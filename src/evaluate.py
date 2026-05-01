import os
import joblib
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
from preprocess import load_data, split_features_target

os.makedirs("outputs", exist_ok=True)

df = load_data()
X, y = split_features_target(df)

model = joblib.load("models/model.pkl")
preds = model.predict(X)

# Confusion Matrix
cm = confusion_matrix(y, preds)
disp = ConfusionMatrixDisplay(confusion_matrix=cm)
disp.plot()
plt.title("Confusion Matrix")
plt.savefig("outputs/confusion_matrix.png")
plt.close()

# Feature Importance
importances = model.feature_importances_
features = X.columns

plt.figure(figsize=(8, 5))
plt.bar(features, importances)
plt.title("Feature Importance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/feature_importance.png")
plt.close()

# Risk Distribution
plt.figure(figsize=(8, 5))
df["final_score"].hist()
plt.title("Risk Distribution")
plt.xlabel("Final Score")
plt.ylabel("Count")
plt.savefig("outputs/risk_distribution.png")
plt.close()

print("All output images generated successfully!")