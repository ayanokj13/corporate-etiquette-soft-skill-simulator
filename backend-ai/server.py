from flask import Flask, request, jsonify
from flask_cors import CORS
from pypdf import PdfReader
import time

app = Flask(__name__)

# 1. Enable CORS for Angular (Port 4200)
CORS(app, origins=["http://localhost:4200"])

@app.route('/api/pdf/analyze', methods=['POST'])
def analyze_pdf():
    try:
        # Check if file is present
        if 'file' not in request.files:
            return jsonify({"error": "No file uploaded"}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({"error": "No file selected"}), 400

        print(f"Received file: {file.filename}")

        # Read PDF
        reader = PdfReader(file)
        text_content = ""
        for page in reader.pages:
            text_content += page.extract_text() + "\n"

        # Simulate AI Processing
        time.sleep(1) # Shortened delay for testing
        word_count = len(text_content.split())
        preview = text_content[:200].replace('\n', ' ')

        # AI Response Format
        ai_response = f"""
### 🤖 AI Analysis Report

**File Name:** {file.filename}
**Word Count:** {word_count} words

---

#### 🔍 Executive Summary
Based on the document uploaded, here is a breakdown of the content:

> "{preview}..."

#### 💡 Key Suggestions
1. **Clarity:** The document appears to contain technical content.
2. **Formatting:** Consider using more bullet points.
3. **Action Items:** Review the requirements listed in the document.

*(This is a simulated AI response.)*
"""

        # Return the string directly as JSON
        return jsonify(ai_response)

    except Exception as e:
        print(f"Error processing PDF: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    print("Starting Python AI Server on Port 5000...")
    # CHANGED PORT TO 5000 TO AVOID CONFLICT
    app.run(port=5000, debug=True)