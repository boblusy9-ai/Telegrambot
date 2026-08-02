import os
import telebot

TOKEN = os.environ.get('BOT_TOKEN')
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, "Сайн байна уу? Би таны шинэ Telegram чатбот байна.")

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, f"Таны мессеж: {message.text}")

if __name__ == '__main__':
    bot.infinity_polling()
