import requests
import time
from telegram import Bot

BOT_TOKEN = "8305523503:AAF9-0VnTCU2aBU_MmPVJY8FQrtMpqmvgWs"
CHANNEL = "@prediksibola968"

bot = Bot(token=BOT_TOKEN)

def kirim_jadwal():
    url = "https://www.scorebat.com/video-api/v3/"
    data = requests.get(url).json()

    pesan = "⚽ JADWAL PERTANDINGAN BOLA ⚽\n\n"

    for m in data["response"][:10]:
        pesan += f"🏆 {m['competition']}\n"
        pesan += f"⚔️ {m['title']}\n"
        pesan += f"🕒 {m['date']}\n\n"

    bot.send_message(chat_id=CHANNEL, text=pesan)

print("Bot aktif...")
while True:
    kirim_jadwal()
    time.sleep(3600)  # update tiap 1 jam
