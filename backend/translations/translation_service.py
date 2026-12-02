import json
from pathlib import Path

TRANSLATION_DIR = Path(__file__).parent

TRANSLATION_FILE = TRANSLATION_DIR / "disease_translations.json"
LANGUAGE_FILE = TRANSLATION_DIR / "language_config.json"


def load_translations():
    try:
        with open(TRANSLATION_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def load_languages():
    try:
        with open(LANGUAGE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


TRANSLATIONS = load_translations()
SUPPORTED_LANGUAGES = load_languages()


def translate_disease_info(disease_info, language, class_name=None):
    if not disease_info or language == "en":
        return disease_info

    if language not in SUPPORTED_LANGUAGES:
        return disease_info

    disease_name = disease_info.get("disease")

    translated_entry = TRANSLATIONS.get(language, {}).get(class_name, {}) if class_name else {}

    if not translated_entry and disease_name:
        translated_entry = TRANSLATIONS.get(language, {}).get(disease_name, {})

    if not translated_entry:
        return disease_info

    result = disease_info.copy()

    for field, translated_value in translated_entry.items():
        if translated_value not in ("", None, []):
            result[field] = translated_value

    result["language"] = language
    return result
