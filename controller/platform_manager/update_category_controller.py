

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class UpdateCategoryController:
#     def update_category_name(self, category_id, new_name):
#         logging.info("update_category_name calling")
#         return PlatformManager.update_category_name(category_id, new_name)

#     def remove_service_from_category(self, service_id, category_id):
#         logging.info("remove_service_from_category calling")
#         return PlatformManager.remove_service_from_category(service_id, category_id)
    


# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class UpdateCategoryController:
#     def update_category_name(self, category_id, new_name):
#         logging.info("update_category_name calling")
#         return Category.update_name(category_id, new_name)

#     def remove_service_from_category(self, service_id, category_id):
#         logging.info("remove_service_from_category calling")
#         return Category.remove_service(category_id, service_id)

# from entity.category import Category
# from entity.service import Service
# import logging

# logger = logging.getLogger(__name__)

# class UpdateCategoryController:
#     def update_category_name(self, category_id, new_name):
#         logger.info("Updating category name")
#         return Category.update_name(category_id, new_name)

#     def remove_service_from_category(self, service_id, category_id):
#         logger.info("Removing service from category")
#         return Category.remove_service(category_id, service_id)

#     def add_service_to_category(self, service_id, category_id):
#         logger.info("Adding service to category")
#         return Service.associate_with_category(service_id, category_id)

#     def get_category_services_data(self, category_id):
#         current_services = Category.get_services(category_id)
#         current_service_ids = [s['id'] for s in current_services]
#         all_services = Service.get_all_services()
#         available_services = [s for s in all_services if s['id'] not in current_service_ids]
#         return current_services, available_services

#     def get_category(self, category_id):
#         return Category.get_by_id(category_id)

from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class UpdateCategoryController:
    def update_category(self, category_id, new_name, new_description):
        logger.info("Updating category name and description")
        return Category.update(category_id, new_name, new_description)

    def get_category(self, category_id):
        logger.info("Getting category for update form")
        return Category.get_by_id(category_id)
    
# IMPLEMENTATION IDEA
# CREATE: controller/platform_manager/read_category_controller.py
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class ReadCategoryController:
#     def get_category(self, category_id):
#         logger.info(f"Getting category {category_id}")
#         return Category.get_by_id(category_id)

# MODIFY: controller/platform_manager/update_category_controller.py
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class UpdateCategoryController:
#     def update(self, category_id, name, description):
#         logger.info(f"Updating category {category_id}")
#         return Category.update(category_id, name, description)