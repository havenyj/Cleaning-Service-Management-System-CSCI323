from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ShortlistServiceController:
    def shortlist_service(self, homeowner_id, service_id):
        logging.info("calling")
        added = Service.add_to_shortlist(homeowner_id, service_id)
        if added:
            Service.increment_shortlist_count(service_id)
        return added

