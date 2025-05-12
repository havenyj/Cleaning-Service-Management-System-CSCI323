from entity.homeowner import Homeowner
import logging

logger = logging.getLogger(__name__)

class SearchShortlistedCleanerController:
    def search_shortlisted_cleaners(self, homeowner_id, query):
        logging.info("calling")
        all_shortlisted = Homeowner.get_shortlisted_cleaners(homeowner_id)
        
        if not query:
            return all_shortlisted
            
        return [cleaner for cleaner in all_shortlisted 
                if query.lower() in cleaner['first_name'].lower() 
                or query.lower() in cleaner['last_name'].lower()
                or query.lower() in cleaner['email'].lower()]