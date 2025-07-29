import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib
def train_model():
    df = pd.read_csv("data/processed/cyberbullying_clean.csv")
    X, y = df["clean_text"], df["label"]

    model = Pipeline([
        ('tfidf', TfidfVectorizer(stop_words='english')),
        ('clf', LogisticRegression(max_iter=200))
    ])
    model.fit(X, y)

    joblib.dump(model, "model/model.pkl")
    print("Model trained and saved at model/model.pkl")
