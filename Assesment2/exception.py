class Insufficient_Balance(Exception):
    pass

balance=10000
withdrawl=7000

try:
    if withdrawl>balance:
        raise Insufficient_Balance("insufficient bank balance")

    balance=balance-withdrawl 
    print("withdrawal successful")
    print("remianing balance:",balance)
except Insufficient_Balance as e:
    print("transactoin failed",e)

finally:
    print("Thanks")
