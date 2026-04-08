from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from model import predict_food

app = Flask(__name__)
CORS(app)

UPLOAD_FOLDER = "uploads"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# ---------- HOME ----------
@app.route('/')
def home():
    return "✅ Backend running!"

# ---------- PREDICT ----------
@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']

    if file.filename == '':
        return jsonify({"error": "No selected file"}), 400

    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    result = predict_food(filepath)

    return jsonify(result)

# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=True, port=5000)