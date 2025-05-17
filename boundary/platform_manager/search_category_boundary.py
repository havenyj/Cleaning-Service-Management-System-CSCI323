

# from flask import Blueprint, request, render_template, session, redirect, url_for
# from controller.platform_manager.search_category_controller import SearchCategoryController
# import logging

# logger = logging.getLogger(__name__)

# search_category_bp = Blueprint('search_category', __name__)

# @search_category_bp.route('/platform_manager/search-category')
# def search():
#     logger.info("search called")
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         return redirect(url_for('user_login.login'))

#     query = request.args.get('query')
#     controller = SearchCategoryController()
#     results = controller.search_categories(query)

#     return render_template('platform_manager_dashboard.html', 
#                          categories=results)

from flask import Blueprint, request, render_template, session, redirect, url_for
from controller.platform_manager.search_category_controller import SearchCategoryController
import logging

logger = logging.getLogger(__name__)

search_category_bp = Blueprint('search_category', __name__)

@search_category_bp.route('/platform_manager/search-category')
def search():
    logger.info("Boundary: search called")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        return redirect(url_for('user_login.login'))

    query = request.args.get('query', '').strip()
    controller = SearchCategoryController()
    results = controller.search_categories(query)

    return render_template('platform_manager_dashboard.html', 
                           categories=results)