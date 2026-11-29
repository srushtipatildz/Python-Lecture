# try:
#     number=int(input("Enter a number"))
#     res=100/number
#     print("Result",res)
# except ValueError:
#     print("invalid input")
# except ZeroDivisionError:
#     print("cannot divide by zero")
# finally:
#     print("calculation completed")

# Q2:

# try:
#     age=int(input("Enter Age:"))

#     if age<18:
#         raise ValueError 
# except:
#     print("Inappropriate age")
# else:
#     print("eligible")

# Q3:
# class InsuffBalance(Exception):
#     pass

# balance=200
# withdrawl=7000

# try:
#     if withdrawl>balance:
#         raise InsuffBalance("Insuff balance")
#     balance=balance-withdrawl
#     print("remaining balance:",balance)
# except InsuffBalance as e:
#     print("transaction failed",e)

# finally:
#     print("byyeeee")
# marks wala program:
try:
    marks=int(input("Enter marks"))
    if marks>100 or marks<=0:
        raise ValueError
    else:
        print("Marks",marks)
except:
    print("Invalid marks")
