import calculator
import random
import datetime
print(calculator.add(2,3))
print(random.random())
print(random.randint(1,5))
print(datetime.datetime.now())
# MAP:
nums=[1,2,3,4]
def square(n):
    return n*n
# map(function,list)
res=map(square,nums)
print(list(res))

# FILTER:
numss=[1,2,3,44,5,6]
def even(n):
    return n%2==0
result=filter(even,numss)
print(list(result))

# REDUCE:
from functools import reduce
# reduce(function, iterable)
numsss=[2,3,4]
def add(n,m):
    return n+m
final=reduce(add,numsss)
print(final)


# num=[1,6,44,5]
# def sq(n):
#     n*n
# res=map(sq,num)
# print(list(res))