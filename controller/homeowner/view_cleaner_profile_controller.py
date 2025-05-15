# from entity.cleaner import Cleaner
# from entity.service import Service

# class ViewCleanerProfileController:
#     @staticmethod
#     def get_cleaner_and_services(cleaner_id):
#         # Fetch cleaner details
#         cleaner = Cleaner(cleaner_id)
#         # You could add DB logic to fill more details here if needed
        
#         # Fetch all services for this cleaner
#         services = Service.get_services_by_cleaner_id(cleaner_id)
        
#         return cleaner, services

# from entity.cleaner import Cleaner

# class ViewCleanerProfileController:
#     def get_cleaner_profile(self, cleaner_id):
#         return Cleaner.get_by_id(cleaner_id)

# controller/view_cleaner_profile_controller.py

from flask import render_template
from entity.user_account import UserAccount
from support_functions.support_functions import get_services_by_cleaner
import logging

logger = logging.getLogger(__name__)

class ViewCleanerProfileController:
    def view_cleaner_profile(self, cleaner_id):
        logging.info("calling")
        cleaner = UserAccount.get_account_by_id(cleaner_id)  # Or however you fetch cleaner
        services = get_services_by_cleaner(cleaner_id)
        return cleaner, services
