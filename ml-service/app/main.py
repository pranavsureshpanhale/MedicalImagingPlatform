from collections import deque
from typing import Annotated

from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.core.config import settings
from app.services.predictor import CovidPredictor, Prediction
from app.services.preprocessing import preprocess_image, validate_filename


class HealthResponse(BaseModel):
    status: str
    service: str
    model_version: str


class PredictionResponse(BaseModel):
    prediction_id: str
    scan_id: str | None
    label: str
    confidence: float
    risk_level: str
    probabilities: dict[str, float]
    heatmap_png_base64: str
    model_version: str
    created_at: str


class UploadResponse(BaseModel):
    image_id: str
    filename: str
    status: str


app = FastAPI(
    title="HealthAI AI Prediction Service",
    description="Versioned medical image preprocessing and COVID abnormality prediction API.",
    version="0.1.0",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

predictor = CovidPredictor()
history: deque[Prediction] = deque(maxlen=settings.max_history)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        service=settings.service_name,
        model_version=settings.model_version,
    )


@app.post("/api/v1/predictions/upload-image", response_model=UploadResponse)
async def upload_image(file: Annotated[UploadFile, File(...)]) -> UploadResponse:
    validate_filename(file.filename)
    content = await file.read()
    if not content:
        raise HTTPException(status_code=400, detail="Image payload is empty")
    return UploadResponse(
        image_id=f"img_{abs(hash((file.filename, len(content))))}",
        filename=file.filename or "scan",
        status="accepted",
    )


@app.post("/api/v1/predictions/predict", response_model=PredictionResponse)
async def predict(
    file: Annotated[UploadFile, File(...)],
    scan_id: Annotated[str | None, Form()] = None,
) -> PredictionResponse:
    try:
        validate_filename(file.filename)
        preprocessed = preprocess_image(await file.read())
        prediction = predictor.predict(preprocessed, scan_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    history.appendleft(prediction)
    return PredictionResponse(
        prediction_id=prediction.prediction_id,
        scan_id=prediction.scan_id,
        label=prediction.label,
        confidence=prediction.confidence,
        risk_level=prediction.risk_level,
        probabilities=prediction.probabilities,
        heatmap_png_base64=prediction.heatmap_png_base64,
        model_version=prediction.model_version,
        created_at=prediction.created_at,
    )


@app.get("/api/v1/predictions/history", response_model=list[PredictionResponse])
def prediction_history() -> list[PredictionResponse]:
    return [PredictionResponse(**prediction.__dict__) for prediction in history]

