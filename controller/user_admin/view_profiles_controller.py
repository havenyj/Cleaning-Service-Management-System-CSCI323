# from entity.user_admin import UserAdmin

# class ViewProfilesController:
#     def get_all_profiles(self):
#         return UserAdmin.get_all_profiles()


# controller/user_admin/view_profiles_controller.py
from entity.user_profile import UserProfile

# class ViewProfilesController:
#     def get_all_profiles(self, status=None):
#         return UserProfile.get_all_profiles(status=status)

class ViewProfilesController:
    def get_all_profiles(self, status=None):
        return UserProfile.get_all_profiles(status=status)