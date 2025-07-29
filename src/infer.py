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
    print(detector.predict_proba("I hate you!"))
# import pandas as pd
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.linear_model import LogisticRegression
# from sklearn.pipeline import Pipeline
# import joblib
# def train_model():
#     df = pd.read_csv("data/processed/cyberbullying_clean.csv")
#     X, y = df["clean_text"], df["label"]

#     model = Pipeline([
#         ('tfidf', TfidfVectorizer(stop_words='english')),
#         ('clf', LogisticRegression(max_iter=200))
#     ])
#     model.fit(X, y)

#     joblib.dump(model, "model/model.pkl")
#     print("Model trained and saved at model/model.pkl")
