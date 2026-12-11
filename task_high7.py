import asyncio


async def task(name, seconds):
    print(f"Задача {name} началась")

    await asyncio.sleep(seconds)

    print(f"Задача {name} завершилась")


async def main():
    await asyncio.gather(
        task("Первая", 3),
        task("Вторая", 2),
        task("Третья", 1)
    )

    print("Все задачи выполнены")


asyncio.run(main())