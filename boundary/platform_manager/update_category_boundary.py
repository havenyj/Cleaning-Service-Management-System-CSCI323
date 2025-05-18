

from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from controller.platform_manager.update_category_controller import UpdateCategoryController
from support_functions.support_functions import get_category
import logging

logger = logging.getLogger(__name__)

update_category_bp = Blueprint('update_category', __name__, template_folder='templates')

@update_category_bp.route('/platform_manager/update-category/<int:category_id>', methods=['GET', 'POST'])
def update_category(category_id):
    logger.info("update_category called")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))

    controller = UpdateCategoryController()
    
    if request.method == 'POST':
        new_name = request.form.get('new_name')
        new_description = request.form.get('new_description', '')
        
        if controller.update_category(category_id, new_name, new_description):
            flash("Category updated successfully!", "success")
        else:
            flash("Failed to update category", "error")
        
        return redirect(url_for('update_category.update_category', category_id=category_id))

    category = get_category(category_id)
    return render_template('update_category.html', 
                         category=category)

