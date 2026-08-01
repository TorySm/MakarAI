import random
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "8921277490:AAGK7XDRq_eaVnYOTYJns6xh_wWZC1sjf9Q"

tasks = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_task(update)


async def send_task(update: Update):
    a = random.randint(2, 9)
    b = random.randint(2, 9)

    tasks[update.effective_chat.id] = a * b
score = {}
    await update.message.reply_text(
        f"🧮 Реши пример:\n\n{a} × {b} = ?"
    )


async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    

    if chat_id not in tasks:
        await send_task(update)
        return

    try:
        user_answer = int(update.message.text)
    except ValueError:
        
        return

    if user_answer == tasks[chat_id]:
        await update.message.reply_text("🎉 Правильно! Молодец!")
        await send_task(update)
        
    else:
        score[update.effective_chat.id] = 0
        await update.message.reply_text("❌ Неправильно. Попробуй ещё.")
chat_id = update.effective_chat.id
score[chat_id] += 1

await update.message.reply_text(
    f"🎉 Правильно!\n"
    f"⭐ Очков: {score[chat_id]}"
)if score[chat_id] >= 10:
    await update.message.reply_text(
        "🏆 Поздравляю!\n"
        "Ты прошёл уровень!"
    )
    score[chat_id] = 0

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))

print("🤖 Репетитор Макара запущен!")

app.run_polling()