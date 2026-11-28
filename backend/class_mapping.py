import json
from backend.config import CLASS_MAPPING_PATH, NUM_CLASSES


def load_class_mapping():
    if not CLASS_MAPPING_PATH.exists():
        raise FileNotFoundError(
            f"Class mapping not found: {CLASS_MAPPING_PATH}"
        )

    with CLASS_MAPPING_PATH.open("r", encoding="utf-8") as file:
        mapping = json.load(file)

    classes = mapping.get("classes")

    if not isinstance(classes, list):
        raise ValueError("Class mapping must contain a 'classes' list.")

    if len(classes) != NUM_CLASSES:
        raise ValueError(
            f"Expected {NUM_CLASSES} classes, found {len(classes)}."
        )

    if len(set(classes)) != NUM_CLASSES:
        raise ValueError("Duplicate class names found in class mapping.")

    return classes


if __name__ == "__main__":
    class_names = load_class_mapping()
    print(f"Successfully loaded {len(class_names)} classes.")
    for index, name in enumerate(class_names):
        print(f"{index}: {name}")
