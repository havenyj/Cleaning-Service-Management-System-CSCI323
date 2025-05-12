from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class SearchServiceController:
    def search_services(self, cleaner_id, query):
        logging.info("search_services called") 
        return Service.search_services_by_cleaner(cleaner_id, query)
