from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.homeowner.view_shortlisted_services_controller import ShortlistServiceController 
import logging

logger = logging.getLogger(__name__)

view_shortlisted_services_bp = Blueprint('view_shortlisted_services', __name__)

@view_shortlisted_services_bp.route('/shortlist/services', methods=['GET'])
def view_shortlisted_services():
    logging.info("view_shortlisted_services called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        flash("Unauthorized access")
        return redirect(url_for('user_login.login'))

    homeowner_id = session['user_id']
    controller = ShortlistServiceController()
    shortlisted_services = controller.get_shortlisted_services(homeowner_id)

    return render_template('view_shortlisted_services.html', services=shortlisted_services)

