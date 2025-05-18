
from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class ViewCategoryController:
    def get_category_services(self, category_id):
        logger.info("Getting category services")
        category = Category.get_by_id(category_id)
        services = Category.get_services(category_id)
        return category, services