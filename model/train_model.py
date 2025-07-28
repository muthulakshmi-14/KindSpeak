import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

df = pd.read_csv("data/cyberbullying_dataset.csv")
X = df["tweet_text"]
y = df["cyberbullying_type"]

model = Pipeline([
    ('tfidf', TfidfVectorizer(stop_words='english')),
    ('clf', LogisticRegression(max_iter=200))
])
model.fit(X, y)

joblib.dump(model, "model/model.pkl")
print("Model saved as model/model.pkl")
