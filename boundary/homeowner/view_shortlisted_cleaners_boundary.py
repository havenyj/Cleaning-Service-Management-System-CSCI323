from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.homeowner.view_shortlisted_cleaners_controller import ViewShortlistedCleanersController
import logging

logger = logging.getLogger(__name__)

view_shortlisted_cleaners_bp = Blueprint('view_shortlisted_cleaners', __name__)

@view_shortlisted_cleaners_bp.route('/shortlist/view')
def view_shortlisted_cleaners():
    logging.info("view_shortlisted_cleaners called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        flash("Unauthorized access")
        return redirect(url_for('user_login.login'))

    homeowner_id = session['user_id']
    cleaners = ViewShortlistedCleanersController.get_shortlisted_cleaners(homeowner_id)
    return render_template('shortlisted_cleaners.html', cleaners=cleaners)
