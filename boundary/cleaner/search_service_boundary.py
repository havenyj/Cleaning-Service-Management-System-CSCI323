from flask import Blueprint, request, render_template, session, redirect, url_for
from controller.cleaner.search_service_controller import SearchServiceController
import logging

logger = logging.getLogger(__name__)

search_service_bp = Blueprint('search_service', __name__)

@search_service_bp.route('/cleaner/search')
def search():
    logging.info("search called")
    if 'user_id' not in session or session.get('role') != 'cleaner':
        return redirect(url_for('user_admin_login.login'))

    query = request.args.get('query')
    controller = SearchServiceController()
    results = controller.search_services(session['user_id'], query)

    return render_template('cleaner_dashboard.html', services=results)
