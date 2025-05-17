# from entity.user_account import UserAccount
# import logging

# logger = logging.getLogger(__name__)

# class SearchAccountController:
#     def search_accounts(self, query):
#         logger.info("Searching accounts with query: %s", query)
#         try:
#             account_id = int(query)
#             account = UserAccount.get_account_by_id(account_id)
#             return [account] if account else []
#         except ValueError:
#             return UserAccount.search_by_username(query)

from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class SearchAccountController:
    def search_accounts(self, query):
        logger.info("Searching accounts with query: %s", query)
        return UserAccount.search_by_username(query)