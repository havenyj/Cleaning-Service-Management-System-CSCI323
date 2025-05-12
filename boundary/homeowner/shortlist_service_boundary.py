from flask import Blueprint, redirect, url_for, session, request, flash
from controller.homeowner.shortlist_service_controller import ShortlistServiceController
import logging

logger = logging.getLogger(__name__)

shortlist_service_bp = Blueprint('shortlist_service', __name__)

@shortlist_service_bp.route('/service/<int:service_id>/shortlist', methods=['POST'])
def shortlist_service(service_id):
    logging.info("shortlist_service called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        flash("Login required to shortlist services.", "error")
        return redirect(url_for('user_login.login'))

    controller = ShortlistServiceController()
    added = controller.shortlist_service(session['user_id'], service_id)

    if added:
        flash("Service successfully shortlisted!")
    else:
        flash("You have already shortlisted this service.")

    return redirect(request.referrer or url_for('home'))

