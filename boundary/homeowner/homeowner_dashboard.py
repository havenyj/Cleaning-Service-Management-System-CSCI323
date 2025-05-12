# boundary/homeowner/homeowner_dashboard.py
from flask import Blueprint, render_template, session, redirect, url_for, flash # type: ignore
from entity.cleaner import Cleaner
import logging

logger = logging.getLogger(__name__)

homeowner_dashboard_bp = Blueprint('homeowner_dashboard', __name__, template_folder='templates')

@homeowner_dashboard_bp.route('/homeowner/dashboard')
def dashboard():
    logging.info("dashboard called")
    if 'user_id' not in session or session.get('role') != 'homeowner':
        flash("You need to log in first", "error")
        return redirect(url_for('user_login.login'))
    
    cleaners = Cleaner.get_all_cleaners()
    return render_template('homeowner_dashboard.html', cleaners=cleaners)
