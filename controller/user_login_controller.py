
    
    
# from flask import session  # Add this import at the top
# from entity.user_account import UserAccount
# from entity.user_profile import UserProfile
# import logging

# logger = logging.getLogger(__name__)

# class UserLoginController:
#     def authenticate(self, username, password):
#         logging.info("authenticate called") 
#         user = UserAccount.authenticate(username, password)
#         if user:
#             role_data = UserProfile.get_role_by_account_id(user['id'])
#             if role_data:
#                 session['user_id'] = user['id']
#                 session['username'] = user['username']
#                 session['role'] = role_data['role']
#                 session['fname'] = user['first_name']
#                 logging.info(f"Login successful - UserID: {user['id']}, Role: {role_data['role']}")
#                 return True
#         logging.warning("Login failed - Invalid credentials")
#         return False

from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class UserLoginController:
    def authenticate(self, username, password):
        logging.info("authenticate called") 
        return UserAccount.authenticate(username, password)