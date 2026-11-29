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

try:
    age=int(input("Enter Age:"))

    if age<18:
        raise ValueError 
except:
    print("Inappropriate age")
else:
    print("eligible")


