from flask import Blueprint, render_template, request, redirect, url_for, flash
from controller.user_admin.create_account_controller import CreateAccountController

create_account_bp = Blueprint('create_account', __name__, template_folder='templates')

@create_account_bp.route('/create_account', methods=['GET', 'POST'])
def render_create_account():
    if request.method == 'POST':
        data = {
            'email': request.form['email'],
            'first_name': request.form['first_name'],
            'last_name': request.form['last_name'],
            'username': request.form['username'],
            'password': request.form['password']
        }
        controller = CreateAccountController()
        success = controller.create_account(data)
        if success:
            flash("Account created successfully!", "success")
            return redirect(url_for('user_admin_dashboard.dashboard'))
        else:
            flash("Failed to create account.", "error")
    return render_template('create_user_account.html')
