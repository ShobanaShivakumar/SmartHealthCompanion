# ml_model/train_model.py
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
import joblib
import os

def create_synthetic_health_data():
    """Create synthetic health data for training"""
    np.random.seed(42)
    n_samples = 1000
    
    data = {
        'sleep_hours': np.random.normal(7, 1.5, n_samples),
        'water_intake': np.random.normal(2.0, 0.5, n_samples),
        'steps': np.random.normal(6000, 2000, n_samples),
        'stress_level': np.random.randint(1, 10, n_samples),
        'age': np.random.randint(18, 70, n_samples)
    }
    
    # Calculate wellness score based on health parameters
    data['wellness_score'] = (
        (np.clip(data['sleep_hours'], 0, 10) / 10 * 25) +
        (np.clip(data['water_intake'], 0, 3) / 3 * 25) +
        (np.clip(data['steps'], 0, 10000) / 10000 * 25) +
        ((10 - data['stress_level']) / 10 * 25)
    )
    
    # Add some symptoms and conditions
    conditions = []
    for i in range(n_samples):
        if data['sleep_hours'][i] < 5 and data['stress_level'][i] > 7:
            conditions.append('Fatigue_Anxiety')
        elif data['water_intake'][i] < 1.0 and data['steps'][i] > 8000:
            conditions.append('Dehydration')
        elif data['sleep_hours'][i] > 9 and data['steps'][i] < 2000:
            conditions.append('Sedentary_Lifestyle')
        elif data['stress_level'][i] > 8:
            conditions.append('High_Stress')
        elif data['wellness_score'][i] > 80:
            conditions.append('Healthy')
        else:
            conditions.append('General_Discomfort')
    
    data['condition'] = conditions
    return pd.DataFrame(data)

def train_wellness_model():
    """Train ML model for health prediction"""
    print("🤖 Training Health Prediction Model...")
    
    # Create training data
    df = create_synthetic_health_data()
    
    # Prepare features and target
    features = ['sleep_hours', 'water_intake', 'steps', 'stress_level', 'age']
    X = df[features]
    y = df['condition']
    
    # Encode labels
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
    
    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Calculate accuracy
    accuracy = model.score(X_test, y_test)
    print(f"✅ Model trained with accuracy: {accuracy:.2f}")
    
    # Save model and encoder
    os.makedirs('ml_model', exist_ok=True)
    joblib.dump(model, 'ml_model/wellness_model.pkl')
    joblib.dump(le, 'ml_model/label_encoder.pkl')
    
    print("💾 Model saved successfully!")
    return model, le, df

if __name__ == "__main__":
    train_wellness_model()