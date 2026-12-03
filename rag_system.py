from pathlib import Path

DOCUMENT_FOLDER = Path("documents")

DISEASE_DOCUMENTS = {
    "Early_blight": "early_blight.txt",
    "Late_blight": "late_blight.txt",
    "Bacterial_spot": "bacterial_spot.txt",
    "Yellow_Leaf_Curl_Virus": "yellow_leaf_curl.txt",
    "Healthy": "healthy.txt"
}


def retrieve_treatment(disease_name):

    document_name = DISEASE_DOCUMENTS.get(disease_name)

    if not document_name:
        return "No treatment document found for this disease."

    document_path = DOCUMENT_FOLDER / document_name

    if not document_path.exists():
        return f"Document not found: {document_name}"

    with open(document_path, "r", encoding="utf-8") as file:
        treatment_information = file.read()

    return treatment_information