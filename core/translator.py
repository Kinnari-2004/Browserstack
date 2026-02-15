import requests
from config import RAPID_API_KEY, RAPID_API_HOST

def translate_title(text):
    url = "https://google-translate113.p.rapidapi.com/api/v1/translator/text"

    payload = {
        "from": "es",
        "to": "en",
        "text": text
    }

    headers = {
        "x-rapidapi-key": RAPID_API_KEY,
        "x-rapidapi-host": RAPID_API_HOST,
        "Content-Type": "application/json"
    }

    response = requests.post(url, json=payload, headers=headers)
    data = response.json()

    return data.get("trans", "")
