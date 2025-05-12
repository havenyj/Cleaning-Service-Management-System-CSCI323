
# search_history_bp.py
from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.homeowner.homeowner_search_history_controller import HomeownerSearchHistoryController

homeowner_search_history_bp = Blueprint('homeowner_search_history_bp', __name__, template_folder='templates')

@homeowner_search_history_bp.route('/homeowner/history/search', methods=['GET', 'POST'])
def search_history():
    if 'user_id' not in session:
        flash('Please login first', 'error')
        return redirect(url_for('user_login.login'))
    
    homeowner_id = session['user_id']
    filters = {
        'service_title': request.form.get('service_title', ''),
        'start_date': request.form.get('start_date', ''),
        'end_date': request.form.get('end_date', '')
    }

    try:
        # Search for service history based on filters
        history = HomeownerSearchHistoryController.search_history_for_homeowner(homeowner_id, filters)
        return render_template('homeowner_history.html', history=history, filters=filters)
    except Exception as e:
        flash(f'Error searching history: {str(e)}', 'error')
        return redirect(url_for('homeowner_view_history_bp.view_history'))


