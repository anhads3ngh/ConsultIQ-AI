from fastapi.testclient import TestClient
from backend.main import app
from backend.classifier import classify
from backend.finance import Scenario,calculate

client=TestClient(app)
S={"hours":4000,"rate":50,"potential":55,"adoption":80,"cost":30000,"opex":10000}
P={"description":"summarize long meeting notes","sensitive":False}

def test_health():
    assert client.get("/api/health").json()["status"]=="ok"

def test_finance():
    m=calculate(Scenario(**S))
    assert m["hours"]==1760 and m["net"]==78000 and m["roi"]==160

def test_zero_cost():
    assert calculate(Scenario(**{**S,"cost":0}))["roi"] is None

def test_negative_benefit():
    assert calculate(Scenario(**{**S,"hours":0}))["payback"] is None

def test_invalid():
    assert client.post("/api/business-case",json={**S,"adoption":101}).status_code==422

def test_sensitivity():
    result=client.post("/api/business-case",json=S).json()
    assert [s["adoption"] for s in result["sensitivity"]]==[60,80,100]
    assert [s["net"] for s in result["sensitivity"]]==[56000,78000,100000]

def test_sensitive():
    assert classify("approve medical diagnosis")["requires_review"]
    assert classify("send weekly report",True)["recommendation"]=="human_review"

def test_unknown():
    assert classify("zzzz qqqqq")["requires_review"]

def test_classifier():
    r=client.post("/api/classify",json=P).json()
    assert r["prediction"]=="ai_assist"
    assert abs(sum(r["scores"].values())-1)<1e-8

def test_persistence(tmp_path,monkeypatch):
    monkeypatch.setenv("CONSULTIQ_DB",str(tmp_path/"test.sqlite3"))
    r=client.post("/api/assessments",json={"process":P,"scenario":S})
    assert r.status_code==201
    assert client.get("/api/assessments").json()[0]["id"]==r.json()["id"]

def test_frontend():
    for path in ("/","/model.js","/workspace.js","/workspace.css"):
        assert client.get(path).status_code==200
