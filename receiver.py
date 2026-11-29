import os
import json
import telebot
from flask import Flask
import threading

TOKEN = os.environ.get('TOKEN')
YOUR_USER_ID = os.environ.get('YOUR_USER_ID')
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
REPO = os.environ.get('REPO')

bot = telebot.TeleBot(TOKEN)
app = Flask(__name__)

# Этот маршрут нужен, чтобы Render видел открытый порт
@app.route('/')
def home():
    return "Bot is alive!"

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # ... (твой код обработки фото, который мы писали раньше) ...
    pass

if __name__ == '__main__':
    # Запускаем Flask в отдельном потоке
    port = int(os.environ.get('PORT', 10000))
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=port), daemon=True).start()
    # Запускаем бота
    bot.polling(non_stop=True)
