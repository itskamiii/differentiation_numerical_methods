balance = 10000.00

while True:
    user_choice = input("Choose an option: Deposit, Withdraw, Check Balance, or Exit: ").title()
    if user_choice == "Withdraw":
        try:
            withdraw_choice = float(input("How much?: "))
            if withdraw_choice > balance:
                print("Insufficient Balance.")
            else:
                balance -= withdraw_choice
                print(f"Withdrew ₱{withdraw_choice:.2f}. Your new Balance: ₱{balance:.2f}")
        except ValueError:
            print("Please enter a numerical value.")
    elif user_choice == "Deposit":
        try:
            deposit_choice = float(input("How much?: "))
            balance += deposit_choice
            print(f"Deposited ₱{deposit_choice:.2f}. Your new balance is: ₱{balance:.2f}")
        except ValueError:
            print("Please enter a numerical value.")
    elif user_choice == "Check Balance":
        print(f"Your current balance is: ₱{balance:.2f}")
    elif user_choice == "Exit":
        print("Thank you for using Kami's Banking.")
        break
    else:
        print("Invalid Option. Please choose one from the choices.")