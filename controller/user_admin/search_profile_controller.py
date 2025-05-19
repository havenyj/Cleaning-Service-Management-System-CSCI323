

from entity.user_profile import UserProfile

class SearchProfileController:
    def search_profiles(self, query):
        return UserProfile.search_by_role(query)