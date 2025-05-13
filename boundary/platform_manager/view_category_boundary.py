

# from flask import Blueprint, render_template, session, redirect, url_for, flash
# from controller.platform_manager.view_category_controller import ViewCategoryController
# import logging

# logger = logging.getLogger(__name__)

# view_category_bp = Blueprint('view_category', __name__)

# @view_category_bp.route('/platform_manager/category/<int:category_id>')
# def view_category_services(category_id):
#     logging.info("view_category_services called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     controller = ViewCategoryController()
#     category, services = controller.get_category_services(category_id)
    
#     return render_template('view_category_services.html', 
#                          category=category, 
#                          services=services)

# from flask import Blueprint, render_template, session, redirect, url_for, flash
# from controller.platform_manager.view_category_controller import ViewCategoryController
# import logging

# logger = logging.getLogger(__name__)

# view_category_bp = Blueprint('view_category', __name__)

# @view_category_bp.route('/platform_manager/category/<int:category_id>')
# def view_category_services(category_id):
#     logging.info("view_category_services called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))
    
#     controller = ViewCategoryController()
#     category, services = controller.get_category_services(category_id)
    
#     return render_template('view_category_services.html', 
#                          category=category, 
#                          services=services)

from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.platform_manager.view_category_controller import ViewCategoryController
import logging

logger = logging.getLogger(__name__)

view_category_bp = Blueprint('view_category', __name__)

@view_category_bp.route('/platform_manager/category/<int:category_id>')
def view_category_services(category_id):
    logger.info("view_category_services called")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    controller = ViewCategoryController()
    category, services = controller.get_category_services(category_id)
    
    return render_template('view_category_services.html', 
                         category=category, 
                         services=services)