# ml_model/predictor.py
import joblib
import numpy as np

class HealthPredictor:
    def __init__(self):
        self.model = None
        self.encoder = None
        self.load_model()
    
    def load_model(self):
        """Load trained ML model"""
        try:
            self.model = joblib.load('ml_model/wellness_model.pkl')
            self.encoder = joblib.load('ml_model/label_encoder.pkl')
            print("✅ ML Model loaded successfully!")
        except:
            print("❌ Model not found. Please train the model first.")
            self.model = None
    
    def predict_health(self, sleep, water, steps, stress, age):
        """Predict health condition using ML model"""
        if self.model is None:
            return self.fallback_prediction(sleep, water, steps, stress)
        
        # Prepare input features
        features = np.array([[sleep, water, steps, stress, age]])
        
        # Make prediction
        prediction_encoded = self.model.predict(features)[0]
        prediction = self.encoder.inverse_transform([prediction_encoded])[0]
        
        # Get prediction probabilities
        probabilities = self.model.predict_proba(features)[0]
        confidence = max(probabilities)
        
        # Generate advice based on prediction
        advice = self.generate_advice(prediction, sleep, water, steps, stress)
        
        # Calculate wellness score
        wellness_score = self.calculate_wellness_score(sleep, water, steps, stress)
        
        return {
            'condition': prediction.replace('_', ' '),
            'advice': advice,
            'wellness_score': wellness_score,
            'confidence': round(confidence * 100, 2),
            'features_used': ['Sleep', 'Water', 'Steps', 'Stress', 'Age']
        }
    
    def fallback_prediction(self, sleep, water, steps, stress):
        """Fallback prediction if ML model not available"""
        wellness_score = self.calculate_wellness_score(sleep, water, steps, stress)
        
        if wellness_score >= 80:
            condition = "Healthy"
            advice = "Great job! Maintain your healthy lifestyle."
        elif wellness_score >= 60:
            condition = "General Discomfort"
            advice = "Some room for improvement. Focus on balanced routine."
        else:
            condition = "Needs Attention"
            advice = "Consider consulting healthcare provider and improving lifestyle habits."
        
        return {
            'condition': condition,
            'advice': advice,
            'wellness_score': wellness_score,
            'confidence': 75.0,
            'features_used': ['Sleep', 'Water', 'Steps', 'Stress']
        }
    
    def calculate_wellness_score(self, sleep, water, steps, stress):
        """Calculate wellness score based on health parameters"""
        sleep_score = max(0, min(25, (sleep / 8) * 25))
        water_score = max(0, min(25, (water / 2.5) * 25))
        steps_score = max(0, min(25, (steps / 10000) * 25))
        stress_score = max(0, min(25, ((10 - stress) / 10) * 25))
        
        return int(sleep_score + water_score + steps_score + stress_score)
    
    def generate_advice(self, condition, sleep, water, steps, stress):
        """Generate personalized health advice"""
        advice_map = {
            'Fatigue Anxiety': f"Get {8-sleep:.1f} more hours of sleep and try meditation for stress relief.",
            'Dehydration': f"Increase water intake by {2.5-water:.1f}L daily and balance activity levels.",
            'Sedentary Lifestyle': f"Aim for {10000-steps} more steps daily and reduce excessive sleep.",
            'High Stress': "Practice deep breathing, take short walks, and ensure 7-8 hours sleep.",
            'Healthy': "Excellent! Maintain your current healthy habits and regular checkups.",
            'General Discomfort': "Focus on balanced sleep, hydration, and moderate exercise."
        }
        
        return advice_map.get(condition, "Maintain balanced diet, exercise, and good sleep hygiene.")

# Global predictor instance
health_predictor = HealthPredictor()