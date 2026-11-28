from pathlib import Path

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "efficientnet_b0_finetuned.keras"
CLASS_MAPPING_PATH = PROJECT_ROOT / "artifacts" / "class_mapping.json"

# Model input settings
IMAGE_SIZE = (224, 224)
NUM_CLASSES = 32
TOP_K = 3

# Upload settings
MAX_IMAGE_SIZE_MB = 10
ALLOWED_IMAGE_TYPES = {"image/jpeg", "image/png", "image/webp"}
