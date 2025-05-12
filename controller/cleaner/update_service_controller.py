# controller/update_service_controller.py
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class UpdateServiceController:
    
    def update(self, service_id, title, price):
        logging.info("update called")
        return Service.update_service(service_id, title, price)
