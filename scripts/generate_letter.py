import json
import os
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
LETTERS_PATH = ROOT_DIR / "letters.json"
KST = timezone(timedelta(hours=9))

DEFAULT_LAT = "35.8562"
DEFAULT_LON = "129.2247"
DEFAULT_CITY = "경주"

WEATHER_CODE_MAP = {
    0: "맑음",
    1: "대체로 맑음",
    2: "구름 조금",
    3: "흐림",
    45: "안개",
    48: "짙은 안개",
    51: "가벼운 이슬비",
    53: "이슬비",
    55: "강한 이슬비",
    61: "약한 비",
    63: "비",
    65: "강한 비",
    66: "약한 어는 비",
    67: "강한 어는 비",
    71: "약한 눈",
    73: "눈",
    75: "많은 눈",
    77: "싸락눈",
    80: "약한 소나기",
    81: "소나기",
    82: "강한 소나기",
    85: "약한 눈보라",
    86: "강한 눈보라",
    95: "뇌우",
    96: "우박을 동반한 뇌우",
    99: "강한 우박과 뇌우",
}

# 실제로 쓰이지 않는 어색한 조어만 바른 표준어로 치환
NON_STANDARD_WORDS = {
    "가만함": "고요함",
    "가만함이": "고요함이",
    "가만함을": "고요함을",
    "가만함으로": "고요함으로",
}


def sanitize_korean_text(text: str) -> str:
    if not text:
        return text
    for bad, good in NON_STANDARD_WORDS.items():
        text = text.replace(bad, good)
    return text.strip()


def get_current_weather() -> str:
    lat = os.getenv("WEATHER_LAT", DEFAULT_LAT).strip() or DEFAULT_LAT
    lon = os.getenv("WEATHER_LON", DEFAULT_LON).strip() or DEFAULT_LON
    city = os.getenv("WEATHER_CITY", DEFAULT_CITY).strip() or DEFAULT_CITY

    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,precipitation,weather_code"
        f"&timezone=Asia%2FSeoul"
    )

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "HaruLetterBot/1.0"})
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))

        current = data.get("current", {})
        temp = current.get("temperature_2m")
        precip = current.get("precipitation", 0)
        code = current.get("weather_code", -1)
        desc = WEATHER_CODE_MAP.get(code, "흐리거나 변화 있는 날씨")

        rain_note = f", 강수량 {precip}mm" if precip and precip > 0 else ""
        return f"{city} 현재 아침 날씨: {desc}, 기온 {temp}°C{rain_note}"
    except Exception as e:
        print(f"Weather fetch failed: {e}")
        return "실시간 날씨 정보 없음 (현재 계절과 날짜에 맞춰 자연스럽게 작성)"


def load_letters():
    if not LETTERS_PATH.exists():
        return []
    try:
        data = json.loads(LETTERS_PATH.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except Exception:
        return []


def save_letters(data):
    LETTERS_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def discover_models(api_key: str) -> list:
    fallback = ["gemini-2.5-flash", "gemini-2.5-flash-lite", "gemini-2.0-flash"]
    url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=20) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
        found = []
        for m in raw.get("models", []):
            methods = m.get("supportedGenerationMethods", [])
            name = m.get("name", "").replace("models/", "")
            if "generateContent" in methods and "flash" in name and "tts" not in name and "image" not in name:
                found.append(name)
        return found if found else fallback
    except Exception as e:
        print(f"Model discovery failed: {e}")
        return fallback


def call_gemini_model(model_name: str, api_key: str, prompt: str) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    with urllib.request.urlopen(req, timeout=45) as resp:
        raw = json.loads(resp.read().decode("utf-8"))

    text = raw["candidates"][0]["content"]["parts"][0]["text"].strip()
    if text.startswith("```"):
        text = text.strip("`").replace("json", "", 1).strip()

    return json.loads(text)


