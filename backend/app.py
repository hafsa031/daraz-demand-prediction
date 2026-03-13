from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

MODEL_PATH   = r"C:\Users\AK\model\demand_model.pkl"
SCALER_PATH  = r"C:\Users\AK\model\scaler.pkl"
ENCODER_PATH = r"C:\Users\AK\model\label_encoder.pkl"

try:
    model         = joblib.load(MODEL_PATH)
    scaler        = joblib.load(SCALER_PATH)
    label_encoder = joblib.load(ENCODER_PATH)
    print("✅ Model loaded!")
    print("✅ Scaler loaded!")
    print("✅ Label encoder loaded!")
except Exception as e:
    print(f"❌ Error: {e}")
    model = scaler = label_encoder = None


@app.route("/", methods=["GET"])
def home():
    return {"message": "API is running!", "status": "ok"}


@app.route("/predict", methods=["POST"])
def predict():
    if model is None:
        return {"success": False, "error": "Model not loaded"}, 503

    data = request.get_json()
    if not data:
        return {"success": False, "error": "No data provided"}, 400

    try:
        product_rating = float(data.get('product_rating'))
        review_count   = int(data.get('review_count'))
        price          = float(data.get('price'))
        seller_rating  = float(data.get('seller_rating'))
        category       = str(data.get('category'))

        if not (1 <= product_rating <= 5):
            return {"success": False, "error": "Rating must be 1-5"}, 400
        if review_count < 0:
            return {"success": False, "error": "Reviews cannot be negative"}, 400
        if price <= 0:
            return {"success": False, "error": "Price must be positive"}, 400
        if not (1 <= seller_rating <= 5):
            return {"success": False, "error": "Seller rating must be 1-5"}, 400

        category_encoded = label_encoder.transform([category])[0]

        input_data = np.array([[
            product_rating,
            review_count,
            price,
            seller_rating,
            category_encoded
        ]])

        input_scaled     = scaler.transform(input_data)
        prediction       = model.predict(input_scaled)[0]
        predicted_demand = int(max(0, round(float(prediction))))

        if predicted_demand < 100:
            demand_level = "Low"
        elif predicted_demand < 500:
            demand_level = "Medium"
        elif predicted_demand < 1000:
            demand_level = "High"
        else:
            demand_level = "Very High"

        return {
            "success"         : True,
            "predicted_demand": predicted_demand,
            "demand_level"    : demand_level,
            "input_data"      : data
        }

    except Exception as e:
        return {"success": False, "error": str(e)}, 500


if __name__ == "__main__":
    print("Starting server on http://localhost:5000")
    app.run(host="0.0.0.0", port=5000, debug=True)