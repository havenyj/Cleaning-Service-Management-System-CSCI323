

from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controller.cleaner.create_service_controller import CreateServiceController
import logging
from support_functions.support_functions import associate_with_category, get_all_categories
logger = logging.getLogger(__name__)

create_service_bp = Blueprint('create_service', __name__, template_folder='templates')

@create_service_bp.route('/cleaner/create-service', methods=['GET', 'POST'])
def add_service():
    logging.info("add service called")
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash('Access denied. Please log in as a cleaner.', 'error')
        return redirect(url_for('user_login.login'))

    controller = CreateServiceController()
    categories = get_all_categories()

    if request.method == 'POST':
        title = request.form.get('title')
        price = request.form.get('price')
        category_id = request.form.get('category')

        if not title or not price or not category_id:
            flash('All fields are required.', 'error')
            return render_template('create_service.html', categories=categories)

        try:
            price = float(price)
            if price <= 0:
                flash('Price must be a positive number.', 'error')
                return render_template('create_service.html', categories=categories)
        except ValueError:
            flash('Price must be a valid number.', 'error')
            return render_template('create_service.html', categories=categories)

        try:
            cleaner_id = session['user_id']
            service_id = controller.create_service(title, price, cleaner_id, category_id)
            if service_id:
                flash('Service created successfully!', 'success')
            else:
                flash('Failed to create service', 'error')
        except Exception as e:
            flash(f'Error creating service: {str(e)}', 'error')

    return render_template('create_service.html', categories=categories)