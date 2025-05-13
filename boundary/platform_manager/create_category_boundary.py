

# from flask import Blueprint, render_template, request, redirect, url_for, flash, session
# from controller.platform_manager.create_category_controller import CreateCategoryController
# from entity.category import Category
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# create_category_bp = Blueprint('create_category', __name__, template_folder='templates')

# @create_category_bp.route('/platform_manager/create-category', methods=['GET', 'POST'])
# def add_category():
#     logger.info("add_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash('Access denied. Please log in as a platform manager.', 'error')
#         return redirect(url_for('user_login.login'))

#     services = Service.get_all_services()
    
#     if request.method == 'POST':
#         if 'service_id' in request.form:
#             service_id = int(request.form.get('service_id'))
#             category_name = request.form.get('name', '')
            
#             if 'selected_services' not in session:
#                 session['selected_services'] = []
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
#                                  services=services,
#                                  selected_services=session.get('selected_services', []),
#                                  name=name,
#                                  description=description,
#                                  Service=Service)
        
#         try:
#             controller = CreateCategoryController()
#             category_id = controller.create_category(name, description)
            
#             if 'selected_services' in session:
#                 for service_id in session['selected_services']:
#                     Service.associate_with_category(service_id, category_id)
#                 session.pop('selected_services')
#                 session.modified = True
            
#             flash('Category created successfully!', 'success')
#             return redirect(url_for('platform_manager_dashboard.dashboard'))
#         except Exception as e:
#             flash(f'Error creating category: {str(e)}', 'error')
    
#     name = request.args.get('name', request.form.get('name', ''))
#     description = request.args.get('description', request.form.get('description', ''))
#     return render_template('create_category.html',
#                          services=services,
#                          selected_services=session.get('selected_services', []),
#                          name=name,
#                          description=description,
#                          Service=Service)

# from flask import Blueprint, render_template, request, redirect, url_for, flash, session
# from controller.platform_manager.create_category_controller import CreateCategoryController
# from entity.category import Category
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# create_category_bp = Blueprint('create_category', __name__, template_folder='templates')

# @create_category_bp.route('/platform_manager/create-category', methods=['GET', 'POST'])
# def add_category():
#     logger.info("add_category called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash('Access denied. Please log in as a platform manager.', 'error')
#         return redirect(url_for('user_login.login'))

#     # Initialize selected services in session if not exists
#     if 'selected_services' not in session:
#         session['selected_services'] = []
#         session.modified = True

#     if request.method == 'POST':
#         # Handle service selection
#         if 'service_id' in request.form:
#             service_id = int(request.form.get('service_id'))
#             category_name = request.form.get('name', '')
            
#             if service_id not in session['selected_services']:
#                 session['selected_services'].append(service_id)
#                 session.modified = True
#                 flash('Service added to category!', 'success')
            
#             return redirect(url_for('create_category.add_category', name=category_name))
        
#         # Handle category creation
#         name = request.form.get('name')
#         description = request.form.get('description', None)
        
#         if not name:
#             flash('Category name is required.', 'error')
#             return render_template('create_category.html',
#                                  services=Service.get_all_services(),
#                                  selected_services=session.get('selected_services', []),
#                                  name=name,
#                                  description=description,
#                                  Service=Service)

#         try:
#             controller = CreateCategoryController()
#             category_id = controller.create_category(name, description)
            
#             # Associate selected services
#             for service_id in session['selected_services']:
#                 Service.associate_with_category(service_id, category_id)
            
#             # Clear session after creation
#             session.pop('selected_services')
#             session.modified = True
            
#             flash('Category created successfully!', 'success')
#             return redirect(url_for('platform_manager_dashboard.dashboard'))
        
#         except Exception as e:
#             flash(f'Error creating category: {str(e)}', 'error')
    
#     # Get available services excluding already selected ones
#     all_services = Service.get_all_services()
#     available_services = [s for s in all_services if s['id'] not in session['selected_services']]
    
#     return render_template('create_category.html',
#                          services=available_services,
#                          selected_services=session.get('selected_services', []),
#                          name=request.args.get('name', ''),
#                          description=request.args.get('description', ''),
#                          Service=Service)

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controller.platform_manager.create_category_controller import CreateCategoryController
import logging

logger = logging.getLogger(__name__)

create_category_bp = Blueprint('create_category', __name__, template_folder='templates')

@create_category_bp.route('/platform_manager/create-category', methods=['GET', 'POST'])
def add_category():
    logger.info("add_category called")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash('Access denied. Please log in as a platform manager.', 'error')
        return redirect(url_for('user_login.login'))

    controller = CreateCategoryController()
    
    if 'selected_services' not in session:
        session['selected_services'] = []
        session.modified = True

    if request.method == 'POST':
        if 'service_id' in request.form:
            service_id = int(request.form.get('service_id'))
            category_name = request.form.get('name', '')
            
            if service_id not in session['selected_services']:
                session['selected_services'].append(service_id)
                session.modified = True
                flash('Service added to category!', 'success')
            
            return redirect(url_for('create_category.add_category', name=category_name))
        
        name = request.form.get('name')
        description = request.form.get('description', None)
        
        if not name:
            flash('Category name is required.', 'error')
            return render_template('create_category.html',
                                 services=controller.get_available_services(session['selected_services']),
                                 selected_services=controller.get_service_details_batch(session['selected_services']),
                                 name=name,
                                 description=description)

        try:
            category_id = controller.create_category(name, description, session['selected_services'])
            session.pop('selected_services')
            session.modified = True
            flash('Category created successfully!', 'success')
            return redirect(url_for('platform_manager_dashboard.dashboard'))
        except Exception as e:
            flash(f'Error creating category: {str(e)}', 'error')

    return render_template('create_category.html',
                         services=controller.get_available_services(session['selected_services']),
                         selected_services=controller.get_service_details_batch(session['selected_services']),
                         name=request.args.get('name', ''),
                         description=request.args.get('description', ''))