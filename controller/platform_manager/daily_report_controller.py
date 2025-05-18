# controller/platform_manager/report_controller.py
from entity.platform_manager import PlatformManager
import logging

logger = logging.getLogger(__name__)

class ReportController:
    def get_daily_report(self, date_str):
        try:
            return PlatformManager.generate_daily_report(date_str)
        except Exception as e:
            logger.error(f"Error generating daily report: {str(e)}")
            return []



