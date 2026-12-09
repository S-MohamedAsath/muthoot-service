from datetime import date, timedelta
from werkzeug.security import generate_password_hash
from app import create_app, db
from app.models import StudyMaterial, AptitudeQuestion, CodingQuestion, Examination, InterviewQuestion, Student

app = create_app()

with app.app_context():
    db.create_all()

    if not Student.query.filter_by(email="admin@studypro.local").first():
        db.session.add(Student(name="Admin", email="admin@studypro.local", password_hash=generate_password_hash("admin123"), is_admin=True))

    if StudyMaterial.query.count() == 0:
        db.session.add_all([
            StudyMaterial(title="Python Basics Notes", subject="Python", description="Variables, loops, functions and OOP basics.", resource_url="https://docs.python.org/3/tutorial/"),
            StudyMaterial(title="DBMS Complete Notes", subject="DBMS", description="ER model, normalization, SQL and transactions.", resource_url="https://www.geeksforgeeks.org/dbms/"),
            StudyMaterial(title="Data Structures Notes", subject="DSA", description="Arrays, stacks, queues, trees and graphs.", resource_url="https://www.geeksforgeeks.org/data-structures/"),
            StudyMaterial(title="Operating System Notes", subject="OS", description="Processes, scheduling, memory and deadlocks.", resource_url="https://www.geeksforgeeks.org/operating-systems/"),
            StudyMaterial(title="Computer Networks Notes", subject="Networks", description="OSI model, TCP/IP, routing and protocols.", resource_url="https://www.geeksforgeeks.org/computer-network-tutorials/"),
            StudyMaterial(title="Web Development Notes", subject="Web", description="HTML, CSS, JavaScript and Flask basics.", resource_url="https://developer.mozilla.org/"),
        ])

    if AptitudeQuestion.query.count() == 0:
        db.session.add_all([
            AptitudeQuestion(category="Percentage", question="What is 20% of 250?", option_a="25", option_b="40", option_c="50", option_d="60", answer="C", explanation="250 x 20/100 = 50."),
            AptitudeQuestion(category="Ratio", question="If A:B = 2:3 and B:C = 4:5, then A:C is?", option_a="8:15", option_b="2:5", option_c="3:5", option_d="4:15", answer="A", explanation="A:C = (2x4):(3x5) = 8:15."),
            AptitudeQuestion(category="Speed", question="A train travels 180 km in 3 hours. Its speed is?", option_a="45 km/h", option_b="60 km/h", option_c="75 km/h", option_d="90 km/h", answer="B", explanation="Speed = 180/3 = 60 km/h."),
            AptitudeQuestion(category="Series", question="Find next number: 2, 6, 12, 20, 30, ?", option_a="36", option_b="40", option_c="42", option_d="44", answer="C", explanation="Differences increase by 2: next difference is 12."),
            AptitudeQuestion(category="Profit", question="CP is Rs.400 and SP is Rs.500. Profit percentage is?", option_a="20%", option_b="25%", option_c="30%", option_d="40%", answer="B", explanation="Profit 100/400 x 100 = 25%."),
            AptitudeQuestion(category="Average", question="Average of 10, 20, 30, 40 is?", option_a="20", option_b="25", option_c="30", option_d="35", answer="B", explanation="Sum 100 divided by 4 = 25."),
        ])

    if CodingQuestion.query.count() == 0:
        db.session.add_all([
            CodingQuestion(title="Reverse a String", language="Python", difficulty="Easy", description="Write a program to reverse a given string.", solution="s = input()\nprint(s[::-1])"),
            CodingQuestion(title="Check Palindrome", language="Python", difficulty="Easy", description="Check whether a string is a palindrome.", solution="s = input()\nprint(s == s[::-1])"),
            CodingQuestion(title="Fibonacci Series", language="Python", difficulty="Easy", description="Print first n Fibonacci numbers.", solution="n=int(input())\na,b=0,1\nfor _ in range(n):\n    print(a,end=' ')\n    a,b=b,a+b"),
            CodingQuestion(title="Find Maximum", language="Python", difficulty="Easy", description="Find the largest number in a list.", solution="nums=list(map(int,input().split()))\nprint(max(nums))"),
            CodingQuestion(title="Count Vowels", language="Python", difficulty="Medium", description="Count vowels in a string.", solution="s=input().lower()\nprint(sum(c in 'aeiou' for c in s))"),
            CodingQuestion(title="Prime Number", language="Python", difficulty="Medium", description="Check whether a number is prime.", solution="n=int(input())\nprint(n>1 and all(n%i for i in range(2,int(n**0.5)+1)))"),
        ])

    if Examination.query.count() == 0:
        today = date.today()
        db.session.add_all([
            Examination(title="Python Unit Test", duration_minutes=60, description="Basics, functions and OOP."),
            Examination(title="DBMS Mid Term", duration_minutes=90, description="SQL, normalization and transactions."),
            Examination(title="DSA Assessment", duration_minutes=90, description="Arrays, trees, graphs and sorting."),
            Examination(title="Aptitude Mock Test", duration_minutes=45, description="Quantitative aptitude practice."),
        ])

    if InterviewQuestion.query.count() == 0:
        db.session.add_all([
            InterviewQuestion(topic="TCS", question="Why do you want to join TCS?", answer="Mention learning, growth, teamwork and long-term career goals."),
            InterviewQuestion(topic="Infosys", question="Explain your final year project.", answer="Explain problem, technology, your role, challenges and outcome."),
            InterviewQuestion(topic="Wipro", question="What are your strengths and weaknesses?", answer="Give honest strengths with examples and a weakness you are improving."),
            InterviewQuestion(topic="Zoho", question="How do you approach a coding problem?", answer="Understand, plan, test edge cases, code and optimize."),
        ])

    db.session.commit()
    print("Seed complete")
    print("Materials:", StudyMaterial.query.count())
    print("Aptitude:", AptitudeQuestion.query.count())
    print("Coding:", CodingQuestion.query.count())
    print("Exams:", Examination.query.count())
    print("Interview:", InterviewQuestion.query.count())





