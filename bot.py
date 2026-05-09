from telegram.ext import Updater, CommandHandler
import datetime

BOT_TOKEN = "8328008803:AAESLFPVvASmS5pvHFacjpBFV2RccWbGLoo"

def analiz(update, context):
    today = datetime.date.today().strftime("%d %B %Y")
    mesaj = f"""⚽ {today} Günün Analizleri
- Galatasaray vs Antalyaspor → MS: 1, KG: Var, Üst
- Beşiktaş vs Trabzonspor → MS: X, KG: Var, Üst
- Konyaspor vs Fenerbahçe → MS: 2, KG: Yok, Alt
"""
    update.message.reply_text(mesaj)

def canli(update, context):
    mesaj = """📡 Canlı Analiz
Real Madrid 1 : 0 Barcelona
xG: 0.9 - 0.7
Analiz: Dengeli maç, ev sahibi az farkla önde.
"""
    update.message.reply_text(mesaj)

if __name__ == "__main__":
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("analiz", analiz))
    dp.add_handler(CommandHandler("canli", canli))

    updater.start_polling()
    updater.idle()
