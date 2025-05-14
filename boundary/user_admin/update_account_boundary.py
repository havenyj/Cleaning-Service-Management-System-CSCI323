# # boundary/user_admin/update_account_boundary.py
# from flask import Blueprint, render_template, request, flash, redirect, url_for, session
# from controller.user_admin.update_account_controller import UpdateAccountController
# from entity.user_account import UserAccount
# import logging

# logger = logging.getLogger(__name__)

# admin_update_account_bp = Blueprint('admin_update_account', __name__, template_folder='templates')

# @admin_update_account_bp.route('/admin/accounts/update/<int:account_id>', methods=['GET', 'POST'])
# def render_update_account(account_id):
#     if 'user_id' not in session or session.get('role') != 'user_admin':
#         flash("Access denied", "error")
#         return redirect(url_for('user_login.login'))
    
#     controller = UpdateAccountController()
#     account = UserAccount.get_account_by_id(account_id)
    
#     if not account:
#         flash("Account not found", "error")
#         return redirect(url_for('view_accounts.view_accounts'))
    
#     if request.method == 'POST':
#         data = {
#             'username': request.form.get('username'),
#             'first_name': request.form.get('first_name'),
#             'last_name': request.form.get('last_name'),
#             'email': request.form.get('email'),
#             'password': request.form.get('password')
#         }
        
#         success = controller.update_account(account_id, data)
        
#         if success:
#             flash("Account updated successfully!", "success")
#             account = UserAccount.get_account_by_id(account_id)  # Refresh data
#         else:
#             flash("Failed to update account", "error")
    
#     return render_template('admin_update_account.html', account=account)


# boundary/user_admin/update_account_boundary.py
from flask import Blueprint, render_template, request, flash, redirect, url_for, session
from controller.user_admin.update_account_controller import UpdateAccountController
import logging

logger = logging.getLogger(__name__)

admin_update_account_bp = Blueprint('admin_update_account', __name__, template_folder='templates')

@admin_update_account_bp.route('/admin/accounts/update/<int:account_id>', methods=['GET', 'POST'])
def render_update_account(account_id):
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))

    controller = UpdateAccountController()

    if request.method == 'POST':
        data = {
            'username': request.form.get('username'),
            'first_name': request.form.get('first_name'),
            'last_name': request.form.get('last_name'),
            'email': request.form.get('email'),
            'password': request.form.get('password')
        }

        success = controller.handle_update(account_id, data)

        if success:
            flash("Account updated successfully!", "success")
        else:
            flash("Failed to update account", "error")
        return redirect(url_for('view_accounts.view_accounts'))

    # GET: Fetch account info for form
    account = controller.handle_update(account_id)

    if not account:
        flash("Account not found", "error")
        return redirect(url_for('view_accounts.view_accounts'))

    return render_template('admin_update_account.html', account=account)
