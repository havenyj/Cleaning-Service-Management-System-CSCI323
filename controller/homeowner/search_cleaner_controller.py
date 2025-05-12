# from entity.cleaner import Cleaner

# class SearchCleanerController:
#     def search_cleaners(self, query):
#         all_cleaners = Cleaner.get_all_cleaners()
#         query_lower = query.lower()

#         filtered = [
#             cleaner for cleaner in all_cleaners
#             if query_lower in cleaner.name.lower() or query_lower in cleaner.email.lower()
#         ]

#         return filtered


from entity.cleaner import Cleaner
import logging

logger = logging.getLogger(__name__)

class SearchCleanerController:
    def search_cleaners(self, query):
        logging.info("calling")
        if query:
            all_cleaners = Cleaner.get_all_cleaners()
            return [cleaner for cleaner in all_cleaners if query.lower() in cleaner.name.lower()]
        else:
            return Cleaner.get_all_cleaners()
