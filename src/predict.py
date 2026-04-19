import pickle
import numpy as np
import pandas as pd

def load_model(model_path):
    with open(model_path, 'rb') as f:
        model = pickle.load(f)
    return model

def predict_price(model, input_data):
    # input_data should be a dictionary with keys matching the feature names
    df = pd.DataFrame([input_data])
    
    # Feature engineering (same as in preprocessing)
    df['Touchscreen'] = df['ScreenResolution'].apply(lambda x: 1 if 'Touchscreen' in x else 0)
    df['Ips'] = df['ScreenResolution'].apply(lambda x: 1 if 'IPS' in x else 0)
    df['Cpu brand'] = df['Cpu'].apply(lambda x: " ".join(x.split()[0:3]))
    
    # Extract Memory type
    df['Memory'] = df['Memory'].astype(str).replace('\.0', '', regex=True)
    df["Memory"] = df["Memory"].str.replace('GB', '')
    df["Memory"] = df["Memory"].str.replace('TB', '000')
    
    # Drop columns not needed for basic model
    df.drop(columns=['ScreenResolution', 'Cpu'], inplace=True)
    
    # Make prediction
    log_price = model.predict(df)
    price = np.exp(log_price) # Inverse log transformation
    
    return float(price[0])
