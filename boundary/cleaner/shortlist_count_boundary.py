from flask import Blueprint, redirect, url_for, session, flash, request, render_template
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

shortlist_count_bp = Blueprint('shortlist_count', __name__)

from flask import Blueprint, session, redirect, url_for, flash, render_template
from controller.cleaner.shortlist_count_controller import ShortlistCountController
import logging

logger = logging.getLogger(__name__)

shortlist_count_bp = Blueprint('shortlist_count', __name__)

@shortlist_count_bp.route('/shortlist_count/<int:service_id>')
def shortlist_count(service_id):
    logger.info("shortlist_count called")
    
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))

    cleaner_id = session['user_id']
    controller = ShortlistCountController()
    count = controller.get_shortlist_count(service_id, cleaner_id)

    return render_template('shortlisted_services.html', count=count)

