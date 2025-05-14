# # controller/user_admin/update_account_controller.py
# from entity.user_account import UserAccount
# import logging

# logger = logging.getLogger(__name__)

# class UpdateAccountController:
#     def update_account(self, account_id, data):
#         try:
#             return UserAccount.update_account(
#                 account_id,
#                 data['username'],
#                 data['first_name'],
#                 data['last_name'],
#                 data['email'],
#                 data['password']
#             )
#         except Exception as e:
#             logger.error(f"Error updating account: {str(e)}")
#             return False

# controller/user_admin/update_account_controller.py
from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class UpdateAccountController:
    def handle_update(self, account_id, data=None):
        if data is None:
            # GET request: return current account info
            return UserAccount.get_account_by_id(account_id)

        try:
            return UserAccount.update_account(
                account_id,
                data['username'],
                data['first_name'],
                data['last_name'],
                data['email'],
                data['password']
            )
        except Exception as e:
            logger.error(f"Error updating account: {str(e)}")
            return False
