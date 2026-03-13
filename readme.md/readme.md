# 🛒 AI-Based Product Demand Prediction System

A full-stack machine learning application that predicts product demand on the Daraz e-commerce platform based on customer ratings, reviews, price, seller rating, and product category.

---

## 📌 Project Overview

This system helps businesses estimate how much of a product should be produced or stocked, based on customer sentiment and product popularity. It uses a trained Random Forest model served via a Flask API and a React frontend dashboard.

---

## 🧠 Tech Stack

| Layer | Technology |
|-------|------------|
| Machine Learning | Python, Scikit-learn, Pandas, NumPy |
| Model Saving | Joblib |
| Backend API | Flask, Flask-CORS |
| Frontend | ReactJS, Vite |
| Notebook | Jupyter Notebook |

---

## 📁 Project Structure

```
DARAZ PREDICTTION/
│
├── backend/
│   ├── app.py                        # Flask API
│   ├── notebooks/
│   │   └── demand_prediction.ipynb   # Jupyter notebook (training)
│   └── model/
│       ├── demand_model.pkl          # Trained ML model
│       ├── scaler.pkl                # Feature scaler
│       └── label_encoder.pkl         # Category encoder
│
└── my-prediction-app/
    └── src/
        └── App.jsx                   # React frontend
```

---

## ⚙️ Features

- Predicts product demand based on:
  - Product Rating (1–5)
  - Number of Reviews
  - Price (PKR)
  - Seller Rating (1–5)
  - Product Category
- Input validation on both frontend and backend
- Demand level classification: Low / Medium / High / Very High
- Clean REST API with `/predict` endpoint
- Responsive React dashboard

---

## 🚀 How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/hafsa031/daraz-demand-prediction.git
cd daraz-demand-prediction
```

### 2. Install Backend Dependencies
```bash
pip install flask flask-cors scikit-learn pandas numpy joblib
```

### 3. Start the Flask API
```bash
cd backend
python app.py
```
Flask will run at: `http://localhost:5000`

### 4. Install Frontend Dependencies
```bash
cd my-prediction-app
npm install
```

### 5. Start the React Frontend
```bash
npm run dev
```
React will run at: `http://localhost:5173`

---

## 📡 API Endpoints

### `GET /`
Returns API status.

**Response:**
```json
{
  "message": "API is running!",
  "status": "ok"
}
```

### `POST /predict`
Returns predicted demand for a product.

**Request Body:**
```json
{
  "product_rating": 4.5,
  "review_count": 1200,
  "price": 2500,
  "seller_rating": 4.2,
  "category": "Electronics"
}
```

**Response:**
```json
{
  "success": true,
  "predicted_demand": 187,
  "demand_level": "Medium",
  "input_data": { ... }
}
```

---

## ✅ Valid Categories

```
Electronics | Fashion | Home & Living | Beauty | Sports | Books
```

---

## 📊 Model Details

| Property | Value |
|----------|-------|
| Algorithm | Random Forest Regressor |
| Training Samples | 800 |
| Test Samples | 200 |
| Evaluation Metric | MAE, RMSE |
| Features | 5 (rating, reviews, price, seller rating, category) |

---

## 👩‍💻 Author

**Hafsa** — University of Engineering and Technology Taxila

---

## 📄 License

This project is for educational purposes.