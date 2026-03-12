"""
Make predictions using trained model
"""
import joblib
import numpy as np
import os

def load_model():
    """Load the trained ML model"""
    model_path = 'models/risk_model.pkl'
    if not os.path.exists(model_path):
        raise FileNotFoundError(
            "❌ Model not found! Please run: python ml/train_model.py"
        )
    return joblib.load(model_path)

def predict_risk_score(company_data, model=None):
    """
    Predict cybersecurity risk score for a company
    
    Args:
        company_data (dict): Dictionary with company security metrics
        model: Trained model (optional, will load if not provided)
    
    Returns:
        float: Risk score between 0-100
    """
    if model is None:
        model = load_model()
    
    # Extract features in the correct order (must match training)
    features = np.array([[
        company_data.get('mfa_enabled', 0),
        company_data.get('security_training', 0),
        company_data.get('incident_response_plan', 0),
        company_data.get('data_encryption', 0),
        company_data.get('regular_backups', 0),
        company_data.get('critical_vulnerabilities', 0),
        company_data.get('high_vulnerabilities', 0),
        company_data.get('patch_frequency_days', 30),
        company_data.get('past_incidents', 0),
        company_data.get('data_breach_occurred', 0),
        company_data.get('ransomware_attack', 0),
        company_data.get('iso27001_certified', 0),
        company_data.get('soc2_certified', 0)
    ]])
    
    # Make prediction
    risk_score = model.predict(features)[0]
    
    # Ensure score is within valid range
    risk_score = max(0, min(100, risk_score))
    
    return risk_score

def get_risk_category(risk_score):
    """
    Categorize risk score into Low/Medium/High
    
    Args:
        risk_score (float): Risk score between 0-100
    
    Returns:
        str: Risk category ("Low Risk", "Medium Risk", or "High Risk")
    """
    if risk_score < 40:
        return "Low Risk"
    elif risk_score < 70:
        return "Medium Risk"
    else:
        return "High Risk"
