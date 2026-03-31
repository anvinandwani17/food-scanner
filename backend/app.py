from flask import Flask, request, jsonify
import os
from tensorflow.keras.applications.mobilenet import MobileNet, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np

# ---------- INIT ----------
app = Flask(__name__)
UPLOAD_FOLDER = "uploads"

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load model once (IMPORTANT)
model = MobileNet(weights='imagenet')

# ---------- FOOD DATA ----------
food_info = {
    "apple": {"calories": "52 kcal", "tip": "Boosts immunity 🍏"},
    "banana": {"calories": "89 kcal", "tip": "Instant energy 🍌"},
    "orange": {"calories": "47 kcal", "tip": "Rich in Vitamin C 🍊"},
    "broccoli": {"calories": "34 kcal", "tip": "Very nutritious 🥦"},
    "carrot": {"calories": "41 kcal", "tip": "Good for eyesight 🥕"}
}

# ---------- GEN AI STYLE ADVICE ----------
def generate_advice(food):
    tips = {
        "apple": "Eating apples daily improves digestion and strengthens immunity.",
        "banana": "Bananas are perfect pre-workout food due to high potassium.",
        "orange": "Oranges help boost immunity and improve skin health.",
        "broccoli": "Broccoli is rich in fiber and helps detox your body.",
        "carrot": "Carrots are great for vision and glowing skin."
    }
    return tips.get(food, "Maintain a balanced diet and stay healthy!")

# ---------- AI PREDICTION ----------
def predict_food(img_path):
    img = image.load_img(img_path, target_size=(224, 224))
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = preprocess_input(img_array)

    preds = model.predict(img_array)
    decoded = decode_predictions(preds, top=3)[0]

    return decoded

# ---------- API ROUTE ----------
@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"})

    file = request.files['file']
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
    file.save(filepath)

    predictions = predict_food(filepath)

    for _, label, confidence in predictions:
        label = label.lower()

        for food in food_info:
            if food in label:
                return jsonify({
                    "food": food,
                    "calories": food_info[food]["calories"],
                    "tip": food_info[food]["tip"],
                    "advice": generate_advice(food),
                    "confidence": float(confidence)
                })

    return jsonify({
        "message": "Food not recognized. Try another image."
    })

# ---------- RUN ----------
if __name__ == '__main__':
    app.run(debug=True)