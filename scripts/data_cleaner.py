
import pandas as pd

# Load the dataset
def clean_data(df):

  #Clean column names
  df.columns = df.columns.str.strip()

  #Drop rows where 3 key fields are missing
  important_cols = ['Gender', 'Age', 'EstimatedSalary']
  
  df = df.dropna(subset=important_cols, how='all')  # Drop rows where all 3 are missing

  # Handle null values

  #mode
  df['Gender']=df['Gender'].fillna(df['Gender'].mode()[0])
  df['HasCrCard']=df['HasCrCard'].fillna(df['HasCrCard'].mode()[0])
  df['Churn'] = df['Churn'].fillna(df['Churn'].mode()[0])
  df['IsActiveMember']=df['IsActiveMember'].fillna(df['IsActiveMember'].mode()[0])
  df['Balance']=df['Balance'].fillna(df['Balance'].median())
  
  # mean
  df['EstimatedSalary'] = df['EstimatedSalary'].fillna(df['EstimatedSalary'].mean())
  # median

  df['Tenure'] = df['Tenure'].fillna(df['Tenure'].median())
  df['Balance'] = df['Balance'].fillna(df['Balance'].median())
  df['NumOfProducts'] = df['NumOfProducts'].fillna(df['NumOfProducts'].median())
  df['Age'] = df['Age'].fillna(df['Age'].median())

  # Handle Outliers using IQR (with capping/flooring)
  def cap_floor_iqr(column):
      Q1 = df[column].quantile(0.25)
      Q3 = df[column].quantile(0.75)
      IQR = Q3 - Q1
      lower_bound = Q1 - 1.5 * IQR
      upper_bound = Q3 + 1.5 * IQR
      df[column] = df[column].apply(lambda x : lower_bound if x<lower_bound else upper_bound if x > upper_bound else x )

  numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
  for col in numeric_cols:
      cap_floor_iqr(col)

  # Fix inconsistent entries
  df = df[df['Age'] > 0]
  df = df[df['EstimatedSalary'] >= 0]
  df.drop_duplicates(inplace=True)
  return df





