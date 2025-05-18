from flask import Blueprint, render_template, redirect, url_for, session, flash
from entity.user_profile import UserProfile

view_suspended_profiles_bp = Blueprint('view_suspended_profiles', __name__)

@view_suspended_profiles_bp.route('/admin/suspended_profiles')
def view_suspended_profiles():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))

    suspended_profiles = UserProfile.get_all_profiles(status='suspended')
    return render_template('suspended_profiles.html', profiles=suspended_profiles)
