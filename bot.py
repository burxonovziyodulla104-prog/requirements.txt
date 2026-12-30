import telebot
from telebot import types
import json
import os
import hashlib
import threading
from flask import Flask

# ================= SOZLAMALAR =================
TOKEN = "9049647981:AAGtc4VeB0hLpGonghrvgFPNIF8_Qa6ld_M"
ADMIN_ID = 8154853493
ADMIN_PASS = "ziyo2026"
CHANNEL_USERNAME = "@httpsdasturchi"
CHANNEL_LINK = "https://t.me/httpsdasturchi"
# ==============================================

bot = telebot.TeleBot(TOKEN)
DATA_FILE = "ff_database.json"

VERSIONS = {
    "beta": "🧪 Beta Server",
    "ff2022": "🔥 Free Fire 2022",
    "ff2019": "🔥 Free Fire 2019",
    "ff2023": "🔥 Free Fire 2023"
}

PLATFORMS = {
    "android": "📱 Android",
    "ios": "🍏 iOS",
    "pc": "💻 PC"
}

def load_data():
    if not os.path.exists(DATA_FILE):
        default_data = {}
        for v_key, v_name in VERSIONS.items():
            default_data[v_key] = {}
            for p_key, p_name in PLATFORMS.items():
                default_data[v_key][p_key] = {
                    "type": "text",
                    "content": f"⏳ {v_name} ({p_name}) uchun fayl hali yuklanmagan. Tez orada qo'shiladi!",
                    "caption": ""
                }
        save_data(default_data)
        return default_data
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

def check_sub(user_id):
    try:
        status = bot.get_chat_member(CHANNEL_USERNAME, user_id).status
        return status in ['member', 'administrator', 'creator']
    except Exception:
        return False

def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        types.KeyboardButton("🧪 Beta Server"),
        types.KeyboardButton("🔥 Free Fire 2022"),
        types.KeyboardButton("🔥 Free Fire 2019"),
        types.KeyboardButton("🔥 Free Fire 2023"),
        types.KeyboardButton("✨ Nik yasash"),
        types.KeyboardButton("🎯 Sensi")
    )
    return markup

def sub_menu():
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("📢 Kanalga obuna bo'lish", url=CHANNEL_LINK),
        types.InlineKeyboardButton("✅ Obunani tekshirish", callback_data="check_sub")
    )
    return markup

@bot.message_handler(commands=['start'])
def start_cmd(message):
    bot.clear_step_handler_by_chat_id(message.chat.id)
    if check_sub(message.from_user.id):
        bot.send_message(
            message.chat.id,
            "👋 Assalomu alaykum! Kerakli bo'limni tanlang:",
            reply_markup=main_menu()
        )
    else:
        bot.send_message(
            message.chat.id,
            "❌ Botdan foydalanish uchun avval rasmiy kanalimizga obuna bo'ling!",
            reply_markup=sub_menu()
        )

@bot.callback_query_handler(func=lambda call: call.data == "check_sub")
def check_callback(call):
    bot.answer_callback_query(call.id)
    if check_sub(call.from_user.id):
        bot.delete_message(call.message.chat.id, call.message.message_id)
        bot.send_message(
            call.message.chat.id,
            "✅ Obuna tasdiqlandi! Kerakli bo'limni tanlang:",
            reply_markup=main_menu()
        )
    else:
        bot.send_message(call.message.chat.id, "❗️ Siz hali kanalga obuna bo'lmadingiz!", reply_markup=sub_menu())

def generate_nicks(name):
    styles = [
        f"꧁༒☬{name}☬༒꧂",
        f"亗『{name}』亗",
        f"乡{name}乡",
        f"★彡[{name}]彡★",
        f"么・{name}ツ",
        f"乂{name}乂",
        f"『FF』・{name}",
        f"×͜× {name} 亗",
        f"⚡{name}⚡",
        f"☠︎︎{name}☠︎︎"
    ]
    normal = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    fancy = "𝓪𝓫𝓬𝓭𝓮𝓯𝓰𝓱𝓲𝓳𝓴𝓵𝓶𝓷𝓸𝓹𝓺𝓻𝓼𝓽𝓾𝓿𝔀𝔁𝔂𝔃𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩"
    trans = str.maketrans(normal, fancy)
    fancy_name = name.translate(trans)
    styles.insert(0, f"꧁༒{fancy_name}༒꧂")
    styles.append(f"亗 {fancy_name} ツ")
    return "\n\n".join([f"`{s}`" for s in styles])

