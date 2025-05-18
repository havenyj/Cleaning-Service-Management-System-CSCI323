# boundary/user_admin/view_suspended_accounts_boundary.py
from flask import Blueprint, render_template, session, redirect, url_for, flash
from entity.user_account import UserAccount

view_suspended_bp = Blueprint('view_suspended_bp', __name__)

@view_suspended_bp.route('/admin/suspended')
def view_suspended():
    if 'user_id' not in session or session.get('role') != 'user_admin':
        flash("Access denied", "error")
        return redirect(url_for('user_login.login'))

    accounts = UserAccount.get_all_accounts(status='suspended')
    return render_template('suspended_accounts.html', accounts=accounts)
