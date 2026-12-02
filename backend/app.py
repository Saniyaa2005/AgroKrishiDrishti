
from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware

from backend.class_mapping import load_class_mapping
from backend.config import MAX_IMAGE_SIZE_MB, ALLOWED_IMAGE_TYPES
from backend.model_service import predict_image, predict_gradcam_image
from backend.disease_info import get_disease_info
from backend.translations.translation_service import (
    SUPPORTED_LANGUAGES,
    translate_disease_info,
)


app = FastAPI(
    title="AgroKrishiDrishti API",
    description="Multi-crop leaf disease detection API",
    version="1.1.0"
)


# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to AgroKrishiDrishti API",
        "status": "running"
    }


# Health check endpoint
@app.get("/health")
def health():
    return {
        "status": "healthy",
        "project": "AgroKrishiDrishti",
        "inference": "local"
    }


# Get all supported disease classes
@app.get("/classes")
def get_classes():
    try:
        classes = load_class_mapping()

        return {
            "total_classes": len(classes),
            "classes": classes
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Could not load class mapping."
        )


# Standard disease prediction endpoint

# Grad-CAM explainable prediction endpoint
@app.post("/predict_gradcam")
async def predict_gradcam(
    file: UploadFile = File(...),
    selected_crop: str = Form(default="")
):
    try:
        if file.content_type not in ALLOWED_IMAGE_TYPES:
            raise HTTPException(
                status_code=400,
                detail="Unsupported image format. Use JPG, PNG, or WEBP."
            )

        image_bytes = await file.read(
            MAX_IMAGE_SIZE_MB * 1024 * 1024 + 1
        )

        if not image_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded image is empty."
            )

        if len(image_bytes) > MAX_IMAGE_SIZE_MB * 1024 * 1024:
            raise HTTPException(
                status_code=400,
                detail="Image exceeds the 10 MB upload limit."
            )

        result = predict_gradcam_image(
            image_bytes,
            filename=file.filename,
            content_type=file.content_type,
            selected_crop=selected_crop or None
        )

        return {
            "success": True,
            "filename": file.filename,
            **result
        }

    except HTTPException:
        raise

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Grad-CAM prediction failed. Check backend logs."
        )

    finally:
        await file.close()

# Multilingual disease information endpoint
@app.get("/disease-info/{class_name}")
def disease_information(class_name: str, language: str = "en"):
    """Return disease information in the requested language."""

    language = language.lower().strip()

    if language not in SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=400,
            detail="Unsupported language. Use a supported language code."
        )

    info = get_disease_info(class_name)

    if info is None:
        raise HTTPException(
            status_code=404,
            detail=f"Disease information not found for {class_name}"
        )

    translated_info = translate_disease_info(
        info,
        language,
        class_name=class_name,
    )

    return {
        "success": True,
        "language": language,
        "translation_available": (
            language == "en" or translated_info != info
        ),
        **translated_info,
    }
