import base64

import cv2
import numpy as np
import tensorflow as tf

from backend.config import MODEL_PATH, TOP_K
from backend.class_mapping import load_class_mapping
from backend.image_preprocessing import preprocess_image


SUPPORTED_CROPS = [
    "Bell_Pepper",
    "Grapes",
    "Paddy",
    "Potato",
    "Tomato",
]

model = None
grad_model = None
class_names = None


def load_model_once():
    global model, grad_model, class_names

    if model is not None:
        return

    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

    for gpu in tf.config.list_physical_devices("GPU"):
        try:
            tf.config.experimental.set_memory_growth(gpu, True)
        except RuntimeError:
            pass

    print("Loading AgroKrishiDrishti model...")

    model = tf.keras.models.load_model(
        MODEL_PATH,
        compile=False
    )

    class_names = load_class_mapping()

    if model.output_shape[-1] != len(class_names):
        raise ValueError("Model output and class mapping do not match.")

    last_conv_layer = model.get_layer("top_conv")

    grad_model = tf.keras.models.Model(
        inputs=model.inputs,
        outputs=[last_conv_layer.output, model.output]
    )

    print("AgroKrishiDrishti model loaded successfully.")
    print("Available GPUs:", tf.config.list_physical_devices("GPU"))


def get_prediction(image_array, selected_crop=None):
    load_model_once()

    predictions = model(
        tf.convert_to_tensor(image_array, dtype=tf.float32),
        training=False
    ).numpy()[0]

    if len(predictions) != len(class_names):
        raise RuntimeError("Unexpected model output size.")

    if selected_crop:
        if selected_crop not in SUPPORTED_CROPS:
            raise ValueError("Invalid crop selection.")

        valid_indices = [
            i for i, name in enumerate(class_names)
            if name.startswith(selected_crop + "___")
        ]
    else:
        valid_indices = list(range(len(class_names)))

    if not valid_indices:
        raise ValueError("No classes found for selected crop.")

    ranked_indices = sorted(
        valid_indices,
        key=lambda i: float(predictions[i]),
        reverse=True
    )

    best_index = ranked_indices[0]

    top3 = [
        {
            "class_name": class_names[index],
            "confidence": round(float(predictions[index]) * 100, 2)
        }
        for index in ranked_indices[:TOP_K]
    ]

    return best_index, predictions, top3


def generate_gradcam(image_array, class_index):
    load_model_once()

    image_tensor = tf.convert_to_tensor(
        image_array,
        dtype=tf.float32
    )

    with tf.GradientTape() as tape:
        conv_outputs, predictions = grad_model(
            image_tensor,
            training=False
        )
        class_score = predictions[:, class_index]

    gradients = tape.gradient(class_score, conv_outputs)

    if gradients is None:
        raise RuntimeError("Could not calculate Grad-CAM gradients.")

    pooled_gradients = tf.reduce_mean(
        gradients,
        axis=(0, 1, 2)
    )

    conv_outputs = conv_outputs[0]

    heatmap = tf.reduce_sum(
        conv_outputs * pooled_gradients,
        axis=-1
    )

    heatmap = tf.maximum(heatmap, 0)

    maximum = tf.reduce_max(heatmap)

    heatmap = heatmap / (
        maximum + tf.keras.backend.epsilon()
    )

    heatmap = heatmap.numpy()

    heatmap = np.ascontiguousarray(heatmap, dtype=np.float32)
    heatmap = cv2.resize(heatmap, (224, 224))

    heatmap_uint8 = np.uint8(255 * heatmap)

    colored_heatmap = cv2.applyColorMap(
        heatmap_uint8,
        cv2.COLORMAP_JET
    )

    original_image = image_array[0].astype(np.uint8)

    original_bgr = cv2.cvtColor(
        original_image,
        cv2.COLOR_RGB2BGR
    )

    overlay = cv2.addWeighted(
        original_bgr,
        0.6,
        colored_heatmap,
        0.4,
        0
    )

    success, encoded_image = cv2.imencode(".png", overlay)

    if not success:
        raise RuntimeError("Could not generate Grad-CAM image.")

    image_base64 = base64.b64encode(
        encoded_image.tobytes()
    ).decode("utf-8")

    return "data:image/png;base64," + image_base64


def predict_image(image_bytes, filename=None, content_type=None):
    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    image_array = preprocess_image(image_bytes, content_type)

    best_index, predictions, top3 = get_prediction(image_array)

    return {
        "prediction": class_names[best_index],
        "confidence": round(float(predictions[best_index]) * 100, 2),
        "top3": top3
    }


def predict_gradcam_image(
    image_bytes,
    filename=None,
    content_type=None,
    selected_crop=None
):
    if not image_bytes:
        raise ValueError("Uploaded image is empty.")

    image_array = preprocess_image(image_bytes, content_type)

    best_index, predictions, top3 = get_prediction(
        image_array,
        selected_crop
    )

    predicted_class = class_names[best_index]

    gradcam_image = generate_gradcam(
        image_array,
        best_index
    )

    detected_crop = predicted_class.split("___")[0]

    return {
        "prediction": predicted_class,
        "confidence": round(float(predictions[best_index]) * 100, 2),
        "top3": top3,
        "gradcam_image": gradcam_image,
        "selected_crop": selected_crop or "Auto-detect",
        "prediction_scope": (
            detected_crop if selected_crop else "All crops"
        )
    }
