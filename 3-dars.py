import asyncio
import googletrans as trans
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message

TOKEN = "8237583362:AAEV73uiXJ7nqrbKng8-i1RxbH7anrq9Mno"

dp = Dispatcher()

@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Hello! I'm a bot created with aiogram.")


@dp.message(Command("help"))
async def command_start_handler(message: Message) -> None:
    await message.answer("bu bot tajriba uchun yaratildi")
import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import Message
from googletrans import Translator

TOKEN = '8791160751:AAFAxS-vflirjyAzgIdVay1jEdICSRfv3_E'

dp = Dispatcher()
translator = Translator()

@dp.message(Command("translate"))
async def command_start_handler(message: Message) -> None:
    await message.answer("Salom! Matn yuboring, O'zbek tiliga tarjima qilaman.")

@dp.message(F.text)
async def translate_text(message: Message):
    translated = await translator.translate(message.text, dest='uz')
    await message.reply(translated.text)

async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass








async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())


