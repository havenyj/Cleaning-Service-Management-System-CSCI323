
# from entity.category import Category
# import logging

# logger = logging.getLogger(__name__)

# class SearchCategoryController:
#     def search_categories(self, query):
#         logger.info(f"Searching categories with query: {query}")
#         try:
#             category_id = int(query)
#             category = Category.get_by_id(category_id)
#             return [category] if category else []
#         except ValueError:
#             return Category.search(query)


from entity.category import Category
import logging

logger = logging.getLogger(__name__)

class SearchCategoryController:
    def search_categories(self, query):
        logger.info(f"Searching categories with query: {query}")
        try:
            category_id = int(query)
            category = Category.search(query)
        except ValueError:
            category = Category.search(query)

        # Build list with service count
        results = []
        for cat in category:
            results.append({
                'id': cat.id,
                'name': cat.name,
                'description': cat.description,
                'status': cat.status,
                'service_count': Category.count_services(cat.id)
            })
        return results  