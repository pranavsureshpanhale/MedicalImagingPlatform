from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from math import exp
from uuid import uuid4

import cv2
import numpy as np

from app.core.config import settings
from app.services.preprocessing import PreprocessedImage

try:
    import tensorflow as tf
except Exception:  # pragma: no cover - optional model runtime
    tf = None


@dataclass(frozen=True)
class Prediction:
    prediction_id: str
    scan_id: str | None
    label: str
    confidence: float
    risk_level: str
    probabilities: dict[str, float]
    heatmap_png_base64: str
    model_version: str
    created_at: str


class CovidPredictor:
    def __init__(self) -> None:
        self.model = self._load_model()

    def predict(self, image: PreprocessedImage, scan_id: str | None) -> Prediction:
        probabilities = self._predict_with_model(image.tensor) if self.model is not None else self._predict_with_heuristic(image.grayscale)
        label = max(probabilities, key=probabilities.get)
        confidence = round(probabilities[label], 4)
        risk_level = self._risk_level(probabilities["covid_related_abnormality"])

        return Prediction(
            prediction_id=f"pred_{uuid4().hex}",
            scan_id=scan_id,
            label=label,
            confidence=confidence,
            risk_level=risk_level,
            probabilities={key: round(value, 4) for key, value in probabilities.items()},
            heatmap_png_base64=image.heatmap_png_base64,
            model_version=settings.model_version,
            created_at=datetime.now(UTC).isoformat(),
        )

    def _load_model(self):
        if tf is None or not settings.model_path:
            return None
        return tf.keras.models.load_model(settings.model_path)

    def _predict_with_model(self, tensor: np.ndarray) -> dict[str, float]:
        raw = self.model.predict(tensor, verbose=0)[0]
        covid_probability = float(raw[0]) if raw.shape[0] == 1 else float(raw[1])
        covid_probability = _clamp(covid_probability)
        return {
            "normal": 1.0 - covid_probability,
            "covid_related_abnormality": covid_probability,
        }

    def _predict_with_heuristic(self, grayscale: np.ndarray) -> dict[str, float]:
        contrast = float(grayscale.std() / 90.0)
        edges = cv2.Canny(grayscale, 35, 120)
        edge_density = float(np.count_nonzero(edges) / edges.size)
        lower_lung_signal = float(grayscale[90:205, 25:200].mean() / 255.0)

        logit = -1.05 + (1.85 * contrast) + (8.5 * edge_density) + (0.7 * lower_lung_signal)
        covid_probability = _clamp(1 / (1 + exp(-logit)))
        return {
            "normal": 1.0 - covid_probability,
            "covid_related_abnormality": covid_probability,
        }

    def _risk_level(self, covid_probability: float) -> str:
        if covid_probability >= 0.72:
            return "HIGH"
        if covid_probability >= 0.45:
            return "MODERATE"
        return "LOW"


def _clamp(value: float) -> float:
    return max(0.001, min(0.999, value))

