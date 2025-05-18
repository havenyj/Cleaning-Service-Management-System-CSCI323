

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
