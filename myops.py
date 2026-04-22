import data

def check_balance():
    print("Balance:", data.balance)

def deposit():
    amt = int(input("Enter amount: "))
    data.balance += amt
    data.transactions.append("Deposit " + str(amt))
    print("Done")

def withdraw():
    amt = int(input("Enter amount: "))
    if amt > data.balance:
        print("Not enough balance")
    else:
        data.balance -= amt
        data.transactions.append("Withdraw " + str(amt))
        print("Done")

def statement():
    print("Transactions:")
    for t in data.transactions:
        print(t)