import pandas as pd
import numpy as np
import os

os.makedirs("data", exist_ok=True)

np.random.seed(42)
n = 1000

data = {
    "attendance": np.random.randint(50, 100, n),
    "study_hours": np.random.randint(1, 10, n),
    "quiz_avg": np.random.randint(20, 100, n),
    "assignment_avg": np.random.randint(30, 100, n),
    "midterm": np.random.randint(30, 100, n)
}

df = pd.DataFrame(data)

df["final_score"] = (
    df["attendance"] * 0.2 +
    df["study_hours"] * 5 +
    df["quiz_avg"] * 0.2 +
    df["assignment_avg"] * 0.2 +
    df["midterm"] * 0.3
)

df["passed"] = (df["final_score"] > 60).astype(int)

df.to_csv("data/students.csv", index=False)
print("Dataset created successfully!")