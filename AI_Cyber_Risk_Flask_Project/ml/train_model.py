"""
Train ML model for cyber risk scoring
"""
import pandas as pd
import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
import joblib
import os

def generate_synthetic_data(n_samples=1000):
    """Generate synthetic training data for risk assessment"""
    np.random.seed(42)
    
    data = []
    
    for _ in range(n_samples):
        # Generate random company security data
        mfa_enabled = np.random.choice([0, 1], p=[0.3, 0.7])
        security_training = np.random.choice([0, 1], p=[0.4, 0.6])
        incident_response_plan = np.random.choice([0, 1], p=[0.5, 0.5])
        data_encryption = np.random.choice([0, 1], p=[0.2, 0.8])
        regular_backups = np.random.choice([0, 1], p=[0.3, 0.7])
        
        critical_vulnerabilities = np.random.randint(0, 20)
        high_vulnerabilities = np.random.randint(0, 50)
        patch_frequency_days = np.random.choice([7, 14, 30, 60, 90])
        
        past_incidents = np.random.randint(0, 5)
        data_breach_occurred = np.random.choice([0, 1], p=[0.8, 0.2])
        ransomware_attack = np.random.choice([0, 1], p=[0.9, 0.1])
        
        iso27001_certified = np.random.choice([0, 1], p=[0.7, 0.3])
        soc2_certified = np.random.choice([0, 1], p=[0.8, 0.2])
        
        # Calculate risk score (0-100) based on security factors
        risk_score = 0
        
        # Security posture (reduces risk)
        risk_score -= mfa_enabled * 5
        risk_score -= security_training * 5
        risk_score -= incident_response_plan * 5
        risk_score -= data_encryption * 5
        risk_score -= regular_backups * 5
        
        # Vulnerabilities (increases risk)
        risk_score += critical_vulnerabilities * 2
        risk_score += high_vulnerabilities * 0.5
        risk_score += (patch_frequency_days / 10)
        
        # Incident history (major risk factor)
        risk_score += past_incidents * 10
        risk_score += data_breach_occurred * 20
        risk_score += ransomware_attack * 15
        
        # Certifications (reduces risk)
        risk_score -= iso27001_certified * 10
        risk_score -= soc2_certified * 8
        
        # Add randomness for realism
        risk_score += np.random.normal(0, 5)
        
        # Normalize to 0-100 range
        risk_score = max(0, min(100, risk_score + 50))
        
        data.append({
            'mfa_enabled': mfa_enabled,
            'security_training': security_training,
            'incident_response_plan': incident_response_plan,
            'data_encryption': data_encryption,
            'regular_backups': regular_backups,
            'critical_vulnerabilities': critical_vulnerabilities,
            'high_vulnerabilities': high_vulnerabilities,
            'patch_frequency_days': patch_frequency_days,
            'past_incidents': past_incidents,
            'data_breach_occurred': data_breach_occurred,
            'ransomware_attack': ransomware_attack,
            'iso27001_certified': iso27001_certified,
            'soc2_certified': soc2_certified,
            'risk_score': risk_score
        })
    
    return pd.DataFrame(data)

def train_model():
    """Train the risk scoring model"""
    print("\n" + "="*60)
    print("🤖 Training Cyber Risk Assessment Model")
    print("="*60)
    
    print("\n📊 Generating training data...")
    df = generate_synthetic_data(1000)
    print(f"✓ Generated {len(df)} training samples")
    
    # Define features and target
    feature_columns = [
        'mfa_enabled', 'security_training', 'incident_response_plan',
        'data_encryption', 'regular_backups', 'critical_vulnerabilities',
        'high_vulnerabilities', 'patch_frequency_days', 'past_incidents',
        'data_breach_occurred', 'ransomware_attack', 'iso27001_certified',
        'soc2_certified'
    ]
    
    X = df[feature_columns]
    y = df['risk_score']
    
    # Split data (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"✓ Split data: {len(X_train)} train, {len(X_test)} test samples")
    
    print("\n🔧 Training Gradient Boosting model...")
    # Train Gradient Boosting Regressor
    model = GradientBoostingRegressor(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=5,
        random_state=42,
        verbose=0
    )
    
    model.fit(X_train, y_train)
    print("✓ Model training completed")
    
    # Evaluate model
    print("\n📈 Evaluating model performance...")
    train_pred = model.predict(X_train)
    test_pred = model.predict(X_test)
    
    train_mae = mean_absolute_error(y_train, train_pred)
    test_mae = mean_absolute_error(y_test, test_pred)
    train_r2 = r2_score(y_train, train_pred)
    test_r2 = r2_score(y_test, test_pred)
    
    print("\n" + "="*60)
    print("📊 Model Performance Metrics")
    print("="*60)
    print(f"Training Set:")
    print(f"  • MAE (Mean Absolute Error): {train_mae:.2f}")
    print(f"  • R² Score: {train_r2:.3f}")
    print(f"\nTest Set:")
    print(f"  • MAE (Mean Absolute Error): {test_mae:.2f}")
    print(f"  • R² Score: {test_r2:.3f}")
    print("="*60)
    
    # Save model
    os.makedirs('models', exist_ok=True)
    model_path = 'models/risk_model.pkl'
    joblib.dump(model, model_path)
    print(f"\n✅ Model saved to: {model_path}")
    print("🎉 Training complete! You can now run the Flask app.")
    
    return model

if __name__ == '__main__':
    train_model()
