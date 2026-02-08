from telegram import Update, ReplyKeyboardMarkup, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8403358357:AAGTArV_9UpkN-npl-0tHlfyaRlsnb_lQRc"

WHATSAPP = "https://wa.me/971523969790"
INSTAGRAM = "https://www.instagram.com/bnk_uae?igsh=MTFsOTQxdjdtanFzYg=="
FACEBOOK = "https://www.facebook.com/share/1WHncKzM8q/"
LINKEDIN = "https://www.linkedin.com/company/bnk-corporate-services-provider/"
SITE = "https://bnkae.com/"
TELEGRAM_CHAT = "https://t.me/BbnkAe"

BOT_MESSAGES = {}
user_language = {}

# ===== Сохранение сообщений бота =====
def save(msg, update, keep=False):
    chat_id = update.effective_chat.id
    if chat_id not in BOT_MESSAGES:
        BOT_MESSAGES[chat_id] = []
    BOT_MESSAGES[chat_id].append((msg.message_id, keep))

# ===== Удаление старых сообщений =====
async def delete_messages(update, context):
    chat_id = update.effective_chat.id
    if chat_id in BOT_MESSAGES:
        for msg_id, keep in BOT_MESSAGES[chat_id]:
            if keep:
                continue
            try:
                await context.bot.delete_message(chat_id, msg_id)
            except:
                pass

        BOT_MESSAGES[chat_id] = [(i, k) for i, k in BOT_MESSAGES[chat_id] if k]

# ===== Главное меню =====
def menu(lang):
    if lang == "EN":
        k = [
            ["📍 Address", "📞 Contact Us"],
            ["⭐ Why Choose Us", "🛠️ Our Services"],
            ["🌐 Change Language"]
        ]
    else:
        k = [
            ["📍 Адрес", "📞 Связь с нами"],
            ["⭐ Почему выбирают нас", "🛠️ Наши услуги"],
            ["🌐 Сменить язык"]
        ]
    return ReplyKeyboardMarkup(k, resize_keyboard=True)

# ===== START =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = await update.message.reply_text(
        "Choose language / Выберите язык",
        reply_markup=ReplyKeyboardMarkup([["English", "Русский"]], resize_keyboard=True)
    )
    save(msg, update, keep=True)

# ===== ОБРАБОТКА СООБЩЕНИЙ =====
async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    chat_id = update.effective_chat.id

    # --- ВЫБОР ЯЗЫКА ---
    if text in ["English", "Русский"]:
        lang = "EN" if text == "English" else "RU"
        user_language[chat_id] = lang

        msg = await update.message.reply_text(
            "Select option:" if lang=="EN" else "Выберите опцию:",
            reply_markup=menu(lang)
        )
        save(msg, update, keep=True)
        return

    lang = user_language.get(chat_id, "EN")

    await delete_messages(update, context)

    # --- АДРЕС ---
    if text in ["📍 Address", "📍 Адрес"]:
        msg = await update.message.reply_text(
            "📍 Dubai, United Arab Emirates",
            reply_markup=menu(lang)
        )
        save(msg, update)
        return

    # --- СВЯЗЬ С НАМИ ---
    if text in ["📞 Contact Us", "📞 Связь с нами"]:

        kb = InlineKeyboardMarkup([
            [InlineKeyboardButton("📞 WhatsApp", url=WHATSAPP)],
            [InlineKeyboardButton("📸 Instagram", url=INSTAGRAM)],
            [InlineKeyboardButton("📘 Facebook", url=FACEBOOK)],
            [InlineKeyboardButton("💼 LinkedIn", url=LINKEDIN)],
            [InlineKeyboardButton("🌐 Website", url=SITE)],
            [InlineKeyboardButton("💬 Telegram Chat", url=TELEGRAM_CHAT)],
        ])

        msg1 = await update.message.reply_text(
            "Contact links:" if lang=="EN" else "Ссылки для связи:",
            reply_markup=menu(lang)
        )
        save(msg1, update)

        msg2 = await update.message.reply_text(
            "⬇ Click to open:" if lang=="EN" else "⬇ Нажмите для перехода:",
            reply_markup=kb
        )
        save(msg2, update)

        return

    # --- ПОЧЕМУ ВЫБИРАЮТ НАС ---
    if text in ["⭐ Why Choose Us", "⭐ Почему выбирают нас"]:

        text_en = """⭐ Why Choose BNK Corporate Services?

✔ Fast & professional service  
✔ Experienced corporate consultants  
✔ Full confidentiality & compliance  
✔ Transparent and competitive pricing  
✔ One-stop business solutions"""

        text_ru = """⭐ Почему выбирают BNK Corporate Services?

✔ Быстро и профессионально  
✔ Опытные консультанты  
✔ Полная конфиденциальность  
✔ Прозрачные цены  
✔ Все услуги в одном месте"""

        msg = await update.message.reply_text(
            text_en if lang=="EN" else text_ru,
            reply_markup=menu(lang)
        )
        save(msg, update)
        return

    # --- НАШИ УСЛУГИ (ПОЛНЫЙ ТЕКСТ) ---
    if text in ["🛠️ Our Services", "🛠️ Наши услуги"]:

        text_en = """🌟 OUR KEY SERVICES

🏢 Company Formation & Business Setup
• Mainland, Free Zone, Offshore  
• Trade license registration  
• Corporate structuring & advisory  

🏛 Visa & PRO Services  
• Investor, partner & employee visas  
• Status changes, Emirates ID  
• Full PRO & government liaison  

🏦 Banking & Financial Setup  
• Corporate bank account opening  
• Bank compliance support  
• Document facilitation  

📚 Bookkeeping & Accounting  
• Monthly bookkeeping  
• Financial statements  
• Payroll processing  
• VAT compliance  

💼 Corporate Tax & Compliance  
• Tax registration  
• Tax planning & advisory  
• Returns filing  

📊 Audit & Assurance  
• Internal & external audits  
• Risk review  
• Audit preparation"""

        text_ru = """🌟 НАШИ УСЛУГИ

🏢 Регистрация компаний  
• Mainland, Free Zone, Offshore  
• Торговая лицензия  
• Структурирование бизнеса  

🏛 Визы и PRO  
• Визы инвесторов и сотрудников  
• Emirates ID  
• Гос. сопровождение  

🏦 Банковские услуги  
• Корпоративные счета  
• Комплаенс  
• Документы  

📚 Бухгалтерия  
• Учёт  
• Отчётность  
• Зарплата  
• VAT  

💼 Налоги  
• Регистрация  
• Планирование  
• Отчёты  

📊 Аудит  
• Внутренний  
• Оценка рисков  
• Подготовка"""

        msg = await update.message.reply_text(
            text_en if lang=="EN" else text_ru,
            reply_markup=menu(lang)
        )
        save(msg, update)
        return

    # --- СМЕНА ЯЗЫКА ---
    if text in ["🌐 Change Language", "🌐 Сменить язык"]:
        msg = await update.message.reply_text(
            "Choose language / Выберите язык",
            reply_markup=ReplyKeyboardMarkup([["English", "Русский"]], resize_keyboard=True)
        )
        save(msg, update, keep=True)
        return


# ===== ЗАПУСК =====
app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler))

print("Bot started...")
app.run_polling()
