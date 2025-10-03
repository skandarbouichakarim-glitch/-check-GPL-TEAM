#نسخه مخصصه للتسريب مقدمه من moh
# تعمل نفس مطور وتسرق قايمه ستارت تتناك فوري 
#صنع من الصفر يواسطه عمك مصري تلغي اسمي منها انيكك
#النسخه ناقصه عشان عايز اشوف مين مطور ومين مطرطر 
#الفرق بين ver2 wa ver3 2100 سطر فرق بينهم 
#تتمنيك تتناك ونيك اي خد عاير يعمل نفسه مطور علينا وتبا لاعداء S1X 
#S1X  </>    FIRAS
# 🫡🫡🫡🫡🫡🫡🫡
#تشوف نفسك تقدر تدخل تيم S1X كلمني @S1X_AMIN      او قائد التيم @S1X_DEV 
import telebot
import requests
from datetime import datetime
import re
import json
import time

# ------------------ الإعدادات ------------------
BOT_TOKEN = "7897818299:AAEmZQPyf99G8SD6gM6AK9TkQVvAxdzRfmE"
bot = telebot.TeleBot()

# معرف المطور
DEVELOPER_ID = 

# المجموعة الأساسية للاشتراك والإستخدام
MAIN_GROUP_ID = [-8356870722,-8356870722  # ضع معرف مجموعتك هنا

# API
API_LIKE_URL = 'https://like-rose.vercel.app/apclikes?uid={uid}'

# بيانات المستخدم للـ /bio
user_data = {}
# ------------------ أمر /like ------------------
@bot.message_handler(commands=["like"])
@require_subscription
def like_cmd(message):
    args = message.text.split()
    if len(args) < 2:
        bot.reply_to(message, "Usage: /like <UID>")
        return
    uid = args[1]
    url = API_LIKE_URL.format(uid=uid)
    waiting_msg = bot.reply_to(message, f"🔄 Sending like to `{escape_markdown(uid)}` ...", parse_mode="Markdown")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        bot.edit_message_text(f"❌ خطأ في الاتصال بالـ API:\n{e}",
                              chat_id=waiting_msg.chat.id,
                              message_id=waiting_msg.message_id)
        return
    required_keys = ["LikesbeforeCommand", "LikesafterCommand", "LikesGivenByAPI", "PlayerNickname", "UID"]
    if all(key in data for key in required_keys):
        reply_msg = (
            "✅ Likes Sent:\n"
            "┌ 👤 Name: {}\n"
            "├ 🆔 UID: {}\n"
            "├ 🐥 Likes Before: {}\n"
            "├ 🐲 Likes After: {}\n"
            "├ ✨ Likes Added: {}\n"
            "└------------------------------------------"
      

# ------------------ أمر /spam ------------------
@bot.message_handler(commands=['spam'])
@require_subscription
def handle_spam(message):
    try:
        parts = message.text.split()
        if len(parts) != 2:
            bot.reply_to(message, "Usage: /spam <UID>")
            
        api_url = f"ضع api يا مطرطر"
        response = requests.get(api_url, timeout=15)
            if not text_response:
                bot.edit_message_text("⚠️ Empty response from API.",
                                      chat_id=message.chat.id,
                                      message_id=loading_msg.message_id)
                return
            msg = f" Spam result for `{uid}`:\n\n{text_response}"
            bot.edit_message_text(msg, chat_id=message.chat.id, message_id=loading_msg.message_id, parse_mode="Markdown")
        else:
             parse_mode="Markdown")
    except Exception as e:
        bot.reply_to(message, f"⚠️ Error: {str(e)}")

# ------------------ أمر /info ------------------
@bot.message_handler(commands=['info'])
@require_subscription
def get_player_info(message):
    args = message.text.split()
    if len(args) != 2:
        return bot.reply_to(message, "Usage: /info <UID>")
    uid = args[1]
    msg = bot.send_message(message.chat.id, f"🔄 Sending info to `{escape_markdown(uid)}` ...", parse_mode="Markdown")
    try:
        info_url = f"ضع api يا مطرطر"
        res = requests.get(info_url, timeout=40)
        if res.status_code != 200:
            bot.edit_message_text("❌ فشل في جلب البيانات.", chat_id=message.chat.id, message_id=msg.message_id)
            return
        data = res.json()
        acc = data.get('basicInfo', {})
        clan = data.get('clanBasicInfo', {})
        leader = data.get('captainBasicInfo', {})
        pet = data.get('petInfo', {})
        contact = data.get('socialInfo', {})
        credit = data.get('creditScoreInfo', {})
        result = f"""🌀 *معلومات الحساب*:
👤 الاسم: {acc.get('nickname') or 'غير متوفر'}
🆔 المعرف: {acc.get('accountId') or 'غير متوفر'}
🌍 المنطقة: {acc.get('region') or 'غير متوفر'}
📊 المستوى: {acc.get('level') or 'غير متوفر'}
🏅 الرتبة: {acc.get('rank') or 'غير متوفر'}
⭐ النقاط: {acc.get('rankingPoints') or 'غير متوفر'}
📅 تاريخ الإنشاء: {format_time(acc.get('createAt'))}
🔓 آخر تسجيل دخول: {format_time(acc.get('lastLoginAt'))}
🤙 اللايكات: {acc.get('liked') or 'غير متوفر'}
📝 البايو: {contact.get('signature') or 'غير متوفر'}
👥 *معلومات الكلان*:
📛 الاسم: {clan.get('clanName') or 'غير متوفر'}
🆔 المعرف: {clan.get('clanId') or 'غير متوفر'}
📈 المستوى: {clan.get('clanLevel') or 'غير متوفر'}
👥 الأعضاء: {clan.get('memberNum') or 'غير متوفر'}/{clan.get('capacity') or 'غير متوفر'}
👑 *قائد الكلان*:
👤 الاسم: {leader.get('nickname') or 'غير متوفر'}
🆔: {leader.get('accountId') or 'غير متوفر'}
🔰 المستوى: {leader.get('level') or 'غير متوفر'}
🤙 اللايكات: {leader.get('liked') or 'غير متوفر'}
🐶 *الحيوان الأليف*:
🆔: {pet.get('id') or 'غير متوفر'}
المستوى: {pet.get('level') or 'غير متوفر'}
💠 *معلومات إضافية*:
💎 تكلفة الماس: {data.get('diamondCostRes', {}).get('diamondCost') or 'غير متوفر'}
🟢 الكريدت سكور: {credit.get('creditScore') or 'غير متوفر'}
ᗪΞV BY ⚙: S 1 X ㅤＡＭＩＮＥ"""
        bot.edit_message_text(chat_id=message.chat.id, message_id=msg.message_id, text=result, parse_mode="Markdown")
        banner_url = f"https://scromnyi-ff.vercel.app/outfits?region=sg&uid={uid}&key=DevScromnyi"
        bot.send_photo(message.chat.id, photo=banner_url, caption=f"👕  : {acc.get('nickname')}\nᗪ Ξ V BY⚙️:️ S 1 X ㅤＡＭＩＮＥ")
    except Exception as e:
        bot.edit_message_text(f"⚠️ حدث خطأ:\n{e}", chat_id=message.chat.id, message_id=msg.message_id)

# ------------------ أمر /check ------------------
@bot.message_handler(commands=['check'])
@require_subscription
def handle_check_ban(message):
    parts = message.text.split()
    if len(parts) < 2 or not parts[1].isdigit():
        bot.send_message(message.chat.id, "📌 Usage: /check <UID>\nمثال: /check 123456789")
        return

    uid = parts[1]
    wait_msg = bot.send_message(message.chat.id, "〘 ! wait 〙")

    url = f"ضع api يا مطرطر"

    try:
        response = requests.get(url, timeout=10)

        try:
            data = response.json()
        except Exception:
            data = {}
        if status.upper() == "BANNED":
            status_msg = "🚫 *BANNED*"
        elif status.upper() == "NOT BANNED":
            status_msg = "✅ *Not Banned*"
        else:
            status_msg = f"⚠️ Status Unknown: {status}"

        reply = (
            f"🛡 *Player Ban Check*\n"
            f"──────────────────\n"
            f"📛 *Name:* {name}\n"
            f"🌍 *Region:* {region}\n"
            f"🆔 *UID:* {uid}\n"
            f"{status_msg}\n"
            f"──────────────────\n"
            f"ᗪΞV BY ⚙ S1X </> AMIN"
        )

        
            text=f"❌ حدث خطأ:\n{escape_markdown(str(e))}",
            parse_mode="Markdown"
        )


