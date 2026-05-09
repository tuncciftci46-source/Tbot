import telebot

BOT_TOKEN = "8328008803:AAESLFPVvASmS5pvHFacjpBFV2RccWbGLoo"
bot = telebot.TeleBot(BOT_TOKEN)

# Sabit fikstür ve analizler
fixtures = {
    "bugun": [
        {"lig":"Premier League","saat":"20:00","home":"Arsenal","away":"Liverpool",
         "analiz":{"MS1":"46%","MSX":"24%","MS2":"30%","KG Var":"69%","KG Yok":"31%","xG":"2.2"}},
        {"lig":"Süper Lig","saat":"19:00","home":"Beşiktaş","away":"Trabzonspor",
         "analiz":{"MS1":"41%","MSX":"29%","MS2":"30%","KG Var":"71%","KG Yok":"29%","xG":"2.5"}},
        {"lig":"Bundesliga","saat":"21:30","home":"Bayern Münih","away":"Dortmund",
         "analiz":{"MS1":"55%","MSX":"22%","MS2":"23%","KG Var":"66%","KG Yok":"34%","xG":"2.8"}}
    ],
    "yarin": [
        {"lig":"La Liga","saat":"21:00","home":"Real Madrid","away":"Valencia",
         "analiz":{"MS1":"61%","MSX":"19%","MS2":"20%","KG Var":"64%","KG Yok":"36%","xG":"2.7"}},
        {"lig":"Serie A","saat":"22:00","home":"Inter","away":"Napoli",
         "analiz":{"MS1":"49%","MSX":"26%","MS2":"25%","KG Var":"72%","KG Yok":"28%","xG":"2.6"}},
        {"lig":"Süper Lig","saat":"20:00","home":"Galatasaray","away":"Fenerbahçe",
         "analiz":{"MS1":"52%","MSX":"23%","MS2":"25%","KG Var":"74%","KG Yok":"26%","xG":"2.9"}}
    ],
    "hafta": [
        {"lig":"Premier League","saat":"18:00","home":"Chelsea","away":"Man City",
         "analiz":{"MS1":"44%","MSX":"27%","MS2":"29%","KG Var":"70%","KG Yok":"30%","xG":"2.4"}},
        {"lig":"La Liga","saat":"19:00","home":"Barcelona","away":"Sevilla",
         "analiz":{"MS1":"57%","MSX":"21%","MS2":"22%","KG Var":"68%","KG Yok":"32%","xG":"2.6"}},
        {"lig":"Serie A","saat":"20:00","home":"Juventus","away":"Milan",
         "analiz":{"MS1":"48%","MSX":"26%","MS2":"26%","KG Var":"71%","KG Yok":"29%","xG":"2.5"}},
        {"lig":"Bundesliga","saat":"21:00","home":"Leipzig","away":"Leverkusen",
         "analiz":{"MS1":"50%","MSX":"25%","MS2":"25%","KG Var":"69%","KG Yok":"31%","xG":"2.7"}},
        {"lig":"Süper Lig","saat":"22:00","home":"Adana Demirspor","away":"Başakşehir",
         "analiz":{"MS1":"42%","MSX":"28%","MS2":"30%","KG Var":"73%","KG Yok":"27%","xG":"2.3"}}
    ]
}

def format_matches(day):
    msg = f"📅 {day.upper()} maçları ve analizler:\n\n"
    matches = []
    for f in fixtures[day]:
        msg += f"🏆 {f['lig']} | ⏰ {f['saat']}\n"
        msg += f"{f['home']} vs {f['away']}\n"
        a = f["analiz"]
        msg += f"🏠 MS1: {a['MS1']} | 🤝 MSX: {a['MSX']} | 🚀 MS2: {a['MS2']}\n"
        msg += f"⚽ KG Var: {a['KG Var']} | ❌ KG Yok: {a['KG Yok']} | 📊 xG: {a['xG']}\n\n"
        max_prob = max(int(a['MS1'].strip('%')), int(a['MSX'].strip('%')), int(a['MS2'].strip('%')))
        matches.append({"home":f["home"],"away":f["away"],"prob":max_prob})
    top_matches = sorted(matches, key=lambda x: x["prob"], reverse=True)[:5]
    msg += "🔥 En yüksek tutma olasılığı Top 5 maç:\n\n"
    for m in top_matches:
        msg += f"{m['home']} vs {m['away']} | 📈 {m['prob']}%\n"
    return msg

@bot.message_handler(commands=['bugun'])
def bugun_handler(message):
    bot.reply_to(message, format_matches("bugun"))

@bot.message_handler(commands=['yarin'])
def yarin_handler(message):
    bot.reply_to(message, format_matches("yarin"))

@bot.message_handler(commands=['hafta'])
def hafta_handler(message):
    bot.reply_to(message, format_matches("hafta"))

bot.polling()
