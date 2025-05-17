# controller/platform_manager/report_controller.py
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ReportController:
    def get_daily_report(self, date_str):
        try:
            return Service.get_service_history_by_date(date_str)
        except Exception as e:
            logger.error(f"Error generating daily report: {str(e)}")
            return []