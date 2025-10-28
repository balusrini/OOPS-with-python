'''
Concepts used: Encapsulation, getter & setter.

Example flow:
BankAccount class → private attribute __balance.
Deposit, withdraw, and check balance methods.
Balance ko direct access na mile, sirf methods ke through.
'''

class BankAccount:
    
    def __init__(self, account_holder=None, initial_balance=None):
        self.Account_Holder = account_holder
        self.__balance = initial_balance
        
    def get_balance(self):
        return self.__balance
    
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited: {amount}")
        else:
            print("Deposit amount must be positive!")
        
    def withdraw(self, amount):
        if amount > self.__balance:
            print("❌ Insufficient balance!")
        elif amount <= 0:
            print("❌ Invalid withdrawal amount!")
        else:
            self.__balance -= amount
            print(f"✅ Withdrawn: {amount}")

acc = BankAccount("Xeeshan", 100) 

while True:
    user_input = int(input('''
    1 -> Current Balance
    2 -> Deposit
    3 -> Withdraw  
    4 -> Exit
    Enter your choice: '''))
    
    if user_input == 1:
        print("💰 Current Balance:", acc.get_balance())  
    elif user_input == 2:
        amt = int(input("Enter amount to deposit: "))
        acc.deposit(amt)
        print("💰 Balance after deposit:", acc.get_balance()) 
    elif user_input == 3:
        amt = int(input("Enter amount to withdraw: "))
        acc.withdraw(amt)
        print("💰 Balance after withdrawal:", acc.get_balance())   
    elif user_input == 4:
        print("👋 Thank you for using our bank!")
        break
    else:
        print("❌ Invalid option, try again.")







