# controller/user_admin_register_controller.py

from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class UserRegisterController:
    def register_user(self, form_data):
        logging.info("calling")
        # Collect data from the form
        email = form_data.get('email')
        first_name = form_data.get('fname')  
        last_name = form_data.get('lname')   
        username = form_data.get('username')
        password = form_data.get('password')

        # Create Account object and save it to DB
        account = UserAccount(email, first_name, last_name, username, password)
        account.save_to_db()
        return True
