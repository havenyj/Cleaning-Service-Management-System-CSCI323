# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class RetrieveCategoryController:
    
#     def get_active_categories(self):
#         logger.info("Retrieve active categories")
#         return Category.get_all_categories(status='active')

from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class RetrieveCategoryController:
    
    def get_active_categories(self):
        logger.info("Retrieve active categories")
        return Category.get_all_categories(status='active')