from entity.user_profile import UserProfile

class CreateProfileController:
    def create_profile(self, data):
        try:
            profile = UserProfile(
                account_id=data['account_id'],
                role=data['role'],
                description=data.get('description')
            )
            profile.save_to_db()
            return True
        except Exception:
            return False
