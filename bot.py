from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes

# =========================
# DATA BOT KAMU
# =========================
BOT_TOKEN = "8786188150:AAH11VWEY3UodeyPKVf_ZrGlHvNarVLjCmk"
CHANNEL_USERNAME = "@ViralsVidiosHot"
CHANNEL_LINK = "https://t.me/ViralsVidiosHot"

# =========================
# CEK USER JOIN CHANNEL
# =========================
async def is_user_joined(bot, user_id):
    try:
        member = await bot.get_chat_member(CHANNEL_USERNAME, user_id)
        return member.status in ["member", "administrator", "creator", "owner"]
    except Exception as e:
        print("Error cek member:", e)
        return False

# =========================
# COMMAND /start
# =========================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if not await is_user_joined(context.bot, user_id):
        keyboard = [
            [InlineKeyboardButton("📢 JOIN CHANNEL", url=CHANNEL_LINK)]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        text = f"""Halo {user_id}

🔥You must join my Channel or Group first
to access the files that I share🔥.

FOR VVIP ACCESS CLICK HERE /vip

Please join first."""
        
        await update.message.reply_text(text, reply_markup=reply_markup)
    else:
        keyboard = [
            [InlineKeyboardButton("🔥 VVIP", callback_data="vip")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)

        await update.message.reply_text(
            "Selamat datang! Kamu sudah join channel.\nKlik VVIP untuk lanjut.",
            reply_markup=reply_markup
        )

# =========================
# COMMAND /vip
# =========================
async def vip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Akses VVIP hubungi admin atau lanjutkan pembayaran."
    )

# =========================
# MAIN
# =========================
def main():
    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("vip", vip))

    print("Bot berjalan...")
    app.run_polling()

if __name__ == "__main__":
    main()