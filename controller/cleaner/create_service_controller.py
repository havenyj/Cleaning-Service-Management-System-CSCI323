# from entity.cleaner import Cleaner
# import logging

# logger = logging.getLogger(__name__)

# class CreateServiceController:
#     def create_service(self, title, price, cleaner_id):
#         logging.info("create_service called")
#         cleaner = Cleaner(id=cleaner_id)
#         cleaner.create_service(title, price)


from entity.service import Service  # Use the actual service class
import logging

logger = logging.getLogger(__name__)

class CreateServiceController:
    def create_service(self, title, price, cleaner_id):
        return Service.create_service(title, price, cleaner_id)