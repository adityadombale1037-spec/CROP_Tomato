from ultralytics import YOLO

# Load trained Tomato disease classification model
MODEL_PATH = "models/best.pt"

model = YOLO(MODEL_PATH)


def detect_disease(image_path):

    # Predict disease from image
    results = model.predict(
        source=image_path,
        imgsz=224,
        verbose=False
    )

    result = results[0]

    # Get predicted class
    class_index = result.probs.top1
    disease_name = result.names[class_index]

    # Get confidence score
    confidence = float(result.probs.top1conf) * 100

    return {
        "disease": disease_name,
        "confidence": round(confidence, 2)
    }