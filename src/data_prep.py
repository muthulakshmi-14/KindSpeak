import re
import os
import pandas as pd

# Regex patterns for cleaning
URL_RE = re.compile(r"https?://\S+|www\.\S+")
MENTION_RE = re.compile(r"@[A-Za-z0-9_]+")

# Label mapping
LABEL_MAP = {
    "age": "harassment",
    "gender": "harassment",                 
    "ethnicity": "harassment",
    "religion": "harassment",
    "other_cyberbullying": "harassment",
    "not_cyberbullying": "neutral"
}

def clean_text(t: str) -> str:
    """Clean text by removing URLs, mentions, and lowercasing."""
    t = t.lower()
    t = URL_RE.sub("", t)
    t = MENTION_RE.sub("", t)
    t = t.strip()
    return t

def load_and_clean(in_path: str, out_path: str):
    """Load dataset, clean it, and save to CSV."""
    df = pd.read_csv(in_path)
    df = df.dropna(subset=["tweet_text"])
    df["clean_text"] = df["tweet_text"].apply(clean_text)

    if "cyberbullying_type" in df.columns:
        df["label"] = df["cyberbullying_type"].map(LABEL_MAP).fillna("bullying")
    else:
        df["label"] = "neutral"

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"Cleaned data saved to {out_path}")
    return df

if __name__ == "__main__":
    load_and_clean(
        "data/raw/cyberbullying_dataset.csv",
        "data/processed/cyberbullying_clean.csv"
    )
