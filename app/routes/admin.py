from functools import wraps
from flask import Blueprint, render_template, abort, request, redirect, url_for, flash
from flask_login import login_required, current_user
from app.models import db,Student, StudyMaterial, AptitudeQuestion, CodingQuestion, Examination, InterviewQuestion
admin_bp = Blueprint('admin', __name__)

def admin_required(fn):
    @wraps(fn)
    @login_required
    def wrapper(*args, **kwargs):
        if not current_user.is_admin:
            flash('Administrator access required.', 'danger')
            return redirect(url_for('main.dashboard'))
        return fn(*args, **kwargs)
    return wrapper

@admin_bp.route('/')
@admin_required
def index():
    return render_template('admin.html', students=Student.query.count(), materials=StudyMaterial.query.count(), aptitude=AptitudeQuestion.query.count(), coding=CodingQuestion.query.count(), exams=Examination.query.count(), interviews=InterviewQuestion.query.count())

@admin_bp.route('/aptitude/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_aptitude():
    if request.method == 'POST':
        q = AptitudeQuestion(
            category=request.form['category'],
            question=request.form['question'],
            option_a=request.form['option_a'],
            option_b=request.form['option_b'],
            option_c=request.form['option_c'],
            option_d=request.form['option_d'],
            answer=request.form['answer'],
            explanation=request.form.get('explanation')
        )
        db.session.add(q)
        db.session.commit()
        flash('Aptitude question added successfully!')
        return redirect('/admin')    
    return render_template('admin_add_aptitude.html')
@admin_bp.route('/coding/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_coding():
    if request.method == 'POST':
        q = CodingQuestion(
            language=request.form['language'],
            title=request.form['title'],
            difficulty=request.form['difficulty'],
            description=request.form['description'],
            sample_input=request.form.get('sample_input'),
            sample_output=request.form.get('sample_output'),
            solution=request.form.get('solution')
        )
        db.session.add(q)
        db.session.commit()
        flash('Coding question added successfully!')
        return redirect('/admin')
    return render_template('admin_add_coding.html')
@admin_bp.route('/material/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_material():
    if request.method == 'POST':
        m = StudyMaterial(
            title=request.form['title'],
            subject=request.form['subject'],
            description=request.form.get('description'),
            resource_url=request.form.get('resource_url')
        )
        db.session.add(m)
        db.session.commit()
        flash('Study material added successfully!')
        return redirect('/admin')
    return render_template('admin_add_material.html')
@admin_bp.route('/exam/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_exam():
    if request.method == 'POST':
        e = Examination(
            title=request.form['title'],
            description=request.form.get('description'),
            duration_minutes=int(request.form['duration_minutes']),
            is_active=True
        )
        db.session.add(e)
        db.session.commit()
        flash('Examination added successfully!')
        return redirect('/admin')
    return render_template('admin_add_exam.html')
@admin_bp.route('/interview/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_interview():
    if request.method == 'POST':
        q = InterviewQuestion(
            topic=request.form['topic'],
            question=request.form['question'],
            answer=request.form.get('answer')
        )
        db.session.add(q)
        db.session.commit()
        flash('Interview question added successfully!')
        return redirect('/admin')
    return render_template('admin_add_interview.html')
@admin_bp.route('/aptitude')
@login_required
@admin_required
def list_aptitude():
    questions = AptitudeQuestion.query.all()
    return render_template('admin_list_aptitude.html', questions=questions)

@admin_bp.route('/aptitude/delete/<int:qid>', methods=['POST'])
@login_required
@admin_required
def delete_aptitude(qid):
    q = AptitudeQuestion.query.get_or_404(qid)
    db.session.delete(q)
    db.session.commit()
    flash('Question deleted!')
    return redirect('/admin/aptitude')