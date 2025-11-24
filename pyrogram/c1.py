from pyrogram import Client

# Получи на https://my.telegram.org/
api_id = 36944864  # Замени на свой api_id
api_hash = '3b0684039137787639c724fb77899119'  # Замени на свой api_hash

app = Client("my_account", api_id=api_id, api_hash=api_hash)

def main():
    app.start()
    # Отправляем сообщение самому себе (в Избранное)
    app.send_message("me", "Привет, это я!")
    app.stop()
    print("✅ Сообщение отправлено в Избранное!")

if __name__ == "__main__":
    main()