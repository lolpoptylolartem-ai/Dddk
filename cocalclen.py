import json
import urllib.request
import time
import os

TOKEN = "8558033954:AAHJ4iFtLyr09hhKjyg0sulPg4gE2Z_3bEA"
ADMIN = "@zxdATAKI"
ADMIN_ID = "7198919693"  # Ваш ID в Telegram (цифры)
REVIEWS_FILE = "reviews.json"
USERS_FILE = "users.json"

# Загружаем отзывы из файла
if os.path.exists(REVIEWS_FILE):
    with open(REVIEWS_FILE, 'r', encoding='utf-8') as f:
        reviews = json.load(f)
else:
    reviews = []

# Загружаем список пользователей
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, 'r', encoding='utf-8') as f:
        users_data = json.load(f)
        users_count = users_data.get("count", 0)
        users_list = users_data.get("users", [])
else:
    users_count = 0
    users_list = []

# Временное хранилище ожидающих отзывов
waiting_reviews = {}

def save_reviews():
    with open(REVIEWS_FILE, 'w', encoding='utf-8') as f:
        json.dump(reviews, f, ensure_ascii=False, indent=2)

def save_users():
    users_data = {
        "count": users_count,
        "users": users_list
    }
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users_data, f, ensure_ascii=False, indent=2)

def add_user(user_id, username):
    global users_count, users_list
    # Проверяем, новый ли пользователь
    if user_id not in users_list:
        users_list.append(user_id)
        users_count += 1
        save_users()

def send(chat, text, kb=None):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {"chat_id": chat, "text": text}
    if kb:
        data["reply_markup"] = kb
    req = urllib.request.Request(url)
    req.add_header('Content-Type', 'application/json')
    req.data = json.dumps(data).encode()
    urllib.request.urlopen(req)

def main_kb():
    return {"inline_keyboard": [[
        {"text": "📱 Telegram", "callback_data": "tg"},
        {"text": "📺 TikTok", "callback_data": "tt"}
    ],[
        {"text": "💼 Другие услуги", "callback_data": "other"},
        {"text": "📁 Папки с чатами", "callback_data": "folders"}
    ],[
        {"text": "💳 Оформление карт", "callback_data": "cards"},
        {"text": "💵 ЗАРАБОТОК", "callback_data": "job"}
    ],[
        {"text": "⭐️ Отзывы", "callback_data": "show_reviews"},
        {"text": "✍️ Оставить отзыв", "callback_data": "create_review"}
    ]]}

def service_kb():
    return {"inline_keyboard": [[
        {"text": "Telegram", "callback_data": "rev_tg"},
        {"text": "TikTok", "callback_data": "rev_tt"},
        {"text": "Другие услуги", "callback_data": "rev_other"}
    ],[
        {"text": "Папки с чатами", "callback_data": "rev_folders"}
    ]]}

def admin_kb():
    return {"inline_keyboard": [[
        {"text": "📊 Статистика", "callback_data": "stats"},
        {"text": "📋 Все отзывы", "callback_data": "all_reviews"}
    ],[
        {"text": "👤 Количество пользователей", "callback_data": "users_count"}
    ]]}

