# 🧬 Cancer Cell Detection & Prediction

An end-to-end Machine Learning web application that predicts whether a breast cancer cell sample is **Benign or Malignant** using a trained Logistic Regression model.

The project combines a machine learning pipeline with a FastAPI backend and a Streamlit frontend to provide an interactive prediction experience.

## 🌐 Live Application

- **Live Website:** https://cancer-prediction-project-xshpzq7cevqdqwudd48jop.streamlit.app/
- **Backend API:** https://cancer-prediction-project.onrender.com/



## 📌 Project Overview

Breast cancer classification is an important application of machine learning in healthcare research.

This project uses selected cell measurement features to classify a sample into one of two categories:

- **Benign:** Non-cancerous classification.
- **Malignant:** Cancerous classification.

A Logistic Regression model was trained and evaluated, and the final model was integrated into a deployed web application.

**Note:** This application is developed for educational and demonstration purposes. It is not a clinically validated diagnostic system and must not be used as a substitute for professional medical evaluation.

## ✨ Key Features

- Machine Learning-based cancer classification.
- Logistic Regression as the final selected model.
- 13 selected input features.
- Interactive Streamlit web interface.
- FastAPI-based prediction backend.
- Model-estimated malignant probability.
- Real-time prediction through API communication.
- Deployed frontend and backend.
- REST API documentation through Swagger UI.

## 🛠️ Tech Stack

| Component | Technologies |
|---|---|
| Programming Language | Python |
| Data Processing | Pandas, NumPy |
| Machine Learning | Scikit-learn |
| Model | Logistic Regression |
| Model Serialization | Joblib |
| Backend | FastAPI |
| API Server | Uvicorn |
| Frontend | Streamlit |
| Dataset Visualization | Matplotlib, Seaborn |
| Deployment | Streamlit Community Cloud, Render |
| Version Control | Git, GitHub |

## 📊 Dataset

- **Dataset:** Cancer Classification Dataset
- **Source:** Kaggle


The dataset contains numerical measurements extracted from cell samples, which are used to train a machine learning classification model.

Dataset source: (https://www.kaggle.com/datasets/sahilnbajaj/cancer-classification)

## ⚙️ Machine Learning Workflow

The project follows an end-to-end machine learning workflow:

1. **Data Collection:** Loaded the cancer classification dataset.
2. **Data Preprocessing:** Prepared the data for model training.
3. **Exploratory Data Analysis:** Examined feature distributions and relationships.
4. **Feature Selection:** Identified the top 13 features using Logistic Regression coefficient magnitudes.
5. **Model Training:** Trained classification models.
6. **Hyperparameter Tuning:** Optimized model parameters.
7. **Model Selection:** Selected Logistic Regression as the final model.
8. **Model Saving:** Saved the fitted model pipeline using Joblib.
9. **Backend Integration:** Loaded the saved model through FastAPI.
10. **Frontend Integration:** Connected Streamlit to the deployed API.

## 🧠 Selected Machine Learning Features

The final model uses the following 13 features:

| Feature Category | Selected Features |
|---|---|
| Worst | worst texture, worst radius, worst concave points, worst area, worst perimeter, worst symmetry, worst smoothness |
| Mean | mean texture, mean concave points, mean area, mean radius |
| Error | radius error, area error |

The backend arranges the input features in the exact order expected by the trained model.

## 🏗️ Project Architecture


User
  |
  v
Streamlit Frontend
  |
  | HTTP POST Request
  v
FastAPI Backend
  |
  | Loads trained model
  v
Logistic Regression Pipeline
  |
  | Prediction + Probability
  v
FastAPI Response
  |
  v
Streamlit Result Display



cancer-prediction-project/
│
├── api/
│   └── main.py
│
├── models/
│   └── final_model.pkl
│
├── app.py
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
