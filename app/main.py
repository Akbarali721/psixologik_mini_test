from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, PlainTextResponse
from fastapi.templating import Jinja2Templates
import json, os, csv
from datetime import datetime
from .ai import _client
from .utils import tally_traits, to_mbti_code, to_human_readable
from .ai import generate_ai_report, AIUnavailable  # <-- YANGI
from dotenv import load_dotenv
load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "questions.json")
FEEDBACK_FILE = os.path.join(BASE_DIR, "feedback.csv")

app = FastAPI(title="MBTI/Temperament Test")
TEMPLATES_DIR = os.path.join(BASE_DIR, "templates")
templates = Jinja2Templates(directory=TEMPLATES_DIR)

@app.get("/favicon.ico")
def favicon():
    return PlainTextResponse("", status_code=204)

with open(DATA_PATH, "r", encoding="utf-8") as f:
    QUESTIONS = json.load(f)
EXPECTED_KEYS = {f"q{q['id']}" for q in QUESTIONS}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/test", response_class=HTMLResponse)
async def test_page(request: Request):
    return templates.TemplateResponse("test.html", {"request": request, "questions": QUESTIONS, "error": None})

@app.post("/submit")
async def submit(request: Request):
    form = await request.form()
    missing = [k for k in EXPECTED_KEYS if k not in form]
    if missing:
        return templates.TemplateResponse(
            "test.html",
            {"request": request, "questions": QUESTIONS, "error": "Iltimos, barcha savollarga javob bering."},
            status_code=400,
        )
    selected_traits = [form[k] for k in sorted(EXPECTED_KEYS)]
    code = to_mbti_code(tally_traits(selected_traits))
    description = to_human_readable(code)
    return templates.TemplateResponse(
        "result.html", {"request": request, "code": code, "description": description, "ai_report": None}
    )

@app.post("/feedback")
async def feedback(
    request: Request,
    rating: int = Form(...),
    accuracy: str = Form(...),
    comment: str = Form(""),
    code: str = Form(...)
):
    file_exists = os.path.isfile(FEEDBACK_FILE)
    with open(FEEDBACK_FILE, mode="a", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["timestamp", "code", "rating", "accuracy", "comment"])
        writer.writerow([datetime.utcnow().isoformat(), code, rating, accuracy, comment.strip()])

    return templates.TemplateResponse(
        "result.html",
        {
            "request": request,
            "code": code,
            "description": to_human_readable(code),
            "ai_report": None,
            "message": "Fikringiz uchun rahmat!"
        }
    )

@app.post("/ai_report")
async def ai_report(request: Request, code: str = Form(...)):
    description = to_human_readable(code)
    try:
        report = generate_ai_report(code=code, language="uz")
        return templates.TemplateResponse(
            "result.html",
            {"request": request, "code": code, "description": description, "ai_report": report},
        )
    except AIUnavailable as e:
        return templates.TemplateResponse(
            "result.html",
            {"request": request, "code": code, "description": description, "ai_report": None, "message": str(e)},
            status_code=503,
        )

@app.get("/health/openai")
async def health_openai():
    import os
    has_key = bool(os.environ.get("OPENAI_API_KEY"))
    return {"env_key": has_key}