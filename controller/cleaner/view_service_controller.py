# controller/cleaner/view_services_controller.py

from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class ViewCleanerServicesController:
    def get_services_by_cleaner(self, cleaner_id):
        logging.info("get_services_by_cleaner called")
        return Service.get_services_by_cleaner_id(cleaner_id)
