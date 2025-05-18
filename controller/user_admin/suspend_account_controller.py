# controller/user_admin/suspend_account_controller.py
from entity.user_account import UserAccount

class SuspendAccountController:
    @staticmethod
    def toggle_account_status(account_id):
        return UserAccount.toggle_status(account_id)