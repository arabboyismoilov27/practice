from aiogram.filters import Command
from datetime import datetime
from aiogram.types import Message
from aiogram import Router

router = Router()
@router.message(Command("time"))
async def time_handler(message: Message):
    now = datetime.now().strftime("%H:%M:%S")
    await message.answer(f"Hozirgi vaqt: {now}")