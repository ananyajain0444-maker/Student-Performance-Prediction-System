import os
import joblib
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from preprocess import load_data, split_features_target

os.makedirs("models", exist_ok=True)

df = load_data()
X, y = split_features_target(df)

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = XGBClassifier(
    n_estimators=100,
    learning_rate=0.1,
    max_depth=4
)

model.fit(X_train, y_train)

joblib.dump(model, "models/model.pkl")
print("Model trained and saved successfully!")