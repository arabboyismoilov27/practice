from aiogram import Dispatcher
from app.handlers.start_handler import router as start_router
from app.handlers.time_handler import router as time_router


dp = Dispatcher()
dp.include_router(time_router)
dp.include_router(start_router)