
from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.homeowner.homeowner_view_history_controller import HomeownerViewHistoryController

homeowner_view_history_bp = Blueprint("homeowner_view_history_bp", __name__)

@homeowner_view_history_bp.route('/homeowner/history')
def view_history():
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))
    
    homeowner_id = session['user_id']
    
    try:
        history = HomeownerViewHistoryController.get_all_history(homeowner_id)
        return render_template('homeowner_history.html', history=history, filters={})
    except Exception as e:
        flash(f'Error loading history: {str(e)}', 'error')
        return redirect(url_for('homeowner_dashboard.dashboard'))  # Redirect to dashboard or appropriate page