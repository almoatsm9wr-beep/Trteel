import requests
import time

TOKEN = "8658756812:AAGZZoeOTS9k4RoiUp0ftbrezSqallPQSno"
CHAT_ID = "-1003980950185"

ayah_number = 1

def get_ayah():
    global ayah_number
    
    if ayah_number > 6236:
        ayah_number = 1

    url = f"http://api.alquran.cloud/v1/ayah/{ayah_number}/quran-simple-clean"
    response = requests.get(url).json()
    
    text = response["data"]["text"]

    # إضافة أقواس للآية
    formatted_text = f"﴿ {text} ﴾"

    ayah_number += 1

    return formatted_text

def send_message():
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    data = {
        "chat_id": CHAT_ID,
        "text": get_ayah()
    }
    requests.post(url, data=data)

while True:
    send_message()
    time.sleep(60)