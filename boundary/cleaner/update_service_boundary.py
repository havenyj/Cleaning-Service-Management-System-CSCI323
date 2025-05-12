from flask import Blueprint, request, render_template, flash
from controller.cleaner.update_service_controller import UpdateServiceController
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

update_service_bp = Blueprint('update_service', __name__, template_folder='templates')

@update_service_bp.route('/cleaner/update/<int:service_id>', methods=['GET', 'POST'])
def update(service_id):
    logging.info("update called")
    controller = UpdateServiceController()  # Create controller instance

    if request.method == 'POST':
        title = request.form['title']
        price = request.form['price']

        success = controller.update(service_id, title, price)  # Perform update

        if success:
            flash('Service updated successfully!', 'success')
        else:
            flash('Failed to update service.', 'error')

    service = Service.get_by_id(service_id)  # Always re-fetch the service
    return render_template('update_service.html', service=service)
