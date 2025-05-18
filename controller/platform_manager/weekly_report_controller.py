# controller/platform_manager/report_controller.py
from entity.platform_manager import PlatformManager
import logging

logger = logging.getLogger(__name__)

class ReportController:
    def get_weekly_report(self, week_start, week_end):
        try:
            print(f"generating monthly report...: {week_start} {week_end}")
            return PlatformManager.generate_weekly_report(week_start, week_end)
        
     

        except Exception as e:
            logger.error(f"Error generating daily report: {str(e)}")
            return []



