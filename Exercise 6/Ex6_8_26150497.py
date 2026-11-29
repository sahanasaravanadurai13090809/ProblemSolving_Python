'''A bank maintains account details using the following dictionary:
accounts = {     "1001": {"name": "Arun", "balance": 5000},
                 "1002": {"name": "Priya", "balance": 8000},
                 "1003": {"name": "Kumar", "balance": 3000} }
a) Accept an account number and display the account holder's name and balance.
b) Deposit an amount into an account after checking that the amount is positive.
c) Withdraw an amount only if sufficient balance is available.
d) Display all account holders and their current balances.
e) Calculate the total amount maintained across all bank accounts.'''


accounts = {
    "1001": {"name": "Arun", "balance": 5000},
    "1002": {"name": "Priya", "balance": 8000},
    "1003": {"name": "Kumar", "balance": 3000}
          }
a = input("Enter account number: ")
if a in accounts:
    print("Name:", accounts[a]["name"])
    print("Balance:", accounts[a]["balance"])
else:
    print("Account not found")

    
a = input("Enter account number for deposit: ")
if a in accounts:
    b = float(input("Enter deposit amount: "))
    if b > 0:
        accounts[a]["balance"] += b
        print("Deposit successful")
        print("Updated balance:", accounts[a]["balance"])
    else:
        print("Amount must be positive")
else:
    print("Account not found")


a = input("Enter account number for withdrawal: ")
if a in accounts:
    b = float(input("Enter withdrawal amount: "))
    if b <= 0:
        print("Amount must be positive")
    elif b <= accounts[a]["balance"]:
        accounts[a]["balance"] -= b
        print("Withdrawal successful")
        print("Updated balance:", accounts[a]["balance"])
    else:
        print("Insufficient balance")
else:
    print("Account not found")


print("All Account Details:")
for a, b in accounts.items():
    print("Account Number:", a)
    print("Name:", b["name"])
    print("Balance:", b["balance"])


total = 0
for a in accounts:
    total += accounts[a]["balance"]
print("Total amount in the bank:", total)
