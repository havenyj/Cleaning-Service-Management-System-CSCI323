# boundary/cleaner/view_service_details_boundary.py
from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.cleaner.view_service_controller import ViewCleanerServicesController
import logging

logger = logging.getLogger(__name__)

view_service_details_bp = Blueprint('view_service_details', __name__, template_folder='templates')

@view_service_details_bp.route('/cleaner/service/<int:service_id>')
def view_service_details(service_id):
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash('Access denied. Please log in as a cleaner.', 'error')
        return redirect(url_for('user_login.login'))

    controller = ViewCleanerServicesController()
    service = controller.get_service_details(service_id, session['user_id'])

    if not service:
        flash('Service not found or access denied.', 'error')
        return redirect(url_for('cleaner_dashboard.dashboard'))

    return render_template('service_details.html', service=service)