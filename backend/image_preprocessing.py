from io import BytesIO

import numpy as np
from PIL import Image, UnidentifiedImageError

from backend.config import (
    IMAGE_SIZE,
    MAX_IMAGE_SIZE_MB,
    ALLOWED_IMAGE_TYPES,
)


def preprocess_image(image_bytes: bytes, content_type: str):
    if content_type not in ALLOWED_IMAGE_TYPES:
        raise ValueError("Unsupported image format. Use JPG, PNG, or WEBP.")

    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    max_bytes = MAX_IMAGE_SIZE_MB * 1024 * 1024

    if len(image_bytes) > max_bytes:
        raise ValueError("Image exceeds the 10 MB upload limit.")

    try:
        with Image.open(BytesIO(image_bytes)) as image:
            image = image.convert("RGB")
            image = image.resize(IMAGE_SIZE)
            image_array = np.asarray(image, dtype=np.float32)

    except (UnidentifiedImageError, OSError):
        raise ValueError("The uploaded file is not a valid image.")

    return np.expand_dims(image_array, axis=0)
