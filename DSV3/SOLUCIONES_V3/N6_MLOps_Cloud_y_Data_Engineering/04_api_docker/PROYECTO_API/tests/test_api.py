from pathlib import Path
import importlib.util
import sys
from fastapi.testclient import TestClient

APP_FILE = Path(__file__).resolve().parents[1] / "app.py"
spec = importlib.util.spec_from_file_location("solution_api", APP_FILE)
module = importlib.util.module_from_spec(spec)
sys.modules["solution_api"] = module
assert spec.loader is not None
spec.loader.exec_module(module)

VALID = {"annual_income": 600000, "loan_amount": 100000, "credit_score": 700, "debt_to_income": 0.25, "employment_months": 48}

def test_contract_and_status_codes():
    with TestClient(module.app) as client:
        assert client.get("/health").status_code == 200
        assert client.get("/ready").status_code == 200
        assert client.get("/version").status_code == 200
        response = client.post("/predict", json=VALID)
        assert response.status_code == 200
        body = response.json()
        assert 0 <= body["default_probability"] <= 1
        assert "X-Request-ID" in response.headers
        assert client.post("/predict", json={**VALID, "credit_score": 100}).status_code == 422
