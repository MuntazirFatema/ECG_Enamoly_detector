# 🫀 ECG Anomaly Detector

A machine learning web application that analyzes ECG heartbeat data 
and detects cardiac anomalies using XGBoost and PCA dimensionality reduction.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange)
![Flask](https://img.shields.io/badge/Backend-Flask-green)
![Render](https://img.shields.io/badge/Deployed-Render-purple)

## 🔗 Live Demo
**[ecg-enamoly-detector.onrender.com](https://ecg-enamoly-detector.onrender.com)**

---

## 📌 Problem Statement
Heart disease is one of the leading causes of death globally. 
Early detection of abnormal heartbeat patterns (arrhythmias) 
can save lives. This project automates ECG analysis using ML — 
helping doctors instantly identify cardiac anomalies from ECG data.

---

## 🔬 Tech Stack
| Component | Technology |
|---|---|
| ML Model | XGBoost Classifier |
| Dimensionality Reduction | PCA (187 → 28 features) |
| Imbalance Handling | SMOTE |
| Backend | Flask |
| Dataset | MIT-BIH Arrhythmia Dataset |
| Deployment | Render |

---

## 📊 Model Performance
| Metric | Score |
|---|---|
| Accuracy | 94.84% |
| Recall (macro) | 90.62% |
| Features (original) | 187 |
| Features (after PCA) | 28 |
| Feature Reduction | 85% |

---

## 🫀 Heartbeat Classes
| Class | Type | Description |
|---|---|---|
| 0 | Normal | Healthy heartbeat |
| 1 | Supraventricular Ectopy | Irregular rhythm from upper chambers |
| 2 | Ventricular Ectopy | Irregular rhythm from lower chambers |
| 3 | Fusion Beat | Combination of normal + abnormal |
| 4 | Unclassified | Other anomalies |

---

## 🚀 ML Pipeline
Raw ECG Data (187 features)
↓
train_test_split
↓
PCA fit on X_train → transform X_train & X_test
↓
SMOTE on X_train_pca (balance classes)
↓
XGBoost training
↓
Evaluate on X_test_pca
---

## 💻 How It Works
1. Doctor uploads CSV file containing ECG heartbeat data
2. App applies saved PCA transformation (187 → 28 features)
3. XGBoost model predicts class for each heartbeat
4. App displays summary with count and % of each class
5. Alert shown if significant anomalies detected

---

## 📁 Project Structure
ECG-Anomaly-Detector/
├── app.py              ← Flask backend
├── ecg_model.pkl       ← Trained XGBoost model
├── pca.pkl             ← Fitted PCA transformer
├── requirements.txt    ← Dependencies
└── templates/
└── index.html      ← Hospital-themed UI
---

## 🛠️ Run Locally
```bash
pip install -r requirements.txt
python app.py
```
Then open: `http://127.0.0.1:5000`

Upload `mitbih_test.csv` to test!

---

## 👩‍💻 Author
**Fatema** — B.E. Electronics & Communication Engineering  
🔗 [GitHub](https://github.com/MuntazirFatema) | 
[LinkedIn](https://www.linkedin.com/in/muntazir-fatema-cte-gecbvn-ec-560871335/)
