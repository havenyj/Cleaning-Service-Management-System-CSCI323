from flask import Blueprint, redirect, url_for, request, flash 
from controller.cleaner.delete_service_controller import DeleteServiceController
import logging

logger = logging.getLogger(__name__)

delete_service_bp = Blueprint('delete_service', __name__)

@delete_service_bp.route('/delete_service/<int:service_id>', methods=['POST'])
def delete(service_id):
    logging.info("delete called")
    cleaner_id = request.form.get('cleaner_id')  # optional, for ownership check
    controller = DeleteServiceController()
    controller.delete_service(service_id)

    try:
        controller.delete_service(service_id)
        # Flash a success message if the deletion is successful
        flash('Service deleted successfully!', 'success')
    except Exception as e:
        flash('Failed to delete service. Please try again.', 'error')
    
    return redirect(url_for('cleaner_dashboard.dashboard'))

    return redirect(url_for('cleaner_dashboard.dashboard'))
