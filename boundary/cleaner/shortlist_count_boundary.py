from flask import Blueprint, redirect, url_for, session, flash, request, render_template
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

shortlist_count_bp = Blueprint('shortlist_count', __name__)

@shortlist_count_bp.route('/service/<int:service_id>/shortlists', methods=['POST'])
def shortlist_count(service_id):
    logging.info("shortlist count called")
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))
    
    # Increment shortlist count
    Service.increment_shortlist_count(service_id)
    
    # Redirect back or to shortlisted services page
    return redirect(request.referrer or url_for('shortlist_count.shortlisted_services'))

@shortlist_count_bp.route('/shortlisted_services')
def shortlisted_services():
    logging.info("shortlisted services called")
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))
    
    # Fetch shortlisted services for the user
    shortlisted = Service.get_shortlisted_services_for_user(session['user_id'])
    
    return render_template('shortlisted_services.html', services=shortlisted)

