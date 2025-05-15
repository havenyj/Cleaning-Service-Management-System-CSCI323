
from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class SuspendCategoryController:
    def toggle_category_status(self, category_id):
        logger.info(f"Toggling status for category {category_id}")
        return Category.toggle_status(category_id)


    