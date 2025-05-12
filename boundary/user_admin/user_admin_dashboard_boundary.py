from flask import Blueprint, render_template, session, redirect, url_for
from flask import flash
import logging

logger = logging.getLogger(__name__)

user_admin_dashboard_bp = Blueprint('user_admin_dashboard', __name__, template_folder='templates')

# Route for the dashboard page
@user_admin_dashboard_bp.route('/admin/dashboard')
def dashboard():
    logging.info("dashboard called")
    # Check if the user is authenticated and is an admin
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("You need to log in first", "error")
        return redirect(url_for('user_login.login'))  # Redirect to login page if not authenticated
    
    # Render the user admin dashboard
    return render_template('user_admin_dashboard.html')
