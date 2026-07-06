from flask import Blueprint, render_template, request

auth = Blueprint('auth', __name__)


@auth.route('/login', methods=['GET', 'POST'])
def login():
    data = request.form
    print(data)
    return render_template('login.html')


@auth.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')
        user = request.form.get('user')

        


        # Here you would typically add logic to save the user to a database
    return render_template('signup.html')


@auth.route('/forgot-password')
def forgot_password():
    return render_template('forgot_password.html')