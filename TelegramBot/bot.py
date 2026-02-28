import telebot
from telebot import types
import random

TOKEN = "8770142853:AAF4MzjvVsOlhBSCp_2YpVGPE8rjXdANov4"

bot = telebot.TeleBot(TOKEN)

tips_files = {
    "Бесплатный совет": "harmful_tips.txt",  # Вредные советы
    "Платный совет": "useful_tips.txt"       # Полезные советы
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn_free = types.KeyboardButton("Бесплатный совет")
    btn_paid = types.KeyboardButton("Платный совет")
    markup.add(btn_free, btn_paid)
    bot.send_message(message.chat.id, "Привет! Выберите тип совета:", reply_markup=markup)


@bot.message_handler(func=lambda message: True)
def send_tip(message):
    if message.text in tips_files:
        filename = tips_files[message.text]
        try:
            with open(filename, "r", encoding="utf-8") as f:
                tips = f.readlines()
            tip = random.choice(tips).strip() 
            bot.send_message(message.chat.id, tip)
        except FileNotFoundError:
            bot.send_message(message.chat.id, f"Файл {filename} не найден!")
    else:
        bot.send_message(message.chat.id, "Пожалуйста, используйте кнопки.")

bot.polling(none_stop=True)