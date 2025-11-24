from telebot import TeleBot, types

BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"

bot = TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start_command(message):
    # Создаем клавиатуру
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button_newcat = types.KeyboardButton('/newcat')
    button_start = types.KeyboardButton('/start')
    keyboard.add(button_newcat, button_start)

    bot.send_message(
        message.chat.id,
        "Привет! Выбери команду:",
        reply_markup=keyboard
    )


@bot.message_handler(commands=['newcat'])
def new_cat(message):
    bot.reply_to(message, "Функция newcat вызвана!")


@bot.message_handler(content_types=['text'])
def handle_text(message):
    bot.reply_to(message, f"Вы сказали: {message.text}")


if __name__ == "__main__":
    print("Бот B2 запущен...")
    bot.polling()