# main.py
# Only menu and routing here — no logic

from atm_package import display_balance, withdraw_money, deposit_money, show_statement

print("\n  Welcome to PyBank ATM")

while True:
    print("  1. Check Balance")
    print("  2. Withdraw")
    print("  3. Deposit")
    print("  4. Statement")
    print("  5. Exit")

    choice = input("\n  Enter choice: ")

    if choice == "1":
        display_balance()
    elif choice == "2":
        withdraw_money()
    elif choice == "3":
        deposit_money()
    elif choice == "4":
        show_statement()
    elif choice == "5":
        print("\n  Goodbye!\n")
        break
    else:
        print("  Invalid choice. Try again.")
