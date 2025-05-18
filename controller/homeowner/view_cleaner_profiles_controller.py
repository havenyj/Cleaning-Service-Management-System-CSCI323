from entity.cleaner import Cleaner
import logging

logger = logging.getLogger(__name__)

class ViewCleanerProfilesController:
    def get_all_cleaners(self):
        try:
            return Cleaner.get_all_cleaners()
        except Exception as e:
            logger.error(f"Error retrieving cleaners: {e}")
            return []