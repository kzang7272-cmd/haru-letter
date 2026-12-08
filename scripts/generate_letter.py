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
        print(f"Weather fetch failed (fallback to season only): {e}")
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


def generate_with_gemini(api_key: str, date_str: str, weather_info: str) -> dict:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
    prompt = f"""
오늘은 {date_str}입니다.
실제 아침 날씨 정보: [{weather_info}]

위 날짜와 실제 날씨 분위기를 담아 한국어 아침 편지 1편을 쓰고, 그 편지의 여운·감정과 자연스럽게 이어지는 짧은 영어 한 문장을 만들어 주세요.

중요 규칙:
1. 실제 날씨와 모순되는 묘사(예: 비가 오는데 맑은 햇살, 서리 등)는 절대 쓰지 마세요.
2. 지명(도시 이름)은 본문에 직접 쓰지 말고, 날씨와 계절의 감각만 자연스럽게 녹여주세요.
3. 영어 문장은 '카페 주문', '길 묻기', '공항 체크인' 같은 딱딱한 실용 회화를 피하세요. 대신 위 편지 글의 핵심 메시지나 따뜻한 감성을 일상에서 그대로 담백하게 건넬 수 있는 짧은 영어 문장(6~11단어 내외)으로 작성하세요.
4. situation 항목에는 딱딱한 장소명 대신 편지와 연결되는 짧은 테마를 적으세요 (예: "오늘의 마음 · 여유", "비 오는 아침 · 다독임", "하루의 시작 · 응원").
5. dialogue 항목은 위 영어 문장을 써서 가족·친구·여행 동행과 따뜻하게 주고받는 짧은 두 줄 대화로 작성하세요.
6. 반드시 순수 JSON 객체 1개만 반환하세요(마크다운 코드블록 없이).

키 형식:
{{
  "title": "짧고 따뜻한 아침 글 제목",
  "body": "2~3문단 분량의 명언/시/짧은 에세이 (문단 사이는 \\n\\n)",
  "closing": "한 줄 맺음말",
  "situation": "오늘의 마음 · 키워드",
  "eng": "편지의 여운과 어울리는 따뜻한 짧은 영어 문장",
  "pron": "[한글 발음 표기]",
  "meaning": "자연스러운 한국어 뜻",
  "dialogue": "A: 영어\\nB: 영어 (괄호 안에 한글 뜻)"
}}
""".strip()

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

    parsed = json.loads(text)
    numeric_id = int(date_str.replace("-", ""))

    return {
        "id": numeric_id,
        "date": date_str,
        "weather": weather_info,
        "title": str(parsed.get("title", "오늘의 하루편지")).strip(),
        "body": str(parsed.get("body", "")).strip(),
        "closing": str(parsed.get("closing", "오늘도 평안한 하루 보내세요.")).strip(),
        "situation": str(parsed.get("situation", "오늘의 마음 · 여유")).strip(),
        "eng": str(parsed.get("eng", "Take your time, there's no rush.")).strip(),
        "pron": str(parsed.get("pron", "[테이크 유어 타임, 데어즈 노 러쉬.]")).strip(),
        "meaning": str(parsed.get("meaning", "천천히 하세요, 서두를 필요 없어요.")).strip(),
        "dialogue": str(parsed.get("dialogue", "")).strip(),
    }


def send_telegram(token: str, chat_id: str, entry: dict, site_url: str):
    if not token or not chat_id:
        return

    link_line = f"\n👉 편지 열기: {site_url}" if site_url else ""
    msg = (
        f"☀️ *정원의 하루편지* ({entry['date']})\n"
        f"*{entry['title']}*\n\n"
        f"🌿 {entry['eng']}\n"
        f"{entry['pron']} · {entry['meaning']}"
        f"{link_line}"
    )

    url = f"[https://api.telegram.org/bot](https://api.telegram.org/bot){token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": msg,
        "parse_mode": "Markdown",
        "disable_web_page_preview": False,
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        resp.read()


def main():
    today_str = datetime.now(KST).strftime("%Y-%m-%d")
    force_run = os.getenv("FORCE_RUN", "false").lower() == "true"
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    tg_token = os.getenv("TELEGRAM_BOT_TOKEN", "").strip()
    tg_chat_id = os.getenv("TELEGRAM_CHAT_ID", "").strip()
    site_url = os.getenv("SITE_URL", "").strip()

    letters = load_letters()
    existing_idx = next((i for i, item in enumerate(letters) if item.get("date") == today_str), None)

    if existing_idx is not None and not force_run:
        print(f"Entry for {today_str} already exists. Skipping.")
        return

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing.")

    weather_info = get_current_weather()
    print(f"Fetched weather: {weather_info}")

    new_entry = generate_with_gemini(api_key, today_str, weather_info)

    if existing_idx is not None:
        letters[existing_idx] = new_entry
    else:
        letters.insert(0, new_entry)

    save_letters(letters)
    print(f"Saved letter for {today_str}: {new_entry['title']}")

    try:
        send_telegram(tg_token, tg_chat_id, new_entry, site_url)
        print("Telegram notification sent.")
    except urllib.error.URLError as e:
        print(f"Telegram send failed (non-fatal): {e}")


if __name__ == "__main__":
    main()
    
