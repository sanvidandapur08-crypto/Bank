
# Bank Account Application

name = input("Enter customer name: ")
balance = float(input("Enter initial account balance: "))

print("\nWelcome", name)
print("Initial Balance: Rs.", balance)

deposit = float(input("\nEnter deposit amount: "))
balance = balance + deposit

print("Balance after deposit: Rs.", balance)

withdraw = float(input("\nEnter withdrawal amount: "))

if balance - withdraw >= 2000:
    balance = balance - withdraw
    print("Balance after withdrawal: Rs.", balance)
else:
    print("Withdrawal failed! Minimum balance of Rs. 2000 must be maintained.")

print("\nCustomer Name:", name)
print("Updated Account Balance: Rs.", balance)
