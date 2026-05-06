from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///emp.db'
db = SQLAlchemy(app)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    salary = db.Column(db.Float)

    dept_id = db.Column(db.Integer, db.ForeignKey('department.id'))

class Project(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

with app.app_context():
    db.create_all()

    d1 = Department(name="IT")
    e1 = Employee(name="Ali", salary=1000, dept_id=1)
    p1 = Project(title="AI System")

    db.session.add_all([d1, e1, p1])
    db.session.commit()
