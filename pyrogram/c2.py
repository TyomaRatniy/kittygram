from pyrogram import Client

api_id = 36944864
api_hash = '3b0684039137787639c724fb77899119'

app = Client("my_account", api_id=api_id, api_hash=api_hash)


def send_to_target():
    app.start()

    # Выбери получателя (username или chat_id)
    target = "niedlich_gesicht"  # Замени на реальный username
    # Или target = 123456789  # chat_id

    try:
        app.send_message(target, "Привет от Client API!")
        print(f"✅ Сообщение отправлено {target}")
    except Exception as e:
        print(f"❌ Ошибка: {e}")

    app.stop()


if __name__ == "__main__":
    send_to_target()