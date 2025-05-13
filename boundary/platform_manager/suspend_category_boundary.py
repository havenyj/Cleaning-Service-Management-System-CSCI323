

# from flask import Blueprint, redirect, request, flash, url_for, render_template, session
# from controller.platform_manager.suspend_category_controller import SuspendCategoryController
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# suspend_category_bp = Blueprint('suspend_category', __name__)

# @suspend_category_bp.route('/suspend_category/<int:category_id>', methods=['POST'])
# def toggle_status(category_id):
#     logging.info("toggle_status called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     referrer = request.referrer  # Get the previous URL
#     controller = SuspendCategoryController()
#     if controller.toggle_category_status(category_id):
#         flash('Category status updated successfully', 'success')
#     else:
#         flash('Failed to update category status', 'error')
    
#     # Redirect back to the previous page
#     if 'suspended' in referrer:
#         return redirect(url_for('suspend_category.view_suspended'))
#     return redirect(url_for('platform_manager_dashboard.dashboard'))

# @suspend_category_bp.route('/platform_manager/suspended')
# def view_suspended():
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     categories = Category.get_all_categories(status='suspended')
#     return render_template('suspended_categories.html', 
#                          categories=categories, 
#                          Category=Category)

# from flask import Blueprint, redirect, request, flash, url_for, render_template, session
# from controller.platform_manager.suspend_category_controller import SuspendCategoryController
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# suspend_category_bp = Blueprint('suspend_category', __name__)

# @suspend_category_bp.route('/suspend_category/<int:category_id>', methods=['POST'])
# def toggle_status(category_id):
#     logger.info(f"Toggle status request for category {category_id}")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     referrer = request.referrer
#     controller = SuspendCategoryController()
#     if controller.toggle_category_status(category_id):
#         flash('Category status updated successfully', 'success')
#     else:
#         flash('Failed to update category status', 'error')
    
#     # Redirect back to appropriate page
#     if referrer and 'suspended' in referrer:
#         return redirect(url_for('suspend_category.view_suspended'))
#     return redirect(url_for('platform_manager_dashboard.dashboard'))

# @suspend_category_bp.route('/platform_manager/suspended')
# def view_suspended():
#     logger.info("Viewing suspended categories")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     categories = Category.get_all_categories(status='suspended')
#     return render_template('suspended_categories.html', 
#                          categories=categories, 
#                          Category=Category)

from flask import Blueprint, redirect, request, flash, url_for, render_template, session
from controller.platform_manager.suspend_category_controller import SuspendCategoryController
import logging

logger = logging.getLogger(__name__)

suspend_category_bp = Blueprint('suspend_category', __name__)

@suspend_category_bp.route('/suspend_category/<int:category_id>', methods=['POST'])
def toggle_status(category_id):
    logger.info(f"Toggle status request for category {category_id}")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    referrer = request.referrer
    controller = SuspendCategoryController()
    
    try:
        if controller.toggle_category_status(category_id):
            flash('Category status updated successfully', 'success')
        else:
            flash('Failed to update category status', 'error')
    except Exception as e:
        logger.error(f"Error toggling category status: {str(e)}")
        flash('An error occurred while updating category status', 'error')
    
    return redirect(referrer or url_for('platform_manager_dashboard.dashboard'))

@suspend_category_bp.route('/platform_manager/suspended')
def view_suspended():
    logger.info("Viewing suspended categories")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    controller = SuspendCategoryController()
    categories = controller.get_suspended_categories()
    
    return render_template('suspended_categories.html', 
                         categories=categories)