import requests
import time
import random

URL = "https://www.alza.cz/hracky/pokemon-mega-evolution-ascended-heroes/18920247.htm"

TOKEN = "8628002678:AAF4ZlgQH3V_U-j3hbhFA-NVxBgLbbdpOag"
CHAT_ID = "7620993131"

def send(msg):
    requests.get(
        f"https://api.telegram.org/bot{TOKEN}/sendMessage",
        params={"chat_id": CHAT_ID, "text": msg}
    )

def check():
    r = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"})
    text = r.text.lower()

    return "skladem" in text

send("🟢 Sniper spuštěn")

while True:
    try:
        if check():
            send("🔥 DROP! Něco je SKLADEM na Alze!")
            break

        time.sleep(random.randint(60, 120))

    except:
        time.sleep(60)
