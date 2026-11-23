# try:
#     num=int(input("Enter a number"))
#     result=100/num
# except(ValueError,ZeroDivisionError):
#     print("Invalid Operation")

#2:

balance =10000
try:
    amount=int(input("Enter Withdrawal Amount"))

    if amount<=0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise Exception("Insufficient Balance")
    balance -= amount
    print("Withdrawal Successful")
    print("Remaining Balance:",balance-amount)
except ValueError as e:
    print(e)
    print("Balance insufficient")

#password generator:
def password():
    try:
        p = input("Enter password: ")

        if p.isalpha():
            print("Valid Password")
        else:
            print("Invalid Password! Only characters allowed.")

    except Exception as e:
        print("Error:", e)

password() 

    