from flask import Blueprint, request, jsonify, render_template, redirect, url_for, flash
from app import db
from app.auth.models import User
from flask_login import login_user, logout_user, login_required, current_user

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
        
    if request.method == 'POST':
        # Check if it's a JSON request or Form request
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form

        email = data.get('email')
        phone = data.get('phone')
        
        if User.query.filter_by(email=email).first():
            if request.is_json:
                return jsonify({'error': 'Email already registered'}), 400
            flash('Email already registered', 'danger')
            return redirect(url_for('auth.register'))
            
        if User.query.filter_by(phone=phone).first():
            if request.is_json:
                return jsonify({'error': 'Phone already registered'}), 400
            flash('Phone already registered', 'danger')
            return redirect(url_for('auth.register'))

        user = User(
            email=email,
            phone=phone,
            full_name=data.get('full_name')
        )
        user.set_password(data.get('password'))
        
        db.session.add(user)
        db.session.commit()
        
        if request.is_json:
            return jsonify({'message': 'User registered successfully'}), 201
            
        flash('Registration successful. Please login.', 'success')
        return redirect(url_for('auth.login'))
        
    return render_template('auth/register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))
        
    if request.method == 'POST':
        if request.is_json:
            data = request.get_json()
        else:
            data = request.form
            
        user = User.query.filter_by(email=data.get('email')).first()
        
        if user and user.check_password(data.get('password')):
            login_user(user)
            if request.is_json:
                # Issue JWT if needed, but for web we use session
                return jsonify({'message': 'Logged in successfully', 'user': user.to_dict()}), 200
            
            next_page = request.args.get('next')
            return redirect(next_page or url_for('main.index'))
            
        if request.is_json:
            return jsonify({'error': 'Invalid credentials'}), 401
        
        flash('Invalid email or password', 'danger')
        return redirect(url_for('auth.login'))
        
    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('main.index'))

@auth_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    # For API
    if request.is_json:
        return jsonify(current_user.to_dict()), 200
    # For Web (TODO: Create profile template)
    return jsonify(current_user.to_dict()), 200
