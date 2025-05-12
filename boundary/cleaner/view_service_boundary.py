# boundary/cleaner/cleaner_dashboard.py

from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.cleaner.view_service_controller import ViewCleanerServicesController
import logging

logger = logging.getLogger(__name__)

cleaner_dashboard_bp = Blueprint('cleaner_dashboard', __name__, template_folder='templates')

@cleaner_dashboard_bp.route('/cleaner/dashboard')
def dashboard():
    logging.info("dashboard called")
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash('Access denied. Please log in as a cleaner.', 'error')
        return redirect(url_for('user_login.login'))

    controller = ViewCleanerServicesController()
    services = controller.get_services_by_cleaner(session['user_id'])

    return render_template('cleaner_dashboard.html', services=services)

