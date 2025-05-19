from entity.user_profile import UserProfile

class SuspendProfileController:
    @staticmethod
    def toggle_profile_status(profile_id):
        return UserProfile.toggle_status(profile_id)