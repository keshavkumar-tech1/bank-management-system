from bank import Bank

bank = Bank()

logged_in_account = None
while True:
    print("Welcome to the Bank Management System!")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        bank.create_account()

    elif choice == "2":
        logged_in_account = bank.login()

        if logged_in_account:
            while True:
                print("\nWelcome to your account!")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. View Transactions")
                print("5. Change Password")
                print("6. Delete Account")
                print("7. Logout")

                account_choice = input("Enter your choice: ")

                if account_choice == "1":
                    bank.deposit(logged_in_account)

                elif account_choice == "2":
                    bank.withdraw(logged_in_account)

                elif account_choice == "3":
                    bank.check_balance(logged_in_account)

                elif account_choice == "4":
                    bank.view_transactions(logged_in_account)

                elif account_choice == "5":
                    bank.change_password(logged_in_account)

                elif account_choice == "6":
                    bank.delete_account(logged_in_account)
                    logged_in_account = None
                    break

                elif account_choice == "7":
                    logged_in_account = None
                    print("Logged out successfully!")
                    break

                else:
                    print("Invalid choice! Please try again.")

    elif choice == "3":
        print("Thank you for using the Bank Management System!")
        break

    else:
        print("Invalid choice! Please try again.")