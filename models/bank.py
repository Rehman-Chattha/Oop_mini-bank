from models.account import Account


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, owner):
        if account_number in self.accounts:
            return False
        self.accounts[account_number] = Account(account_number, owner)
        return True

    def deposit(self, account_number, amount):
        if account_number not in self.accounts:
            return False
        self.accounts[account_number].deposit(amount)
        return True

    def withdraw(self, account_number, amount):
        if account_number not in self.accounts:
            return False
        return self.accounts[account_number].withdraw(amount)

    def get_balance(self, account_number):
        if account_number not in self.accounts:
            return None
        return self.accounts[account_number].balance