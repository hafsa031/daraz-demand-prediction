import React, { useState } from 'react';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    product_rating: 4.0,
    review_count: 100,
    price: 299.99,
    seller_rating: 4.0,
    category: 'Electronics'
  });
  
  const [prediction, setPrediction] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const categories = [
    'Electronics', 'Fashion', 'Home & Living', 
    'Beauty', 'Sports', 'Books'
];

  const handleInputChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: name === 'category' ? value : parseFloat(value) || 0
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    
    try {
      const response = await fetch('http://127.0.0.1:5000/predict', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(formData)
      });
      
      const result = await response.json();
      
      if (result.success) {
        setPrediction(result);
      } else {
        setError(result.error);
      }
    } catch (err) {
      setError('Failed to connect to server. Make sure backend is running!');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="App">
      <header>
        <h1>🎯 AI Product Demand Predictor</h1>
        <p>Enter product details to predict demand</p>
      </header>

      <main style={{ maxWidth: '800px', margin: '0 auto', padding: '20px' }}>
        <form onSubmit={handleSubmit} style={{ marginBottom: '30px' }}>
          <div className="form-grid">

            <div className="form-group">
              <label>Product Rating (1-5):</label>
              <input
                type="number"
                name="product_rating"
                min="1" max="5" step="0.1"
                value={formData.product_rating}
                onChange={handleInputChange}
                required
              />
            </div>

            <div className="form-group">
              <label>Review Count:</label>
              <input
                type="number"
                name="review_count"
                min="0"
                value={formData.review_count}
                onChange={handleInputChange}
                required
              />
            </div>

            <div className="form-group">
              <label>Price ($):</label>
              <input
                type="number"
                name="price"
                min="0.01" step="0.01"
                value={formData.price}
                onChange={handleInputChange}
                required
              />
            </div>

            <div className="form-group">
              <label>Seller Rating (1-5):</label>
              <input
                type="number"
                name="seller_rating"
                min="1" max="5" step="0.1"
                value={formData.seller_rating}
                onChange={handleInputChange}
                required
              />
            </div>

            <div className="form-group">
              <label>Category:</label>
              <select
                name="category"
                value={formData.category}
                onChange={handleInputChange}
                required
              >
                {categories.map(cat => (
                  <option key={cat} value={cat}>{cat}</option>
                ))}
              </select>
            </div>

          </div>

          <button type="submit" disabled={loading} className="predict-btn">
            {loading ? '🤖 Predicting...' : '𝐏𝐫𝐞𝐝𝐢𝐜𝐭 𝐃𝐞𝐦𝐚𝐧𝐝'}
          </button>
        </form>

        {error && (
          <div className="error-message">
            ❌ Error: {error}
          </div>
        )}

        {prediction && (
          <div className="prediction-result">
            <h2>📊 Prediction Results</h2>
            <div className="result-grid">
              <div className="result-card">
                <h3>Predicted Demand</h3>
                <div className="big-number">{prediction.predicted_demand}</div>
                <p>units should be produced/stocked</p>
              </div>
              <div className="result-card">
                <h3>Demand Level</h3>
                <div className={`demand-level ${prediction.demand_level.toLowerCase()}`}>
                  {prediction.demand_level}
                </div>
              </div>
            </div>
            <div className="input-summary">
              <h4>Input Summary:</h4>
              <p>⭐ Rating: {prediction.input_data.product_rating}/5 | 
                 💬 Reviews: {prediction.input_data.review_count} | 
                 💰 Price: ${prediction.input_data.price} | 
                 📱 Category: {prediction.input_data.category}</p>
            </div>
          </div>
        )}
      </main>
    </div>
  );
}

export default App;