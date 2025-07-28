 import joblib

class CyberBullyingDetector:
    def __init__(self, model_path="model/model.pkl"):
        self.model = joblib.load(model_path)
    
    def predict(self, text: str) -> str:
        return self.model.predict([text])[0]
    
    def predict_proba(self, text: str):
        return self.model.predict_proba([text])[0]

if __name__ == "__main__":
    detector = CyberBullyingDetector()
    print(detector.predict("I hate you!"))
