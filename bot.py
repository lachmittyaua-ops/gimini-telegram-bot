import logging
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import google.generativeai as genai
import asyncio

# Токены и ключи вставлены
TELEGRAM_TOKEN = "8881672534:AAHVTMxC_BNA3UbxZn89TxGnYlfOsWfDP1Y"
GOOGLE_API_KEY = "AIzaSyAb2gXYTdGnihF3RSgng1B748TW-sH1di8"

# Настройка Gemini
genai.configure(api_key=GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-1.5-flash')

# Настройка бота
bot = Bot(token=TELEGRAM_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer("Привет! Я готов к работе. Напиши мне что-нибудь.")

@dp.message()
async def handle_message(message: types.Message):
    # Отправляем текст в Gemini
    response = model.generate_content(message.text)
    await message.answer(response.text)

async def main():
    await dp.start_polling(bot)

if __name__== "__main__":
    asyncio.run(main())
