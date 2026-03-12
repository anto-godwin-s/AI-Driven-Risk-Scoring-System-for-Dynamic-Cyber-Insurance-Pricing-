from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import json
import os
from datetime import datetime
from ml.predict import predict_risk_score, get_risk_category, load_model
from utils.auth import login_required, verify_user
from utils.recommender import generate_recommendations

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Load ML model on startup
try:
    model = load_model()
    print("✓ ML Model loaded successfully")
except Exception as e:
    print(f"✗ Error loading model: {e}")
    model = None

# Database helper functions
def load_database():
    """Load database from JSON file"""
    try:
        with open('database/users.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return {"users": [], "assessments": []}

def save_database(data):
    """Save database to JSON file"""
    with open('database/users.json', 'w') as f:
        json.dump(data, f, indent=2)

# Routes
@app.route('/')
def index():
    """Landing page - redirect to login or dashboard"""
    if 'user' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        user = verify_user(username, password)
        
        if user:
            session['user'] = user['username']
            session['role'] = user['role']
            return redirect(url_for('dashboard'))
        else:
            return render_template('login.html', error="Invalid credentials")
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard showing statistics"""
    db = load_database()
    assessments = db.get('assessments', [])
    
    # Calculate statistics
    total_assessments = len(assessments)
    high_risk_count = sum(1 for a in assessments if a.get('risk_category') == 'High Risk')
    medium_risk_count = sum(1 for a in assessments if a.get('risk_category') == 'Medium Risk')
    low_risk_count = sum(1 for a in assessments if a.get('risk_category') == 'Low Risk')
    
    # Get recent assessments
    recent_assessments = sorted(
        assessments, 
        key=lambda x: x.get('timestamp', ''), 
        reverse=True
    )[:5]
    
    stats = {
        'total': total_assessments,
        'high_risk': high_risk_count,
        'medium_risk': medium_risk_count,
        'low_risk': low_risk_count,
        'recent': recent_assessments
    }
    
    return render_template('dashboard.html', stats=stats, user=session.get('user'))

@app.route('/assess', methods=['GET', 'POST'])
@login_required
def assess():
    """Risk assessment form and processing"""
    if request.method == 'POST':
        try:
            # Collect form data
            company_data = {
                'company_name': request.form.get('company_name'),
                'industry': request.form.get('industry'),
                'employee_count': int(request.form.get('employee_count', 0)),
                'annual_revenue': float(request.form.get('annual_revenue', 0)),
                
                # Security metrics
                'mfa_enabled': int(request.form.get('mfa_enabled', 0)),
                'security_training': int(request.form.get('security_training', 0)),
                'incident_response_plan': int(request.form.get('incident_response_plan', 0)),
                'data_encryption': int(request.form.get('data_encryption', 0)),
                'regular_backups': int(request.form.get('regular_backups', 0)),
                
                # Vulnerability metrics
                'critical_vulnerabilities': int(request.form.get('critical_vulnerabilities', 0)),
                'high_vulnerabilities': int(request.form.get('high_vulnerabilities', 0)),
                'patch_frequency_days': int(request.form.get('patch_frequency_days', 30)),
                
                # Incident history
                'past_incidents': int(request.form.get('past_incidents', 0)),
                'data_breach_occurred': int(request.form.get('data_breach_occurred', 0)),
                'ransomware_attack': int(request.form.get('ransomware_attack', 0)),
                
                # Compliance
                'iso27001_certified': int(request.form.get('iso27001_certified', 0)),
                'soc2_certified': int(request.form.get('soc2_certified', 0)),
                'cyber_insurance_existing': int(request.form.get('cyber_insurance_existing', 0))
            }
            
            # Predict risk score
            risk_score = predict_risk_score(company_data, model)
            risk_category = get_risk_category(risk_score)
            
            # Generate recommendations
            recommendations = generate_recommendations(company_data, risk_score)
            
            # Calculate estimated premium
            base_premium = calculate_premium(company_data, risk_score)
            
            # Save assessment
            assessment_result = {
                'id': len(load_database().get('assessments', [])) + 1,
                'company_name': company_data['company_name'],
                'industry': company_data['industry'],
                'risk_score': round(risk_score, 2),
                'risk_category': risk_category,
                'premium_estimate': base_premium,
                'recommendations': recommendations,
                'assessed_by': session.get('user'),
                'timestamp': datetime.now().isoformat(),
                'company_data': company_data
            }
            
            # Save to database
            db = load_database()
            db['assessments'].append(assessment_result)
            save_database(db)
            
            return render_template('report.html', 
                                 result=assessment_result,
                                 user=session.get('user'))
        
        except Exception as e:
            return render_template('risk_form.html', 
                                 error=f"Error processing assessment: {str(e)}",
                                 user=session.get('user'))
    
    return render_template('risk_form.html', user=session.get('user'))

@app.route('/report/<int:assessment_id>')
@login_required
def view_report(assessment_id):
    """View a specific assessment report"""
    db = load_database()
    assessments = db.get('assessments', [])
    
    assessment = next((a for a in assessments if a['id'] == assessment_id), None)
    
    if assessment:
        return render_template('report.html', 
                             result=assessment,
                             user=session.get('user'))
    else:
        return "Assessment not found", 404

@app.route('/api/stats')
@login_required
def api_stats():
    """API endpoint for dashboard statistics"""
    db = load_database()
    assessments = db.get('assessments', [])
    
    return jsonify({
        'total': len(assessments),
        'high_risk': sum(1 for a in assessments if a.get('risk_category') == 'High Risk'),
        'medium_risk': sum(1 for a in assessments if a.get('risk_category') == 'Medium Risk'),
        'low_risk': sum(1 for a in assessments if a.get('risk_category') == 'Low Risk')
    })

def calculate_premium(company_data, risk_score):
    """Calculate estimated insurance premium"""
    base_rate = 5000  # Base premium
    
    # Industry multiplier
    industry_multipliers = {
        'healthcare': 2.0,
        'finance': 2.0,
        'retail': 1.5,
        'technology': 1.3,
        'manufacturing': 1.2,
        'other': 1.0
    }
    
    industry = company_data.get('industry', 'other').lower()
    industry_mult = industry_multipliers.get(industry, 1.0)
    
    # Revenue multiplier
    revenue = company_data.get('annual_revenue', 0)
    revenue_mult = 1 + (revenue / 10000000)  # Add 1 for every $10M
    
    # Risk score multiplier (higher risk = higher premium)
    risk_mult = 1 + (risk_score / 50)  # Risk score 0-100
    
    # Calculate final premium
    premium = base_rate * industry_mult * revenue_mult * risk_mult
    
    # Apply discounts for good security practices
    discount = 0
    if company_data.get('iso27001_certified'):
        discount += 0.1
    if company_data.get('soc2_certified'):
        discount += 0.1
    if company_data.get('mfa_enabled'):
        discount += 0.05
    
    premium = premium * (1 - discount)
    
    return round(premium, 2)

if __name__ == '__main__':
    # Directories already created
    pass

    
    # Initialize database if not exists
    if not os.path.exists('database/users.json'):
        initial_data = {
            "users": [
                {
                    "id": 1,
                    "username": "admin",
                    "password": "admin123",
                    "role": "fund_manager",
                    "email": "admin@cyberfund.com"
                }
            ],
            "assessments": []
        }
        save_database(initial_data)
    
    app.run(debug=True, port=5000)
