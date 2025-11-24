from telebot import TeleBot

BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"

bot = TeleBot(BOT_TOKEN)


@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(message, "Отправь /cat чтобы получить котика!")


@bot.message_handler(commands=['cat'])
def send_cat_photo(message):
    # Ссылки на случайных котиков
    cat_urls = [
        "https://cataas.com/cat",
        "https://placekitten.com/200/300",
        "https://thecatapi.com/api/images/get?format=src&type=jpg"
    ]

    try:
        # Берем первую работающую ссылку
        bot.send_photo(message.chat.id, cat_urls[0], caption="Вот твой котик! 🐱")
    except Exception as e:
        bot.reply_to(message, f"Ошибка загрузки котика: {e}")


@bot.message_handler(content_types=['text'])
def handle_text(message):
    bot.reply_to(message, "Используй /start или /cat")


if __name__ == "__main__":
    print("Бот B3 запущен...")
    bot.polling()