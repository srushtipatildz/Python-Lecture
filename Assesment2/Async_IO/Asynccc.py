import asyncio
async def greet():
    print("helloo")
    await asyncio.sleep(2)
    print("byee!!")

async def greet2():
    print("helloo2")
    await asyncio.sleep(1)
    print("byee2!!")

async def main():
    await asyncio.gather(greet(),greet2())

asyncio.run(main())








# async def demo():
#     print("im demo")
#     await asyncio.sleep(2)
#     print('demo ended')

# async def demo2():
#     print("im demo2")
#     await asyncio.sleep(2)
#     print('demo ended2')
# async def main():
#     await asyncio.gather(demo(),demo2())
# asyncio.run(main())