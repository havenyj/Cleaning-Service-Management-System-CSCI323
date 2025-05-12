# from flask import Blueprint, render_template, request
# from controller.homeowner.search_cleaner_controller import SearchCleanerController


# search_cleaner_bp = Blueprint('search_cleaner', __name__)

# @search_cleaner_bp.route('/homeowner/search_cleaner', methods=['GET'])
# def search():
#     query = request.args.get('query', '')
#     controller = SearchCleanerController()
#     results = controller.search_cleaners(query)
#     return render_template('search_cleaner_results.html', cleaners=results, query=query)

# from flask import Blueprint, request, render_template, session, redirect, url_for
# from controller.homeowner.search_cleaner_controller import SearchCleanerController

# search_cleaner_bp = Blueprint('search_cleaner', __name__)
# controller = SearchCleanerController()

# @search_cleaner_bp.route('/homeowner/search')
# def search():
#     if 'user_id' not in session or session.get('role') != 'homeowner':
#         return redirect(url_for('user_login.login'))

#     query = request.args.get('query', '')
#     results = controller.search_cleaners(query) if query else []

#     return render_template('homeowner_dashboard.html', cleaners=results, query=query)


from flask import Blueprint, request, render_template, session, redirect, url_for
from controller.homeowner.search_cleaner_controller import SearchCleanerController
import logging

logger = logging.getLogger(__name__)

search_cleaner_bp = Blueprint('search_cleaner', __name__)

@search_cleaner_bp.route('/homeowner/search')
def search():
    logging.info("search called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        return redirect(url_for('user_admin_login.login'))

    query = request.args.get('query', '')
    controller = SearchCleanerController()
    results = controller.search_cleaners(query)

    return render_template('homeowner_dashboard.html', cleaners=results, query=query)
