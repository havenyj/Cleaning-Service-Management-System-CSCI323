from flask import Blueprint, render_template, request, session, redirect, url_for, flash
from controller.platform_manager.monthly_report_controller import MonthlyReportController

monthly_report_bp = Blueprint('monthly_report', __name__, template_folder='templates')

@monthly_report_bp.route('/platform_manager/monthly_report', methods=['GET', 'POST'])
def generate_monthly_report():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("Please log in as platform manager to access reports.", "error")
        return redirect(url_for('user_login.login'))

    controller = MonthlyReportController()
    report_data = None
    selected_date = ''

    if request.method == 'POST':
        selected_date = request.form.get('selected_date')
        report_type = request.form.get('report_type', 'monthly')
        if report_type == 'monthly' and selected_date:
            report_data = controller.get_monthly_report(selected_date)
        else:
            flash("Please select a month.", "error")

    return render_template('generate_monthly_report.html', 
                           report_data=report_data, 
                           selected_date=selected_date)