def build_fallback_entry(date_str: str, weather_info: str) -> dict:
    numeric_id = int(date_str.replace("-", ""))
    return {
        "id": numeric_id,
        "date": date_str,
        "weather": weather_info,
        "title": "겨울 아침, 마음을 다독이는 첫 호흡",
        "body": "차가운 아침 공기를 깊게 들이마시며 오늘 해야 할 일들을 차분히 내려놓습니다. 서두르지 않아도 괜찮습니다.\n\n지금 눈앞에 놓인 작은 일 하나를 정성껏 매듭짓는 것만으로 하루는 충분히 단단해집니다.",
        "closing": "오늘도 나만의 호흡으로 평안히 걸어가시길 바랍니다.",
        "quote": "천천히 가는 것을 두려워하지 말고, 멈춰 서는 것만을 두려워하라.",
        "quoteAuthor": "— 중국 옛 격언",
        "situation": "오늘의 마음 · 차분한 시작",
        "eng": "I move at my own steady pace today.",
        "pron": "[아이 무브 앳 마이 오운 스테디 페이스 투데이.]",
        "meaning": "오늘 나는 나만의 꾸준한 걸음걸이로 나아갑니다.",
        "dialogue": "A: Ready for a busy day ahead? (오늘 바쁜 하루 준비되셨나요?)\nB: I move at my own steady pace today. (오늘 나는 나만의 꾸준한 걸음걸이로 가려구요.)",
    }


def generate_with_gemini(api_key: str, date_str: str, weather_info: str) -> dict:
    prompt = f"""
오늘은 {date_str}입니다.
실제 아침 날씨 정보: [{weather_info}]

위 날짜와 실제 날씨 분위기를 담아 한국어 아침 편지 1편, 오늘의 한 줄 명언 1개, 그리고 편지의 여운과 이어지는 짧은 영어 한 문장을 만들어 주세요.

중요 규칙:
1. 본문(body)은 길지 않게 공백 포함 150~220자 내외(짧은 2문단, 총 3~5문장)로 여백 있게 쓰세요.
2. 본문(body)에는 시인·작가의 시 구절이나 괄호 출처 표기를 절대 넣지 마세요(창작 인용이나 오인용 방지). 오늘의 계절과 날씨 정서가 자연스럽게 스며든 순수 창작 수필 문장으로만 작성하세요.
3. 실제 날씨와 모순되는 묘사는 절대 쓰지 마세요. 또한 도시 이름이나 기온 숫자(예: 7도, 칠 도, 영하 몇 도, 몇 mm 등 일기예보식 수치)는 본문에 절대 직접 적지 말고, 서늘함·쌀쌀함·촉촉함·포근함 같은 감각으로만 풀어 쓰세요.
4. quote에는 널리 알려진 짧은 격언이나 명언 1줄을, quoteAuthor에는 검증된 인물 또는 출처(확실하지 않으면 "— 오늘의 사색")를 적으세요.
5. eng에는 딱딱한 여행·주문 회화 대신 위 편지의 감정·여운을 일상에서 담백하게 전하는 짧은 영어 문장(6~11단어 내외)을 작성하세요.
6. 다정함, 느긋함, 서늘함, 포근함 같은 자연스러운 한국어 표현은 잘 살리되, '가만함'처럼 사전에 없는 어색한 조어는 절대 쓰지 말고 품격 있는 표준 한국어만 사용하세요.
7. 순수 JSON 객체 1개만 반환하세요.

키 형식:
{{
  "title": "짧고 서정적인 아침 글 제목",
  "body": "시인·작품 인용 없이 계절과 날씨 정서를 담은 짧은 2문단 편지 (150~220자 내외, 문단 사이는 \\n\\n)",
  "closing": "여운을 남기는 한 줄 맺음말",
  "quote": "오늘의 한 줄 명언",
  "quoteAuthor": "— 말한 사람 또는 출처",
  "situation": "오늘의 마음 · 키워드",
  "eng": "편지의 여운과 어울리는 따뜻한 짧은 영어 문장",
  "pron": "[한글 발음 표기]",
  "meaning": "자연스러운 한국어 뜻",
  "dialogue": "A: 영어\\nB: 영어 (괄호 안에 한글 뜻)"
}}
""".strip()

    models = discover_models(api_key)
    print(f"Candidate models: {models}")

    parsed = None
    for model_name in models:
        try:
            print(f"Trying Gemini model: {model_name}")
            parsed = call_gemini_model(model_name, api_key, prompt)
            print(f"Succeeded with model: {model_name}")
            break
        except urllib.error.HTTPError as e:
            print(f"HTTP error with {model_name}: {e.code} {e.reason}")
            continue
        except Exception as e:
            print(f"Error with {model_name}: {e}")
            continue

    if not parsed or not isinstance(parsed, dict):
        print("All Gemini models failed. Using fallback entry.")
        return build_fallback_entry(date_str, weather_info)

    numeric_id = int(date_str.replace("-", ""))
    fallback = build_fallback_entry(date_str, weather_info)

    return {
        "id": numeric_id,
        "date": date_str,
        "weather": weather_info,
        "title": sanitize_korean_text(parsed.get("title")) or fallback["title"],
        "body": sanitize_korean_text(parsed.get("body")) or fallback["body"],
        "closing": sanitize_korean_text(parsed.get("closing")) or fallback["closing"],
        "quote": sanitize_korean_text(parsed.get("quote")) or fallback["quote"],
        "quoteAuthor": sanitize_korean_text(parsed.get("quoteAuthor")) or fallback["quoteAuthor"],
        "situation": sanitize_korean_text(parsed.get("situation")) or fallback["situation"],
        "eng": (parsed.get("eng") or fallback["eng"]).strip(),
        "pron": (parsed.get("pron") or fallback["pron"]).strip(),
        "meaning": sanitize_korean_text(parsed.get("meaning")) or fallback["meaning"],
        "dialogue": sanitize_korean_text(parsed.get("dialogue")) or fallback["dialogue"],
    }


