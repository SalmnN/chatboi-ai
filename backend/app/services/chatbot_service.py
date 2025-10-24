from openai import OpenAI
from dotenv import load_dotenv
import os

import urllib.parse

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# def get_bot_response(user_input: str) -> str:
#     try:
#         completion = client.chat.completions.create(
#             model="gpt-3.5-turbo",
#             messages=[
#                 {"role": "system", "content": "Kamu adalah asisten AI yang ramah dan membantu."},
#                 {"role": "user", "content": user_input}
#             ],
#         )
#         return completion.choices[0].message.content.strip()
#     except Exception as e:
#         print("Error:", e)
#         return "Maaf, sistem AI mengalami kendala."


def get_bot_response(user_input: str) -> str:
    """
    Chatbot dummy yang merespons dengan gaya AI dan menyertakan link pencarian Google.
    """
    # Buat link Google otomatis
    query = urllib.parse.quote(user_input)
    google_link = f"https://www.google.com/search?q={query}"

    # Logika dasar agar terasa seperti AI
    lower_input = user_input.lower()
    if "halo" in lower_input or "hai" in lower_input:
        response = "Hai! Senang bisa ngobrol denganmu 😊"
    elif "cuaca" in lower_input:
        response = "Untuk info cuaca terkini, kamu bisa cek di link berikut 🌦️"
    elif "siapa" in lower_input or "apa" in lower_input or "bagaimana" in lower_input:
        response = f"Aku belum bisa memberikan jawaban pasti, tapi kamu bisa menemukan info lebih lanjut di sini 👉 {google_link}"
    else:
        response = f"Aku belum yakin, tapi mungkin kamu bisa temukan jawabannya di sini 🔍 {google_link}"

    return response
