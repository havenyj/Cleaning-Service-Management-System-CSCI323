# # boundary/user_admin/update_profile_boundary.py
# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.user_admin.update_profile_controller import UpdateProfileController
# from entity.user_profile import UserProfile
# import logging

# logger = logging.getLogger(__name__)

# update_profile_bp = Blueprint('update_profile', __name__, template_folder='templates')


# @update_profile_bp.route('/admin/profiles/update/<int:profile_id>', methods=['GET', 'POST'])
# def render_update_profile(profile_id):
#     if 'user_id' not in session or session.get('role') != 'user_admin':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))
    
#     controller = UpdateProfileController()
#     profile = UserProfile.get_by_id(profile_id)
    
#     if not profile:
#         flash("Profile not found", "error")
#         return redirect(url_for('view_profiles.view_profiles'))
    
#     if request.method == 'POST':
#         new_description = request.form.get('description', '').strip()
#         success = controller.update_profile_description(profile_id, new_description)
        
#         if success:
#             flash("Profile updated successfully!", "success")
#             profile = UserProfile.get_by_id(profile_id)  # Refresh data
#         else:
#             flash("Failed to update profile", "error")
    

#     return render_template('update_profile.html', profile=profile)

# boundary/user_admin/update_profile_boundary.py
from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from controller.user_admin.update_profile_controller import UpdateProfileController
from entity.user_profile import UserProfile
import logging

logger = logging.getLogger(__name__)

admin_update_profile_bp = Blueprint('admin_update_profile', __name__, template_folder='templates')

@admin_update_profile_bp.route('/admin/profiles/update/<int:profile_id>', methods=['GET', 'POST'])
def render_update_profile(profile_id):
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    controller = UpdateProfileController()
    profile = UserProfile.get_by_id(profile_id)
    
    if not profile:
        flash("Profile not found", "error")
        return redirect(url_for('view_profiles.view_profiles'))
    
    if request.method == 'POST':
        new_description = request.form.get('description', '').strip()
        success = controller.update_profile_description(profile_id, new_description)
        
        if success:
            flash("Profile updated successfully!", "success")
            profile = UserProfile.get_by_id(profile_id)  # Refresh data
        else:
            flash("Failed to update profile", "error")
    
    return render_template('admin_update_profile.html', profile=profile)