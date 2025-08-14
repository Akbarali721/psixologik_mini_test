from collections import Counter
from typing import Dict, List

PAIR_MAP = [("E", "I"), ("S", "N"), ("T", "F"), ("J", "P")]

MBTI_DESCRIPTIONS = {
    "ESTJ": "Tartibli, mas'uliyatli, amaliy natijaga yo‘naltirilgan.",
    "ENTJ": "Rahbarlik qobiliyati kuchli, strategik fikrlaydi.",
    "ESFJ": "Odamlar bilan ishlashni yoqtiradi, g‘amxo‘r va tashkiliy.",
    "ENFJ": "Empatik lider, boshqalarga ilhom beradi.",
    "ISTJ": "Ishonchli, aniq rejalaydi, faktlarga suyanadi.",
    "INTJ": "Mustaqil strateg, tizimli fikrli.",
    "ISFJ": "Tinch, e'tiborli, xizmat ko‘rsatishga moyil.",
    "INFJ": "Ma'no izlovchi, chuqur fikrli va sezgir.",
    "ESTP": "Harakatga moyil, muammolarni joyida hal qiladi.",
    "ESFP": "Ochiqko‘ngil, hozirgi ondan zavqlanadi.",
    "ENTP": "Ijodkor muhokamachi, g‘oya generatori.",
    "ENFP": "Ilhomli, qadriyatlarga sodiq, moslashuvchan.",
    "ISTP": "Analitik ustaxona, amaliy muammolarni hal qiladi.",
    "ISFP": "Tinch ijodkor, qadriyatga sodiq, mulohazali.",
    "INTP": "Tadqiqotchi, mantiqiy g‘oya yaratadi.",
    "INFP": "Idealist, ma'naviy maqsadli, sezgir."
}


def tally_traits(selected_traits: List[str]) -> Dict[str, int]:
    return Counter(selected_traits)


def to_mbti_code(trait_counts: Dict[str, int]) -> str:
    code = []
    for a, b in PAIR_MAP:
        a_val = trait_counts.get(a, 0)
        b_val = trait_counts.get(b, 0)
        code.append(a if a_val >= b_val else b)
    return "".join(code)


def to_human_readable(code: str) -> str:
    return MBTI_DESCRIPTIONS.get(code, "Sizning tipingiz bo‘yicha qisqa ta'rif topilmadi, lekin bu normal holat — savollar sonini ko‘paytirish mumkin.")