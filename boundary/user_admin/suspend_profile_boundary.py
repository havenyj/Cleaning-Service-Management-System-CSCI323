

# from flask import Blueprint, redirect, url_for, flash, session, render_template
# from entity.user_profile import UserProfile
# import logging

# logger = logging.getLogger(__name__)

# suspend_profile_bp = Blueprint('suspend_profile_bp', __name__)

# @suspend_profile_bp.route('/suspend_profile/<int:profile_id>', methods=['POST'])
# def toggle_status(profile_id):
#     if 'user_id' not in session or session.get('role') != 'user_admin':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))
    
#     if UserProfile.toggle_status(profile_id):
#         flash("Profile status updated successfully", "success")
#     else:
#         flash("Failed to update profile status", "error")
    
#     return redirect(url_for('view_profiles.view_profiles'))

# @suspend_profile_bp.route('/admin/suspended_profiles')
# def view_suspended():
#     if 'user_id' not in session or session.get('role') != 'user_admin':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))
    
#     return render_template('suspended_profiles.html', 
#                          profiles=UserProfile.get_all_profiles(status='suspended'))


from flask import Blueprint, redirect, url_for, flash, session
from controller.user_admin.suspend_profile_controller import SuspendProfileController
import logging
logger = logging.getLogger(__name__)

suspend_profile_bp = Blueprint('suspend_profile_bp', __name__)

@suspend_profile_bp.route('/suspend_profile/<int:profile_id>', methods=['POST'])
def toggle_status(profile_id):
    # Check for user access
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    # Call the controller to handle the logic
    result = SuspendProfileController.toggle_profile_status(profile_id)
    
    if result:
        flash("Profile status updated successfully", "success")
    else:
        flash("Failed to update profile status", "error")
    
    return redirect(url_for('view_profiles.view_profiles'))
