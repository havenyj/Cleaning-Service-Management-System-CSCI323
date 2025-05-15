# controller/shortlist_controller.py
from entity.homeowner import Homeowner

import logging

logger = logging.getLogger(__name__)

class ShortlistController:
    def add_to_shortlist(self, homeowner_id, cleaner_id):
        logging.info("calling")
        # Delegate everything to the entity
        return Homeowner.attempt_shortlist(homeowner_id, cleaner_id)
