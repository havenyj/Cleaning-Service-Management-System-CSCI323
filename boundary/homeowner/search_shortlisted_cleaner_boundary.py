from flask import Blueprint, request, render_template, session, redirect, url_for
from controller.homeowner.search_shortlisted_cleaner_controller import SearchShortlistedCleanerController
import logging

logger = logging.getLogger(__name__)

search_shortlisted_cleaner_bp = Blueprint('search_shortlisted_cleaner', __name__)

@search_shortlisted_cleaner_bp.route('/homeowner/shortlist/search')
def search_shortlisted():
    logging.info("search shortlisted called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        return redirect(url_for('user_login.login'))

    query = request.args.get('query', '')
    homeowner_id = session['user_id']
    controller = SearchShortlistedCleanerController()
    results = controller.search_shortlisted_cleaners(homeowner_id, query)

    return render_template('shortlisted_cleaners.html', cleaners=results, query=query)