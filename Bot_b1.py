import os
import json
import urllib.parse
import urllib.request
from datetime import date

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["B1_CHAT_ID"]

with open("topics_365_b1(1).json", encoding="utf-8") as f:
    topics = json.load(f)["topics"]

today = date.today()
day_number = today.timetuple().tm_yday

topic = topics[day_number - 1]

def bullets(items):
    return "\n".join("• " + item for item in items)

message = f"""🇩🇪 DEUTSCH B1 – TAGESAUFGABE #{day_number}

📌 THEMA
{topic["title"]}

🗣 SPRECHEN
{topic["speaking"]["questions"][0]}
{topic["speaking"]["questions"][1]}

🎤 Aufgabe:
{topic["speaking"]["task"]}

✍️ SCHREIBEN
📄 Format: {topic["writing"]["format"]}
📏 Länge: {topic["writing"]["word_count"]}

📝 Aufgabe:
{topic["writing"]["task"]}

🔎 Achte auf:
{bullets(topic["writing"]["checklist"])}

📚 WORTSCHATZ
{bullets(topic["vocabulary"])}

🔹 REDEMITTEL
{bullets(topic["redemittel"])}

🧩 GRAMMATIK
{topic["grammar"]}

🇩🇪 Viel Erfolg!
"""

url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

data = urllib.parse.urlencode({
    "chat_id": CHAT_ID,
    "text": message
}).encode()

with urllib.request.urlopen(url, data=data, timeout=30) as response:
    print(response.read().decode("utf-8"))

