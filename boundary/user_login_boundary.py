

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controller.user_login_controller import UserLoginController
import logging

logger = logging.getLogger(__name__)

user_login_bp = Blueprint('user_login', __name__, template_folder='templates')

@user_login_bp.route('/login', methods=['GET', 'POST'])
def login():
    logging.info("login called")
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        login_controller = UserLoginController()
        user = login_controller.authenticate(username, password)
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            session['fname'] = user['first_name']

            if user['role'] == 'user_admin':
                return redirect(url_for('user_admin_dashboard.dashboard'))
            elif user['role'] == 'cleaner':
                return redirect(url_for('cleaner_dashboard.dashboard'))
            elif user['role'] == 'homeowner':
                return redirect(url_for('homeowner_dashboard.dashboard'))
            elif user['role'] == 'platform_manager':
                return redirect(url_for('platform_manager_dashboard.dashboard'))
        else:
            flash("Invalid username or password. Please try again.", "error")
            return redirect(url_for('user_login.login'))

    return render_template('login.html')