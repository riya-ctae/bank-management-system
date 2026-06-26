names = []
pins = []
bals = []
def createAcc():
    name = input("Enter name: ")
    names.append(name)
    pin = int(input("Enter your pin number: "))
    pins.append(pin)
    bal = float(input("Enter balance to deposit initially: "))
    bals.append(bal)
def deposit():
    name = input("Enter name: ")
    if name in names:
        amount = float(input("Enter amount: "))
        i = names.index(name)
        bals[i] += amount
        print("Money Deposited!!!")
    else:
        print("Account not found!!")
def withdraw():
    name = input("Enter name: ")
    if name in names:
        amount = float(input("Enter amount: "))
        i = names.index(name)
        if amount+1000<=bals[i]:
            bals[i] -= amount
            print("Money Withdrawn successful!!!")
        else:
            print("Insufficient balance!!")
    else:
        print("Account not found!!")
def check_balance():
    name = input("Enter name: ")
    if name in names:
        i = names.index(name)
        print(f"Name is {name} and pin number is: {pins[i]} Balance is {bals[i]}")
    else:
        print("Account not found!!")
def view_accs():
    if len(names) == 0:
        print("No accounts available!!")
    else:
        for i in range(len(names)):
            print(f"Name: {names[i]} and pin number is: {pins[i]} balance: {bals[i]}")
while True:
    print("1 to create account \n2 to deposit money \n3 to withraw money \n4 to check account \n5 to view all accounts \n6 to exit")
    ch = int(input("Enter your choice: "))
    if(ch==1):
        createAcc()
    elif(ch==2):
        deposit()
    elif(ch==3):
        withdraw()
    elif(ch==4):
        check_balance()
    elif(ch==5):
        view_accs()
    elif(ch==6):
        break
    else:
        print("You entered wrong choice!!")