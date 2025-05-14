from flask import Blueprint, render_template
from controller.cleaner.view_count_controller import ServiceViewCountController

cleaner_view_count_boundary = Blueprint('cleaner_view_count_boundary', __name__)

@cleaner_view_count_boundary.route('/cleaner/view_count/<int:service_id>')
def view_count(service_id):
    view_count = ServiceViewCountController.get_view_count(service_id)
    return render_template('cleaner_dashboard.html', service_id=service_id, view_count=view_count)
