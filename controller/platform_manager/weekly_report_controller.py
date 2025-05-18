# # from entity.service import Service
# # import logging
# # from datetime import datetime, timedelta

# # logger = logging.getLogger(__name__)

# # class WeeklyReportController:
# #     def get_weekly_report(self, year, month, week_number):
# #         try:
# #             # Calculate start and end dates for the selected week
# #             first_day = datetime(year=year, month=month, day=1)
            
# #             # Find the first Monday of the month
# #             while first_day.weekday() != 0:  # 0 is Monday
# #                 first_day += timedelta(days=1)
                
# #             # Calculate the start date of the selected week
# #             start_date = first_day + timedelta(weeks=week_number-1)
            
# #             # Calculate the end date (6 days after start date)
# #             end_date = start_date + timedelta(days=6)
            
# #             # Get services between these dates
# #             return Service.get_service_history_by_date_range(start_date.strftime('%Y-%m-%d'), 
# #                                                           end_date.strftime('%Y-%m-%d'))
# #         except Exception as e:
# #             logger.error(f"Error generating weekly report: {str(e)}")
# #             return []

# # controller/platform_manager/weekly_report_controller.py
# from entity.service import Service
# import logging
# from datetime import datetime, timedelta

# logger = logging.getLogger(__name__)

# class WeeklyReportController:
#     def get_weekly_report(self, year, month, week_number):
#         try:
#             # Calculate week dates
#             first_day = datetime(year=year, month=month, day=1)
            
#             # Find the first Monday of the month
#             while first_day.weekday() != 0:  # 0 is Monday
#                 first_day += timedelta(days=1)
                
#             # Calculate start date of the selected week
#             start_date = first_day + timedelta(weeks=week_number-1)
#             end_date = start_date + timedelta(days=6)

#             logger.info(f"Weekly report range: {start_date} to {end_date}")
            
#             return Service.get_service_history_by_date_range(
#                 start_date.strftime('%Y-%m-%d'), 
#                 end_date.strftime('%Y-%m-%d')
#             )
#         except Exception as e:
#             logger.error(f"Error in weekly report: {str(e)}")
#             raise

from entity.service import Service
import logging
from datetime import datetime, timedelta

logger = logging.getLogger(__name__)

class WeeklyReportController:
    def get_weekly_report(self, year, month, week_number):
        try:
            # Calculate the first day of the month
            first_day = datetime(year=year, month=month, day=1)
            
            # Find the first Monday of the month
            while first_day.weekday() != 0:  # 0 is Monday
                first_day += timedelta(days=1)
            
            # Calculate start and end dates for the selected week
            start_date = first_day + timedelta(weeks=week_number-1)
            end_date = start_date + timedelta(days=6)
            
            # Ensure we don't go beyond the month
            if start_date.month != month:
                start_date = datetime(year=year, month=month, day=1)
            
            if end_date.month != month:
                end_date = datetime(year=year, month=month, day=1) + timedelta(days=31)
                end_date = min(end_date, datetime(year=year, month=month+1, day=1) - timedelta(days=1))
            
            logger.info(f"Fetching weekly report for {start_date.date()} to {end_date.date()}")
            
            return Service.get_service_history_by_date_range(
                start_date.strftime('%Y-%m-%d'), 
                end_date.strftime('%Y-%m-%d')
            )
        except Exception as e:
            logger.error(f"Error in weekly report: {str(e)}")
            raise