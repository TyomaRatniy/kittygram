from pyrogram import Client

api_id = 36944864
api_hash = '3b0684039137787639c724fb77899119'

app = Client("my_account", api_id=api_id, api_hash=api_hash)


def mass_mailing():
    app.start()

    # Список получателей
    recipients = [
        "me",  # Избранное
        "username1",  # Замени на реальные username
        "username2",
        123456789  # или chat_id
    ]

    message = "Привет от массовой рассылки!"

    for recipient in recipients:
        try:
            app.send_message(recipient, message)
            print(f"✅ Отправлено {recipient}")
        except Exception as e:
            print(f"❌ Ошибка для {recipient}: {e}")

    app.stop()


if __name__ == "__main__":
    mass_mailing()