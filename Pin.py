pin = "1234"
balance = 5000

user_pin = input("Enter PIN: ")
if user_pin == pin:
    print("1. Check Balance\n2. Withdraw\n3. Deposit")
    choice = input("Choose: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amt = int(input("Enter amount: "))
        if amt <= balance:
            balance -= amt
            print("Withdrawn. New Balance:", balance)
        else:
            print("Insufficient funds")

    elif choice == "3":
        amt = int(input("Enter amount: "))
        balance += amt
        print("New Balance:", balance)

else:
    print("Incorrect PIN!")