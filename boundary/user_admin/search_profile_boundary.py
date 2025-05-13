from flask import Blueprint, request, render_template, session, redirect, url_for
from controller.user_admin.search_profile_controller import SearchProfileController
import logging

logger = logging.getLogger(__name__)

search_profile_bp = Blueprint('search_profile', __name__)

@search_profile_bp.route('/admin/search-profiles')
def search_profiles():
    logging.info("search_profiles called")
    if 'user_id' not in session or session.get('role') != 'user_admin':
        return redirect(url_for('user_login.login'))

    query = request.args.get('query', '')
    controller = SearchProfileController()
    results = controller.search_profiles(query)

    return render_template('view_profiles.html', profiles=results, query=query)