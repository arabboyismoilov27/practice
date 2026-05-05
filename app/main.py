from app.bot import tg_bot
from app.dispatcher import dp
import asyncio

from app.handlers.usdtouzs_handler import router as usdtouzs_router

dp.include_router(usdtouzs_router)


async def main():
    print("bot started ...")
    await dp.start_polling(tg_bot)


if __name__ == "__main__":
    asyncio.run(main())
