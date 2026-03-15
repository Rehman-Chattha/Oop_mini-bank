from models.bank import Bank


def test_create_account():
    bank = Bank()
    assert bank.create_account("1", "Ali") == True


def test_deposit():
    bank = Bank()
    bank.create_account("1", "Ali")
    bank.deposit("1", 100)
    assert bank.get_balance("1") == 100


def test_withdraw():
    bank = Bank()
    bank.create_account("1", "Ali")
    bank.deposit("1", 100)
    bank.withdraw("1", 50)
    assert bank.get_balance("1") == 50