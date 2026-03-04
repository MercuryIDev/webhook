import requests
import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.environ.get('BOT_TOKEN')
WEBHOOK_URL = os.environ.get('WEBHOOK_URL')

if not BOT_TOKEN:
    print("BOT_TOKEN не найден")
    exit()

# Проверка токена
print("Проверка токена...")
test = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getMe")
print(test.json())
print()

# Установка вебхука
if test.json().get('ok') and WEBHOOK_URL:
    print("Установка вебхука...")
    response = requests.get(
        f"https://api.telegram.org/bot{BOT_TOKEN}/setWebhook",
        params={"url": WEBHOOK_URL}
    )
    print(response.json())
    print()
    
    print("Проверка вебхука...")
    info = requests.get(f"https://api.telegram.org/bot{BOT_TOKEN}/getWebhookInfo")
    print(info.json())