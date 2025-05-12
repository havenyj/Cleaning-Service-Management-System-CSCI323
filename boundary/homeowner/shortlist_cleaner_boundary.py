# boundary/shortlist_boundary.py
from flask import Blueprint, redirect, url_for, session, flash
from controller.homeowner.shortlist_cleaner_controller import ShortlistController
import logging

logger = logging.getLogger(__name__)

homeowner_shortlist_bp = Blueprint('homeowner_shortlist', __name__)
controller = ShortlistController()

# @homeowner_shortlist_bp.route('/shortlist/<int:service_id>', methods=['POST'])
# def shortlist_cleaner(service_id):
#     if 'user_id' not in session or session.get('role') != 'homeowner':
#         flash("Unauthorized.")
#         return redirect(url_for('user_login.login'))

#     success = controller.add_to_shortlist(session['user_id'], service_id)
#     flash("Cleaner shortlisted." if success else "Error occurred.")
#     return redirect(url_for('search_cleaner.search'))

# @homeowner_shortlist_bp.route('/shortlist/<int:cleaner_id>', methods=['POST'])
# def shortlist_cleaner(cleaner_id):
#     if 'user_id' not in session or session.get('role') != 'homeowner':
#         flash("Unauthorized.", "error")
#         return redirect(url_for('user_login.login'))

#     success, message = controller.add_to_shortlist(session['user_id'], cleaner_id)
#     flash(message, "success" if success else "error")
#     return redirect(url_for('search_cleaner.search'))

@homeowner_shortlist_bp.route('/shortlist/<int:cleaner_id>', methods=['POST'])
def shortlist_cleaner(cleaner_id):
    logging.info("shortlist_cleaner called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        flash("Unauthorized.", "error")
        return redirect(url_for('user_login.login'))

    success, message = controller.add_to_shortlist(session['user_id'], cleaner_id)
    flash(message, "success" if success else "error")
    return redirect(url_for('search_cleaner.search'))
