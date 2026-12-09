# StudyPro – Smart Student Learning Platform

A beginner-friendly BCA final-year project starter using Python Flask and MySQL. It includes student registration/login, dashboard, learning-content listing pages, database models and a basic admin overview.

## Requirements
- Python 3.10 or newer
- MySQL Server 8.x (or use SQLite for a quick local test)
- VS Code (recommended)

## Setup on Windows
1. Extract this ZIP and open the `StudyPro` folder in VS Code.
2. Create a MySQL database and user in MySQL Workbench:

```sql
CREATE DATABASE studypro_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'studypro_user'@'localhost' IDENTIFIED BY 'YourStrongPassword123';
GRANT ALL PRIVILEGES ON studypro_db.* TO 'studypro_user'@'localhost';
FLUSH PRIVILEGES;
```

Replace the example password with your own password.
3. Copy `.env.example` to `.env` and update `DATABASE_URL` with your MySQL username and password. For SQLite testing, set `DATABASE_URL=sqlite:///studypro.db`.
4. Open a terminal in the project folder:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python run.py
```

If PowerShell blocks activation, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` and activate again.
5. Open http://127.0.0.1:5000 and register a student account.

## Make your account an administrator
Stop the server with Ctrl+C, then run:

```powershell
flask --app run shell
```

In the Python shell:

```python
from app import db
from app.models import Student
user = Student.query.filter_by(email='your-email@example.com').first()
user.is_admin = True
db.session.commit()
exit()
```

Start the app again with `python run.py`. Sign in; the Admin link will appear.

## Included modules
- Student registration, login and dashboard
- Aptitude question listing
- Coding question listing
- Study material listing
- Active examination listing (exam-taking and grading are not implemented yet)
- Placement interview question listing
- Basic admin dashboard and database models

## Important project status
This is a **starter foundation**, not a fully completed production system. Timed exams, automatic grading, admin CRUD forms, secure file uploads, progress analytics, stronger validation, CSRF protection, and deployment hardening should be implemented and tested before final submission. Do not deploy the debug server publicly. Keep `.env` private and never share database passwords.
