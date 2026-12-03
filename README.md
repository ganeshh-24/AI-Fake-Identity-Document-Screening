# AI-Based Fake Identity & Document Screening System

**Smart India Hackathon 2026**  
**Problem Statement ID:** 26188  
**Theme:** Blockchain & Cybersecurity  
**Team:** Innovators

## Project overview
A defensive screening prototype that accepts an authorized sample document, extracts readable text where OCR is available, performs a few basic quality/consistency checks, calculates a SHA-256 file fingerprint, and displays a prototype risk indicator for human review.

This is an educational MVP, not a production identity-verification service. It does not connect to government databases, verify document chips/signatures, detect sophisticated image manipulation, or prove that a document is genuine.

## Features in this version
- Document ingestion for PNG, JPG, JPEG, and PDF
- OCR text extraction for images (Tesseract)
- PDF text extraction (PyMuPDF)
- Basic image quality checks
- SHA-256 integrity fingerprint
- Explainable prototype risk indicator
- Downloadable screening summary
- Human-review warning

## Tech stack
- Python
- Streamlit
- Tesseract OCR
- Pillow
- PyMuPDF

## Run locally

### 1. Install Python
Install Python 3.10 or newer. During Windows installation, enable **Add Python to PATH**.

### 2. Install Tesseract OCR
The Python package `pytesseract` is only a connector. Tesseract OCR itself must also be installed.

- Windows: install the Tesseract OCR application, then ensure its installation folder is on PATH.
- Ubuntu/Debian: `sudo apt install tesseract-ocr`
- macOS (Homebrew): `brew install tesseract`

### 3. Open the project folder in VS Code
Open a terminal in this folder and run:

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell**
```powershell
.\venv\Scripts\Activate.ps1
```

**macOS/Linux**
```bash
source venv/bin/activate
```

### 4. Install Python packages
```bash
python -m pip install -r requirements.txt
```

### 5. Start the application
```bash
streamlit run app.py
```

The app opens in your browser. Use only sample documents that you are authorized to process. Do not upload real identity documents to a public demo.

## Repository structure

```text
AI_Fake_Identity_Document_Screening/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Important limitations
- The risk indicator is rule-based and is not a trained AI model.
- A SHA-256 hash detects whether the exact file bytes change; it does not authenticate the issuer.
- OCR can make mistakes, especially with blurry, rotated, or low-quality images.
- No face recognition or biometric matching is implemented in this MVP.
- Final decisions must be made by authorized human reviewers using lawful, trusted sources.

## Future enhancements
- Issuer-authorized API verification
- Signed QR / cryptographic signature validation
- Document-field consistency rules for supported document types
- Tamper-detection model evaluated on a properly licensed dataset
- Role-based access, audit logging, encryption, and privacy-preserving retention controls
- Human-review dashboard and feedback workflow

## Team
Innovators
