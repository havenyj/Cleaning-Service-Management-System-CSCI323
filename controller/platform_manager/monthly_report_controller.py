from entity.platform_manager import PlatformManager  # Adjust import as needed
import logging

logger = logging.getLogger(__name__)

class MonthlyReportController:
    def get_monthly_report(self, year_month_str):
        try:
            return PlatformManager.generate_monthly_report(year_month_str)
        except Exception as e:
            logger.error(f"Error generating monthly report: {e}")
            return None
