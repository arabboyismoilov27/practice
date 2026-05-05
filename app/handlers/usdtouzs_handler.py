from aiogram import Router, F
from aiogram.types import Message

router = Router()

ONEUSD = 11998.00


@router.message(F.text.startswith("/usdtouzs"))
async def handle_usdtouzs(message: Message):
    usd = float(message.text.split(' ')[1])
    uzs = ONEUSD * usd
    await message.answer(text=f"{usd} USD = {uzs} UZS")
