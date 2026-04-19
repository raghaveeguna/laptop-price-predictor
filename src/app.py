from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import pickle
from src.predict import load_model, predict_price

app = Flask(__name__)

# Load the trained model
model = load_model("model.pkl")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    if request.method == "POST":
        data = request.form.to_dict()
        
        # Convert numerical values to appropriate types
        data["Inches"] = float(data["Inches"])
        data["Ram"] = int(data["Ram"])
        data["Weight"] = float(data["Weight"])
        
        # Make prediction
        predicted_price = predict_price(model, data)
        
        return render_template("index.html", prediction_text=f"Predicted Laptop Price: ₹{predicted_price:,.2f}")

if __name__ == "__main__":
    app.run(debug=True, host=\'0.0.0.0\', port=5000)
