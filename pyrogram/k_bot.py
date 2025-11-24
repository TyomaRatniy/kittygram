import requests
from telebot import TeleBot, types

BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"
API_URL = "http://127.0.0.1:8000/cats/"

bot = TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(types.KeyboardButton('🐱 Все котики'))
    markup.add(types.KeyboardButton('➕ Добавить котика'))
    markup.add(types.KeyboardButton('ℹ️ Помощь'))

    bot.send_message(
        message.chat.id,
        "🐾 Добро пожаловать в Kittygram Bot!\n"
        "Управляй котиками через Telegram!",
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


@bot.message_handler(func=lambda message: message.text == 'ℹ️ Помощь')
def help_command(message):
    bot.send_message(
        message.chat.id,
        "📖 Команды:\n"
        "• 🐱 Все котики - показать всех\n"
        "• ➕ Добавить котика - создать нового\n"
        "• /start - перезапустить бота"
    )


if __name__ == "__main__":
    print("🐱 Kittygram Bot запущен...")
    bot.polling()