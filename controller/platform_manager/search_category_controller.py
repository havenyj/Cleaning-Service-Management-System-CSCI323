

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class SearchCategoryController:
#     def search_categories(self, query):
#         logging.info("calling")
#         return PlatformManager.search_categories(query)

from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class SearchCategoryController:
    def search_categories(self, query):
        logging.info("Searching categories with query")
        return Category.search(query)