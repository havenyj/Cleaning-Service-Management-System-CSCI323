# from flask import Blueprint, render_template, request # type: ignore
# from controller.homeowner.view_cleaner_profile_controller import ViewCleanerProfileController

# view_cleaner_profile = Blueprint('homeowner_view_cleaner', __name__)

# # Route to view the cleaner profile based on cleaner_id
# @view_cleaner_profile.route('/profile/<int:cleaner_id>')
# def view_cleaner_profile_func(cleaner_id):
#     # Logic for viewing cleaner profile
#     return f"Viewing profile of cleaner with ID: {cleaner_id}"

from flask import Blueprint, render_template, request, session, redirect, url_for
from controller.homeowner.view_cleaner_profile_controller import ViewCleanerProfileController
import logging

logger = logging.getLogger(__name__)

view_cleaner_profile = Blueprint('homeowner_view_cleaner', __name__)

@view_cleaner_profile.route('/profile/<int:cleaner_id>')
def view_cleaner_profile_func(cleaner_id):
    logging.info("view_cleaner_profile_func called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        return redirect(url_for('user_login.login'))

    controller = ViewCleanerProfileController()
    cleaner, services = controller.view_cleaner_profile(cleaner_id)


    if not cleaner:
        return "Cleaner not found", 404

    return render_template('cleaner_profile.html', cleaner=cleaner, services=services)
