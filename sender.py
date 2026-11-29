import os
import json
import random
import telebot
import base64
import requests

TOKEN = os.environ.get('TOKEN')
CHANNEL_ID = os.environ.get('CHANNEL_ID')
YOUR_USER_ID = os.environ.get('YOUR_USER_ID')
GITHUB_TOKEN = os.environ.get('GITHUB_TOKEN')
REPO = os.environ.get('REPO')

bot = telebot.TeleBot(TOKEN)

def main():
    with open('cats.json', 'r') as f:
        cats = json.load(f)

    if not cats:
        print("Список пуст.")
        return

    cat_id = random.choice(cats)
    
    try:
        bot.send_photo(CHANNEL_ID, cat_id)
        print("Котик отправлен!")
        
        cats.remove(cat_id)
        
        with open('cats.json', 'w') as f:
            json.dump(cats, f, indent=2)
            
        remaining = len(cats)
        if remaining == 0:
            bot.send_message(YOUR_USER_ID, "🚨 Котики закончились!")
        elif remaining <= 3:
            bot.send_message(YOUR_USER_ID, f"⚠️ Осталось всего: {remaining}.")
            
    except Exception as e:
        print(f"Ошибка: {e}")
        return

    # Сохраняем изменения на GitHub
    url = f"https://api.github.com/repos/{REPO}/contents/cats.json"
    headers = {"Authorization": f"token {GITHUB_TOKEN}"}
    r = requests.get(url, headers=headers)
    sha = r.json().get('sha') if r.status_code == 200 else None
    
    content = base64.b64encode(open('cats.json', 'rb').read()).decode()
    data = {
        "message": "Send cat",
        "content": content,
        "branch": "main"
    }
    if sha:
        data["sha"] = sha
    requests.put(url, headers=headers, json=data)

if __name__ == '__main__':
    main()
