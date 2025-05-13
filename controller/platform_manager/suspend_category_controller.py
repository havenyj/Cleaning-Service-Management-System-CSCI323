

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class SuspendCategoryController:
#     def toggle_category_status(self, category_id):
#         logging.info("calling")
#         return PlatformManager.toggle_category_status(category_id)

# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class SuspendCategoryController:
#     def toggle_category_status(self, category_id):
#         logger.info("Attempting to toggle category status")
#         return Category.toggle_status(category_id)


from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class SuspendCategoryController:
    def toggle_category_status(self, category_id):
        logger.info(f"Toggling status for category {category_id}")
        return Category.toggle_status(category_id)

    def get_suspended_categories(self):
        categories = Category.get_all_categories(status='suspended')
        for cat in categories:
            cat.service_count = Category.count_services(cat.id)
        return categories
        return categories