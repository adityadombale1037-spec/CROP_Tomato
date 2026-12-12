#   Cost-Aware Agentic AI for Personalized Crop Disease Treatment Recommendation

##   Project Overview

This project is an AI-based tomato crop disease detection and cost-aware treatment recommendation system.

It uses a YOLO-based image classification model to identify tomato leaf diseases. After disease identification, a Retrieval-Augmented Generation (RAG)-based document retrieval system provides treatment information.

The system compares treatment costs based on the farmer's farm size and available budget and identifies the lowest-cost affordable option in the demo dataset.

##   Objectives

- Detect tomato leaf diseases using AI.
- Estimate the affected area and disease severity.
- Retrieve relevant treatment information.
- Calculate treatment costs based on farm size.
- Compare treatment options with the available budget.
- Identify affordable options from the available dataset.

##   Key Features

1. **Disease Detection:** Identifies tomato diseases from uploaded leaf images.
2. **Affected Area Estimation:** Estimates the percentage of affected leaf area.
3. **Severity Classification:** Displays an estimated severity level.
4. **Treatment Information:** Retrieves treatment details from disease-specific documents.
5. **Cost Calculation:** Calculates the estimated treatment cost for the selected farm size.
6. **Budget Comparison:** Identifies options within and over the given budget.
7. **Affordable Option Selection:** Selects the lowest-cost affordable option from the demo dataset.

##   Supported Tomato Diseases

- Bacterial Spot
- Early Blight
- Late Blight
- Yellow Leaf Curl Virus
- Healthy Leaf

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| YOLO | Tomato leaf disease classification |
| Flask | Web application framework |
| RAG-based retrieval | Treatment document retrieval |
| HTML | Webpage structure |
| CSS | Webpage styling |
| JavaScript | Frontend interactions |
| JSON | Treatment information and cost dataset |
| OpenCV | Image processing |

##   Project Workflow

1. Farmer uploads a tomato leaf image.
2. Farmer enters farm size and available budget.
3. YOLO model predicts the disease class.
4. The system estimates affected area and severity.
5. The retrieval system fetches relevant treatment information.
6. The cost calculator calculates treatment costs.
7. The system compares costs with the farmer's budget.
8. The website displays the treatment comparison and lowest-cost affordable option.

##   Project Structure

```text
CROP_Tomato/
│
├── app.py
├── agent.py
├── disease_detection.py
├── severity.py
├── rag_system.py
├── cost_calculator.py
├── price_search.py
│
├── models/
│   └── best.pt
│
├── database/
│   └── treatment_data.json
│
├── documents/
│   ├── bacterial_spot.txt
│   ├── early_blight.txt
│   ├── late_blight.txt
│   ├── yellow_leaf_curl.txt
│   └── healthy.txt
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── uploads/
│
├── requirements.txt
└── README.md
```

##   Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/adityadombale1037-spec/CROP_Tomato.git
```

### 2. Open the Project Folder

```bash
cd CROP_Tomato
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

```text
http://127.0.0.1:5000
```

##   Example Output

The system displays:

- Detected tomato disease
- Prediction confidence
- Estimated affected area
- Estimated disease severity
- Treatment information
- Treatment cost per acre
- Total cost based on farm size
- Budget status
- Lowest-cost affordable option

##   Disclaimer

This project is developed for academic and seminar demonstration purposes.

The disease classification model is trained using a PlantVillage dataset and may not provide reliable predictions for all real-world field images. Affected-area estimation is approximate.

Treatment information and prices are demonstration/research data. The lowest-cost option is not necessarily the most effective or agronomically suitable treatment. Always verify pesticide registration, crop-specific label instructions, dosage, and safety precautions with qualified agricultural experts before actual use.

##   Developer

**Aditya Dombale**

Department of Computer Engineering

##  Project Type

Academic Project / AI and Machine Learning