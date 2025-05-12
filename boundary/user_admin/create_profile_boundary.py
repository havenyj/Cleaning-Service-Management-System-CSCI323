from flask import Blueprint, render_template, request, redirect, url_for, flash
from controller.user_admin.create_profile_controller import CreateProfileController

create_profile_bp = Blueprint('create_profile', __name__, template_folder='templates')

@create_profile_bp.route('/create_profile', methods=['GET', 'POST'])
def render_create_profile():
    if request.method == 'POST':
        data = {
            'account_id': request.form['account_id'],
            'role': request.form['role'],
            'description': request.form['description']
        }
        controller = CreateProfileController()
        success = controller.create_profile(data)
        if success:
            flash("Profile created successfully!", "success")
            return redirect(url_for('user_admin_dashboard.dashboard'))
        else:
            flash("Failed to create profile.", "error")
    return render_template('create_user_profile.html')

