# from flask import Blueprint, render_template, session, redirect, url_for, flash
# from entity.user_account import UserAccount
# import logging

# logger = logging.getLogger(__name__)

# view_accounts_bp = Blueprint('view_accounts', __name__)

# @view_accounts_bp.route('/admin/accounts')
# def view_accounts():
#     if 'user_id' not in session or session.get('role') != 'user_admin':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))
    
#     accounts = UserAccount.get_all_accounts()
#     return render_template('view_accounts.html', accounts=accounts)

from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.user_admin.view_accounts_controller import ViewAccountsController
import logging

logger = logging.getLogger(__name__)

view_accounts_bp = Blueprint('view_accounts', __name__)

@view_accounts_bp.route('/admin/accounts')
def view_accounts():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    controller = ViewAccountsController()
    accounts = controller.get_all_accounts(status='active')
    return render_template('view_accounts.html', accounts=accounts)
