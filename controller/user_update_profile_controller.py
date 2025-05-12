from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class UpdateProfileController:
    def update_user(user_id, email, first_name, last_name, password):
        logging.info("calling")
        updated_fields = {
            'email': email,
            'first_name': first_name,
            'last_name': last_name,
            'password': password
        }
        user = UserAccount(email, first_name, last_name, None, password, None)
        try:
            user.update_fields(user_id, updated_fields)  
            return True
        except Exception as e:
            return False
