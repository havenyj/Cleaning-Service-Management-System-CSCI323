# controller/user_admin/update_profile_controller.py
from entity.user_profile import UserProfile
import logging

logger = logging.getLogger(__name__)

class UpdateProfileController:
    def update_profile_description(self, profile_id, new_description):
        try:
            return UserProfile.update_description(profile_id, new_description)
        except Exception as e:
            logger.error(f"Error updating profile: {str(e)}")
            return False