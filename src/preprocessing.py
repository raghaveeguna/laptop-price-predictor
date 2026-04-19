import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

def load_and_preprocess_data(file_path):
    df = pd.read_csv(file_path)
    
    # Feature engineering (simplified for this project)
    # Extract resolution
    df['Touchscreen'] = df['ScreenResolution'].apply(lambda x: 1 if 'Touchscreen' in x else 0)
    df['Ips'] = df['ScreenResolution'].apply(lambda x: 1 if 'IPS' in x else 0)
    
    # Extract CPU brand
    df['Cpu brand'] = df['Cpu'].apply(lambda x: " ".join(x.split()[0:3]))
    
    # Extract Memory type
    df['Memory'] = df['Memory'].astype(str).replace('\.0', '', regex=True)
    df["Memory"] = df["Memory"].str.replace('GB', '')
    df["Memory"] = df["Memory"].str.replace('TB', '000')
    
    # Drop columns not needed for basic model
    df.drop(columns=['ScreenResolution', 'Cpu'], inplace=True)
    
    X = df.drop(columns=['Price'])
    y = np.log(df['Price']) # Log transformation for price
    
    return X, y

def get_pipeline():
    # Define categorical and numerical columns
    categorical_cols = ['Company', 'TypeName', 'Memory', 'Gpu', 'OpSys', 'Cpu brand']
    numerical_cols = ['Inches', 'Ram', 'Weight', 'Touchscreen', 'Ips']
    
    # Preprocessing for numerical data
    numerical_transformer = StandardScaler()
    
    # Preprocessing for categorical data
    categorical_transformer = OneHotEncoder(handle_unknown='ignore', sparse_output=False)
    
    # Bundle preprocessing for numerical and categorical data
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ])
    
    return preprocessor
