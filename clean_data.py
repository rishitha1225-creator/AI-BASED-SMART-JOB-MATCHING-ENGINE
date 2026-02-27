import pandas as pd

def clean_text(text):
    return text.lower().strip()

def clean_candidates(path):
    df = pd.read_csv(path)
    df["skills"] = df["skills"].apply(clean_text)
    df["location"] = df["location"].apply(clean_text)
    return df

def clean_jobs(path):
    df = pd.read_csv(path)
    df["required_skills"] = df["required_skills"].apply(clean_text)
    df["location"] = df["location"].apply(clean_text)
    return df