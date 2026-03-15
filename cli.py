from models.bank import Bank

bank = Bank()

while True:
    print("\n1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        acc = input("Account Number: ")
        name = input("Owner Name: ")
        if bank.create_account(acc, name):
            print("Account created")
        else:
            print("Account already exists")

    elif choice == "2":
        acc = input("Account Number: ")
        amount = float(input("Amount: "))
        if bank.deposit(acc, amount):
            print("Deposit successful")
        else:
            print("Account not found")

    elif choice == "3":
        acc = input("Account Number: ")
        amount = float(input("Amount: "))
        if bank.withdraw(acc, amount):
            print("Withdraw successful")
        else:
            print("Insufficient balance or account not found")

    elif choice == "4":
        acc = input("Account Number: ")
        balance = bank.get_balance(acc)
        if balance is None:
            print("Account not found")
        else:
            print("Balance:", balance)

    elif choice == "5":
        break