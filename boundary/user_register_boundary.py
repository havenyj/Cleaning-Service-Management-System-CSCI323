# boundary/user_admin_register_boundary.py

from flask import Blueprint, render_template, request, redirect, url_for
from controller.user_register_controller import UserRegisterController
import logging

logger = logging.getLogger(__name__)

user_register_bp = Blueprint('register', __name__)

@user_register_bp.route('/register', methods=['GET', 'POST'])
def register():
    logging.info("register called")
    if request.method == 'POST':
        # Create controller instance
        controller = UserRegisterController()
        
        # Call register_user method and pass form data
        success = controller.register_user(request.form)
        
        # If registration is successful, redirect to login
        if success:
            return redirect(url_for('user_login.login'))
        else:
            # If registration fails (e.g., username already taken), show error
            error_message = "Username already taken. Please choose another one."
            return render_template('register.html', error=error_message)

    return render_template('register.html')
