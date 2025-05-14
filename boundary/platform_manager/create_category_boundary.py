
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controller.platform_manager.create_category_controller import CreateCategoryController
import logging

logger = logging.getLogger(__name__)

create_category_bp = Blueprint('create_category', __name__, template_folder='templates')

# @create_category_bp.route('/platform_manager/create-category', methods=['GET', 'POST'])
# def add_category():
#     logger.info("add_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash('Access denied. Please log in as a platform manager.', 'error')
#         return redirect(url_for('user_login.login'))

#     controller = CreateCategoryController()
    
#     if 'selected_services' not in session:
#         session['selected_services'] = []
#         session.modified = True

#     if request.method == 'POST':
#         if 'service_id' in request.form:
#             service_id = int(request.form.get('service_id'))
#             category_name = request.form.get('name', '')
            
#             if service_id not in session['selected_services']:
#                 session['selected_services'].append(service_id)
#                 session.modified = True
#                 flash('Service added to category!', 'success')
            
#             return redirect(url_for('create_category.add_category', name=category_name))
        
#         name = request.form.get('name')
#         description = request.form.get('description', None)
        
#         if not name:
#             flash('Category name is required.', 'error')
#             return render_template('create_category.html',
#                                  services=controller.get_available_services(session['selected_services']),
#                                  selected_services=controller.get_service_details_batch(session['selected_services']),
#                                  name=name,
#                                  description=description)

#         try:
#             category_id = controller.create_category(name, description, session['selected_services'])
#             session.pop('selected_services')
#             session.modified = True
#             flash('Category created successfully!', 'success')
#             return redirect(url_for('platform_manager_dashboard.dashboard'))
#         except Exception as e:
#             flash(f'Error creating category: {str(e)}', 'error')

#     return render_template('create_category.html',
#                          services=controller.get_available_services(session['selected_services']),
#                          selected_services=controller.get_service_details_batch(session['selected_services']),
#                          name=request.args.get('name', ''),
#                          description=request.args.get('description', ''))

@create_category_bp.route('/platform_manager/create-category', methods=['GET', 'POST'])
def add_category():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash('Access denied. Please log in as a platform manager.', 'error')
        return redirect(url_for('user_login.login'))

    controller = CreateCategoryController()
    
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description', None)
        
        if not name:
            flash('Category name is required.', 'error')
            return render_template('create_category.html',
                                 name=name,
                                 description=description)

        try:
            controller.create_category(name, description)
            flash('Category created successfully!', 'success')
            return redirect(url_for('platform_manager_dashboard.dashboard'))
        except Exception as e:
            flash(f'Error creating category: {str(e)}', 'error')

    return render_template('create_category.html',
                         name=request.args.get('name', ''),
                         description=request.args.get('description', ''))