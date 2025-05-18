

from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.platform_manager.daily_report_controller import ReportController
import logging

logger = logging.getLogger(__name__)

report_bp = Blueprint('report_bp', __name__, template_folder='templates')
 
@report_bp.route('/platform_manager/reports', methods=['GET', 'POST'])
def generate_report():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))

    controller = ReportController()
    report_data = {}
    report_type = 'daily'  # set a default value to avoid UnboundLocalError

    if request.method == 'POST':
        report_type = request.form.get('report_type', 'daily')
        selected_date = request.form.get('selected_date')
        
        if report_type == 'daily' and selected_date:
            report_data = controller.get_daily_report(selected_date)

    return render_template('generate_report.html', 
                         report_type=report_type,
                         report_data=report_data,
                         selected_date=request.form.get('selected_date', ''))


