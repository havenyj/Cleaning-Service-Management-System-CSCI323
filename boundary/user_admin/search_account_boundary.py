from flask import Blueprint, request, render_template, session, redirect, url_for, flash
from controller.user_admin.search_account_controller import SearchAccountController
import logging

logger = logging.getLogger(__name__)

search_account_bp = Blueprint('search_account', __name__)

@search_account_bp.route('/admin/search-accounts')
def search_accounts():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))

    query = request.args.get('query', '')
    controller = SearchAccountController()
    results = controller.search_accounts(query)

    return render_template('view_accounts.html', accounts=results, query=query)