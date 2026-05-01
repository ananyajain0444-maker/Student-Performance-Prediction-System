# 🎓 Student Performance Prediction System

An end-to-end **Machine Learning + FastAPI project** that predicts student academic performance using behavioral and academic data.
This system helps identify **at-risk students early**, enabling timely interventions and improved learning outcomes.

---

## 🚀 Overview

Educational institutions and EdTech platforms increasingly rely on **predictive analytics** to improve student success.
This project simulates a real-world system that:

* 📊 Analyzes student academic data
* 🤖 Trains ML models to predict outcomes
* ⚠️ Identifies at-risk students
* 🌐 Serves predictions via FastAPI
* 📈 Visualizes insights using generated outputs

---

## 🎯 Key Features

* ✅ Synthetic dataset generation (realistic simulation)
* ✅ End-to-end ML pipeline (data → model → evaluation)
* ✅ XGBoost-based prediction model
* ✅ FastAPI REST API for inference
* ✅ Visual analytics (3 generated graphs)
* ✅ Clean modular project structure
* ✅ Docker-ready deployment

---

## 🧠 Tech Stack

* **Programming:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn, XGBoost
* **Visualization:** Matplotlib, Seaborn
* **Backend API:** FastAPI
* **Model Storage:** Joblib
* **Deployment:** Docker

---

## 📂 Project Structure

```id="sirzdr"
Student-Performance-Prediction/
│
├── data/
├── notebooks/
├── src/
├── models/
├── outputs/
├── images/
├── main.py
├── requirements.txt
├── README.md
└── Dockerfile
```

---

## ⚙️ Installation & Setup

```bash id="6xg8qh"
# Create virtual environment
python -m venv venv

# Activate environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Run the Project

```bash id="uyvcvm"
# Step 1: Generate dataset
python src/data_generator.py

# Step 2: Train model
python src/train.py

# Step 3: Generate outputs
python src/evaluate.py

# Step 4: Run API
uvicorn main:app --reload
```

📍 Open API Docs:
http://127.0.0.1:8000/docs

---

## 📊 Model Outputs

### Confusion Matrix

![Confusion Matrix](images/confusion_matrix.png)

### Feature Importance

![Feature Importance](images/feature_importance.png)

### Risk Distribution

![Risk Distribution](images/risk_distribution.png)

---

## 📈 Key Insights

* 📌 Attendance is a strong predictor of performance
* 📌 Midterm scores significantly impact final outcomes
* 📌 Low engagement correlates with higher failure risk

---

## 🧪 Machine Learning Workflow

```id="28speg"
Data Generation → Preprocessing → Model Training → Evaluation → Prediction API
```

---

## 🌐 API Endpoint

### POST `/predict`

**Input Example:**

```json id="v7lin3"
{
  "attendance": 75,
  "study_hours": 5,
  "quiz_avg": 60,
  "assignment_avg": 65,
  "midterm": 55
}
```

**Output:**

```json id="kpv510"
{
  "prediction": 1,
  "result": "Pass"
}
```

---

## 🐳 Docker Support

```bash id="uqa2gt"
docker build -t student-performance .
docker run -p 8000:8000 student-performance
```

---

## 🎯 Real-World Applications

* 🎓 Universities → Student retention systems
* 📚 EdTech platforms → Personalized learning
* 🏫 Coaching institutes → Performance tracking
* 🧑‍💼 Corporate L&D → Training outcome prediction

---

## 🚀 Future Improvements

* 📊 Next.js interactive dashboard
* 📡 Real-time data streaming
* 🧠 SHAP explainability
* ☁️ Cloud deployment (AWS/GCP)
* ⚖️ Fairness & bias analysis

---

## 💼 Resume Value

This project demonstrates:

* Machine Learning pipeline development
* API development using FastAPI
* Data simulation & analytics
* Model evaluation & visualization
* Production-ready project structuring

---

## 👩‍💻 Author

**Ananya Jain**

---
