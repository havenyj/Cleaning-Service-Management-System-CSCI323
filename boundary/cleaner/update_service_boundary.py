
from flask import Blueprint, request, render_template, flash, redirect, url_for
from controller.cleaner.update_service_controller import UpdateServiceController
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

update_service_bp = Blueprint('update_service', __name__, template_folder='templates')

@update_service_bp.route('/cleaner/update/<int:service_id>', methods=['GET', 'POST'])
def update(service_id):
    controller = UpdateServiceController()

    if request.method == 'POST':
        title = request.form['title']
        price = request.form['price']
        success = controller.update(service_id, title, price)

        if success:
            flash("Service updated successfully!", "success")
        else:
            flash("Failed to update service.", "error")
        return redirect(url_for('cleaner_dashboard.dashboard'))

    # On GET, render the form with empty/default values
    return render_template('update_service.html', service_id=service_id)