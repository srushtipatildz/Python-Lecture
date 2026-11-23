#Palindrome:
# n="srushti"
# if str(n)==str(n)[::-1]:
#     print("Palindrome")
# else:
#     print("not a palindrome")

#armstrong:
# n=153
# s=0
# for d in str(n):
#     s+=int(d)**3
# if s==n:
#     print("Armstrong")
# else:
#     print("Not Armstrong")

#FABONACCI
# a=0
# b=1
# for i in range(6):
#  print(a, end=" ")
#  a, b = b, a + b

n=5
fact=1
for i in range(1,n+1):
    fact=fact*i
print(fact)