from bot import create_bot
from flask import Flask, request
import os

app = Flask(__name__)
bot = create_bot()

@app.route('/')
def index():
    return "🤖 Business Chat Bot is running!"

@app.route(f'/{bot.token}', methods=['POST'])
def webhook():
    """Обработчик веб-хуков для Telegram"""
    update = Update.de_json(request.get_json(), bot.application.bot)
    bot.application.process_update(update)
    return 'OK'

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=os.getenv('PORT', 5000))