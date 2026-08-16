# Customer Churn Prediction

## Project Overview

This project uses Machine Learning to predict whether a telecom customer is likely to churn.

The project covers the complete machine learning workflow, including data loading, data cleaning, model building, model evaluation, and deployment through a Streamlit web application.

## Objective

The main objective is to predict customer churn and identify customers who may be at risk of leaving the company.

This can help businesses understand customer behavior and take appropriate customer-retention actions.

## Machine Learning Model

The project uses a **Random Forest Classifier** for customer churn prediction.

### Model Performance

- Accuracy: 0.9772888573456352
- The model was evaluated using:
  - Confusion Matrix
  - Precision
  - Recall
  - F1-score
  - Classification Report

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## Project Structure

```text
Customer-Churn-Prediction/
│
├── app/
│   └── app.py
│
├── data/
│   ├── cleaned_churn.csv
│   ├── feature_importance.csv
│   └── telco.csv
│
├── models/
│   ├── default_input.pkl
│   ├── feature_names.pkl
│   └── Random_Forest_Model.pkl
│
├── notebooks/
│   ├── 01_Data_Loading.ipynb
│   ├── 02_Data_Cleaning.ipynb
│   └── 03_Model_Building.ipynb
│
├── src/
├── .gitignore
├── README.md
└── requirements.txt

## Machine Learning Workflow

1) Data Loading
2) Data Cleaning
3) Exploratory Data Analysis
4) Feature Engineering
5) Encoding Categorical Variables
6) Train-Test Split
7) Random Forest Model Training
8) Model Evaluation
9) Model Saving
10)Streamlit Application

## Streamlit Application

The project includes a Streamlit web application where users can enter customer information and get a churn prediction.
The application provides a simple interface for testing the trained machine learning model with different customer data.

## How to Run the Project

### 1. Create a virtual environment

python -m venv venv

### 2. Activate the virtual environment

venv\Scripts\activate

### 3. Install the required libraries

pip install -r requirements.txt

### 4.Run the Streamlit application

streamlit run app/app.py

## Results

The Random Forest model acheived approximately 98% accuracy on the test dataset.
The Streamlit application was tested with different customer inputs and successfully generated churn predictions.

## Future Improvements

- Improve model performance through hyperparameter tuning
- Compare multiple machine learning algorithms
- Add visualizations to the Streamlit application
- Deploy the application online 
- Add customer-retention recommendations based on churn risk


