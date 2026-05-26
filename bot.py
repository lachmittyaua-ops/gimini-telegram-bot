import os
import logging
from dotenv import load_dotenv

import telebot
from google import genai
from google.genai import types

load_dotenv()

# ====================== НАСТРОЙКИ ======================
BOT_TOKEN = os.getenv("8881672534:AAHVTMxC_BNA3UbxZn89TxGnYlfOsWfDP1Y")
GEMINI_API_KEY = os.getenv("AIzaSyAlyztx1bGoD5JUPwXFJC_KL2lwDZXGSsw")   # ← можно также GOOGLE_API_KEY

# =====================================================

logging.basicConfig(level=logging.INFO)

# Инициализация Gemini (новый способ)
client = genai.Client(api_key=GEMINI_API_KEY)

# Настройки безопасности (чтобы не блокировал ответы)
safety_settings = [
    types.SafetySetting(
        category=types.HarmCategory.HARM_CATEGORY_HARASSMENT,
        threshold=types.HarmBlockThreshold.BLOCK_NONE
    ),
    types.SafetySetting(
        category=types.HarmCategory.HARM_CATEGORY_HATE_SPEECH,
        threshold=types.HarmBlockThreshold.BLOCK_NONE
    ),
    types.SafetySetting(
        category=types.HarmCategory.HARM_CATEGORY_SEXUALLY_EXPLICIT,
        threshold=types.HarmBlockThreshold.BLOCK_NONE
    ),
    types.SafetySetting(
        category=types.HarmCategory.HARM_CATEGORY_DANGEROUS_CONTENT,
        threshold=types.HarmBlockThreshold.BLOCK_NONE
    ),
]

# Инициализация Telegram бота
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Я готов к работе. Напиши мне что-нибудь.")

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash-exp",          # или gemini-2.5-flash / gemini-1.5-pro
            contents=message.text,
            config=types.GenerateContentConfig(
                safety_settings=safety_settings,
                temperature=0.7,
            )
        )
        bot.reply_to(message, response.text)
        
    except Exception as e:
        logging.error(f"Error: {e}")
        bot.reply_to(message, "Извини, произошла ошибка при обработке запроса.")

if name == "main":
    print("Бот запущен...")
    bot.infinity_polling()
