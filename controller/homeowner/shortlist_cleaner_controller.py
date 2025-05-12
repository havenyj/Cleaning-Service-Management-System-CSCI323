# controller/shortlist_controller.py
from entity.homeowner import Homeowner

# class ShortlistController:
#     def add_to_shortlist(self, homeowner_id, service_id):
#         try:
#             Homeowner.save_cleaner_to_shortlist(homeowner_id, service_id)
#             return True
#         except Exception as e:
#             print(f"Error shortlisting cleaner: {e}")
#             return False

#     def remove_from_shortlist(self, homeowner_id, service_id):
#         try:
#             Homeowner.remove_cleaner_from_shortlist(homeowner_id, service_id)
#             return True
#         except Exception as e:
#             print(f"Error removing cleaner: {e}")
#             return False

# class ShortlistController:
#     def add_to_shortlist(self, homeowner_id, cleaner_id)->bool:
#         try:
#             # Check if already shortlisted
#             if Homeowner.is_cleaner_shortlisted(homeowner_id, cleaner_id):
#                 return False, "This cleaner is already in your shortlist"
                
#             success = Homeowner.save_cleaner_to_shortlist(homeowner_id, cleaner_id)
#             return success, "Cleaner shortlisted successfully" if success else "Error occurred"
#         except Exception as e:
#             print(f"Error shortlisting cleaner: {e}")
#             return False, "Error shortlisting cleaner"

import logging

logger = logging.getLogger(__name__)

class ShortlistController:
    def add_to_shortlist(self, homeowner_id, cleaner_id):
        logging.info("calling")
        # Delegate everything to the entity
        return Homeowner.attempt_shortlist(homeowner_id, cleaner_id)
