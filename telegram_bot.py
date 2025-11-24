import requests
from telebot import TeleBot, types
import random

BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"  # Замени на свой токен
API_URL = "http://127.0.0.1:8000/cats/"

bot = TeleBot(BOT_TOKEN)


# ===== KITTYGRAM ФУНКЦИИ =====
@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('🐱 Все котики'))
    markup.add(types.KeyboardButton('➕ Добавить котика'))
    markup.add(types.KeyboardButton('🐱 Получить котика'))  # Новая кнопка!
    markup.add(types.KeyboardButton('ℹ️ Помощь'))

    bot.send_message(
        message.chat.id,
        "🐾 Добро пожаловать в Kittygram Bot!\n"
        "Управляй котиками и получай картинки!",
        reply_markup=markup
    )


@bot.message_handler(func=lambda message: message.text == '🐱 Все котики')
def show_all_cats(message):
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            cats = response.json()
            if cats:
                text = "📋 Ваши котики:\n\n"
                for cat in cats:
                    text += f"🐱 {cat['name']}\n"
                    text += f"   Цвет: {cat['color']}\n"
                    text += f"   Год: {cat['birth_year']}\n\n"
                bot.send_message(message.chat.id, text)
            else:
                bot.send_message(message.chat.id, "😿 Пока нет котиков")
        else:
            bot.send_message(message.chat.id, "❌ Ошибка сервера")
    except:
        bot.send_message(message.chat.id, "❌ Не могу подключиться к Kittygram")


@bot.message_handler(func=lambda message: message.text == '➕ Добавить котика')
def add_cat_prompt(message):
    msg = bot.send_message(
        message.chat.id,
        "Введите данные котика в формате:\n"
        "`Имя Цвет Год`\n\n"
        "Пример: `Барсик Серый 2020`",
        parse_mode='Markdown'
    )
    bot.register_next_step_handler(msg, process_cat)


def process_cat(message):
    try:
        parts = message.text.split()
        if len(parts) != 3:
            bot.send_message(message.chat.id, "❌ Нужно 3 параметра: Имя Цвет Год")
            return

        name, color, year = parts
        cat_data = {
            "name": name,
            "color": color,
            "birth_year": int(year)
        }

        response = requests.post(API_URL, json=cat_data)

        if response.status_code == 201:
            bot.send_message(message.chat.id, f"✅ Котик {name} добавлен!")
        else:
            error = response.json()
            bot.send_message(message.chat.id, f"❌ Ошибка: {error}")

    except ValueError:
        bot.send_message(message.chat.id, "❌ Год должен быть числом!")
    except Exception as e:
        bot.send_message(message.chat.id, f"❌ Ошибка: {e}")


# ===== КАРТИНКИ КОТИКОВ =====
@bot.message_handler(commands=['cat'])
@bot.message_handler(func=lambda message: message.text == '🐱 Получить котика')
def send_cat_photo(message):
    """Отправляет случайного котика"""
    cat_urls = [
        "https://cataas.com/cat",
        "https://cataas.com/cat/gif",
        "https://placekitten.com/400/300",
        "https://placekitten.com/500/400",
        "https://cataas.com/cat/says/Hello%20Kitty!",
    ]

    try:
        cat_url = random.choice(cat_urls)

        # Показываем что загружаем
        bot.send_chat_action(message.chat.id, 'upload_photo')

        # Отправляем фото
        if cat_url.endswith('.gif'):
            bot.send_animation(message.chat.id, cat_url, caption="Вот гифка с котиком! 🐱")
        else:
            bot.send_photo(message.chat.id, cat_url, caption="Вот котик! 🐱")

    except Exception as e:
        bot.reply_to(message, f"Котик сбежал! 😿 Ошибка: {e}")


# ===== КОМАНДА HELP =====
@bot.message_handler(commands=['help'])
@bot.message_handler(func=lambda message: message.text == 'ℹ️ Помощь')
def help_command(message):
    help_text = (
        "📖 **Доступные команды:**\n\n"
        "• 🐱 Все котики - показать всех котиков\n"
        "• ➕ Добавить котика - создать нового котика\n"
        "• 🐱 Получить котика - получить картинку котика\n"
        "• /cat - тоже получить картинку котика\n"
        "• /start - перезапустить бота\n"
        "• /help - эта справка\n\n"
        "**Управление:**\n"
        "Добавляй котиков в базу и получай случайные картинки!"
    )
    bot.send_message(message.chat.id, help_text, parse_mode='Markdown')


# ===== ОБРАБОТКА ТЕКСТА =====
@bot.message_handler(content_types=['text'])
def handle_other_text(message):
    bot.reply_to(
        message,
        "Используй кнопки или команды:\n"
        "/start - меню\n"
        "/cat - котик\n"
        "/help - справка"
    )


if __name__ == "__main__":
    print("🐱 Универсальный Kittygram Bot запущен!")
    print("Функции: Управление котиками + Картинки котиков")
    bot.polling()