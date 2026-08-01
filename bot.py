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
score = {}


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    score[chat_id] = 0
    await send_task(update)


async def send_task(update: Update):
    chat_id = update.effective_chat.id

    a = random.randint(2, 9)
    b = random.randint(2, 9)

    tasks[chat_id] = a * b

    await update.message.reply_text(
        f"🧮 Реши пример:\n\n{a} × {b} = ?"
    )


async def answer(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id

    if chat_id not in tasks:
        await send_task(update)
        return

    try:
        user_answer = int(update.message.text)
    except ValueError:
        await update.message.reply_text("Напиши только число.")
        return

    if user_answer == tasks[chat_id]:
        score[chat_id] = score.get(chat_id, 0) + 1

        if score[chat_id] >= 10:
            await update.message.reply_text(
                "🏆 Молодец!\n"
                "Ты решил 10 примеров!\n"
                "Переходим на следующий уровень!"
            )
            score[chat_id] = 0

        else:
            await update.message.reply_text(
                f"🎉 Правильно!\n"
                f"⭐ Очков: {score[chat_id]}/10"
            )

        await send_task(update)

    else:
        await update.message.reply_text(
            "❌ Неправильно. Попробуй ещё."
        )


app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, answer)
)

print("🤖 Репетитор Макара запущен!")

app.run_polling()