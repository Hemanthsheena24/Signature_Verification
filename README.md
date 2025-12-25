# Offline Handwritten Signature Verification

This is a web application for verifying handwritten signatures using Offline Signature Verification (OSV) methodology with Histogram of Oriented Gradients (HOG) for feature extraction and Support Vector Machine (SVM) for classification.

## Algorithm

“We use OCR hOG for feature extraction and SVM for classification to verify whether two offline handwritten signature images are genuine or forged.”

## Features

- Upload original (reference) signature image
- Upload test (verification) signature image
- Preprocessing: Grayscale conversion, Gaussian blur, Otsu thresholding, resizing
- Feature extraction using HOG
- Similarity computation using cosine similarity (simulating SVM classification)
- Decision: Genuine if similarity >= 0.8, else Forged

## Installation

1. Install Python 3.13+
2. Clone or download the project
3. Install dependencies: `pip install -r backend/requirements.txt`
4. Run the app: `python run.py`
5. Open http://127.0.0.1:5000 in browser

### Using Docker

1. Install Docker and Docker Compose
2. Run: `docker-compose up --build`
3. Access backend at http://localhost:5000
4. Access frontend static files at http://localhost:8080

## Usage

1. Login with any email and password (both fields required)
2. Upload the original signature image.
3. Upload the test signature image.
4. Click "Verify Signature".
5. View the result: Genuine or Forged.

## Project Structure

```
clgproject/
├── backend/
│   ├── app.py                 # Flask backend application
│   ├── requirements.txt       # Python dependencies
│   ├── models/               # ML models (if any)
│   ├── uploads/              # Uploaded signature images
│   └── Dockerfile            # Docker for backend
├── frontend/
│   ├── static/
│   │   ├── css/
│   │   │   └── style.css     # Application styles
│   │   └── js/
│   │       └── script.js     # Frontend JavaScript
│   └── templates/
│   │   ├── index.html        # Main upload page
│   │   ├── result.html       # Results display page
│   │   └── login.html       # Login page
│   └── Dockerfile           # Docker for frontend
├── .github/
│   └── copilot-instructions.md
├── docker-compose.yml        # Docker compose setup
├── package.json              # Node.js metadata
├── package-lock.json         # Node.js lockfile
├── run.py                    # Main entry point
└── README.md                 # This file
```
## C:/Users/user/AppData/Local/Programs/Python/Python313/python.exe run.py