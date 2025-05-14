# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# class DeleteServiceController:
#     def delete_service(self, service_id):
#         logging.info("delete_service called")
#         Service.delete_by_id(service_id)

from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class DeleteServiceController:
    def delete_service(self, service_id):
        logging.info("delete_service called")
        Service.delete_by_id(service_id)