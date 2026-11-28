import qrcode
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes, MessageHandler, filters CommandHandler, CallbackQueryHandler, ContextTypes

# --- CONFIGURATION ---
BOT_TOKEN = "9139337876:AAEug0MT-Obd1H4fb4VgGflomYWRmq2TKBE"  # Yaha apna Bot Token daalein
UPI_ID = "mkssnmoddalai@fam"       # Aapki UPI ID
NAME = "MKSSN"                     # Aapka Naam
ADMIN_ID = 8835911870               # Yaha apni Telegram ID daalein (Admin ka photo aayega)
SUPPORT_LINK = "https://t.me/click2click1" 

# --- AUTO QR CODE GENERATOR ---
def generate_qr(amount, user_id, panel_name):
    upi_url = f"upi://pay?pa={UPI_ID}&pn={NAME}&am={amount}&cu=INR&tn={panel_name}"
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(upi_url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    file_path = f"qr_{user_id}.png"
    img.save(file_path)
    return file_path

# --- START MENU ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    text = (
        f"✦ 𝟏𝟎𝟎% 𝙁𝙧𝙚𝙚 𝙋𝙖𝙣𝙚𝙡 ✦\n\n"
        f"➤ Welcome, {user_name}\n"
        f"➤ 𝙅𝙤𝙞𝙣 𝙏𝙚𝙡𝙚𝙜𝙧𝙖𝙢 𝙇𝙞𝙣𝙠 𝙈𝙮 𝘽𝙞𝙤\n\n"
        f"▀▄▀▄ FF MKSSN F92 ▄▀▄▀"
    )
    # SHOP NOW bada, baaki chhote (side by side)
    keyboard = [
        [InlineKeyboardButton("🛒 SHOP NOW 🛒", callback_data='shop_now')],
        [
            InlineKeyboardButton("👤 PROFILE", callback_data='profile'),
            InlineKeyboardButton("✅ CHECK VERIFY", callback_data='check_verify')
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(text, reply_markup=reply_markup, parse_mode='HTML')

# --- SHOP MENU ---
async def shop_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = "🛍️ **SELECT YOUR CATEGORY**\n\nChoose the panel you want to buy:"
    keyboard = [
        [InlineKeyboardButton("📱 Android Non Root Panel", callback_data='non_root')],
        [InlineKeyboardButton("⚙️ Android Root Panel", callback_data='root')],
        [InlineKeyboardButton("🔙 BACK", callback_data='back_start')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- NON ROOT PANEL LIST ---
async def non_root_panels(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = "📱 **ANDROID NON ROOT PANELS**\n\nSelect a panel:"
    keyboard = [
        [InlineKeyboardButton("X REG Non Root", callback_data='panel_xreg')],
        [InlineKeyboardButton("BR Mod Non Root", callback_data='panel_brmod')],
        [InlineKeyboardButton("Rezzx Non Root", callback_data='panel_rezzx')],
        [InlineKeyboardButton("Drip Client", callback_data='panel_drip')],
        [InlineKeyboardButton("🔙 BACK", callback_data='shop_now')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- ROOT PANEL LIST ---
async def root_panels(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    text = "⚙️ **ANDROID ROOT PANELS**\n\nSelect a panel:"
    keyboard = [
        [InlineKeyboardButton("X REG Root", callback_data='panel_root_xreg')],
        [InlineKeyboardButton("BR Mod Root", callback_data='panel_root_brmod')],
        [InlineKeyboardButton("🔙 BACK", callback_data='shop_now')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- PANEL DETAILS & PLANS ---
async def panel_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == 'panel_xreg':
        text = (
            "🛒 **X REG Non Root**\n\n"
            "📊 **PLANS & PRICING :**\n\n"
            "➔ ⏱️ Validity : 1 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹13.00 INR\n\n"
            "➔ ⏱️ Validity : 6 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹32.00 INR\n\n"
            "➔ ⏱️ Validity : 12 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹55.00 INR\n\n"
            "➔ ⏱️ Validity : 1 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹87.00 INR\n\n"
            "➔ ⏱️ Validity : 3 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹120.00 INR\n\n"
            "➔ ⏱️ Validity : 7 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹300.00 INR\n\n"
            "➔ ⏱️ Validity : 30 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹630.00 INR"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 HOURS - ₹13", callback_data='pay_13_XREG')],
            [InlineKeyboardButton("🛒 Buy 6 HOURS - ₹32", callback_data='pay_32_XREG')],
            [InlineKeyboardButton("🛒 Buy 12 HOURS - ₹55", callback_data='pay_55_XREG')],
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹87", callback_data='pay_87_XREG')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹120", callback_data='pay_120_XREG')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹300", callback_data='pay_300_XREG')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹630", callback_data='pay_630_XREG')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
        
    elif data == 'panel_brmod':
        text = (
            "🛒 **Br mod Apk Non root [Safe]**\n\n"
            "📊 **PLANS & PRICING :**\n\n"
            "➔ ⏱️ Validity : 1 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹60.00 INR\n\n"
            "➔ ⏱️ Validity : 10 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹350.00 INR\n\n"
            "➔ ⏱️ Validity : 30 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹720.00 INR"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹60", callback_data='pay_60_BR')],
            [InlineKeyboardButton("🛒 Buy 10 DAYS - ₹350", callback_data='pay_350_BR')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹720", callback_data='pay_720_BR')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
        
    elif data == 'panel_rezzx':
        text = (
            "🛒 **Rezzx Android Non Root**\n\n"
            "📊 **PLANS & PRICING :**\n\n"
            "➔ ⏱️ Validity : 1 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹10.00 INR\n\n"
            "➔ ⏱️ Validity : 2 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹15.00 INR\n\n"
            "➔ ⏱️ Validity : 3 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹22.00 INR\n\n"
            "➔ ⏱️ Validity : 6 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹32.00 INR\n\n"
            "➔ ⏱️ Validity : 12 HOURS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹50.00 INR\n\n"
            "➔ ⏱️ Validity : 1 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹65.00 INR\n\n"
            "➔ ⏱️ Validity : 3 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹110.00 INR\n\n"
            "➔ ⏱️ Validity : 7 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹300.00 INR\n\n"
            "➔ ⏱️ Validity : 10 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹350.00 INR"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 HOURS - ₹10", callback_data='pay_10_REZ')],
            [InlineKeyboardButton("🛒 Buy 2 HOURS - ₹15", callback_data='pay_15_REZ')],
            [InlineKeyboardButton("🛒 Buy 3 HOURS - ₹22", callback_data='pay_22_REZ')],
            [InlineKeyboardButton("🛒 Buy 6 HOURS - ₹32", callback_data='pay_32_REZ')],
            [InlineKeyboardButton("🛒 Buy 12 HOURS - ₹50", callback_data='pay_50_REZ')],
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹65", callback_data='pay_65_REZ')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹110", callback_data='pay_110_REZ')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹300", callback_data='pay_300_REZ')],
            [InlineKeyboardButton("🛒 Buy 10 DAYS - ₹350", callback_data='pay_350_REZ')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
        
    elif data == 'panel_drip':
        text = (
            "🛒 **DRIP client Apk mod [non root]**\n\n"
            "📊 **PLANS & PRICING :**\n\n"
            "➔ ⏱️ Validity : 1 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹64.00 INR\n\n"
            "➔ ⏱️ Validity : 3 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹151.00 INR\n\n"
            "➔ ⏱️ Validity : 7 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹311.00 INR\n\n"
            "➔ ⏱️ Validity : 15 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹444.00 INR\n\n"
            "➔ ⏱️ Validity : 30 DAYS\n➔ ✅ Stock: In Stock\n➔ 💰 Price: ₹567.00 INR"
        )
        keyboard = [
            [InlineKeyboardButton("🛒 Buy 1 DAYS - ₹64", callback_data='pay_64_DRIP')],
            [InlineKeyboardButton("🛒 Buy 3 DAYS - ₹151", callback_data='pay_151_DRIP')],
            [InlineKeyboardButton("🛒 Buy 7 DAYS - ₹311", callback_data='pay_311_DRIP')],
            [InlineKeyboardButton("🛒 Buy 15 DAYS - ₹444", callback_data='pay_444_DRIP')],
            [InlineKeyboardButton("🛒 Buy 30 DAYS - ₹567", callback_data='pay_567_DRIP')],
            [InlineKeyboardButton("🔙 BACK", callback_data='non_root')]
        ]
        
    else:
        await non_root_panels(update, context)
        return

    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- AUTO QR PAYMENT GENERATOR ---
async def process_payment(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    data = query.data.split('_')
    amount = data[1]
    panel_name = data[2]
    
    text = (
        f"💳 **PAYMENT FOR {panel_name} PANEL**\n\n"
        f"💰 **Amount:** ₹{amount}.00 INR\n"
        f"📌 **UPI ID:** `{UPI_ID}`\n\n"
        f"⬇️ **SCAN QR CODE TO PAY** ⬇️\n\n"
        f"⚠️ *Payment karne ke baad niche diye gaye button se screenshot bhejein.*"
    )
    
    qr_file = generate_qr(amount, query.from_user.id, panel_name)
    
    # Purana message delete karke naya QR photo bhejna
    await query.message.delete()
    await query.message.reply_photo(
        photo=open(qr_file, 'rb'),
        caption=text,
        parse_mode='Markdown',
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🔙 BACK TO PANEL", callback_data=f'panel_{panel_name.lower()}')]])
    )
    
    os.remove(qr_file)

# --- CHECK VERIFY (Photo to Admin) ---
async def check_verify(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer("Loading... Admin ko screenshot bhejein.", show_alert=True)
    
    text = (
        "📤 **CHECK VERIFY**\n\n"
        "Apna payment screenshot yahan bhejein. Yeh direct Admin ko chala jayega.\n"
        "Admin verify karke aapko panel de dega."
    )
    keyboard = [[InlineKeyboardButton("🔙 BACK", callback_data='back_start')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')
    
    # User ko state set karna ki woh photo bhejega
    context.user_data['awaiting_proof'] = True

# --- HANDLE PHOTO (Screenshot) ---
async def handle_photo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get('awaiting_proof'):
        user = update.effective_user
        photo = update.message.photo[-1]
        
        # Admin ko photo forward karna
        try:
            await context.bot.send_photo(
                chat_id=ADMIN_ID,
                photo=photo.file_id,
                caption=f"📸 **New Payment Proof**\n\n👤 User: {user.first_name}\n🆔 ID: `{user.id}`\n🔗 Username: @{user.username if user.username else 'None'}"
            )
            await update.message.reply_text("✅ Aapka screenshot Admin ko bhej diya gaya hai. Jaldi hi verify hoga!")
        except Exception as e:
            await update.message.reply_text("❌ Admin ko bhejne mein error aaya. Kripya support par contact karein.")
        
        context.user_data['awaiting_proof'] = False

# --- MY PROFILE ---
async def profile(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user = query.from_user
    text = (
        f"👤 **MY PROFILE**\n\n"
        f"🆔 ID: `{user.id}`\n"
        f"📛 Name: {user.first_name}\n"
        f"💰 Balance: ₹0\n"
        f"🛍️ Total Orders: 0"
    )
    keyboard = [[InlineKeyboardButton("🔙 BACK", callback_data='back_start')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='Markdown')

# --- BUTTON HANDLER ---
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data
    
    if data == 'shop_now':
        await shop_menu(update, context)
    elif data == 'non_root':
        await non_root_panels(update, context)
    elif data == 'root':
        await root_panels(update, context)
    elif data == 'profile':
        await profile(update, context)
    elif data == 'check_verify':
        await check_verify(update, context)
    elif data == 'back_start':
        text = "✦ 𝟏𝟎𝟎% 𝙁𝙧𝙚𝙚 𝙋𝙖𝙣𝙚𝙡 ✦\n\n➤ Main Menu"
        keyboard = [
            [InlineKeyboardButton("🛒 SHOP NOW 🛒", callback_data='shop_now')],
            [
                InlineKeyboardButton("👤 PROFILE", callback_data='profile'),
                InlineKeyboardButton("✅ CHECK VERIFY", callback_data='check_verify')
            ]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(text, reply_markup=reply_markup, parse_mode='HTML')
    elif data.startswith('panel_'):
        await panel_details(update, context)
    elif data.startswith('pay_'):
        await process_payment(update, context)

# --- MAIN FUNCTION ---
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.PHOTO, handle_photo)) # Photo handle karne ke liye
    
    print("Bot is running...")
    app.run_polling()

if __name__ == '__main__':
    main()