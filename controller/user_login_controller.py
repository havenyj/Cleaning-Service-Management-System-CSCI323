
from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class UserLoginController:
    def authenticate(self, username, password):
        logging.info("authenticate called") 
        return UserAccount.authenticate(username, password)