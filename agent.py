import json
from pathlib import Path

from disease_detection import detect_disease
from severity import estimate_affected_area
from rag_system import retrieve_treatment
from cost_calculator import compare_treatments

DATABASE_PATH = Path("database/treatment_data.json")


def load_treatment_database():
    with open(DATABASE_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def run_agent(image_path, farm_size, budget):

    # Step 1: Detect Disease
    detection = detect_disease(image_path)

    disease = detection["disease"]
    confidence = detection["confidence"]

    # Step 2: Estimate Affected Area and Severity
    severity_result = estimate_affected_area(
        image_path,
        disease
    )

    affected_area = severity_result["affected_area"]
    severity = severity_result["severity"]

    # Step 3: Healthy Crop
    if disease == "Healthy":
        return {
            "disease": disease,
            "confidence": confidence,
            "affected_area": affected_area,
            "severity": severity,
            "treatment": "No disease detected. Continue regular crop monitoring."
        }

    # Step 4: Retrieve Treatment Information
    treatment = retrieve_treatment(disease)

    database = load_treatment_database()
    treatment_options = database.get(disease, [])

    if not treatment_options:
        return {
            "disease": disease,
            "confidence": confidence,
            "affected_area": affected_area,
            "severity": severity,
            "treatment": treatment,
            "error": "No treatment options available in database."
        }

    # Step 5: Compare Treatment Costs
    comparison = compare_treatments(
        treatment_options,
        farm_size,
        budget
    )

    if "error" in comparison:
        return {
            "disease": disease,
            "confidence": confidence,
            "affected_area": affected_area,
            "severity": severity,
            "treatment": treatment,
            "error": comparison["error"]
        }

    # Step 6: Final Result
    return {
        "disease": disease,
        "confidence": confidence,
        "affected_area": affected_area,
        "severity": severity,

        "treatment": treatment,

        # All treatment details for website display
        "treatment_options": treatment_options,

        # Treatment cost comparison
        "treatment_comparison": comparison
    }