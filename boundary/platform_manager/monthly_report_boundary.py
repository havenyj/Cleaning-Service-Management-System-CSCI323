

from flask import Blueprint, render_template, request, session, flash, redirect, url_for
from controller.platform_manager.monthly_report_controller import ReportController
import logging

logger = logging.getLogger(__name__)

monthly_report_bp = Blueprint('monthly_report_bp', __name__, template_folder='templates')

@monthly_report_bp.route('/platform_manager/monthlyreport', methods=['GET', 'POST'])
def generate_monthly_report():
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))

    controller = ReportController()
    report_data = {}
    report_type = "monthly"

    if request.method == 'POST':
        report_type = request.form.get('report_type', 'monthly')
        selected_month = request.form.get('selected_month')
        
        if report_type == 'monthly' and selected_month:
            report_data = controller.get_monthly_report(selected_month)
            print(report_data)

    return render_template('generate_report.html', 
                         report_type=report_type,
                         report_data=report_data,
                         selected_month=selected_month,
                         selected_date=request.form.get('selected_month', ''))


