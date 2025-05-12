
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ViewCountController:
    def increment_view_count(self, service_id)->int:
        logger.info("handle_view_count called")
        Service.increment_view_count(service_id)
        return Service.get_by_id(service_id)