def process_nick(message):
    if message.text in ["🧪 Beta Server", "🔥 Free Fire 2022", "🔥 Free Fire 2019", "🔥 Free Fire 2023", "✨ Nik yasash", "🎯 Sensi", "/start", "/admin"]:
        handle_buttons(message)
        return
    if not message.text or len(message.text) > 20:
        msg = bot.send_message(message.chat.id, "❗️ Iltimos, 20 ta harfdan oshmaydigan oddiy ism yozing:")
        bot.register_next_step_handler(msg, process_nick)
        return

    nicks = generate_nicks(message.text)
    bot.send_message(
        message.chat.id,
        f"✨ **{message.text}** uchun tayyor niklar (ustiga bossangiz nusxalanadi):\n\n{nicks}",
        parse_mode="Markdown",
        reply_markup=main_menu()
    )
def generate_phone_sensi(device_name, platform_type):
    h = int(hashlib.md5(device_name.lower().strip().encode()).hexdigest(), 16)
    name_low = device_name.lower()

    if platform_type == "ios":
        base = 168
        if any(x in name_low for x in ["pro", "14", "15", "16", "13"]):
            base = 162
        elif any(x in name_low for x in ["x", "xs", "11", "12"]):
            base = 172
        else:
            base = 180
        gen = base + (h % 8)
        red = gen - 6
        s2x = gen - 12
        s4x = gen - 18
        awm = 95 + (h % 15)
        free = 135 + (h % 15)
        btn = 42 + (h % 6)
        dpi_text = "• DPI (Cursor): `Yakka (Single) — 115`"
    else:
        base = 185
        if any(x in name_low for x in ["ultra", "pro", "s23", "s24", "rog", "poco x", "poco f"]):
            base = 176
        elif any(x in name_low for x in ["a10", "a12", "a03", "redmi 9", "redmi 10", "c11", "spark"]):
            base = 193
        gen = base + (h % 7)
        red = gen - 5
        s2x = gen - 10
        s4x = gen - 16
        awm = 100 + (h % 15)
        free = 145 + (h % 15)
        btn = 45 + (h % 7)
        dpi_val = 480 + ((h % 5) * 20)
        dpi_text = f"• Tavsiya etilgan DPI: `{dpi_val}`"

    return (
        f"🎯 **{device_name.upper()}** uchun maxsus Headshot Sensi:\n\n"
        f"• Obzor (General): `{gen}`\n"
        f"• Kollimator (Red Dot): `{red}`\n"
        f"• 2x Pritsel: `{s2x}`\n"
        f"• 4x Pritsel: `{s4x}`\n"
        f"• Snayper (AWM): `{awm}`\n"
        f"• Erkin ko'rish (Free Look): `{free}`\n"
        f"• Otish tugmasi o'lchami: `{btn}%`\n"
        f"{dpi_text}"
    )

def process_device_name(message, platform_type):
    if message.text in ["🧪 Beta Server", "🔥 Free Fire 2022", "🔥 Free Fire 2019", "🔥 Free Fire 2023", "✨ Nik yasash", "🎯 Sensi", "/start", "/admin"]:
        handle_buttons(message)
        return
    if not message.text or len(message.text) > 35:
        msg = bot.send_message(message.chat.id, "❗️ Iltimos, telefon modelini to'g'ri yozing (masalan: `Redmi Note 12` yoki `iPhone 13`):", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_device_name, platform_type)
        return

    res = generate_phone_sensi(message.text, platform_type)
    bot.send_message(message.chat.id, res, parse_mode="Markdown", reply_markup=main_menu())

