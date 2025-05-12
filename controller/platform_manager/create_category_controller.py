

# from entity.platform_manager import PlatformManager
# import logging

# logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create_category(self, name):
#         logging.info("calling")
#         return PlatformManager.create_category(name)
    
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class CreateCategoryController:
#     def create(self, name):
#         logging.info("Calling")
#         return Category.create(name)

from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class CreateCategoryController:
    def create_category(self, name, description=None):
        logger.info("Creating new category")
        try:
            return Category.create(name, description)
        except Exception as e:
            logger.error(f"Error creating category: {str(e)}")
            raise
