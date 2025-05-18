
from entity.user_profile import UserProfile

class ViewProfilesController:
    def get_all_profiles(self, status=None):
        return UserProfile.get_all_profiles(status=status)