@bot.message_handler(commands=['admin'])
def admin_panel(message):
    bot.clear_step_handler_by_chat_id(message.chat.id)
    if message.from_user.id != ADMIN_ID:
        bot.send_message(message.chat.id, "⛔️ Siz admin emassiz!")
        return
    msg = bot.send_message(message.chat.id, "🔐 **Admin panelga kirish uchun parolni yozing:**", parse_mode="Markdown")
    bot.register_next_step_handler(msg, check_admin_pass)

def check_admin_pass(message):
    if message.text == ADMIN_PASS:
        try:
            bot.delete_message(message.chat.id, message.message_id)
        except Exception:
            pass
        markup = types.InlineKeyboardMarkup(row_width=2)
        for v_key, v_name in VERSIONS.items():
            markup.add(types.InlineKeyboardButton(f"✏️ {v_name}", callback_data=f"adm_ver_{v_key}"))
        bot.send_message(message.chat.id, "✅ **Parol tasdiqlandi!**\n⚙️ Qaysi bo'lim faylini yangilamoqchisiz?", parse_mode="Markdown", reply_markup=markup)
    else:
        bot.send_message(message.chat.id, "❌ **Parol noto'g'ri!** Kirish rad etildi.", parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: call.data.startswith("adm_ver_"))
def admin_choose_platform(call):
    bot.answer_callback_query(call.id)
    if call.from_user.id != ADMIN_ID:
        return
    v_key = call.data.replace("adm_ver_", "")
    markup = types.InlineKeyboardMarkup(row_width=3)
    for p_key, p_name in PLATFORMS.items():
        markup.add(types.InlineKeyboardButton(p_name, callback_data=f"adm_set_{v_key}_{p_key}"))
    bot.edit_message_text(
        f"⚙️ **{VERSIONS[v_key]}** uchun qaysi platforma faylini yuklaysiz?",
        call.message.chat.id,
        call.message.message_id,
        parse_mode="Markdown",
        reply_markup=markup
    )

@bot.callback_query_handler(func=lambda call: call.data.startswith("adm_set_"))
def admin_ask_file(call):
    bot.answer_callback_query(call.id)
    if call.from_user.id != ADMIN_ID:
        return
    parts = call.data.split("_")
    v_key = parts[2]
    p_key = parts[3]
    msg = bot.send_message(
        call.message.chat.id,
        f"📤 **{VERSIONS[v_key]} — {PLATFORMS[p_key]}** uchun fayl (APK / IPA / EXE) yoki havola (link) yuboring:",
        parse_mode="Markdown"
    )
    bot.register_next_step_handler(msg, save_new_content, v_key, p_key)

def save_new_content(message, v_key, p_key):
    data = load_data()
    if message.document:
        data[v_key][p_key] = {
            "type": "document",
            "content": message.document.file_id,
            "caption": message.caption or f"{VERSIONS[v_key]} ({PLATFORMS[p_key]})"
        }
    elif message.text:
        data[v_key][p_key] = {
            "type": "text",
            "content": message.text,
            "caption": ""
        }
    else:
        bot.send_message(message.chat.id, "❌ Faqat fayl yoki havola/matn yuboring!")
        return

    save_data(data)
    bot.send_message(message.chat.id, f"✅ **{VERSIONS[v_key]} — {PLATFORMS[p_key]}** muvaffaqiyatli saqlandi!", parse_mode="Markdown")

