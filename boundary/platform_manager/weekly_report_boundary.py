# # boundary/platform_manager/weekly_report_boundary.py
# from flask import Blueprint, render_template, request, session, flash, redirect, url_for
# from controller.platform_manager.weekly_report_controller import WeeklyReportController
# import logging
# from datetime import datetime

# logger = logging.getLogger(__name__)

# weekly_report_bp = Blueprint('weekly_report_bp', __name__, template_folder='templates')

# @weekly_report_bp.route('/platform_manager/weekly-report', methods=['GET', 'POST'])
# def generate_weekly_report():
#     if 'user_id' not in session or session.get('role') != 'platform_manager':
#         flash("You need to log in as a platform manager first", "error")
#         return redirect(url_for('user_login.login'))

#     controller = WeeklyReportController()
#     report_data = []
    
#     if request.method == 'POST':
#         selected_month = request.form.get('selected_month')
#         selected_week = request.form.get('selected_week')
        
#         if selected_month and selected_week:
#             try:
#                 # Parse month and week
#                 month = int(selected_month)
#                 week_number = int(selected_week)
#                 year = datetime.now().year
                
#                 report_data = controller.get_weekly_report(year, month, week_number)
#             except ValueError:
#                 flash("Invalid month or week selection", "error")

#     return render_template('generate_report.html', 
#                          report_data=report_data,
#                          report_type="weekly",
#                          selected_month=request.form.get('selected_month', ''),
#                          selected_week=request.form.get('selected_week', ''))

from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.platform_manager.weekly_report_controller import WeeklyReportController
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

weekly_report_bp = Blueprint('weekly_report_bp', __name__, template_folder='templates')

@weekly_report_bp.route('/platform_manager/weekly-report', methods=['GET', 'POST'])
def generate_weekly_report():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))

    controller = WeeklyReportController()
    report_data = []
    report_type = 'weekly'
    selected_date = ''
    current_year = datetime.now().year  # Get current year dynamically
    
    if request.method == 'POST':
        selected_month = request.form.get('selected_month', '1')
        selected_week = request.form.get('selected_week', '1')
        
        try:
            report_data = controller.get_weekly_report(
                current_year,
                int(selected_month),
                int(selected_week)
            )
            if not report_data:
                flash("No records found for the selected week", "info")
        except Exception as e:
            logger.error(f"Error generating weekly report: {str(e)}")
            flash("Error generating report. Please try again.", "error")

    return render_template('generate_report.html',
                         report_data=report_data,
                         report_type=report_type,
                         selected_date=selected_date,
                         selected_month=request.form.get('selected_month', '1'),
                         selected_week=request.form.get('selected_week', '1'),
                         datetime=datetime)