from app.bot import tg_bot
from app.dispatcher import dp
import asyncio


async def main():
    print("bot started ...")
    await dp.start_polling(tg_bot)
    

if __name__ == "__main__":
    asyncio.run(main())

