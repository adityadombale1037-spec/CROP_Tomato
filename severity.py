import cv2
import numpy as np


def estimate_affected_area(image_path, disease_name):

    # Healthy crop has no detected disease
    if disease_name == "Healthy":
        return {
            "affected_area": 0.0,
            "severity": "Healthy"
        }

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read uploaded image")

    # Resize image
    image = cv2.resize(image, (500, 500))

    # Convert image to HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # Identify possible leaf region
    leaf_mask = cv2.inRange(
        hsv,
        np.array([5, 30, 30]),
        np.array([100, 255, 255])
    )

    # Identify possible affected regions
    brown_mask = cv2.inRange(
        hsv,
        np.array([0, 40, 20]),
        np.array([20, 255, 180])
    )

    yellow_mask = cv2.inRange(
        hsv,
        np.array([20, 40, 40]),
        np.array([40, 255, 255])
    )

    affected_mask = cv2.bitwise_or(
        brown_mask,
        yellow_mask
    )

    # Count leaf pixels
    leaf_pixels = cv2.countNonZero(leaf_mask)

    if leaf_pixels == 0:
        return {
            "affected_area": 0.0,
            "severity": "Unable to Estimate"
        }

    # Count affected pixels inside leaf region
    affected_inside_leaf = cv2.bitwise_and(
        affected_mask,
        leaf_mask
    )

    affected_pixels = cv2.countNonZero(
        affected_inside_leaf
    )

    percentage = (affected_pixels / leaf_pixels) * 100

    percentage = min(round(percentage, 2), 100)

    # Calculate severity
    if percentage <= 10:
        severity = "Low"
    elif percentage <= 30:
        severity = "Moderate"
    else:
        severity = "High"

    return {
        "affected_area": percentage,
        "severity": severity
    }