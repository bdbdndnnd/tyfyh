import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, ContextTypes, filters

API_TOKEN = os.getenv("API_TOKEN")
GROUP_CHAT_ID = os.getenv("GROUP_CHAT_ID")  # Например "@hhhltewcbut"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton("✅ Согласна", callback_data="agree")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        "Привет! Если вы ищете работу без вложений — нажмите «✅ Согласна».",
        reply_markup=reply_markup
    )

async def button_click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "agree":
        text = (
            "📌 *Все ссылки:*\n\n"
            "👥 Чат работников: [ссылка](https://t.me/+Z3K-xYr6Cxo4YjJi)\n"
            "📢 Канал заказов: [Stellary2](https://t.me/Stellary2)\n"
            "📲 Связь с менеджером: [@mashi_kss](https://t.me/mashi_kss)"
        )
        await query.message.reply_text(text, parse_mode="Markdown")

async def forward_to_group(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        username = update.message.from_user.username or update.message.from_user.id
        try:
            await context.bot.send_message(
                chat_id=GROUP_CHAT_ID,
                text=f"Новая заявка от @{username}:\n{update.message.text}"
            )
        except Exception as e:
            print(f"Ошибка пересылки: {e}")

def main():
    if not API_TOKEN or not GROUP_CHAT_ID:
        print("ERROR: Не указаны API_TOKEN или GROUP_CHAT_ID в переменных окружения")
        return

    app = Application.builder().token(API_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_click))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, forward_to_group))

    print("Бот запущен. Запуск polling...")
    app.run_polling()

if __name__ == "__main__":
    main()
