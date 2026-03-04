from flask import Flask, request
import requests
import os
from dotenv import load_dotenv

load_dotenv()
app = Flask(__name__)

BOT_TOKEN = os.environ.get('BOT_TOKEN')
TELEGRAM_API = f"https://api.telegram.org/bot{BOT_TOKEN}"

@app.route('/')
def index():
    return "Bot is running!"

@app.route('/webhook', methods=['POST'])
def webhook():
    update = request.get_json()
    
    if 'message' in update:
        chat_id = update['message']['chat']['id']
        text = update['message'].get('text', '')
        user = update['message']['from'].get('first_name', 'Anonymous')
        
        print(f"Message from {user}: {text}")
        
        # Простая логика ответа
        if text == '/start':
            send_message(chat_id, f"Привет, {user}! Я работаю на Railway 🚀")
        else:
            send_message(chat_id, f"Ты написал: {text}")
    
    return {"ok": True}, 200

def send_message(chat_id, text):
    url = f"{TELEGRAM_API}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    requests.post(url, json=data)

if __name__ == '__main__':
    # Railway автоматически задает PORT
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)