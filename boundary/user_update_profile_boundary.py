from flask import Blueprint, render_template, request, redirect, session, flash, url_for
from controller.user_update_profile_controller import UpdateProfileController
import logging

logger = logging.getLogger(__name__)

update_profile_bp = Blueprint('update_profile', __name__)

@update_profile_bp.route('/update-profile', methods=['GET', 'POST'])
def update_profile():
    logging.info("update_profile called")
    if request.method == 'POST':
        # Get the data from the form
        user_id = session.get('user_id')    
        email = request.form.get('email')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        password = request.form.get('password')

        # Check if any field is empty
        if not email or not first_name or not last_name or not password:
            flash("All fields must be filled. Please try again.", "error")
            return render_template("update_profile.html", role=session.get("role"), error="Update failed")

        # Attempt to update the profile
        result = UpdateProfileController.update_user(user_id, email, first_name, last_name, password)
        
        if result:
            flash("Profile updated successfully!")
            return redirect(url_for('update_profile.update_profile'))  # Redirect to the same page after successful update
        else:
            flash("Update failed. Please try again.", "error")
            return render_template("update_profile.html", role=session.get("role"), error="Update failed")

    return render_template("update_profile.html", role=session.get("role"))
