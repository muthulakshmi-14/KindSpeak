from flask import Flask, request, jsonify
from src.infer import CyberBullyingDetector

app = Flask(__name__)
detector = CyberBullyingDetector()

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    text = data.get("text", "")
    prediction = detector.predict(text)
    return jsonify({"text": text, "prediction": prediction})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
    print("API is running on http://localhost:5000/predict")