from entity.homeowner import Homeowner
import logging

logger = logging.getLogger(__name__)

class ShortlistServiceController:
    def get_shortlisted_services(self, homeowner_id):
        logging.info("calling")
        return Homeowner.get_shortlisted_services(homeowner_id)
