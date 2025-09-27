import logging
import os
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram.constants import ParseMode

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class SimpleBot:
    def __init__(self):
        self.token = os.getenv('BOT_TOKEN', '2202017979:AAH0Cl9b0cUMdeFxE_v-i-Ag9Y0XtDgD98A')
        self.admin_id = int(os.getenv('ADMIN_ID', '2201919851'))
        
        self.application = Application.builder().token(self.token).build()
        self.setup_handlers()

    def setup_handlers(self):
        self.application.add_handler(CommandHandler("start", self.start))
        self.application.add_handler(CommandHandler("help", self.help))

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user = update.effective_user
        await update.message.reply_text(
            f"🤖 Привет, {user.mention_html()}! Бот работает!",
            parse_mode=ParseMode.HTML
        )

    async def help(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("📖 Помощь: /start - запуск бота")

def create_bot():
    return SimpleBot()

if __name__ == "__main__":
    bot = create_bot()
    bot.application.run_polling()