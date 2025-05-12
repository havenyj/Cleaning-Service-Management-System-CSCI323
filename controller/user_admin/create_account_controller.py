from entity.user_account import UserAccount

class CreateAccountController:
    def create_account(self, data)->bool:
        try:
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