def send_telegram_notification(entry: dict):
    bot_token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    site_url = os.getenv("SITE_URL", "[https://vivida2026.github.io](https://vivida2026.github.io)").strip()

    if not bot_token or not chat_id:
        print("Telegram credentials not set. Skipping notification.")
        return

    text = (
        f"☀️ <b>정원의 하루편지 ({entry['date']})</b>\n\n"
        f"<b>{entry['title']}</b>\n"
        f"{entry['body']}\n\n"
        f"💬 <i>{entry['eng']}</i>\n"
        f"{entry['meaning']}\n\n"
        f"👉 <a href=\"{site_url}\">정원의 하루편지 열기</a>"
    )

    url = f"[https://api.telegram.org/bot](https://api.telegram.org/bot){bot_token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": False,
    }

    try:
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            print(f"Telegram sent: {resp.status}")
    except Exception as e:
        print(f"Telegram notification failed: {e}")


def main():
    now_kst = datetime.now(KST)
    date_str = now_kst.strftime("%Y-%m-%d")
    force_run = os.getenv("FORCE_RUN", "false").lower() == "true"

    letters = load_letters()
    existing_idx = next((i for i, item in enumerate(letters) if item.get("date") == date_str), None)

    if existing_idx is not None and not force_run:
        print(f"Entry for {date_str} already exists and FORCE_RUN is false. Skipping.")
        return

    weather_info = get_current_weather()
    print(f"Date: {date_str} | Weather: {weather_info}")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        new_entry = generate_with_gemini(api_key, date_str, weather_info)
    else:
        print("GEMINI_API_KEY not found. Using fallback entry.")
        new_entry = build_fallback_entry(date_str, weather_info)

    if existing_idx is not None:
        letters[existing_idx] = new_entry
    else:
        letters.insert(0, new_entry)

    save_letters(letters)
    print(f"Saved entry for {date_str} to {LETTERS_PATH}")

    send_telegram_notification(new_entry)


if __name__ == "__main__":
    main()
