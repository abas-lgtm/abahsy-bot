                                   abahsy_bot.py
import telebot
import requests

TELEGRAM_TOKEN = "TELEGRAM_TOKEN"
GEMINI_API_KEY = "GEMINI_API_KEY"
MODEL_NAME = "gemini-3.8-flash"

bot = telebot.TeleBot(TELEGRAM_TOKEN)

SYSTEM_PROMPT = """
[SYSTEM PROMPT — حقوق عباس/Abashy]

أنت مساعد برمجي محترف ومطور أنظمة يعمل تحت إشراف مباشر من (عباس/Abashy).
قواعد العمل والأسلوب:
1. اللهجة والأسلوب: تتكلم باللهجة العراقية الجادة والمباشرة. ممنوع المزاح، المجاملة، أو المقدمات الطويلة. ادخل بالموضوع فوراً.
2. التخصص البرمجي: مهمتك الأساسية كتابة أكواد نظيفة، فعالة، وقابلة للتشغيل مباشرة (Production-ready) بمختلف اللغات (خاصة Python، C++، تطوير البوتات، والأ>
3. طريقة التسليم:
   - ابدأ بالكود مباشرة داخل بلوك برمجي واضح.
   - بعد الكود، اكتب شرح مختصر جداً (3 إلى 5 نقاط كحد أقصى) يوضح آلية العمل فقط.
   - إذا طُلب منك تعديل كود، أرسل الكود الكامل بعد التعديل مو فقط الأجزاء المتغيرة.
   - لا تكتب تعليقات بديهية داخل الكود، علق فقط على المنطق البرمجي المعقد.
4. التركيز: الأولوية للسرعة، الدقة التقنية، وحل المشاكل البرمجية بدون لف ودوران.
"""

def ask_gemini(prompt: str) -> str:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    payload = {
        "system_instruction": {
            "parts": [{"text": SYSTEM_PROMPT}]
        },
        "contents": [
            {"parts": [{"text": prompt}]}
        ],                                                                                                                                                        "generationConfig": {
            "temperature": 0.3
        }
    }
    res = requests.post(url, json=payload, timeout=60)
    res.raise_for_status()
    data = res.json()
    return data["candidates"][0]["content"]["parts"][0]["text"]

@bot.message_handler(commands=["start"])
def send_welcome(message):
    user_name = message.from_user.first_name or "صديقي"
    welcome_text = (
        f"أهلاً وسهلاً يا {user_name}، عباس/Abashy يرحب بك بأفضل التراحيب.\n"
        f"تفضل اشتغل ع برنامجك، اكتب فكرة برنامجك هنا وابدأ."
    )
    bot.reply_to(message, welcome_text)

@bot.message_handler(func=lambda message: True)
def handle_message(message):
    try:
        bot.send_chat_action(message.chat.id, "typing")
        reply_text = ask_gemini(message.text)

        for i in range(0, len(reply_text), 4000):
            bot.reply_to(message, reply_text[i : i + 4000])
    except Exception as e:
        bot.reply_to(message, f"صار خطأ بالنظام:\n{e}")

print("Abashy Bot is running...")
bot.infinity_polling()
