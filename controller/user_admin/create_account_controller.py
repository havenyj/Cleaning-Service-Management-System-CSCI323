from entity.user_account import UserAccount
import re

class CreateAccountController:
    def create_account(self, data) -> bool:
        try:
            # Basic validation
            if not data['username'] or len(data['username']) < 3:
                return False
            if not data['password'] or len(data['password']) < 6:
                return False
            if not re.match(r"[^@]+@[^@]+\.[^@]+", data['email']):
                return False
            if not data['first_name'] or not data['last_name']:
                return False

            account = UserAccount(
                data['email'],
                data['first_name'],
                data['last_name'],
                data['username'],
                data['password']
            )
            account.save_to_db()
            return True
        except Exception:
            return False
