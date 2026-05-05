from aiogram import Dispatcher
from app.handlers.start_handler import router as start_router


dp = Dispatcher()

dp.include_router(start_router)