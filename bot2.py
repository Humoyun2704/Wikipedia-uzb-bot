import asyncio
from aiogram import Bot, Dispatcher, Router, types
from aiogram.filters import Command
from aiogram.types import Message
import wikipedia

TOKEN = "7506970929:AAH4fWDWQrtfbjd0-6o3bT21SSX9b0on7oM"

bot = Bot(token=TOKEN)
dp = Dispatcher()
router = Router()


wikipedia.set_lang('uz')    
# /start komandasi
@router.message(Command("start"))
async def start_command(message: Message):
    await message.answer("Salom! Men Wikipedia uzb botiman. Buyruqlar ro‘yxati uchun /help ni bosing.")

# # /help komandasi
@router.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Mavjud buyruqlar:\n/start - Botni ishga tushirish\n/help - Yordam")

#  kiritilgan matinni o'ziga qaytarish
@router.message()
async def sendWiki(message: Message):
    # await message.answer(f"Siz \n {message.text} \n deb yozdingiz!")
    try:
        respond = wikipedia.summary(message.text)
        await message.answer(respond)
    except:
        await message.answer("Bu mavzuga oid maqola topilmadi!") 

# Routerni Dispatcherga qo‘shish
dp.include_router(router)

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())