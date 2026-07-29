from contextlib import asynccontextmanager
from pathlib import Path
import uuid
import joblib
from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).with_name("model.joblib")
STATE: dict = {}

@asynccontextmanager
async def lifespan(app: FastAPI):
    if MODEL_PATH.exists():
        STATE.update(joblib.load(MODEL_PATH))
    yield
    STATE.clear()

app = FastAPI(title="Loan risk API", version="1.0.0", lifespan=lifespan)

class LoanRequest(BaseModel):
    annual_income: float = Field(gt=0, le=100_000_000)
    loan_amount: float = Field(gt=0, le=100_000_000)
    credit_score: int = Field(ge=300, le=850)
    debt_to_income: float = Field(ge=0, le=2)
    employment_months: int = Field(ge=0, le=900)

class PredictionResponse(BaseModel):
    default_probability: float
    decision: bool
    model_version: str

@app.middleware("http")
async def add_request_id(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Request-ID"] = request.headers.get("X-Request-ID", str(uuid.uuid4()))
    return response

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@app.get("/ready")
def ready() -> dict[str, str]:
    if "model" not in STATE:
        raise HTTPException(status_code=503, detail="model unavailable")
    return {"status": "ready"}

@app.get("/version")
def version() -> dict[str, str]:
    return {"api": app.version, "model": STATE.get("version", "unavailable")}

@app.post("/predict", response_model=PredictionResponse)
def predict(item: LoanRequest) -> PredictionResponse:
    if "model" not in STATE:
        raise HTTPException(status_code=503, detail="model unavailable")
    row = [[getattr(item, f) for f in STATE["features"]]]
    probability = float(STATE["model"].predict_proba(row)[0, 1])
    return PredictionResponse(default_probability=probability, decision=probability >= 0.5, model_version=STATE["version"])
