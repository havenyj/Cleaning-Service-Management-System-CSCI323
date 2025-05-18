

from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.platform_manager.weekly_report_controller import ReportController



import logging

logger = logging.getLogger(__name__)

weekly_report_bp = Blueprint('weekly_report_bp', __name__, template_folder='templates')

@weekly_report_bp.route('/platform_manager/weeklyreport', methods=['GET', 'POST'])
def generate_weekly_report():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))

    controller = ReportController()
    report_data = {}
    report_type = "weekly"

    if request.method == 'POST':
        report_type = request.form.get('report_type', 'weekly')
        week_start = request.form.get('week_start_date')
        week_end = request.form.get('week_end_date')
        selected_week = request.form.get('selected_week')
        selected_month = request.form.get('selected_month')
        print(request.form)


        print(f"weekly_report_bp generate_weekly_report {report_type}-{week_start}- {week_end}")
        if report_type == 'weekly' and week_start and week_end:
            print(f"inside weekly_report_bp generate_weekly_report $$$$ ")
            report_data = controller.get_weekly_report(week_start, week_end)
            print(report_data)

    return render_template('generate_report.html', 
                         report_type=report_type,
                         selected_week=selected_week,
                         selected_month=selected_month,
                         report_data=report_data,
                         selected_date=request.form.get('selected_week', ''))


