# from flask import Blueprint, request, render_template, flash
# from controller.cleaner.update_service_controller import UpdateServiceController
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# update_service_bp = Blueprint('update_service', __name__, template_folder='templates')

# @update_service_bp.route('/cleaner/update/<int:service_id>', methods=['GET', 'POST'])
# def update(service_id):
#     logging.info("update called")
#     controller = UpdateServiceController()  # Create controller instance

#     if request.method == 'POST':
#         title = request.form['title']
#         price = request.form['price']

#         success = controller.update(service_id, title, price)  # Perform update

#         if success:
#             flash('Service updated successfully!', 'success')
#         else:
#             flash('Failed to update service.', 'error')

#     service = Service.get_by_id(service_id)  # Always re-fetch the service
#     return render_template('update_service.html', service=service)


from flask import Blueprint, request, render_template, flash, redirect, url_for, session
from controller.cleaner.update_service_controller import UpdateServiceController
from controller.cleaner.create_service_controller import CreateServiceController
import logging

logger = logging.getLogger(__name__)

update_service_bp = Blueprint('update_service', __name__, template_folder='templates')

@update_service_bp.route('/cleaner/update/<int:service_id>', methods=['GET', 'POST'])
def update(service_id):
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash('Please login as cleaner', 'error')
        return redirect(url_for('user_login.login'))

    update_controller = UpdateServiceController()
    create_controller = CreateServiceController()

    if request.method == 'POST':
        title = request.form['title']
        price = request.form['price']
        category_id = request.form.get('category', '0')

        # Validate inputs
        if not title or not price:
            flash('Title and price required', 'error')
        else:
            try:
                price = float(price)
                if price <= 0:
                    flash('Invalid price', 'error')
                else:
                    # Update service
                    if update_controller.update(service_id, title, price):
                        # Update category
                        if update_controller.update_service_category(service_id, category_id):
                            flash('Service updated!', 'success')
                            return redirect(url_for('cleaner_dashboard.dashboard'))
                        else:
                            flash('Category update failed', 'error')
                    else:
                        flash('Update failed', 'error')
            except ValueError:
                flash('Invalid price format', 'error')

    # Get current data
    service = update_controller.get_service_details(service_id)
    categories = create_controller.get_all_categories()

    if not service:
        flash('Service not found', 'error')
        return redirect(url_for('cleaner_dashboard.dashboard'))

    return render_template('update_service.html',
                         service=service,
                         categories=categories,
                         current_category=service.get('category_id'))