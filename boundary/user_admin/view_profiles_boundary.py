from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.user_admin.view_profiles_controller import ViewProfilesController
import logging

logger = logging.getLogger(__name__)

view_profiles_bp = Blueprint('view_profiles', __name__)

@view_profiles_bp.route('/admin/profiles')
def view_profiles():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    controller = ViewProfilesController()
    profiles = controller.get_all_profiles(status='active')  # Only active profiles
    return render_template('view_profiles.html', profiles=profiles)