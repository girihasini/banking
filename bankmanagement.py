class Account:
  def __init__(self, name, email, dob, pan_no, initial_balance=0):
    self.name = name
    self.email = email
    self.dob = dob
    self.pan_no = pan_no
    self.balance = initial_balance
    print(f'Account successfully created for {self.name}.')

class Atm:
  def __init__(self, account):
    self.account = account

  def deposit(self):
    location = input('Enter your branch name: ')
    try:
      amount = int(input('Enter the amount you want to deposit: '))
      if amount <= 0:
        print('Amount must be positive.')
        return
      self.account.balance += amount
      print(f'Successfully deposited {amount} at {location} branch.')
    except ValueError:
      print('Invalid amount. Please enter a valid number.')

  def withdrawal(self):
    location = input('Enter your branch name: ')
    try:
      amount = int(input('Enter the amount you want to withdraw: '))
      if amount <= 0:
        print('Amount must be positive.')
        return
      if amount > self.account.balance:
        print(f'Insufficient funds! Your current balance is {self.account.balance}.')
      else:
        self.account.balance -= amount
        print(f'Successfully withdrew {amount} from {location} branch.')
    except ValueError:
        print('Invalid amount. Please enter a valid number.')

  def check_balance(self):
    print(f'Account Holder: {self.account.name}')
    print(f'Current Balance: {self.account.balance}')

    class Account:
        def __init__(self, name, email, dob, pan_no, initial_balance=0):
            self.name = name
            self.email = email
            self.dob = dob
            self.pan_no = pan_no
            self.balance = initial_balance
            print(f'Account successfully created for {self.name}.')
# Example Demonstration of the Refactored Flow:
print("--- Creating Account ---")
name = input('Enter your name: ')
email = input('Enter your email: ')
dob = input('Enter your date of birth: ')
pan = input('Enter your pan number: ')
bank_name = input('Enter Bank Name: ')
initial_balance = 500
# Instantiate the Account with an initial balance
user_account = Account(name, email, dob, pan, initial_balance=500)

# Instantiate the ATM with the created account
atm = Atm(user_account)

print("\n--- ATM Actions ---")
while True:
    print("\nSelect an action:")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    choice = input("Enter your choice (1/2/3/4): ")
    if choice == '1':
        atm.deposit()
    elif choice == '2':
        atm.withdrawal()
    elif choice == '3':
        atm.check_balance()
    elif choice == '4':
        print("Exiting ATM. Goodbye!")
        break
    else:
        print("Invalid choice. Please select a valid option.")

