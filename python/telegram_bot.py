"""
Minimal Telegram bot connected to Dina Labs API.

Requirements:
  pip install openai python-telegram-bot>=21

Environment variables:
  export DINALABS_API_KEY="sk-dina-..."
  export TELEGRAM_BOT_TOKEN="123456:ABC-..."
"""

import os
from openai import OpenAI
from telegram import Update
from telegram.ext import Application, ContextTypes, MessageHandler, filters

client = OpenAI(
    base_url="https://api.dinalabs.ir/v1",
    api_key=os.environ["DINALABS_API_KEY"],
)


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    reply = client.chat.completions.create(
        model="dinalabs/auto",
        messages=[
            {"role": "system", "content": "تو یک دستیار فارسی‌زبان دقیق و کوتاه‌گو هستی."},
            {"role": "user", "content": update.message.text},
        ],
    )
    await update.message.reply_text(reply.choices[0].message.content or "")


def main() -> None:
    app = Application.builder().token(os.environ["TELEGRAM_BOT_TOKEN"]).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()


if __name__ == "__main__":
    main()
