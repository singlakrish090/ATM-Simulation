import myops

while True:
    print("\n1. Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Statement")
    print("5. Exit")

    ch = input("Enter choice: ")

    if ch == "1":
        myops.check_balance()

    elif ch == "2":
        myops.deposit()

    elif ch == "3":
        myops.withdraw()

    elif ch == "4":
        myops.statement()

    elif ch == "5":
        break

    else:
        print("Invalid")