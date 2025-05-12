
# search_history_bp.py
from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.cleaner.cleaner_search_history_controller import CleanerSearchHistoryController

search_history_bp = Blueprint('search_history_bp', __name__, template_folder='templates')

@search_history_bp.route('/cleaner/history/search', methods=['GET', 'POST'])
def search_history():
    if 'user_id' not in session:
        return redirect(url_for('user_login.login'))
    
    cleaner_id = session['user_id']
    filters = {
        'service_title': request.form.get('service_title', ''),
        'start_date': request.form.get('start_date', ''),
        'end_date': request.form.get('end_date', '')
    }

    try:
        # Search for service history based on filters
        history = CleanerSearchHistoryController.search_history(cleaner_id, filters)
        return render_template('cleaner_history.html', history=history, filters=filters)
    except Exception as e:
        flash(f'Error searching history: {str(e)}', 'error')
        return redirect(url_for('cleaner_history.view_history'))


