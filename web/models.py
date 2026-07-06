from . import db 
from flask_login import UserMixin
from sqlalchemy.sql import func

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    username = db.Column(db.String(150))
    problems = db.relationship('Problem')  # Establish relationship with Problems model
    solutions = db.relationship('Solution')  # Establish relationship with Solutions model

class Problem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    problem = db.Column(db.String(10000))
    date = db.Column(db.DateTime(timezone=True), default=db.func.now())
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    creator = db.Column(db.String(150), db.ForeignKey('user.username'))

class Solution(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    solution = db.Column(db.String(10000))
    date = db.Column(db.DateTime(timezone=True), default=db.func.now())
    problem_id = db.Column(db.Integer, db.ForeignKey('problem.id'))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    creator = db.Column(db.String(150), db.ForeignKey('user.username'))



