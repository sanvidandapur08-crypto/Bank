name = input("Enter customer name: ")
balance = float(input("Enter initial account balance: "))
print("\nWelcome", name)
print("Initial Balance: Rs.", balance)
deposit = float(input("\nEnter deposit amount: "))
balance = balance + deposit
print("Balance after deposit: Rs.", balance)
withdraw = float(input("\nEnter withdrawal amount: "))
balance = balance - withdraw
print("Balance after withdrawal: Rs.", balance)
print("\nCustomer Name:", name)
print("Updated Account Balance: Rs.", balance)
