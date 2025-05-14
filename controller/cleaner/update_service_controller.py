# # controller/update_service_controller.py
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# class UpdateServiceController:
    
#     def update(self, service_id, title, price):
#         logging.info("update called")
#         return Service.update_service(service_id, title, price)

from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class UpdateServiceController:
    def update(self, service_id, title, price):
        return Service.update_service(service_id, title, price)

    def get_service_details(self, service_id):
        return Service.get_service_with_category(service_id)

    def update_service_category(self, service_id, category_id):
        try:
            # Remove existing associations
            Service.disassociate_from_category(service_id)
            
            # Add new association if valid category
            if category_id and category_id != '0':
                Service.associate_with_category(service_id, category_id)
            return True
        except Exception as e:
            logger.error(f"Category update failed: {str(e)}")
            return False