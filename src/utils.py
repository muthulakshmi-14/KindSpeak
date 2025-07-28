import pandas as pd

def get_label_counts(data_path="data/processed/cyberbullying_clean.csv"):
    df = pd.read_csv(data_path)
    return df["label"].value_counts()
