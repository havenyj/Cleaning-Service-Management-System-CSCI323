# boundary/user_admin/suspend_account_boundary.py
from flask import Blueprint, redirect, url_for, flash, session, render_template
from controller.user_admin.suspend_account_controller import SuspendAccountController
from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

suspend_account_bp = Blueprint('suspend_account', __name__)

@suspend_account_bp.route('/suspend_account/<int:account_id>', methods=['POST'])
def toggle_status(account_id):
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    try:
        if SuspendAccountController.toggle_account_status(account_id):
            flash("Account status updated successfully", "success")
        else:
            flash("Failed to update account status", "error")
    except Exception as e:
        logger.error(f"Error toggling account status: {str(e)}")
        flash("An error occurred while updating account status", "error")
    
    return redirect(url_for('view_accounts.view_accounts'))

@suspend_account_bp.route('/admin/suspended')
def view_suspended():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))
    
    accounts = UserAccount.get_all_accounts(status='suspended')
    return render_template('suspended_accounts.html', accounts=accounts)