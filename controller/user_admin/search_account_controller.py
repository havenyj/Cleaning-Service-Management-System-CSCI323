from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class SearchAccountController:
    def search_accounts(self, query):
        logger.info("Searching accounts with query: %s", query)
        return UserAccount.search_by_username(query)