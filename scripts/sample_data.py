import pandas as pd

def import_sample_data():
    return pd.DataFrame([
        {
            'Age': 30,
            'Tenure': 3,
            'Balance': 62000.0,
            'NumOfProducts': 2,
            'HasCrCard': 0,
            'IsActiveMember': 1,
            'EstimatedSalary': 85000,
            'Gender': 'Male'
        },
        {
            'Age': 45,
            'Tenure': 6,
            'Balance': 120000.0,
            'NumOfProducts': 1,
            'HasCrCard': 1,
            'IsActiveMember': 0,
            'EstimatedSalary': 56000,
            'Gender': 'Female'
        },
        {
            'Age': 28,
            'Tenure': 2,
            'Balance': 20000,
            'NumOfProducts': 3,
            'HasCrCard': 1,
            'IsActiveMember': 1,
            'EstimatedSalary': 93000,
            'Gender': 'Male'
        }
    ])


