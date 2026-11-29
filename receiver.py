import os
import json
import telebot
import requests
import base64

TOKEN = os.environ.get('TOKEN')
YOUR_USER_ID = os.environ.get('YOUR_USER_ID')
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
REPO = os.environ.get('REPO')

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_id = message.photo[-1].file_id
    
    # Читаем текущий список
    try:
        with open('cats.json', 'r') as f:
            cats = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        cats = []
        
    cats.append(file_id)
    
    with open('cats.json', 'w') as f:
        json.dump(cats, f, indent=2)
        
    bot.reply_to(message, f"Котик сохранён! В очереди: {len(cats)}.")

    # Отправляем обновленный файл на GitHub
    url = f"https://api.github.com/repos/{REPO}/contents/cats.json"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    r = requests.get(url, headers=headers)
    sha = r.json().get('sha') if r.status_code == 200 else None
    
    content = base64.b64encode(open('cats.json', 'rb').read()).decode()
    
    data = {
        "message": "Add new cat",
        "content": content,
        "branch": "main"
    }
    if sha:
        data["sha"] = sha
        
    res = requests.put(url, headers=headers, json=data)
    if res.status_code in [200, 201]:
        bot.reply_to(message, "✅ Сохранено на GitHub!")
    else:
        bot.reply_to(message, f"❌ Ошибка GitHub: {res.status_code}")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Кидай мне фото котиков.")

if __name__ == '__main__':
    print("Бот запущен и ждет фото...")
    bot.polling(non_stop=True)
