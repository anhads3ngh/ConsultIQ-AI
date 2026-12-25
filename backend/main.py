from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from .finance import Scenario, calculate, sensitivity
from .classifier import classify
from .store import save, list_recent

ROOT = Path(__file__).resolve().parents[1]
app = FastAPI(title="ConsultIQ AI", version="2.0.0", description="Synthetic-data consulting prototype. No authentication: local demo only.")

class Process(BaseModel):
    description: str = Field(min_length=5,max_length=1000)
    sensitive: bool = False

class Assessment(BaseModel):
    process: Process
    scenario: Scenario

@app.get("/api/health")
def health():
    return {"status":"ok","mode":"local-demo"}

@app.post("/api/classify")
def predict(process: Process):
    return classify(process.description,process.sensitive)

@app.post("/api/business-case")
def business_case(scenario: Scenario):
    return {"metrics":calculate(scenario),"sensitivity":sensitivity(scenario)}

@app.post("/api/assessments",status_code=201)
def create_assessment(a: Assessment):
    return save({"process":a.process.model_dump(),"scenario":a.scenario.model_dump(),
                 "classification":predict(a.process),"business_case":business_case(a.scenario)})

@app.get("/api/assessments")
def assessments():
    return list_recent()

@app.get("/")
def home():
    return FileResponse(ROOT/"index.html")

@app.get("/model.js")
def model():
    return FileResponse(ROOT/"model.js",media_type="application/javascript")

@app.get("/workspace.js")
def workspace():
    return FileResponse(ROOT/"workspace.js",media_type="application/javascript")

@app.get("/workspace.css")
def styles():
    return FileResponse(ROOT/"workspace.css",media_type="text/css")
