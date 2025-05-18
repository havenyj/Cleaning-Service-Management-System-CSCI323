from db_config import get_connection
from entity.category import Category
from entity.service import Service
import mysql.connector
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PlatformManager:
    def __init__(self, id, name=None, email=None):
        self.id = id
        self.name = name
        self.email = email

    @staticmethod
    def get_by_id(manager_id):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            cursor.execute("""
            SELECT a.id, a.first_name, a.last_name, a.email
            FROM accounts a
            JOIN profiles p ON a.id = p.account_id
            WHERE a.id = %s AND p.role = 'platform_manager'
        """, (manager_id,))
            row = cursor.fetchone()
            if row:
                return PlatformManager(
                    id=row['id'],
                    name=f"{row['first_name']} {row['last_name']}",
                    email=row['email']
                )
            return None
        finally:
            cursor.close()
            conn.close()

    def get_daily_report(self, report_date):
        report = {}

        # Format date to YYYY-MM-DD
        date_str = report_date.strftime('%Y-%m-%d')

        try:
            # Total services completed on the given day
            self.cursor.execute("""
                SELECT COUNT(*) AS total_services
                FROM service_history
                WHERE DATE(booking_date) = %s
            """, (date_str,))
            report['total_services'] = self.cursor.fetchone()['total_services']

            # Total revenue from services on that day
            self.cursor.execute("""
                SELECT SUM(s.price) AS total_revenue
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE(sh.booking_date) = %s
            """, (date_str,))
            revenue = self.cursor.fetchone()['total_revenue']
            report['total_revenue'] = round(revenue if revenue else 0, 2)

            # Most popular service (by count) on that day
            self.cursor.execute("""
                SELECT s.title, COUNT(*) AS count
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE(sh.booking_date) = %s
                GROUP BY s.id
                ORDER BY count DESC
                LIMIT 1
            """, (date_str,))
            popular = self.cursor.fetchone()
            report['most_popular_service'] = popular['title'] if popular else "N/A"

            return report

        except Exception as e:
            print("Error generating report:", e)
            return None
        
    @staticmethod
    def generate_daily_report(date_str):
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        try:
            # 1) Detailed service history (your original)
            query_history = """
                SELECT sh.*, s.title as service_title, 
                    a_cleaner.first_name as cleaner_first_name,
                    a_cleaner.last_name as cleaner_last_name,
                    a_homeowner.first_name as homeowner_first_name,
                    a_homeowner.last_name as homeowner_last_name
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE DATE(sh.booking_date) = %s
                ORDER BY sh.booking_date DESC
            """
            cursor.execute(query_history, (date_str,))
            service_history = cursor.fetchall()

            # 2) Total services count
            query_total_services = """
                SELECT COUNT(*) AS total_services
                FROM service_history
                WHERE DATE(booking_date) = %s
            """
            cursor.execute(query_total_services, (date_str,))
            total_services = cursor.fetchone()['total_services']

            # 3) Total revenue
            query_total_revenue = """
                SELECT SUM(s.price) AS total_revenue
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE(sh.booking_date) = %s
            """
            cursor.execute(query_total_revenue, (date_str,))
            revenue = cursor.fetchone()['total_revenue']
            total_revenue = round(revenue if revenue else 0, 2)

            # 4) Most popular service
            query_popular_service = """
                SELECT s.title, COUNT(*) AS count
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE(sh.booking_date) = %s
                GROUP BY s.id
                ORDER BY count DESC
                LIMIT 1
            """
            cursor.execute(query_popular_service, (date_str,))
            popular = cursor.fetchone()
            most_popular_service = popular['title'] if popular else "N/A"

            # Return combined dict
            return {
                'service_history': service_history,
                'total_services': total_services,
                'total_revenue': total_revenue,
                'most_popular_service': most_popular_service
            }

        finally:
            cursor.close()
            conn.close()

    @staticmethod
    def generate_monthly_report(year_month_str):
        # year_month_str format: 'YYYY-MM' (e.g., '2025-06')
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        print(f"generate_monthly_report from platform manager: {year_month_str} ")
        date_obj = datetime.strptime(year_month_str, '%Y-%m-%d')
        month_str = date_obj.strftime('%m')  # This will be '12' (as a string)
        month_int = int(month_str)  # convert to int to match MONTH() output

        print(f"generate_monthly_report month_str from platform manager: {month_str} ")
        try:
            #    SELECT sh.*, s.title as service_title, 
            #         a_cleaner.first_name as cleaner_first_name,
            #         a_cleaner.last_name as cleaner_last_name,
            #         a_homeowner.first_name as homeowner_first_name,
            #         a_homeowner.last_name as homeowner_last_name
            #     FROM service_history sh
            #     JOIN services s ON sh.service_id = s.id
            #     JOIN accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
            #     JOIN accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
            #     WHERE DATE_FORMAT(sh.booking_date, '%Y-%m') = %s
            #     ORDER BY sh.booking_date DESC
            query_history = """        
                SELECT sh.*, s.title as service_title, 
                    a_cleaner.first_name as cleaner_first_name,
                    a_cleaner.last_name as cleaner_last_name,
                    a_homeowner.first_name as homeowner_first_name,
                    a_homeowner.last_name as homeowner_last_name
                FROM cleaning_service.service_history sh
                    JOIN cleaning_service.services s ON sh.service_id = s.id
                    JOIN cleaning_service.accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                    JOIN cleaning_service.accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE MONTH(sh.booking_date) = '%s'
                ORDER BY sh.booking_date DESC;
            """
            print(f"service_history: 1" )
            cursor.execute(query_history, (month_int,))

            print(f"service_history: 2" )
            service_history = cursor.fetchall()
            print(f"service_history: {service_history}" )

            query_total_services = """
                SELECT COUNT(*) AS total_services
                FROM service_history
                WHERE DATE_FORMAT(booking_date, '%m') = %s
            """
            cursor.execute(query_total_services, (month_str,))
            total_services = cursor.fetchone()['total_services']
            print(f"total_services: {total_services}" )

            query_total_revenue = """
                SELECT SUM(s.price) AS total_revenue
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE_FORMAT(sh.booking_date, '%m') = %s
            """
            cursor.execute(query_total_revenue, (month_str,))
            revenue = cursor.fetchone()['total_revenue']
            total_revenue = round(revenue if revenue else 0, 2)
            print(f"total_revenue: {total_revenue}" )

            query_popular_service = """
                SELECT s.title, COUNT(*) AS count
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE DATE_FORMAT(sh.booking_date, '%m') = %s
                GROUP BY s.id
                ORDER BY count DESC
                LIMIT 1
            """
            cursor.execute(query_popular_service, (month_str,))
            popular = cursor.fetchone()
            most_popular_service = popular['title'] if popular else "N/A"
            print(f"most_popular_service: {most_popular_service}" )
 
            return {
                'service_history': service_history,
                'total_services': total_services,
                'total_revenue': total_revenue,
                'most_popular_service': most_popular_service
            }
        except Exception as e:
            print(f"PLATFORM MANAGER SQL An error occurred: {e}")
        finally:
            cursor.close()
            conn.close()



    @staticmethod
    def generate_weekly_report(week_start, week_end):
        # year_month_str format: 'YYYY-MM' (e.g., '2025-06')
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)
        print(f"generate_weekly_report from platform manager: {week_start} ")
        print(f"generate_weekly_report from platform manager: {week_end} ")
        # date_obj = datetime.strptime(year_month_str, '%Y-%m-%d')
        # month_str = date_obj.strftime('%m')  # This will be '12' (as a string)
        # month_int = int(month_str)  # convert to int to match MONTH() output

        # print(f"generate_monthly_report month_str from platform manager: {month_str} ")
        try:
            query_history = """        
                SELECT sh.*, s.title as service_title, 
                    a_cleaner.first_name as cleaner_first_name,
                    a_cleaner.last_name as cleaner_last_name,
                    a_homeowner.first_name as homeowner_first_name,
                    a_homeowner.last_name as homeowner_last_name
                FROM cleaning_service.service_history sh
                    JOIN cleaning_service.services s ON sh.service_id = s.id
                    JOIN cleaning_service.accounts a_cleaner ON sh.cleaner_id = a_cleaner.id
                    JOIN cleaning_service.accounts a_homeowner ON sh.homeowner_id = a_homeowner.id
                WHERE sh.booking_date BETWEEN %s AND %s
                ORDER BY sh.booking_date DESC;
            """
            print(f"generate_weekly_report: 1" )
            cursor.execute(query_history, (week_start, week_end))

            print(f"generate_weekly_report: 2" )
            service_history = cursor.fetchall()
            print(f"generate_weekly_report sh : {service_history}" )
 
            query_total_services = """
                SELECT COUNT(*) AS total_services
                FROM service_history  
                WHERE booking_date BETWEEN %s AND %s

            """


            cursor.execute(query_total_services, (week_start, week_end))
            total_services = cursor.fetchone()['total_services']

            # print(f"generate_weekly_report total_services: {query_total_services} " )
            # result = cursor.execute(query_history, (week_start, week_end))
            # if result:
            #     total_services = result[0]
            # else:
            #     total_services = 0
            print(f"generate_weekly_report total_services vvv: {total_services} " )
            #total_services = cursor.fetchone()['total_services']
            # row = cursor.fetchone()
            # total_services = row[0] if row else 0

            print(f"generate_weekly_report total_services: {total_services}" )

            try:
                while cursor.nextset():
                    cursor.fetchall()
            except:
                pass

            query_total_revenue = """
                SELECT SUM(s.price) AS total_revenue
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE sh.booking_date BETWEEN %s AND %s

            """
            print(f"generate_weekly_report revenue: 1 " )
 
            cursor.execute(query_total_revenue, (week_start, week_end))
            revenue = cursor.fetchone()['total_revenue']
            total_revenue = round(revenue if revenue else 0, 2)
            print(f"total_revenue: {total_revenue}" )

 
            print(f"generate_weekly_report revenue:4 " )
            print(f"generate_weekly_report revenue: {revenue}" )

            #revenue = cursor.fetchone()['total_revenue']
            print(f"generate_weekly_report total_revenue: {total_revenue}" )

            query_popular_service = """
                SELECT s.title, COUNT(*) AS count
                FROM service_history sh
                JOIN services s ON sh.service_id = s.id
                WHERE sh.booking_date BETWEEN %s AND %s
                GROUP BY s.id
                ORDER BY count DESC
                LIMIT 1
            """
            cursor.execute(query_popular_service, (week_start, week_end))
            popular = cursor.fetchone()
            # row = cursor.fetchone()
            # popular = row['popular'] if row else  "N/A"

            most_popular_service = popular['title'] if popular else "N/A"
            print(f"generate_weekly_report most_popular_service: {most_popular_service}" )
 
            return {
                'service_history': service_history,
                'total_services': total_services,
                'total_revenue': total_revenue,
                'most_popular_service': most_popular_service
            }
        except Exception as e:
            print(f"PLATFORM MANAGER generate_weekly_report SQL An error occurred: {e}")
        finally:
            cursor.close()
            conn.close()

