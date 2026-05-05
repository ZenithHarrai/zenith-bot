# ZenithHarrai Bot - Free Server Deploy လမ်းညွှန်

## Option 1: Koyeb (အကောင်းဆုံး Free Option)

### အဆင့် ၁: Koyeb Account ဖွင့်ရန်
1. https://www.koyeb.com သွားပါ
2. "Sign Up" နှိပ်ပြီး GitHub account နဲ့ ဝင်ပါ

### အဆင့် ၂: GitHub Repository တင်ရန်
1. https://github.com သွားပါ
2. "New Repository" ဖန်တီးပါ (repo name: `zenith-bot`)
3. ငါပေးထားတဲ့ files တွေကို upload လုပ်ပါ:
   - `zenith_harrai_bot.py`
   - `requirements.txt`
   - `Dockerfile`

### အဆင့် ၃: Koyeb မှာ Deploy လုပ်ရန်
1. Koyeb Dashboard ဝင်ပါ
2. "Create App" နှိပ်ပါ
3. "GitHub" ရွေးပါ
4. မင်းရဲ့ `zenith-bot` repo ကို ရွေးပါ
5. Builder: "Dockerfile" ရွေးပါ
6. Instance type: "Free" ရွေးပါ
7. "Deploy" နှိပ်ပါ

ပြီးပါပြီ! Bot 24/7 run နေမယ်။

---

## Option 2: Render (အလွယ်ဆုံး)

### အဆင့် ၁: Render Account ဖွင့်ရန်
1. https://render.com သွားပါ
2. GitHub account နဲ့ Sign Up လုပ်ပါ

### အဆင့် ၂: Deploy လုပ်ရန်
1. Dashboard မှာ "New +" > "Background Worker" ရွေးပါ
2. GitHub repo ချိတ်ပါ
3. Build Command: `pip install -r requirements.txt`
4. Start Command: `python zenith_harrai_bot.py`
5. Instance Type: "Free" ရွေးပါ
6. "Create Background Worker" နှိပ်ပါ

---

## Option 3: PythonAnywhere (အရိုးရှင်းဆုံး)

1. https://www.pythonanywhere.com သွားပါ
2. Free account ဖွင့်ပါ
3. "Files" tab ဝင်ပြီး `zenith_harrai_bot.py` နဲ့ `requirements.txt` upload လုပ်ပါ
4. "Consoles" > "Bash" ဖွင့်ပါ
5. `pip install aiogram` ရိုက်ပါ
6. "Tasks" tab ဝင်ပြီး Always-on task အနေနဲ့ `python /home/yourusername/zenith_harrai_bot.py` ထည့်ပါ

---

## မှတ်ချက်
- Koyeb နဲ့ Render က free tier မှာ sleep mode ဝင်နိုင်တယ်၊ ဒါပေမယ့် Telegram bot polling ဆိုတော့ ပြဿနာ မရှိဘူး
- Credit card မလိုဘူး (Koyeb free tier)
- Bot token ကို environment variable အနေနဲ့ ထည့်ချင်ရင် code မှာ `os.environ.get("BOT_TOKEN")` သုံးလို့ရတယ်
