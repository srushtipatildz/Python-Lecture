import asyncio
# q1
async def greet():
    print("hello")
    await asyncio.sleep(2)
    print("welcome to python")
asyncio.run(greet()) 
# q2
async def print_num():
    for i in range(1,6):
        print(i)
        await asyncio.sleep(2)

asyncio.run(print_num())