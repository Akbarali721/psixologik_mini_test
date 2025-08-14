import os
from openai import OpenAI
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

class AIUnavailable(Exception):
    pass
PROJECT_ROOT=Path(__file__).resolve().parents[1]
ENV_PATH=PROJECT_ROOT /".env"
load_dotenv(dotenv_path=ENV_PATH)


API_KEY = os.environ.get("OPENAI_API_KEY")
_client = OpenAI(api_key=API_KEY) if API_KEY else None

def generate_ai_report(code: str, language: str = "uz") -> str:
    if not _client:
        raise AIUnavailable("AI hozircha yoqilmagan: OPENAI_API_KEY o'rnatilmagan.")

    system = (
        "Siz tajribali psixolog maslahatchisiz. Foydalanuvchiga sodda, foydali va aniq maslahatlar bering. "
        "Matn tilini foydalanuvchining tiliga moslang. Boshqa tiplarni tilga olmay, aynan shu foydalanuvchiga yo'naltiring."
    )
    user = (
        f"Foydalanuvchining MBTI tipi: {code}.\n"
        f"Til kodi: {language}.\n\n"
        "3 bo'limdan iborat qisqa hisobot yozing (300-500 so'z):\n"
        "1) Umumiy tavsif (kuchli tomonlar)\n"
        "2) Ish/uslub bo'yicha tavsiyalar\n"
        "3) Rivojlanish uchun 3 ta aniq qadam\n"
        "Ohang: do'stona, motivatsion, ammo aniq."
    )

    resp = _client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        temperature=0.7,
        max_tokens=700,
    )
    return resp.choices[0].message.content.strip()
