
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