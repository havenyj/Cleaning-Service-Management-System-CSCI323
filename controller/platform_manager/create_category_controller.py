

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create_category(self, name):
#         logging.info("calling")
#         return PlatformManager.create_category(name)
    
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create(self, name):
#         logging.info("Calling")
#         return Category.create(name)

# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create_category(self, name, description=None):
#         logger.info("Creating new category")
#         try:
#             return Category.create(name, description)
#         except Exception as e:
#             logger.error(f"Error creating category: {str(e)}")
#             raise

from entity.category import Category
# from entity.service import Service
import logging

logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create_category(self, name, description, service_ids):
#         logger.info("Creating new category")
#         try:
#             category_id = Category.create(name, description)
#             for service_id in service_ids:
#                 Service.associate_with_category(service_id, category_id)
#             return category_id
#         except Exception as e:
#             logger.error(f"Error creating category: {str(e)}")
#             raise

#     def get_available_services(self, excluded_service_ids):
#         all_services = Service.get_all_services()
#         return [s for s in all_services if s['id'] not in excluded_service_ids]

#     def get_service_details_batch(self, service_ids):
#         return [Service.get_by_id(sid) for sid in service_ids if Service.get_by_id(sid)]

class CreateCategoryController:
    def create_category(self, name, description):
        logger.info("Creating new category")
        try:
            return Category.create(name, description)
        except Exception as e:
            logger.error(f"Error creating category: {str(e)}")
            raise

    # Remove all service-related methods