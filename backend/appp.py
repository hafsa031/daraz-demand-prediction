from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np
import os

app = Flask(__name__)
CORS(app)

# ─── Load Saved Model Files ──────────────────────────────────
# Direct paths — no __file__ needed
MODEL_PATH   = 'notebooks/model/demand_model.pkl'
SCALER_PATH  = 'notebooks/model/scaler.pkl'
ENCODER_PATH = 'notebooks/model/label_encoder.pkl'

try:
    model         = joblib.load(MODEL_PATH)
    scaler        = joblib.load(SCALER_PATH)
    label_encoder = joblib.load(ENCODER_PATH)
    print("✅ Model, Scaler, and Encoder loaded successfully")
except Exception as e:
    print(f"❌ Error loading model files: {e}")


@app.route('/', methods=['GET'])
def home():
    return jsonify({"message": "Demand Prediction API is running!", "status": "ok"})


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        rating        = float(data.get('rating'))
        reviews       = int(data.get('reviews'))
        price         = float(data.get('price'))
        seller_rating = float(data.get('seller_rating'))
        category      = str(data.get('category'))

        # Validation
        if not (1 <= rating <= 5):
            return jsonify({"error": "Rating must be between 1 and 5"}), 400
        if reviews < 0:
            return jsonify({"error": "Reviews cannot be negative"}), 400
        if price <= 0:
            return jsonify({"error": "Price must be greater than 0"}), 400
        if not (1 <= seller_rating <= 5):
            return jsonify({"error": "Seller rating must be between 1 and 5"}), 400

        valid_categories = list(label_encoder.classes_)
        if category not in valid_categories:
            return jsonify({"error": f"Invalid category. Choose from: {valid_categories}"}), 400

        # Encode + Scale + Predict
        category_encoded = label_encoder.transform([category])[0]
        input_data       = np.array([[rating, reviews, price, seller_rating, category_encoded]])
        input_scaled     = scaler.transform(input_data)
        prediction       = round(float(model.predict(input_scaled)[0]), 2)

        return jsonify({
            "status"          : "success",
            "predicted_demand": prediction,
            "unit"            : "units"
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=5000)
