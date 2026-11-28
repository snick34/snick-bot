import os
import telebot
import random
import threading
import time
from flask import Flask

TOKEN = '9040481153:AAFYxYsMq9wg5TUZx-1wxz_suRG_E0R-I3w'
CHANNEL_ID = '-1005831796727'
YOUR_USER_ID = '1555294253' 
CATS_DIR = 'cats'
INTERVAL = 43200 # 12 часов

bot = telebot.TeleBot(TOKEN)
os.makedirs(CATS_DIR, exist_ok=True)

app = Flask(__name__)

@app.route('/')
def home():
    return "Bot is alive!"

def run_web_server():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 10000)))

def send_and_delete_cat():
    files = os.listdir(CATS_DIR)
    if not files:
        bot.send_message(YOUR_USER_ID, "🚨 Папка с котиками пуста! Срочно кидай новые фото!")
        return

    random_cat = random.choice(files)
    file_path = os.path.join(CATS_DIR, random_cat)
    
    try:
        with open(file_path, 'rb') as photo:
            bot.send_photo(CHANNEL_ID, photo)
        os.remove(file_path)
        remaining = len(files) - 1
        if remaining == 0:
            bot.send_message(YOUR_USER_ID, "🚨 Котики закончились! Кидай еще!")
        elif remaining <= 3:
            bot.send_message(YOUR_USER_ID, f"⚠️ Котики заканчиваются! Осталось всего: {remaining}.")
    except Exception as e:
        print(f"Ошибка: {e}")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_info = bot.get_file(message.photo[-1].file_id)
    downloaded_file = bot.download_file(file_info.file_path)
    filename = f"{CATS_DIR}/{message.message_id}.jpg"
    with open(filename, 'wb') as new_file:
        new_file.write(downloaded_file)
    count = len(os.listdir(CATS_DIR))
    bot.reply_to(message, f"Котик сохранён! В копилке: {count} шт.")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Кидай мне фото котиков, я буду отправлять их в канал и удалять.")

def scheduler():
    while True:
        time.sleep(INTERVAL)
        send_and_delete_cat()

if __name__ == '__main__':
    threading.Thread(target=scheduler, daemon=True).start()
    threading.Thread(target=run_web_server, daemon=True).start()
    bot.polling(non_stop=True)
