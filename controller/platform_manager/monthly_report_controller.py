# controller/platform_manager/report_controller.py
from entity.platform_manager import PlatformManager
import logging

logger = logging.getLogger(__name__)

class ReportController:
    def get_monthly_report(self, month_str):
        try:
            print(f"generating monthly report...: {month_str} ")
            return PlatformManager.generate_monthly_report(month_str)
        except Exception as e:
            logger.error(f"Error generating daily report: {str(e)}")
            return []



