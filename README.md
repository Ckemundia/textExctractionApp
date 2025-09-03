TextExtraction WebApp (Flask + Tesseract)

A simple web application that extracts text from images using Tesseract OCR and Flask.
Supports multiple image uploads and allows downloading the extracted text as a .txt file.

Features
Upload one or more images (JPG, PNG, etc.).
Extract text from images using Tesseract OCR
View extracted text directly in the browser.
Download results as a plain text file.

Requirements

Python 3.8+
Tesseract OCR
installed and available in your system PATH.
Installation

Clone the repo:

git clone https://github.com/your-username/ocrWebApp.git
cd ocrWebApp


Create virtual environment:

python -m venv .venv
source .venv/bin/activate   # On Linux/macOS
.venv\Scripts\activate      # On Windows


Install dependencies:

pip install -r requirements.txt
Verify Tesseract installation:
tesseract --version


If you see version info, you’re good to go!!
