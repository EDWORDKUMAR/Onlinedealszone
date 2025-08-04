
import os, re, asyncio
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

URL_RE = re.compile(r'https?://\S+|www\.\S+', re.I)

def clean(text):
    first_line = text.split('\n')[0]
    return URL_RE.sub('', first_line).strip()

async def handle(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    msg = update.effective_message
    if not msg:
        return
    raw = msg.caption or msg.text or ""
    clean_text = clean(raw)
    try:
        await ctx.bot.delete_message(msg.chat.id, msg.message_id)
    except:
        pass
    if msg.photo:
        await ctx.bot.send_photo(msg.chat.id, msg.photo[-1].file_id, caption=clean_text)
    elif msg.video:
        await ctx.bot.send_video(msg.chat.id, msg.video.file_id, caption=clean_text)
    elif msg.document:
        await ctx.bot.send_document(msg.chat.id, msg.document.file_id, caption=clean_text)
    else:
        await ctx.bot.send_message(msg.chat.id, clean_text)

async def main():
    app = ApplicationBuilder().token(os.environ["TOKEN"]).build()
    app.add_handler(MessageHandler(filters.ALL, handle))
    await app.run_polling()

if __name__ == "__main__":
    asyncio.run(main())
