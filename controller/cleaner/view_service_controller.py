from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ViewCleanerServicesController:
    def get_service_details(self, service_id, cleaner_id):
        service = Service.get_service_with_category(service_id)
        if service and service['cleaner_id'] == cleaner_id:
            return service
        return None