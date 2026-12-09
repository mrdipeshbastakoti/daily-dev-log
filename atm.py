balance = 10000
pin = "1234"

if input("Enter your PIN: ") == pin:
    while True:
        print("\n--- ATM Menu ---")
        print("1. Check balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Current balance:", balance)
        elif choice == "2" or choice == "3":
            try:
                amount = int(input("Enter amount: "))
            except ValueError:
                print("Please enter a valid number.")
                continue

            if amount <= 0:
                print("Amount must be greater than zero.")
            elif choice == "2":
                balance += amount
                print("Deposit successful.")
                print("Current balance:", balance)
            elif amount > balance:
                print("Insufficient balance.")
            else:
                balance -= amount
                print("Withdrawal successful.")
                print("Current balance:", balance)
        elif choice == "4":
            print("Thank you for using the ATM.")
            break
        else:
            print("Invalid choice.")
else:
    print("Incorrect PIN.")
