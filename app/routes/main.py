from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import AptitudeQuestion, CodingQuestion, StudyMaterial, Examination, InterviewQuestion, ExamResult
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def home(): return render_template('home.html')

@main_bp.route('/dashboard')
@login_required
def dashboard():
    return render_template('dashboard.html', aptitude_count=AptitudeQuestion.query.count(), coding_count=CodingQuestion.query.count(), material_count=StudyMaterial.query.count(), exam_count=Examination.query.filter_by(is_active=True).count(), results=ExamResult.query.filter_by(student_id=current_user.id).order_by(ExamResult.taken_at.desc()).limit(5).all())

@main_bp.route('/aptitude')
@login_required
def aptitude(): return render_template('list.html', heading='Aptitude Practice', items=AptitudeQuestion.query.order_by(AptitudeQuestion.id.desc()).all(), kind='aptitude')

@main_bp.route('/coding')
@login_required
def coding(): return render_template('list.html', heading='Coding Practice', items=CodingQuestion.query.order_by(CodingQuestion.id.desc()).all(), kind='coding')

@main_bp.route('/materials')
@login_required
def materials(): return render_template('list.html', heading='Study Materials', items=StudyMaterial.query.order_by(StudyMaterial.id.desc()).all(), kind='materials')

@main_bp.route('/exams')
@login_required
def exams(): return render_template('list.html', heading='Online Examinations', items=Examination.query.filter_by(is_active=True).all(), kind='exams')

@main_bp.route('/placement')
@login_required
def placement(): return render_template('list.html', heading='Placement Preparation', items=InterviewQuestion.query.order_by(InterviewQuestion.id.desc()).all(), kind='placement')
