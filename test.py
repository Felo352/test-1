import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ''.join(
    random.choice(characters) for _ in range(length)
)

print("Your generated password:", password)
 
balance = 1000

while True:
    print("\n--- BANKING SYSTEM ---")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("Balance:", balance)

    elif choice == "2":
        amount = float(input("Deposit amount: "))
        if amount > 0:
            balance += amount
            print("Deposit successful!")

    elif choice == "3":
        amount = float(input("Withdrawal amount: "))
        if 0 < amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient funds or invalid amount.")

    elif choice == "4":
        print("Thank you for using our bank!")
        break

    else:
        print("Invalid option.")
