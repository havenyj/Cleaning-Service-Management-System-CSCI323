

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class SearchCategoryController:
#     def search_categories(self, query):
#         logging.info("calling")
#         return PlatformManager.search_categories(query)

# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class SearchCategoryController:
#     def search_categories(self, query):
#         logging.info("Searching categories with query")
#         return Category.search(query)

from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class SearchCategoryController:
    def search_categories(self, query):
        logger.info(f"Searching categories with query: {query}")
        try:
            category_id = int(query)
            category = Category.get_by_id(category_id)
            return [category] if category else []
        except ValueError:
            return Category.search(query)