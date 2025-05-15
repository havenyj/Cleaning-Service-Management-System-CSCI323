from entity.service import Service
from support_functions.support_functions import associate_with_category
import logging

logger = logging.getLogger(__name__)

class CreateServiceController:
    def create_service(self, title, price, cleaner_id, category_id):
        logging.info("create_service called")
        try:
            # Create the service using Service class
            service_id = Service.create_service(title, price, cleaner_id)
            if service_id and category_id:
                associate_with_category(service_id, category_id)
            return service_id
        except Exception as e:
            logger.error(f"Error creating service: {str(e)}")
            raise e
