from entity.homeowner import Homeowner

import logging

logger = logging.getLogger(__name__)

class ViewShortlistedCleanersController:
    @staticmethod
    def get_shortlisted_cleaners(homeowner_id):
        logging.info("calling")
        return Homeowner.get_shortlisted_cleaners(homeowner_id)
