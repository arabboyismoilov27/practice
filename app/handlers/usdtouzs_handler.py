from aiogram import Router, F
from aiogram.types import Message

router = Router()


@router.message(F.text.startswith("/usdtouzs"))
async def handle_usdtouzs(message: Message):
    usd = int(message.text.split(' ')[1])
    uzs = 11998.00 * usd
    await message.answer(text=f"{usd} USD = {uzs} UZS")
