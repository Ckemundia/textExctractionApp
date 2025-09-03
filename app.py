from flask import Flask, request, jsonify, render_template, send_file
import pytesseract
from PIL import Image
import io
import os
import tempfile
import pytesseract

pytesseract.pytesseract.tesseract_cmd = r"D:\Program Files\Tesseract-OCR\tesseract.exe"


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = tempfile.gettempdir()

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/upload", methods=["POST"])
def upload_files():
    if "files" not in request.files:
        return jsonify({"error": "No files uploaded"}), 400

    uploaded_files = request.files.getlist("files")
    extracted_texts = []

    for file in uploaded_files:
        try:
            image = Image.open(file.stream)
            text = pytesseract.image_to_string(image)
            extracted_texts.append(text.strip())
        except Exception as e:
            extracted_texts.append(f"Error processing {file.filename}: {str(e)}")

    combined_text = "\n\n---\n\n".join(extracted_texts)

    # Save to temp file
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], "extracted_text.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(combined_text)

    return jsonify({
        "extracted_text": combined_text,
        "download_url": "/download"
    })

@app.route("/download")
def download_text():
    output_path = os.path.join(app.config['UPLOAD_FOLDER'], "extracted_text.txt")
    return send_file(output_path, as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)
