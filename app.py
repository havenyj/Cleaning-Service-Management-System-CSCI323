from flask import Flask, redirect

from boundary.user_admin.user_admin_dashboard_boundary import user_admin_dashboard_bp
from boundary.user_admin.create_account_boundary import create_account_bp
from boundary.user_admin.create_profile_boundary import create_profile_bp
from boundary.user_admin.suspend_account_boundary import suspend_account_bp
from boundary.user_admin.suspend_profile_boundary import suspend_profile_bp
from boundary.user_admin.view_profiles_boundary import view_profiles_bp
from boundary.user_admin.view_accounts_boundary import view_accounts_bp
from boundary.user_admin.search_profile_boundary import search_profile_bp
from boundary.user_admin.search_account_boundary import search_account_bp
from boundary.user_admin.update_profile_boundary import admin_update_profile_bp
from boundary.user_admin.update_account_boundary import admin_update_account_bp
from boundary.user_admin.view_suspended_accounts import  view_suspended_bp
from boundary.user_admin.view_suspended_profiles import view_suspended_profiles_bp

from boundary.user_login_boundary import user_login_bp
from boundary.user_logout_boundary import user_logout_bp
from boundary.user_admin.user_admin_dashboard_boundary import user_admin_dashboard_bp

# CLEANER
from boundary.cleaner.cleaner_dashboard import cleaner_dashboard_bp;
from boundary.cleaner.create_service_boundary import create_service_bp
from boundary.cleaner.view_service_boundary import cleaner_dashboard_bp
from boundary.cleaner.search_service_boundary import search_service_bp
from boundary.cleaner.delete_service_boundary import delete_service_bp
from boundary.cleaner.update_service_boundary import update_service_bp

from boundary.cleaner.shortlist_count_boundary import shortlist_count_bp
from boundary.cleaner.cleaner_view_history_boundary import cleaner_history_bp
from boundary.cleaner.cleaner_search_history_boundary import search_history_bp
from boundary.cleaner.view_count_boundary import cleaner_view_count_boundary
from boundary.cleaner.view_service_details_boundary import view_service_details_bp

#HOMEOWNER
from boundary.homeowner.homeowner_dashboard import homeowner_dashboard_bp
from boundary.homeowner.view_cleaner_profile_boundary import view_cleaner_profile
from boundary.homeowner.search_cleaner_boundary import search_cleaner_bp
from boundary.homeowner.view_cleaner_profile_boundary import view_cleaner_profile
from boundary.homeowner.shortlist_cleaner_boundary import homeowner_shortlist_bp
from boundary.homeowner.view_shortlisted_cleaners_boundary import view_shortlisted_cleaners_bp
from boundary.homeowner.search_shortlisted_cleaner_boundary import search_shortlisted_cleaner_bp
from boundary.homeowner.view_shortlisted_services_boundary import view_shortlisted_services_bp
from boundary.homeowner.shortlist_service_boundary import shortlist_service_bp
from boundary.homeowner.homeowner_view_history_boundary import homeowner_view_history_bp
from boundary.homeowner.homeowner_search_history_boundary import homeowner_search_history_bp
from boundary.homeowner.homeowner_view_cleaner import homeowner_view_service_details

#PLATFORM MANAGER
from boundary.platform_manager.platform_manager_boundary import platform_manager_bp
from boundary.platform_manager.search_category_boundary import search_category_bp
from boundary.platform_manager.create_category_boundary import create_category_bp
from boundary.platform_manager.update_category_boundary import update_category_bp
from boundary.platform_manager.suspend_category_boundary import suspend_category_bp
from boundary.platform_manager.view_category_boundary import view_category_bp
from boundary.platform_manager.support_view_suspended_category import support_view_suspended_category_bp
from boundary.platform_manager.daily_report_boundary import report_bp
from boundary.platform_manager.monthly_report_boundary import monthly_report_bp
from boundary.platform_manager.weekly_report_boundary import weekly_report_bp

from datetime import timedelta
import logging.config
import logging
import yaml 
from logging.handlers import RotatingFileHandler


logging.config.dictConfig(yaml.safe_load(open('logging.yaml')))

handler = RotatingFileHandler("logs/app.log", maxBytes=1_000_000, backupCount=3)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)
logger.info("Logger started successfully....")


app = Flask(__name__)
app.secret_key = 'your_very_strong_secret_key_here'  
app.config['SESSION_PERMANENT'] = True

#LOGIN LOGOUT
app.register_blueprint(user_login_bp, url_prefix='/auth')
app.register_blueprint(user_logout_bp)

#USER ADMIN
app.register_blueprint(user_admin_dashboard_bp)
app.register_blueprint(create_account_bp)
app.register_blueprint(create_profile_bp)
app.register_blueprint(suspend_account_bp)
app.register_blueprint(suspend_profile_bp)
app.register_blueprint(view_profiles_bp)
app.register_blueprint(view_accounts_bp)
app.register_blueprint(search_profile_bp)
app.register_blueprint(search_account_bp)
app.register_blueprint(admin_update_profile_bp)
app.register_blueprint(admin_update_account_bp)
app.register_blueprint(view_suspended_bp)
app.register_blueprint(view_suspended_profiles_bp)

# CLEANER 
app.register_blueprint(cleaner_dashboard_bp)
app.register_blueprint(create_service_bp)
app.register_blueprint(search_service_bp)
app.register_blueprint(delete_service_bp)
app.register_blueprint(update_service_bp)
app.register_blueprint(view_service_details_bp)
app.register_blueprint(shortlist_count_bp)
app.register_blueprint(cleaner_history_bp)
app.register_blueprint(search_history_bp)
app.register_blueprint(cleaner_view_count_boundary)

# PLATFORM MANAGER
app.register_blueprint(platform_manager_bp)
app.register_blueprint(search_category_bp)
app.register_blueprint(create_category_bp)
app.register_blueprint(update_category_bp)
app.register_blueprint(suspend_category_bp)
app.register_blueprint(view_category_bp)
app.register_blueprint(support_view_suspended_category_bp)
app.register_blueprint(report_bp)
app.register_blueprint(monthly_report_bp)
app.register_blueprint(weekly_report_bp)

# HOMEOWNER
app.register_blueprint(homeowner_dashboard_bp, url_prefix='/homeowner')
app.register_blueprint(view_cleaner_profile)
app.register_blueprint(search_cleaner_bp)
app.register_blueprint(homeowner_shortlist_bp)
app.register_blueprint(view_shortlisted_cleaners_bp)
app.register_blueprint(search_shortlisted_cleaner_bp)
app.register_blueprint(view_shortlisted_services_bp)
app.register_blueprint(shortlist_service_bp)
app.register_blueprint(homeowner_view_history_bp)
app.register_blueprint(homeowner_search_history_bp)
app.register_blueprint(homeowner_view_service_details)




# Add a simple dashboard route
@app.route('/dashboard')
def dashboard():
    return "Dashboard is working!"

@app.route('/')
def home():
    return redirect('/auth/login')

if __name__ == '__main__':
    app.run(debug=True)
