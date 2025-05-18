from entity.user_account import UserAccount
import logging

logger = logging.getLogger(__name__)

class ViewAccountsController:
    def get_all_accounts(self, status=None):
        logger.info("Fetching all accounts with status: %s", status)
        return UserAccount.get_all_accounts(status=status)