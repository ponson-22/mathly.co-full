from flask import Blueprint, render_template, request

from web import auth

problems = Blueprint('problems', __name__)


@problems.route('/create', methods=['GET', 'POST'])
def create_problem():
    if request.method == 'POST':
        title = request.form.get('title')
        problem_statement = request.form.get('problem_statement')
        image = request.files.get('image')
        topic = request.form.get('topic')
        difficulty = request.form.get('difficulty')

        # Here you would typically add logic to save the problem to a database
    return render_template('problemcreate.html')
