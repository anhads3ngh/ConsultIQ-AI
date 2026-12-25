# ConsultIQ AI
An independent AI and automation consulting portfolio, using fictional business processes. Not affiliated with IBM. No client outcomes are claimed.

**Static demo:** https://anhads3ngh.github.io/ConsultIQ-AI/ (requires GitHub Pages enabled).
The static demo supports financial modelling, sensitivity analysis, CSV export, the opportunity register, browser-trained multinomial naive Bayes classification using the same 30 synthetic examples, and localStorage assessment history. The separate Python service uses TF-IDF/logistic regression and SQLite. Model scores are uncalibrated and neither model is externally benchmarked.

## Run full stack locally
Python 3.11–3.12 recommended.
```sh
python -m venv .venv
source .venv/bin/activate # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python -m uvicorn backend.main:app --reload
```
Open http://127.0.0.1:8000 and API docs at http://127.0.0.1:8000/docs.

## Docker
```sh
docker build -t consultiq .
docker run --rm -p 127.0.0.1:8000:8000 -v consultiq-data:/data consultiq
```

## Architecture
Browser (HTML/CSS/JS) → FastAPI → finance service / TF-IDF + logistic regression → SQLite assessment store.
The browser demo works without a Python server; saved history stays on the device. Use fictional data only. The API also implements server-side calculations, validation and sensitivity analysis. The classifier trains on 30 hand-authored synthetic examples at startup; its outputs are uncalibrated and have not been externally benchmarked. It is not an LLM. Explicit sensitive flags, keyword checks and uncertainty trigger human review. These controls are illustrative and do not guarantee safety. No authentication is implemented: run the service locally, with fictional data only. A public backend requires authentication, rate limiting, retention controls and hosting configuration.

## Financial assumptions
Released hours = annual workload × automation potential × adoption. Gross benefit = released hours × loaded hourly rate. Annual net benefit = gross benefit − recurring costs. Year-one ROI = (net benefit − implementation cost) / implementation cost. Payback assumes uniform monthly net benefit. Released capacity is not necessarily cash savings; model excludes ramp-up, taxes and discounting.

## Tests
```sh
python -m pytest -q
node test.js
node --check workspace.js
```
See discovery.md for consulting deliverables. GitHub Actions executes the tests on pushes and pull requests.
