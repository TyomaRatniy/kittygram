from telebot import TeleBot

BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"

bot = TeleBot(BOT_TOKEN)

# Важен порядок! Узкий хендлер выше общего

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(message, "✅ Это хендлер КОМАНДЫ /start")

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(message, "✅ Это хендлер КОМАНДЫ /help")

@bot.message_handler(content_types=['text'])
def general_text_handler(message):
    bot.reply_to(message, f"📝 Это ОБЩИЙ текстовый хендлер. Вы сказали: {message.text}")

if __name__ == "__main__":
    print("Бот B4 запущен... Проверь порядок хендлеров!")
    bot.polling()