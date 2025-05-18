# from entity.user_profile import UserProfile

# class SearchProfileController:
#     def search_profiles(self, query):
#         try:
#             # Try converting query to integer for ID search
#             profile_id = int(query)
#             profile = UserProfile.get_by_id(profile_id)
#             return [profile] if profile else []
#         except ValueError:
#             # If not numeric, search by role
#             return UserProfile.search_by_role(query)

from entity.user_profile import UserProfile

class SearchProfileController:
    def search_profiles(self, query):
        return UserProfile.search_by_role(query)