from flask import Blueprint, redirect, url_for, render_template
from entity.service import Service

homeowner_view_service_details = Blueprint('homeowner_view_service_details_bp', __name__)

@homeowner_view_service_details.route('/increment_view_count/<int:service_id>', methods=['POST'])
def increment_view_count(service_id):
    Service.increment_view_count(service_id)
    service = Service.get_by_id(service_id)  # You'll need this data for the template
    return render_template('service_details_homeowner.html', service=service)
