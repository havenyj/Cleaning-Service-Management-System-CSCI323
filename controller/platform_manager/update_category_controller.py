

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
    


from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class UpdateCategoryController:
    def update_category_name(self, category_id, new_name):
        logging.info("update_category_name calling")
        return Category.update_name(category_id, new_name)

    def remove_service_from_category(self, service_id, category_id):
        logging.info("remove_service_from_category calling")
        return Category.remove_service(category_id, service_id)