from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ShortlistCountController:
    @staticmethod
    def get_shortlist_count(service_id, cleaner_id):
        logging.info("get_shortlist_count called")
        """Simple passthrough to Service class"""
        return Service.get_shortlist_count_for_cleaner(service_id, cleaner_id)