@bot.message_handler(func=lambda message: True)
def handle_buttons(message):
    bot.clear_step_handler_by_chat_id(message.chat.id)
    if not check_sub(message.from_user.id):
        bot.send_message(
            message.chat.id,
            "❌ Botdan foydalanish uchun avval kanalimizga obuna bo'ling!",
            reply_markup=sub_menu()
        )
        return

    rev_versions = {v: k for k, v in VERSIONS.items()}
    if message.text in rev_versions:
        v_key = rev_versions[message.text]
        markup = types.InlineKeyboardMarkup(row_width=3)
        markup.add(
            types.InlineKeyboardButton("📱 Android", callback_data=f"get_{v_key}_android"),
            types.InlineKeyboardButton("🍏 iOS", callback_data=f"get_{v_key}_ios"),
            types.InlineKeyboardButton("💻 PC", callback_data=f"get_{v_key}_pc")
        )
        bot.send_message(
            message.chat.id,
            f"📥 **{message.text}** uchun qurilmangizni tanlang:",
            parse_mode="Markdown",
            reply_markup=markup
        )

    elif message.text == "✨ Nik yasash":
        msg = bot.send_message(message.chat.id, "✍️ O'yin uchun ismingizni yozing (masalan: `Asadbek`):", parse_mode="Markdown")
        bot.register_next_step_handler(msg, process_nick)

    elif message.text == "🎯 Sensi":
        markup = types.InlineKeyboardMarkup(row_width=3)
        markup.add(
            types.InlineKeyboardButton("📱 Android", callback_data="sensi_plat_android"),
            types.InlineKeyboardButton("🍏 iOS", callback_data="sensi_plat_ios"),
            types.InlineKeyboardButton("💻 PC", callback_data="sensi_plat_pc")
        )
        bot.send_message(
            message.chat.id,
            "🎯 **Sensi (Sezgirlik)** sozlamalari uchun qurilmangizni tanlang:",
            parse_mode="Markdown",
            reply_markup=markup
        )

@bot.callback_query_handler(func=lambda call: call.data.startswith("get_"))
def send_platform_file(call):
    bot.answer_callback_query(call.id)
    if not check_sub(call.from_user.id):
        bot.send_message(call.message.chat.id, "❗️ Avval kanalga obuna bo'ling!", reply_markup=sub_menu())
        return

    parts = call.data.split("_")
    v_key = parts[1]
    p_key = parts[2]
    data = load_data()
    item = data.get(v_key, {}).get(p_key)

    if item and item["type"] == "document":
        bot.send_document(call.message.chat.id, item["content"], caption=item["caption"])
    elif item:
        bot.send_message(call.message.chat.id, item["content"], parse_mode="Markdown")
    else:
        bot.send_message(call.message.chat.id, "⏳ Bu bo'lim uchun fayl hali yuklanmagan!")

@bot.callback_query_handler(func=lambda call: call.data.startswith("sensi_plat_"))
def sensi_platform_chosen(call):
    bot.answer_callback_query(call.id)
    plat = call.data.replace("sensi_plat_", "")
    if plat == "pc":
        pc_sensi = (
            "💻 **PC (BlueStacks / MSI App Player) uchun Headshot Sensi:**\n\n"
            "• O'yin ichidagi Obzor (General): `0` yoki `15`\n"
            "• Kollimator (Red Dot): `65`\n"
            "• 2x Pritsel: `75`\n"
            "• 4x Pritsel: `80`\n"
            "• Snayper (AWM): `50`\n"
            "• Emulyator X o'qi (Yonbosh): `1.45`\n"
            "• Emulyator Y o'qi (Tepaga tortish): `2.15`\n"
            "• Sichqoncha (Mouse) DPI: `800` yoki `1000`"
        )
        bot.edit_message_text(pc_sensi, call.message.chat.id, call.message.message_id, parse_mode="Markdown")
    elif plat == "android":
        bot.delete_message(call.message.chat.id, call.message.message_id)
        msg = bot.send_message(
            call.message.chat.id,
            "📱 **Android** telefoningiz aniq nomini yozing\n*(Masalan: `Redmi Note 11`, `Samsung A52`, `Poco X3 Pro`)*:",
            parse_mode="Markdown"
        )
        bot.register_next_step_handler(msg, process_device_name, "android")
    elif plat == "ios":
        bot.delete_message(call.message.chat.id, call.message.message_id)
        msg = bot.send_message(
            call.message.chat.id,
            "🍏 **iPhone / iPad** modelingiz nomini yozing\n*(Masalan: `iPhone 11`, `iPhone 13 Pro`, `iPhone X`)*:",
            parse_mode="Markdown"
        )
      def start_bot():
    try:
        bot.remove_webhook()
    except Exception:
        pass
    print("Bot Render.com da ishga tushdi...")
    bot.infinity_polling(allowed_updates=["message", "callback_query"], timeout=60, long_polling_timeout=60)

if __name__ == "__main__":
    threading.Thread(target=start_bot, daemon=True).start()
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

        bot.remove_webhook()
    except Exception:
        pass
    print("Bot Render.com da ishga tushdi...")
