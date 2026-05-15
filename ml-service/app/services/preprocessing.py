import base64
from dataclasses import dataclass

import cv2
import numpy as np


SUPPORTED_EXTENSIONS = (".png", ".jpg", ".jpeg", ".dcm")


@dataclass(frozen=True)
class PreprocessedImage:
    tensor: np.ndarray
    grayscale: np.ndarray
    heatmap_png_base64: str


def validate_filename(filename: str | None) -> None:
    if not filename or not filename.lower().endswith(SUPPORTED_EXTENSIONS):
        supported = ", ".join(SUPPORTED_EXTENSIONS)
        raise ValueError(f"Unsupported scan format. Supported extensions: {supported}")


def preprocess_image(image_bytes: bytes) -> PreprocessedImage:
    if not image_bytes:
        raise ValueError("Image payload is empty")

    encoded = np.frombuffer(image_bytes, dtype=np.uint8)
    image = cv2.imdecode(encoded, cv2.IMREAD_GRAYSCALE)
    if image is None:
        raise ValueError("Could not decode scan image")

    resized = cv2.resize(image, (224, 224), interpolation=cv2.INTER_AREA)
    normalized = resized.astype(np.float32) / 255.0
    tensor = normalized.reshape(1, 224, 224, 1)
    heatmap = _build_probability_heatmap(resized)
    return PreprocessedImage(tensor=tensor, grayscale=resized, heatmap_png_base64=heatmap)


def _build_probability_heatmap(grayscale: np.ndarray) -> str:
    blurred = cv2.GaussianBlur(grayscale, (15, 15), 0)
    edges = cv2.Canny(blurred, 40, 120)
    activation = cv2.addWeighted(blurred, 0.72, edges, 0.28, 0)
    colored = cv2.applyColorMap(activation, cv2.COLORMAP_TURBO)
    success, png = cv2.imencode(".png", colored)
    if not success:
        raise ValueError("Could not encode probability heatmap")
    return base64.b64encode(png.tobytes()).decode("ascii")

