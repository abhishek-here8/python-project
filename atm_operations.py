# atm_operations.py
# All ATM logic lives here

from datetime import datetime

balance = 10000.0
transactions = []


def display_balance():
    print(f"\n  Your Balance: Rs. {balance:.2f}\n")


def withdraw_money():
    global balance
    amount = float(input("  Enter amount to withdraw: Rs. "))
    if amount <= 0:
        print("  Invalid amount.")
    elif amount > balance:
        print("  Insufficient balance.")
    else:
        balance -= amount
        transactions.append(f"{datetime.now().strftime('%d-%m-%Y %H:%M')}  DEBIT   Rs.{amount:.2f}   Balance: Rs.{balance:.2f}")
        print(f"  Rs. {amount:.2f} withdrawn successfully.")


def deposit_money():
    global balance
    amount = float(input("  Enter amount to deposit: Rs. "))
    if amount <= 0:
        print("  Invalid amount.")
    else:
        balance += amount
        transactions.append(f"{datetime.now().strftime('%d-%m-%Y %H:%M')}  CREDIT  Rs.{amount:.2f}   Balance: Rs.{balance:.2f}")
        print(f"  Rs. {amount:.2f} deposited successfully.")


def show_statement():
    print("\n  --- Mini Statement ---")
    if not transactions:
        print("  No transactions yet.")
    else:
        for t in transactions:
            print(" ", t)
    print()
