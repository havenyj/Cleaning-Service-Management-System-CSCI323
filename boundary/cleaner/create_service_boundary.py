from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from controller.cleaner.create_service_controller import CreateServiceController
import logging

logger = logging.getLogger(__name__)

create_service_bp = Blueprint('create_service', __name__, template_folder='templates')

@create_service_bp.route('/cleaner/create-service', methods=['GET', 'POST'])
def add_service():
    logging.info("add service called")
    if 'user_id' not in session or session.get('role') != 'cleaner':
        flash('Access denied. Please log in as a cleaner.', 'error')
        return redirect(url_for('user_login.login'))

    if request.method == 'POST':
        title = request.form.get('title')
        price = request.form.get('price')

        # First, check if the fields are empty
        if not title or not price:
            flash('All fields are required.', 'error')
            return render_template('create_service.html')

        # Now validate the price
        try:
            price = float(price)
            if price <= 0:
                flash('Price must be a positive number.', 'error')
                return render_template('create_service.html')
        except ValueError:
            flash('Price must be a valid number.', 'error')
            return render_template('create_service.html')

        # If both fields are valid, attempt to create the service
        try:
            cleaner_id = session['user_id']
            controller = CreateServiceController()
            controller.create_service(title, price, cleaner_id)
            flash('Service created successfully!', 'success')
        except Exception as e:
            flash(f'Error creating service: {str(e)}', 'error')

    return render_template('create_service.html')

