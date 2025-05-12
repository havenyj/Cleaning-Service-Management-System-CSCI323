from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.cleaner.cleaner_view_history_controller import CleanerViewHistoryController

cleaner_history_bp = Blueprint('cleaner_history_bp', __name__, template_folder='templates')

@cleaner_history_bp.route('/cleaner/history')
def view_history():
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))
    
    cleaner_id = session['user_id']
    
    try:
        history = CleanerViewHistoryController.get_all_history(cleaner_id)
        return render_template('cleaner_history.html', history=history, filters={})
    except Exception as e:
        flash(f'Error loading history: {str(e)}', 'error')
        return redirect(url_for('cleaner_dashboard.dashboard'))  # Redirect to dashboard or appropriate page