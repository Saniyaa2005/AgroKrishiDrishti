
import os

import requests
from dotenv import load_dotenv

load_dotenv()

CLOUD_API_URL = os.getenv("CLOUD_API_URL", "").rstrip("/")
CLOUD_API_KEY = os.getenv("CLOUD_API_KEY", "")


def predict_image(image_bytes, filename=None, content_type=None):

    if not CLOUD_API_URL or not CLOUD_API_KEY:
        raise RuntimeError("Cloud API configuration is missing.")

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    url = f"{CLOUD_API_URL}/predict"

    headers = {
        "x-api-key": CLOUD_API_KEY
    }

    files = {
        "file": (
            filename or "leaf_image",
            image_bytes,
            content_type or "application/octet-stream"
        )
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            files=files,
            timeout=(15, 120)
        )

        if response.status_code == 400:
            try:
                detail = response.json().get("detail", "Invalid image.")
            except ValueError:
                detail = "Invalid image."
            raise ValueError(detail)

        response.raise_for_status()

        result = response.json()

        if not result.get("success"):
            raise RuntimeError("Cloud prediction was unsuccessful.")

        required_fields = {"prediction", "confidence", "top3"}

        if not required_fields.issubset(result):
            raise RuntimeError("Invalid response from cloud model.")

        return {
            "prediction": result["prediction"],
            "confidence": result["confidence"],
            "top3": result["top3"]
        }

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            "Could not connect to the cloud prediction service."
        ) from error


def predict_gradcam_image(
    image_bytes,
    filename=None,
    content_type=None,
    selected_crop=None
):

    if not CLOUD_API_URL or not CLOUD_API_KEY:
        raise RuntimeError("Cloud API configuration is missing.")

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    url = f"{CLOUD_API_URL}/predict_gradcam"

    headers = {
        "x-api-key": CLOUD_API_KEY
    }

    files = {
        "file": (
            filename or "leaf_image",
            image_bytes,
            content_type or "application/octet-stream"
        )
    }

    # Send the selected crop to the Colab API
    data = {
        "selected_crop": selected_crop or ""
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            files=files,
            data=data,
            timeout=(15, 180)
        )

        if response.status_code == 400:
            try:
                detail = response.json().get(
                    "detail", "Invalid image."
                )
            except ValueError:
                detail = "Invalid image."

            raise ValueError(detail)

        if response.status_code == 401:
            raise RuntimeError("Cloud API authentication failed.")

        response.raise_for_status()

        result = response.json()

        required_fields = {
            "prediction",
            "confidence",
            "top3",
            "gradcam_image"
        }

        if not result.get("success"):
            raise RuntimeError("Grad-CAM prediction was unsuccessful.")

        if not required_fields.issubset(result):
            raise RuntimeError("Invalid Grad-CAM response.")

        if not result["gradcam_image"].startswith(
            "data:image/png;base64,"
        ):
            raise RuntimeError("Invalid Grad-CAM image.")

        return {
            "prediction": result["prediction"],
            "confidence": result["confidence"],
            "top3": result["top3"],
            "gradcam_image": result["gradcam_image"],
            "selected_crop": result.get("selected_crop", "Auto-detect"),
            "prediction_scope": result.get("prediction_scope", "All crops")
        }

    except requests.exceptions.RequestException as error:
        raise RuntimeError(
            "Could not connect to the cloud Grad-CAM service."
        ) from error
