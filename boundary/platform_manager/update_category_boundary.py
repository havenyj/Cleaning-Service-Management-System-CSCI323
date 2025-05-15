

# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.platform_manager.update_category_controller import UpdateCategoryController
# from entity.category import Category
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# update_category_bp = Blueprint('update_category', __name__, template_folder='templates')

# @update_category_bp.route('/platform_manager/update-category/<int:category_id>', methods=['GET', 'POST'])
# def update_category(category_id):
#     logging.info("update_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))

#     controller = UpdateCategoryController()
#     category = Category.get_by_id(category_id)
    
#     if request.method == 'POST':
#         new_name = request.form.get('new_name')
#         if new_name and new_name != category.name:
#             if controller.update_category_name(category_id, new_name):
#                 flash("Category name updated!", "success")
#                 category.name = new_name
        
#         remove_services = request.form.getlist('remove_services')
#         for service_id in remove_services:
#             if controller.remove_service_from_category(int(service_id), category_id):
#                 flash(f"Service removed from category!", "success")
        
#         return redirect(url_for('update_category.update_category', category_id=category_id))

#     services = Category.get_services(category_id)
#     return render_template('update_category.html', 
#                          category=category,
#                          services=services)

# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.platform_manager.update_category_controller import UpdateCategoryController
# from entity.category import Category
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# update_category_bp = Blueprint('update_category', __name__, template_folder='templates')

# @update_category_bp.route('/platform_manager/update-category/<int:category_id>', methods=['GET', 'POST'])
# def update_category(category_id):
#     logging.info("update_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))

#     controller = UpdateCategoryController()
#     category = Category.get_by_id(category_id)
    
#     if request.method == 'POST':
#         # Handle name update
#         new_name = request.form.get('new_name')
#         if new_name and new_name != category.name:
#             if controller.update_category_name(category_id, new_name):
#                 flash("Category name updated!", "success")
#                 category.name = new_name
        
#         # Handle service removal
#         remove_services = request.form.getlist('remove_services')
#         for service_id in remove_services:
#             if controller.remove_service_from_category(int(service_id), category_id):
#                 flash(f"Service removed from category!", "success")
        
#         # Handle service addition
#         if 'add_service' in request.form:
#             service_id = int(request.form.get('add_service'))
#             if Service.associate_with_category(service_id, category_id):
#                 flash("Service added to category!", "success")
        
#         return redirect(url_for('update_category.update_category', category_id=category_id))

#     # Get current services and available services
#     current_services = Category.get_services(category_id)
#     current_service_ids = [s['id'] for s in current_services]
#     all_services = Service.get_all_services()
#     available_services = [s for s in all_services if s['id'] not in current_service_ids]

#     return render_template('update_category.html', 
#                          category=category,
#                          current_services=current_services,
#                          available_services=available_services)


# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.platform_manager.update_category_controller import UpdateCategoryController
# import logging

# logger = logging.getLogger(__name__)

# update_category_bp = Blueprint('update_category', __name__, template_folder='templates')

# @update_category_bp.route('/platform_manager/update-category/<int:category_id>', methods=['GET', 'POST'])
# def update_category(category_id):
#     logger.info("update_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))

#     controller = UpdateCategoryController()
    
#     if request.method == 'POST':
#         new_name = request.form.get('new_name')
#         if new_name:
#             if controller.update_category_name(category_id, new_name):
#                 flash("Category name updated!", "success")
        
#         remove_services = request.form.getlist('remove_services')
#         for service_id in remove_services:
#             if controller.remove_service_from_category(int(service_id), category_id):
#                 flash(f"Service removed from category!", "success")
        
#         if 'add_service' in request.form:
#             service_id = int(request.form.get('add_service'))
#             if controller.add_service_to_category(service_id, category_id):
#                 flash("Service added to category!", "success")
        
#         return redirect(url_for('update_category.update_category', category_id=category_id))

#     current_services, available_services = controller.get_category_services_data(category_id)
#     category = controller.get_category(category_id)

#     return render_template('update_category.html', 
#                          category=category,
#                          current_services=current_services,
#                          available_services=available_services)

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

# IMPLEMENTATION IDEA
# MODIFY: boundary/platform_manager/update_category_boundary.py

# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.platform_manager.update_category_controller import UpdateCategoryController
# from controller.platform_manager.read_category_controller import ReadCategoryController
# import logging

# logger = logging.getLogger(__name__)

# update_category_bp = Blueprint('update_category', __name__, template_folder='templates')

# @update_category_bp.route('/platform_manager/update-category/<int:category_id>', methods=['GET', 'POST'])
# def update_category(category_id):
#     logger.info("update_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))

#     if request.method == 'POST':
#         # Use only the update controller
#         update_controller = UpdateCategoryController()
#         success = update_controller.update(
#             category_id,
#             request.form.get('new_name'),
#             request.form.get('new_description', '')
#         )
#         if success:
#             flash("Category updated successfully!", "success")
#         else:
#             flash("Failed to update category", "error")
#         return redirect(url_for('update_category.update_category', category_id=category_id))
#     else:
#         # Use the separate read controller
#         read_controller = ReadCategoryController()
#         category = read_controller.get_category(category_id)
#         return render_template('update_category.html', category=category)