import sys

balance = 0
transactions = []

# ---------------- USER DEFINED FUNCTIONS ----------------

def create_account(account_type="Savings"):
    """Create a new account"""
    global balance
    name = input("Enter Customer Name: ")
    balance = 0
    print("\nAccount Created Successfully")
    print("Customer Name:", name)
    print("Account Type:", account_type)


def deposit(balance, amount):
    """Deposit amount into account"""
    balance = balance + amount
    transactions.append("Deposited " + str(amount))
    return balance


def withdraw(balance, amount):
    """Withdraw amount from account"""
    if amount <= balance:
        balance = balance - amount
        transactions.append("Withdrawn " + str(amount))
        return balance
    else:
        print("Insufficient Balance")
        return balance


def check_balance(balance):
    """Display balance"""
    print("Current Balance =", balance)


def transaction_history(*history):
    """Display transaction history"""
    print("\nTransaction History")
    for i in history:
        print(i)


def customer_details(**data):
    print("\nCustomer Details")
    for key, value in data.items():
        print(key, ":", value)


def loan_eligibility(balance):
    """Check loan eligibility"""
    if balance >= 10000:
        return "Eligible for Loan"
    else:
        return "Not Eligible for Loan"


# ---------------- PRINT VS RETURN ----------------

def print_value():
    print("This is printed directly")


def return_value():
    return "This value is returned"


# ---------------- NONE RETURN ----------------

def display_message():
    print("Welcome to Online Banking")


# ---------------- SCOPE ----------------

bank_name = "ABC Bank"

def scope_demo():
    bank_name = "Local Bank"
    print("Local Scope:", bank_name)

scope_demo()
print("Global Scope:", bank_name)


# ---------------- NONLOCAL ----------------

def outer():
    message = "Welcome"

    def inner():
        nonlocal message
        message = "Hello Customer"

    inner()
    print("Nonlocal:", message)

outer()


# ---------------- LEGB ----------------

name = "Global"

def legb():
    name = "Local"
    print("LEGB Example:", name)

legb()


# ---------------- LAMBDA ----------------

gst = lambda amount: amount * 0.18
interest = lambda amount: amount * 0.05


# ---------------- RECURSION ----------------

def pin_attempt(attempt):
    print("PIN Verification Attempt:", attempt)

    if attempt == 3:
        print("Maximum Attempts Reached")
        return
    else:
        pin_attempt(attempt + 1)


def compound_interest(amount, years):
    if years == 0:
        return amount
    return compound_interest(amount * 1.05, years - 1)


def countdown(n):
    if n == 0:
        print("Transaction Timeout")
        return
    print(n)
    countdown(n - 1)


# ---------------- MAIN PROGRAM ----------------

while True:

    print("\n------ ONLINE BANKING SYSTEM ------")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Loan Eligibility")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        create_account()

    elif choice == 2:
        amount = int(input("Enter Deposit Amount: "))
        balance = deposit(balance, amount)
        print("Updated Balance:", balance)

    elif choice == 3:
        amount = int(input("Enter Withdraw Amount: "))
        balance = withdraw(balance, amount)
        print("Updated Balance:", balance)

    elif choice == 4:
        check_balance(balance)

    elif choice == 5:
        transaction_history(*transactions)

    elif choice == 6:
        print(loan_eligibility(balance))

    elif choice == 7:
        print("Thank You")
        break

    else:
        print("Invalid Choice")


# ---------------- ARGUMENT EXAMPLES ----------------

print("\nPositional Arguments")
print(deposit(5000, 2000))

print("\nKeyword Arguments")
print(deposit(amount=3000, balance=5000))

print("\nDefault Argument")
create_account()

print("\n**kwargs Example")
customer_details(Name="Rahul", Age=25, City="Trivandrum")


# ---------------- PRINT VS RETURN ----------------

print("\nPrint Function")
print_value()

print("\nReturn Function")
value = return_value()
print(value)


# ---------------- NONE RETURN ----------------

print("\nNone Return Example")
result = display_message()
print(result)


# ---------------- LAMBDA ----------------

print("\nGST on 1000 =", gst(1000))
print("Interest on 10000 =", interest(10000))


# ---------------- MAP FILTER SORTED ----------------

balances = [5000, 15000, 20000, 25000]

interest_list = list(map(interest, balances))
print("\nInterest List:", interest_list)

high_balance = list(filter(lambda x: x > 10000, balances))
print("Balance Greater Than 10000:", high_balance)

customers = ["Rahul", "Anu", "Sneha"]
print("Sorted Customers:", sorted(customers))


# ---------------- BUILT-IN FUNCTIONS ----------------

print("\nLength:", len(balances))
print("Sum:", sum(balances))
print("Maximum:", max(balances))
print("Minimum:", min(balances))
print("Rounded:", round(12.6789, 2))


# ---------------- RECURSION ----------------

print("\nPIN Verification")
pin_attempt(1)

print("\nCompound Interest")
print(round(compound_interest(10000, 3), 2))

print("\nCountdown")
countdown(5)

print("\nRecursion Limit")
print(sys.getrecursionlimit())