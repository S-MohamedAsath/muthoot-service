from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, current_user
from app import db
from app.models import Student

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated: return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        email = request.form.get('email', '').strip().lower()
        password = request.form.get('password', '')
        if not name or not email or len(password) < 8:
            flash('Enter all details. Password must contain at least 8 characters.', 'danger')
        elif Student.query.filter_by(email=email).first():
            flash('Email already registered.', 'warning')
        else:
            student = Student(name=name, email=email)
            student.set_password(password)
            db.session.add(student); db.session.commit()
            login_user(student)
            return redirect(url_for('main.dashboard'))
    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated: return redirect(url_for('main.dashboard'))
    if request.method == 'POST':
        student = Student.query.filter_by(email=request.form.get('email', '').strip().lower()).first()
        if student and student.check_password(request.form.get('password', '')):
            login_user(student); return redirect(url_for('main.dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')

@auth_bp.route('/logout')
def logout():
    logout_user(); return redirect(url_for('main.home'))
