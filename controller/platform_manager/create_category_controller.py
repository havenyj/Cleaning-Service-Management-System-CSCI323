
from entity.category import Category
# from entity.service import Service
import logging

logger = logging.getLogger(__name__)



class CreateCategoryController:
    def create_category(self, name, description)->int:
        logger.info("Creating new category")
        try:
            return Category.create(name, description)
        except Exception as e:
            logger.error(f"Error creating category: {str(e)}")
            raise

    # Remove all service-related methods