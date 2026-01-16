from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

TOKEN = "PASTE_YOUR_BOT_TOKEN_HERE"

def start(update, context):
    update.message.reply_text(
        "Hello! I am your AI assistant.\nAsk me about banking or cybersecurity."
    )

def reply(update, context):
    text = update.message.text.lower()

    if "hello" in text:
        response = "Hello! How can I help you?"
    elif "password" in text:
        response = "Use strong and unique passwords."
    elif "bank" in text:
        response = "Never share your bank details."
    else:
        response = "Sorry, I don't understand."

    update.message.reply_text(response)

updater = Updater(TOKEN, use_context=True)
dp = updater.dispatcher

dp.add_handler(CommandHandler("start", start))
dp.add_handler(MessageHandler(Filters.text & ~Filters.command, reply))

updater.start_polling()
updater.idle()
