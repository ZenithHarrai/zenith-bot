import asyncio
import logging
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# ===== CONFIG =====
BOT_TOKEN = "7740146083:AAHn9sxdhep2M3hs5RUnBYq6nimUWLxSGro"
PORT = 10000
# ==================


# Simple web server to keep Render happy
class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b'ZenithHarrai Bot is running!')

    def log_message(self, format, *args):
        pass


def run_web_server():
    server = HTTPServer(('0.0.0.0', PORT), HealthHandler)
    server.serve_forever()

# Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Bot and Dispatcher
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Inline Keyboard
def get_inline_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🌐 Website သွားရန်",
                url="https://zenithharraishop.com"
            )
        ],
        [
            InlineKeyboardButton(
                text="👨‍💻 Owner နှင့် တိုက်ရိုက်ပြောရန်",
                url="https://t.me/ZenithHarrai"
            )
        ]
    ])
    return keyboard


# /start command handler
@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    user_name = message.from_user.first_name or "Customer"
    welcome_text = (
        f"မင်္ဂလာပါ {user_name}! 🎮✨\n\n"
        f"ZenithHarrai Shop မှ ကြိုဆိုပါတယ်!\n\n"
        f"Dia / UC အပြင် တခြားသော Game Items တွေကိုလည်း "
        f"စျေးသက်သာပြီး စိတ်ချစွာ ဝယ်ယူနိုင်ပါတယ်။ 💎\n\n"
        f"ငွေဖြည့်လိုပါက သင့်ရဲ့ Order ID ကို ဒီမှာ ပို့ပေးပါ {user_name}။\n"
        f"Admin အဖွဲ့မှ အမြန်ဆုံး ဆောင်ရွက်ပေးပါမည်။ 💞"
    )
    await message.answer(welcome_text, reply_markup=get_inline_keyboard())


# Message handler (Order ID detection)
@dp.message()
async def handle_order_id(message: types.Message):
    try:
        message_text = message.text.strip() if message.text else ""

        if not message_text:
            await message.answer("Order ID ကို စာသားဖြင့် ပို့ပေးပါ။")
            return

        reply_text = (
            f"လူကြီးမင်း၏ အမှာစာ (Order ID: {message_text}) ကို လက်ခံရရှိပါပြီ။ ✨\n\n"
            f"ငွေဖြည့်သွင်းမှု မှားယွင်းမှုမရှိစေရန်နှင့် လုံခြုံစိတ်ချရစေရန်အတွက် "
            f"ကျွန်ုပ်တို့၏ Admin အဖွဲ့သားများမှ အသေးစိတ် စစ်ဆေးနေပါပြီ။ 🔍\n\n"
            f"🕒 စောင့်ဆိုင်းချိန် (၃ မိနစ် မှ ၁၃ မိနစ်) အတွင်း အမြန်ဆုံး ဆောင်ရွက်ပေးပါမည်။\n\n"
            f"ခဏတာ စောင့်ဆိုင်းပေးခြင်းအတွက် ကျေးဇူးတင်ရှိပါသည်။ 💞"
        )

        await message.answer(reply_text, reply_markup=get_inline_keyboard())

    except Exception as e:
        logger.error(f"Error handling message: {e}")
        await message.answer("တစ်ခုခု မှားယွင်းနေပါသည်။ ထပ်မံ ကြိုးစားပေးပါ။")


# Main function
async def main():
    # Start web server in background thread
    web_thread = threading.Thread(target=run_web_server, daemon=True)
    web_thread.start()
    logger.info(f"Web server started on port {PORT}")

    logger.info("Bot is starting...")
    try:
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Bot error: {e}")
    finally:
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
