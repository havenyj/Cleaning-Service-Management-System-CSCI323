from flask import Blueprint, render_template, session, redirect, url_for
from flask import flash
import logging

logger = logging.getLogger(__name__)

cleaner_dashboard_bp = Blueprint('cleaner_dashboard', __name__, template_folder='templates')

# Route for the dashboard page
@cleaner_dashboard_bp.route('/cleaner/dashboard')
def dashboard():
    logging.info("dashboard called")

    # Check if the user is authenticated and is an admin
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash("You need to log in first", "error")
        return redirect(url_for('user_admin_login.login'))  # Redirect to login page if not authenticated
    
    # Render the user admin dashboard
    return render_template('cleaner_dashboard.html')


#TEST TEST