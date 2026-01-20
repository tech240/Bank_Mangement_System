import random

# global variables
account_no = None
balance = 0.0
code = None
codeW = None
codeD = None

# ---------------- MENU ----------------
def menu():
    print("\n--- BANK SYSTEM ---")
    print("1. Create account")
    print("2. Deposit money")
    print("3. Withdraw money")
    print("4. View account")
    print("5. Exit")

# ---------------- CREATE ACCOUNT ----------------
def create_account():
    global account_no, balance, code #TO GET GLOBLE VARIABLES

    name = input("Enter your full name: ")
    age = int(input("Enter your age: "))
    nic = input("Enter your NIC number: ")
    birth = input("Enter birth date (YYYYMMDD): ")

    # generate verification code
    code = random.randint(100000, 999999)
    print("Verification code:", code)

    while True:
        verify = int(input("Enter verification code: "))
        if verify == code:
            print("Account successfully created!")
            break
        else:
            print("Wrong code, try again.")

    # generate account number
    account_no = nic[:4] + birth[-4:] + nic[-2:]
    balance = 0.0

    print("Account Number:", account_no)
    print("Balance:", balance)

# ---------------- DEPOSIT ----------------
def deposit_money():
    global balance, code

    if account_no is None:
        print("No account found!")
        return

    amount = float(input("Enter deposit amount: "))
    codeD = random.randint(100000, 999999)
    print("Verification code:", codeD)
    while True:
        verify = int(input("Enter verification code: "))
        if verify == codeD:
            balance += amount
            print("Deposit successful!")
            break
        else:
            print("Wrong code")

    print("New Balance:", balance)

# ---------------- WITHDRAW ----------------
def withdraw_money():
    global balance, code

    if account_no is None:
        print("No account found!")
        return

    amount = float(input("Enter withdraw amount: "))

    if amount > balance:
        print("Insufficient balance!")
        return
    codeW = random.randint(100000, 999999)
    print("Verification code:", codeW)
    while True:
        verify = int(input("Enter verification code: "))
        if verify == codeW:
            balance -= amount
            print("Withdraw successful!")
            break
        else:
            print("Wrong code")

    print("New Balance:", balance)

# ---------------- VIEW ----------------
def view_account():
    if account_no is None:
        print("No account created yet.")
    else:
        print("Account Number:", account_no)
        print("Balance:", balance)

# ---------------- MAIN LOOP ----------------
while True:
    menu()
    choice = input("Select one: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit_money()
    elif choice == "3":
        withdraw_money()
    elif choice == "4":
        view_account()
    elif choice == "5":
        print("Exiting system...")
        break
    else:
        print("Invalid choice!")