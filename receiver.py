import os
import json
import telebot

TOKEN = os.environ.get('TOKEN')
YOUR_USER_ID = os.environ.get('YOUR_USER_ID')
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
REPO = os.environ.get('REPO') # Например: "snick34/snick-bot"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    file_id = message.photo[-1].file_id
    
    # Читаем текущий список
    with open('cats.json', 'r') as f:
        cats = json.load(f)
    
    cats.append(file_id)
    
    # Сохраняем
    with open('cats.json', 'w') as f:
        json.dump(cats, f, indent=2)
        
    bot.reply_to(message, f"Котик сохранён! Всего в очереди: {len(cats)}.")

    # Отправляем обновленный файл на GitHub
    import requests
    url = f"https://api.github.com/repos/{REPO}/contents/cats.json"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    
    # Получаем SHA текущего файла
    r = requests.get(url, headers=headers)
    sha = r.json().get('sha') if r.status_code == 200 else None
    
    import base64
    content = base64.b64encode(open('cats.json', 'rb').read()).decode()
    
    data = {
        "message": "Add new cat",
        "content": content,
        "branch": "main"
    }
    if sha:
        data["sha"] = sha
        
    requests.put(url, headers=headers, json=data)
    bot.reply_to(message, "✅ Список обновлен на GitHub!")

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Привет! Кидай мне фото котиков, я буду их запоминать.")

if __name__ == '__main__':
    bot.polling(non_stop=True)
