from telebot import TeleBot

# Получи у @BotFather
BOT_TOKEN = "8099277515:AAERL7K_3v2tuOqjtUn4W3FRY1JkeTsno0A"  # Замени на реальный токен

bot = TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.reply_to(message, "Спасибо, что включили меня")

@bot.message_handler(content_types=['text'])
def echo_all(message):
    bot.reply_to(message, "Привет, я KittyBot!")

if __name__ == "__main__":
    print("Бот B1 запущен...")
    bot.polling()