import pandas as pd

def load_data():
    df = pd.read_csv("data/students.csv")
    return df


def split_features_target(df):
    X = df.drop(["passed", "final_score"], axis=1)
    y = df["passed"]
    return X, y