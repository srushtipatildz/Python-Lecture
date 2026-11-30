import asyncio
# # q1
async def greet():
    print("hello")
    await asyncio.sleep(2)
    print("welcome to python")
asyncio.run(greet()) 
# # q2
async def print_num():
    for i in range(1,6):
        print(i)
        await asyncio.sleep(2)

asyncio.run(print_num())

# q3:
async def print_range():
    for i in range(5,0,-1):
        print(i)
        await asyncio.sleep(1)
    print("time up")
asyncio.run(print_range())

# Q4:
async def names(name):
    await asyncio.sleep(2)
    print("welcome",name)

asyncio.run(names("srushh"))
asyncio.run(names("rahull"))

# Q5:
async def square(n):
    await asyncio.sleep(2)
    return n*n

result=asyncio.run(square(4))
print(result)

# Q.6 Create an asynchronous function cube(n)
#  that returns the cube of a number after waiting for 2 seconds.
# Test the function with at least three different numbers.

async def cube(n):
    await asyncio.sleep(2)
    return (n*n*n)
async def main():
    result=await asyncio.gather(cube(2),cube(3),cube(4))
    print(result)
asyncio.run(main())

# # Create an asynchronous function add(a, b) 
# # that waits for 1 second and returns the sum of two numbers.
# # Call the function and print the result.
async def addition(a,b):
    await asyncio.sleep(1)
    return (a+b)
res=asyncio.run(addition(2,5))
print(res)

# # Q8:
async def even_odd(a):
    await asyncio.sleep(1)
    if(a%2==0):
        print("even num")
    else:
        print("odd")

asyncio.run(even_odd(4))

# Q9:
async def msg1():
    await asyncio.sleep(2)
    print("message 1")
async def msg2():
    await asyncio.sleep(2)
    print("message 2")
async def main():
    await asyncio.gather(msg1(),msg2())
asyncio.run(main())