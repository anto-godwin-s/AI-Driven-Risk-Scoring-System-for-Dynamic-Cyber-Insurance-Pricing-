"""
Authentication utilities for Flask app
"""
import json
from functools import wraps
from flask import session, redirect, url_for

def load_users():
    """Load users from database"""
    try:
        with open('database/users.json', 'r') as f:
            data = json.load(f)
            return data.get('users', [])
    except FileNotFoundError:
        return []

def verify_user(username, password):
    """
    Verify user credentials
    
    Args:
        username: Username to verify
        password: Password to verify
    
    Returns:
        User object if valid, None otherwise
    """
    users = load_users()
    
    for user in users:
        if user['username'] == username and user['password'] == password:
            return {
                'id': user['id'],
                'username': user['username'],
                'role': user['role'],
                'email': user['email']
            }
    
    return None

def login_required(f):
    """
    Decorator to protect routes that require authentication
    
    Usage:
        @app.route('/protected')
        @login_required
        def protected_route():
            return "This is protected"
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def get_current_user():
    """Get current logged-in user from session"""
    return session.get('user')

def is_authenticated():
    """Check if user is authenticated"""
    return 'user' in session
