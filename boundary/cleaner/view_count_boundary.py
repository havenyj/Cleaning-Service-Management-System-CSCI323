
from flask import Blueprint, request, render_template
from controller.cleaner.view_count_controller import ViewCountController

view_count_bp = Blueprint('view_count_bp', __name__)
controller = ViewCountController()

@view_count_bp.route('/increment_view_count/<int:service_id>', methods=['POST'])
def increment_view_count(service_id):
    service = controller.increment_view_count(service_id)
    return render_template('service_details.html', service=service)