def handle_callback(chat, data, user_id, username):
    
    if data == "tg":
        text = f"""✈️ НАКРУТКА ТЕЛЕГРАМ:
        
📱 Подписчики:
Боты: 100-30₽ | 500-50₽ | 1к-100₽
Русские: 100-79₽ | 1к-429₽ | 5к-1119₽
Премиум: 100-209₽ | 1к-559₽ | 3к-1200₽

👀 Просмотры:
100-30₽ | 1000-50₽ | 3000-150₽

💬 Для заказа пишите: {ADMIN}"""
        send(chat, text)
        
    elif data == "tt":
        text = f"""📱 НАКРУТКА TIKTOK:
        
🔥 Подписчики:
100-50₽ | 500-120₽ | 1000-240₽

⚡️ Лайки:
100-30₽ | 500-90₽ | 1000-130₽

👀 Просмотры:
100-30₽ | 1000-60₽ | 3000-180₽

💬 Для заказа пишите: {ADMIN}"""
        send(chat, text)
        
    elif data == "other":
        text = f"""💼 ДРУГИЕ УСЛУГИ:
        
📌 Сигны на заказ - 50₽/25⭐️

🌐 Сайт с аккаунтами - 70₽
F.A.Q: Там вы можете купить очень дёшево аккаунт telegram. От 10₽

🇺🇸 Продам аккаунты США +1 (новорег) - 80₽

💬 Для заказа пишите: {ADMIN}"""
        send(chat, text)
        
    elif data == "folders":
        text = f"""📁 ПАПКИ С ЧАТАМИ - 69₽

📁 ЛЮБАЯ ТЕМАТИКА 📁

🎁 При покупке вы получаете 3 папки 

🚀 БОЛЬШОЕ КОЛИЧЕСТВО ЧАТОВ

💬 Для заказа пишите: {ADMIN}"""
        send(chat, text)
        
    elif data == "cards":
        text = f"""🔤🔤🔤🔤🔤🔤🔤🔤

🗣 ПЛАЧУ ЗА ОФОРМЛЕНИЕ ДЕБЕТОВЫХ КАРТ
ПО МОЕЙ РЕФЕРАЛЬНОЙ ССЫЛКЕ

💸💸💸💸💸💸

💳 Ozon Банк (14+) - 750₽
🏦 Т-Банк (14+) - 1000₽
🏦 Альфа Банк (14+) - 500₽

📱 Связь: {ADMIN}"""
        send(chat, text)
        
    elif data == "job":
        text = f"""❗ТРЕБУЮТСЯ ПОМОЩНИКИ❗

📃 Мне нужны помощники, которые будут отвечать клиентам готовым текстом, текст дам вам я.

💵 З/п в день 600 - 3000₽
💬 Пишите сюда: {ADMIN}"""
        send(chat, text)
        
    elif data == "show_reviews":
        if reviews:
            # Показываем последние 10 отзывов
            recent_reviews = reviews[-10:]  # Последние 10 отзывов
            text = "⭐️ ПОСЛЕДНИЕ ОТЗЫВЫ:\n\n"
            for i, rev in enumerate(recent_reviews, 1):
                text += f"{len(reviews)-10+i if len(reviews) > 10 else i}. @{rev.get('username', 'Пользователь')}:\n"
                text += f"   {rev.get('text', '')}\n"
                text += f"   Услуга: {rev.get('service', 'Неизвестно')}\n"
                text += f"   Дата: {rev.get('date', '')}\n\n"
        else:
            text = "Пока нет отзывов. Будьте первым!"
        send(chat, text)
        
    elif data == "create_review":
        send(chat, "Выберите услугу, по которой хотите оставить отзыв:", service_kb())
        
    # Админские команды
    elif str(user_id) == ADMIN_ID:
        if data == "stats":
            text = f"""📊 СТАТИСТИКА БОТА:

👤 Всего пользователей: {users_count}
⭐️ Всего отзывов: {len(reviews)}

🛒 Услуги:
• Telegram накрутка
• TikTok накрутка
• Другие услуги
• Папки с чатами
• Оформление карт
• Работа помощником

💬 Контакт: {ADMIN}"""
            send(chat, text)
            
        elif data == "all_reviews":
            if reviews:
                text = "📋 ВСЕ ОТЗЫВЫ:\n\n"
                for i, rev in enumerate(reviews, 1):
                    text += f"{i}. @{rev.get('username', 'Пользователь')}:\n"
                    text += f"   {rev.get('text', '')}\n"
                    text += f"   Услуга: {rev.get('service', 'Неизвестно')}\n"
                    text += f"   Дата: {rev.get('date', '')}\n\n"
                # Разделяем если слишком длинный
                if len(text) > 4000:
                    half = len(text) // 2
                    send(chat, text[:half])
                    send(chat, text[half:])
                else:
                    send(chat, text)
            else:
                send(chat, "Пока нет отзывов.")
                
        elif data == "users_count":
            text = f"""👤 СТАТИСТИКА ПОЛЬЗОВАТЕЛЕЙ:

📊 Всего пользователей: {users_count}
📈 Уникальных: {len(users_list)}
⭐️ Отзывов оставлено: {len(reviews)}

💬 Контакт: {ADMIN}"""
            send(chat, text)
    
    elif data.startswith("rev_"):
        service = data.replace("rev_", "")
        service_name = {
            "tg": "Telegram",
            "tt": "TikTok", 
            "other": "Другие услуги",
            "folders": "Папки с чатами"
        }.get(service, "Неизвестно")
        
        # Сохраняем ожидание отзыва
        waiting_reviews[user_id] = {
            "username": username,
            "service": service_name,
            "time": time.time()
        }
        
        send(chat, f"📝 Теперь напишите текст отзыва о услуге '{service_name}':")

offset = 0
while True:
    try:
        url = f"https://api.telegram.org/bot{TOKEN}/getUpdates?offset={offset}"
        data = json.loads(urllib.request.urlopen(url).read())
        
        for upd in data.get("result", []):
            offset = upd["update_id"] + 1
            
            if "callback_query" in upd:
                cb = upd["callback_query"]
                chat = cb["message"]["chat"]["id"]
                user_id = cb["from"]["id"]
                username = cb["from"].get("username", "Пользователь")
                handle_callback(chat, cb["data"], user_id, username)
                
            elif "message" in upd:
                msg = upd["message"]
                chat = msg["chat"]["id"]
                user_id = msg["from"]["id"]
                username = msg["from"].get("username", "Пользователь")
                
                # Добавляем пользователя в статистику
                add_user(user_id, username)
                
                if "text" in msg:
                    txt = msg["text"]
                    
                    # Команда админа
                    if str(user_id) == ADMIN_ID and txt == "/admin":
                        send(chat, "👑 АДМИН ПАНЕЛЬ", admin_kb())
                        continue
                    
                    # Проверяем, ждем ли мы отзыв от этого пользователя
                    if user_id in waiting_reviews:
                        # Пользователь отправляет отзыв
                        review_data = waiting_reviews[user_id]
                        new_review = {
                            "id": len(reviews) + 1,
                            "username": review_data["username"],
                            "service": review_data["service"],
                            "text": txt,
                            "time": time.time(),
                            "date": time.strftime("%d.%m.%Y %H:%M")
                        }
                        reviews.append(new_review)
                        del waiting_reviews[user_id]  # Удаляем ожидание
                        
                        # Сохраняем в файл
                        save_reviews()
                        
                        send(chat, f"✅ Спасибо за отзыв!\n\n@{ADMIN} - успешный заказ! 👍")
                        send(chat, "🛒 ATAKI SHOP\n\n👇 Выберите услугу:", main_kb())
                        
                    elif "/start" in txt:
                        send(chat, "🛒 ATAKI SHOP\n\n👇 Выберите услугу:", main_kb())
                    else:
                        send(chat, f"💬 Для заказа пишите: {ADMIN}")
                        
    except Exception as e:
        print(f"Ошибка: {e}")
        continue