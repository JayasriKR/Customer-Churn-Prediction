# Customer Churn Prediction

A Machine Learning project that predicts whether a telecom customer is likely to churn.

The project implements a complete Machine Learning workflow, starting from data loading and cleaning to model training, evaluation, model saving, and deployment using Streamlit.

**Live Demo:** [https://customer-churn-prediction-bpm3f8n6mepgc3zcdzj9bg.streamlit.app/]


---

## Project Overview

Customer churn is an important business problem for telecommunication companies.

When customers leave a company, it can result in revenue loss and increased customer acquisition costs. Therefore, predicting customers who are likely to churn can help businesses take appropriate customer-retention actions.

This project uses a **Random Forest Classifier** to predict whether a telecom customer is likely to churn based on customer-related information.

The trained Machine Learning model is integrated into a **Streamlit web application**, allowing users to enter customer information and receive a churn prediction.


---

## Objective

The main objective of this project is to:

- Predict whether a telecom customer is likely to churn.
- Identify customer characteristics associated with churn.
- Build and evaluate a Machine Learning classification model.
- Save the trained model for future predictions.
- Develop an interactive Streamlit application.
- Deploy the application as a web application.


---

## Machine Learning Workflow

The project follows these major steps:

1. Data Loading
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Categorical Variable Encoding
6. Train-Test Split
7. Random Forest Model Training
8. Model Evaluation
9. Model Saving
10. Streamlit Application Development
11. Deployment


---

## Machine Learning Model

The project uses a **Random Forest Classifier** for customer churn prediction.

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to make predictions.

It was selected because it:

- Handles both numerical and categorical features after encoding.
- Can capture non-linear relationships.
- Is suitable for classification problems.
- Generally provides good performance on structured datasets.
- Provides feature importance information.


---

## Model Performance

The Random Forest Classifier achieved approximately:

### **97.73% Accuracy**

The model was evaluated using:

- Accuracy
- Confusion Matrix
- Precision
- Recall
- F1-Score
- Classification Report

The evaluation helps measure how effectively the model distinguishes between customers who are likely to churn and customers who are likely to stay.


---

## Key Features

The project provides the following features:

- Customer churn prediction
- Random Forest Machine Learning model
- Data cleaning and preprocessing
- Feature engineering
- Categorical variable encoding
- Model evaluation
- Saved Machine Learning model
- Interactive Streamlit web application
- Online deployment
- Feature importance analysis


---

## Streamlit Application

The project includes an interactive Streamlit web application.

Users can enter customer information through the application and obtain a churn prediction from the trained Machine Learning model.

The application provides a simple interface for testing the trained model with different customer inputs.


### Live Application

**[https://customer-churn-prediction-bpm3f8n6mepgc3zcdzj9bg.streamlit.app/]**

## Technologies Used

The following technologies and libraries were used:
Python – Programming language
Pandas – Data manipulation and analysis
NumPy – Numerical operations
Scikit-learn – Machine Learning
Streamlit – Web application development
Joblib – Model saving and loading
Jupyter Notebook – Data analysis and model development

## Project Structure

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
├── .gitignore
├── README.md
└── requirements.txt

## Dataset

The project uses a telecommunication customer dataset containing customer demographic, service, contract, payment, and billing information.

The dataset is used to identify patterns that may indicate whether a customer is likely to churn.

Important types of information include:
- Customer demographics
- Contract information
- Payment method
- Internet service information
- Monthly charges
- Total charges
- Customer status
- Churn information

## Data Preprocessing

The dataset was prepared before training the Machine Learning model.

The preprocessing workflow included:

- Inspecting the dataset
- Handling missing values
- Removing unnecessary columns
- Cleaning numerical features
- Checking data types
- Performing exploratory data analysis
- Encoding categorical variables
- Preparing the final feature set for Machine Learning

## Feature Engineering & Encoding

Categorical variables were converted into numerical representations so that they could be used by the Machine Learning algorithm.

The project uses techniques such as one-hot encoding for categorical variables.

The final processed dataset contains numerical features that are suitable for training the Random Forest Classifier.

## Train-Test Split

The processed dataset was divided into:
Training data – Used to train the Machine Learning model.
Testing data – Used to evaluate the performance of the trained model.
This helps measure how well the model performs on data that it has not seen during training.

## Model Evaluation

The trained model was evaluated using several classification metrics.
Accuracy
The Random Forest model achieved approximately: 97.73% accuracy on the test dataset.
Other evaluation methods
The project also considers:

- Confusion Matrix
- Precision
- Recall
- F1-Score
- Classification Report
These metrics provide a broader understanding of model performance rather than relying only on accuracy.

## Model Saving

After training, the Machine Learning model was saved using Joblib.
The saved model is stored in:
 - models/Random_Forest_Model.pkl

Additional files used by the application include:
- models/default_input.pkl
- models/feature_names.pkl

These files allow the Streamlit application to load and use the trained model for predictions.

## How to Run the Project Locally

Follow the steps below to run the project on your computer.
1. Clone the repository
git clone https://github.com/JayasriKR/Customer-Churn-Prediction.git
Move into the project directory:
cd Customer-Churn-Prediction

2. Create a virtual environment
python -m venv venv

3. Activate the virtual environment
Windows PowerShell
venv\Scripts\Activate.ps1
Windows Command Prompt
venv\Scripts\activate

4. Install the required libraries
pip install -r requirements.txt

5. Run the Streamlit application
streamlit run app/app.py

The application will open in your browser.

## Deployment

The Streamlit application has been deployed using Streamlit Community Cloud.

The deployment is connected to the GitHub repository, allowing the application to be updated whenever changes are pushed to the repository.

Live Application
https://customer-churn-prediction-bpm3f8n6mepgc3zcdzj9bg.streamlit.app/

## Results

The project successfully developed a complete Machine Learning pipeline for customer churn prediction.

The Random Forest Classifier achieved approximately 97.73% accuracy on the test dataset.

The trained model was successfully integrated into a Streamlit application, allowing users to enter customer information and receive predictions through an interactive web interface.

## Future Improvements

The project can be improved further by:

- Improving model performance through hyperparameter tuning.
- Comparing Random Forest with other Machine Learning algorithms.
- Adding more data visualizations to the Streamlit application.
- Displaying the probability of customer churn.
- Providing customer-retention recommendations based on churn risk.
- Improving the user interface and overall application design.
- Adding additional customer data for better model generalization.
- Monitoring model performance after deployment.

## Learning Outcomes

Through this project, the following concepts were learned and applied:

- Python programming
- Data loading and preprocessing
- Data cleaning
- Exploratory Data Analysis
- Feature engineering
- Categorical variable encoding
- Train-test splitting
- Classification
- Random Forest
- Model evaluation
- Model persistence using Joblib
- Streamlit application development
- Git and GitHub
- Machine Learning project organization
- Cloud deployment

## Project

Customer Churn Prediction
Built using Python, Scikit-learn and Streamlit.

GitHub Repository:
https://github.com/JayasriKR/Customer-Churn-Prediction

Live Application:
https://customer-churn-prediction-bpm3f8n6mepgc3zcdzj9bg.streamlit.app/

## Acknowledgement
This project was developed as part of a Machine Learning project to understand and implement the complete Machine Learning workflow from data preprocessing to model deployment.