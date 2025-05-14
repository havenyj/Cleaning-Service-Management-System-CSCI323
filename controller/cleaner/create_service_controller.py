# from entity.cleaner import Cleaner
# import logging

# logger = logging.getLogger(__name__)

# class CreateServiceController:
#     def create_service(self, title, price, cleaner_id):
#         logging.info("create_service called")
#         cleaner = Cleaner(id=cleaner_id)
#         cleaner.create_service(title, price)


# from entity.service import Service  # Use the actual service class
# import logging

# logger = logging.getLogger(__name__)

# class CreateServiceController:
#     def create_service(self, title, price, cleaner_id):
#         return Service.create_service(title, price, cleaner_id)

from entity.cleaner import Cleaner
from entity.category import Category
from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class CreateServiceController:
    def create_service(self, title, price, cleaner_id, category_id):
        logging.info("create_service called")
        try:
            # Create the service using Service class
            service_id = Service.create_service(title, price, cleaner_id)
            if service_id and category_id:
                self.associate_with_category(service_id, category_id)
            return service_id
        except Exception as e:
            logger.error(f"Error creating service: {str(e)}")
            raise e

    def associate_with_category(self, service_id, category_id):
        Service.associate_with_category(service_id, category_id)

    def get_all_categories(self):
        return Category.get_all_categories(status='active')