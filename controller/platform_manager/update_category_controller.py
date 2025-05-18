
from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class UpdateCategoryController:
    def update_category(self, category_id, new_name, new_description):
        logger.info("Updating category name and description")
        return Category.update(category_id, new_name, new_description)

