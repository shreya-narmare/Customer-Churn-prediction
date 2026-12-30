Customer Churn Prediction & Analytics

Project Overview

Customer Churn Prediction is a machine learning project that analyses customer behaviour and predicts whether a customer is likely to leave a service.

The project includes an interactive dashboard built using Streamlit to explore customer data, understand churn patterns, and generate customer churn predictions.

Objectives

- Analyse customer retention and churn patterns.
- Identify customer segments with higher churn rates.
- Build a machine learning model to predict customer churn.
- Present insights through an interactive dashboard.

Features

- Overview Dashboard: Displays total customers, churned customers, retention rate and churn rate.
- Customer Analytics: Visualises churn distribution and churn by contract type.
- Churn Prediction: Predicts customer churn using customer information.
- Reports: Displays customer reports and allows CSV downloads.
- Settings: Shows project and dataset information.

Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

Machine Learning

The project uses Logistic Regression with class balancing to predict customer churn.

The dataset is preprocessed using:

- Missing-value handling
- Categorical feature encoding
- Training and testing split
- Feature scaling
- Model evaluation

Dataset

The project uses a telecom customer churn dataset containing customer demographics, service details, contract information, charges and churn status.

Project Structure

Customer-churn-prediction/
│
├── data/
├── models/
│   ├── churn_model.pkl
│   └── model_columns.pkl
│
├── notebooks/
├── src/
├── app.py
├── streamlit_app.py
├── requirements.txt
└── README.md

How to Run the Project

1. Clone the repository:

git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

cd Customer-churn-prediction

3. Create and activate a virtual environment:

python -m venv venv

Windows PowerShell:

.\venv\Scripts\Activate.ps1

4. Install dependencies:

pip install -r requirements.txt

5. Run the Streamlit dashboard:

python -m streamlit run streamlit_app.py

Future Enhancements

- Compare multiple machine learning algorithms.
- Improve model performance and prediction reliability.
- Add interactive customer segmentation.
- Deploy the application online.
- Add more advanced business intelligence visualisations.

Author

Developed as a Customer Churn Prediction and Analytics project using Python and Machine Learning.