@bot.message_handler(commands=['bio'])
def bio_cmd(message):
    user_id = message.from_user.id
    chat_id = message.chat.id
    # بدء جلسة جديدة للعضو
    user_data[user_id] = {
        "active": True,
        "step": "access",
        "access": None,
        "messages": [message.message_id]
    }

    msg = bot.send_message(chat_id, "🔑 ارسل مفتاح الـ Access (64 حرف Hex):")
    user_data[user_id]["messages"].append(msg.message_id)


# =========================
# متابعة خطوات /bio
# =========================
@bot.message_handler(
    func=lambda m: (
        m.from_user.id in user_data and 
        user_data[m.from_user.id].get("active", False) and 
        not (m.text and m.text.startswith("/"))
    ), 
    content_types=['text']
)
def handle_bio_steps(message):
    user_id = message.from_user.id
    chat_id = message.chat.id

    
        cleanup(user_id, chat_id)
        return

    user_data[user_id]["messages"].append(message.message_id)
    step = user_data[user_id].get("step")

    
        access = user_data[user_id]["access"]
        bio_text = message.text.strip()

        temp_msg = bot.send_message(chat_id, "⏳ جاري تغيير البايو...")
        
            else:
                message_text = f"❌ فشل الاتصال بالـ API. Status code: {response.status_code}"
        except Exception as e:
            message_text = f"⚠️ حدث خطأ أثناء الاتصال: {e}"

        # إرسال النتيجة
        bot.send_message(chat_id, message_text + "\n\nᗪΞV BY ⚙️ MOH </> MOH")

        # تنظيف الرسائل المؤقتة
        cleanup(user_id, chat_id)
    
# ------------------ أمر /start و /help ------------------
@bot.message_handler(commands=['start', 'help'])
def send_start_help(message):
    first = message.from_user.first_name or ""
    last = message.from_user.last_name or ""
    full_name = (first + " " + last).strip()

    msg = f"""
👤 الطالب: 

{full_name}

✨ اهلا بيك/ي في بوت S 1 X ＡＭＩＮＥ ✨

⚡ الأوامر المتاحة:
🤙 /like UID     - لاضافه الليكات للحساب


🆔 /spam UID     - سبام اللاعب


🆔 /info UID     - معلومات اللاعب


🛡 /check UID    - فحص الحظر


📌 /bio                 - تغيير البايو


Contact Developers:
DEV BY ⚙️ [B12_MOH™](https://t.me/+RxTcBSuwss83MWI0)
"""
    bot.send_message(message.chat.id, msg, parse_mode="Markdown")

# ------------------ بدء البوت ------------------
print("✅ البوت يعمل الآن ...")
bot.infinity_polling(timeout=10, long_polling_timeout=5)