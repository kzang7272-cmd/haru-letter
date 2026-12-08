import os
import json
import urllib.request
import urllib.error
from datetime import datetime, timezone, timedelta

KST = timezone(timedelta(hours=9))
now_kst = datetime.now(KST)
today_str = now_kst.strftime("%Y-%m-%d")

LETTERS_PATH = "letters.json"

def load_letters():
    if os.path.exists(LETTERS_PATH):
        with open(LETTERS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def get_candidate_models(api_key):
    preferred = [
        "gemini-2.5-flash-lite",
        "gemini-3-flash-preview",
        "gemini-3.1-flash-lite-preview",
        "gemini-2.0-flash",
    ]
    try:
        list_url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
        with urllib.request.urlopen(list_url, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        available = []
        for m in data.get("models", []):
            methods = m.get("supportedGenerationMethods", [])
            name = m.get("name", "").replace("models/", "")
            if "generateContent" in methods and "gemini" in name:
                if not any(x in name for x in ["image", "audio", "tts", "embedding", "aqa", "robotics", "computer"]):
                    available.append(name)
        flash_first = [n for n in available if "flash" in n]
        others = [n for n in available if "flash" not in n]
        for name in flash_first + others:
            if name not in preferred:
                preferred.append(name)
    except Exception as e:
        print("Model list lookup skipped:", e)
    return preferred

def generate_with_gemini(existing_titles):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY 환경변수가 설정되지 않았습니다.")

    recent_list = ", ".join(existing_titles[:15]) if existing_titles else "없음"

    prompt = f"""당신은 매일 아침 9시에 가족과 지인들에게 배달되는 따뜻한 아침 편지 작가이자, 네이버 클립(숏폼) 크리에이터를 돕는 콘텐츠 기획자입니다.
오늘 날짜는 {today_str}입니다.

아래 3가지 항목을 JSON 형식으로만 작성해 주세요.
1. 아침 이야기 (title, body, closing):
   - 계절감, 일상 속 작은 위로, 가족·이웃 간의 정, 마음의 여유를 주제로 40~60대 독자가 읽어도 담백하고 따뜻하게 공감할 수 있는 수필(에세이) 2문단(문단 사이 \\n\\n)으로 작성하세요.
   - 명언이나 인용구 형식은 넣지 마세요.
   - 최근 사용된 제목({recent_list})과 겹치지 않는 새로운 주제로 쓰세요.
2. 여행·일상 실생활 영어 (situation, eng, pron, meaning, dialogue):
   - 해외여행(공항, 호텔, 카페, 식당, 쇼핑, 길 묻기, 사진 부탁 등)이나 일상 대화에서 바로 써먹을 수 있는 자연스러운 영어 1문장을 고르세요.
   - pron: 한국인이 소리 내어 읽기 쉬운 한글 발음 표기 (예: [쿠다이 겟 디스 투 고, 플리즈?])
   - meaning: 자연스러운 우리말 뜻
   - dialogue: A와 B의 짧은 2줄 실전 대화 (영어 + 괄호 안 우리말 해석, 줄바꿈은 \\n 사용)
3. 네이버 클립 15~20초 숏폼 제작 세트 (clip_title, clip_script, clip_desc, clip_tags):
   - clip_title: 클립 업로드용 호기심·공감형 짧은 제목 (25자 이내)
   - clip_script: 아침 풍경·커피 영상 위에 얹을 15~20초 자막 대본 (0~3초 오프닝 한 줄 / 4~12초 영어 문장·발음·뜻 / 13~18초 따뜻한 마무리 멘트, 줄바꿈은 \\n 사용)
   - clip_desc: 클립 본문 설명글 2줄 (저장·공유 유도 + 프로필 링크 '하루편지' 안내 포함)
   - clip_tags: 네이버 클립 검색용 핵심 해시태그 8개 (한 줄로 공백 구분, 예: #아침편지 #여행영어 #하루한문장 ...)

반드시 아래 JSON 스키마만 출력하세요 (마크다운 코드블록 없이 순수 JSON만 출력):
{{
  "title": "아침글 제목",
  "body": "첫째 문단\\n\\n둘째 문단",
  "closing": "따뜻한 맺음말 한 줄",
  "situation": "상황 (예: 카페 · 주문하기)",
  "eng": "영어 한 문장",
  "pron": "[한글 발음]",
  "meaning": "우리말 뜻",
  "dialogue": "A: 영어 (우리말)\\nB: 영어 (우리말)",
  "clip_title": "클립 제목",
  "clip_script": "[0~3초] 자막\\n[4~12초] 영어 자막\\n[13~18초] 마무리 자막",
  "clip_desc": "클립 본문 설명",
  "clip_tags": "#해시태그1 #해시태그2"
}}
"""

    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.85,
            "responseMimeType": "application/json"
        }
    }

    last_error = None
    for model_name in get_candidate_models(api_key):
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
        req = urllib.request.Request(
            url,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        try:
            with urllib.request.urlopen(req, timeout=45) as resp:
                res_data = json.loads(resp.read().decode("utf-8"))
            print("Used model:", model_name)
            raw_text = res_data["candidates"][0]["content"]["parts"][0]["text"].strip()
            if raw_text.startswith("```"):
                raw_text = raw_text.strip("`").replace("json", "", 1).strip()
            item = json.loads(raw_text)
            eng_val = item.get("eng", "Have a wonderful day!")
            pron_val = item.get("pron", "[해브 어 원더풀 데이!]")
            meaning_val = item.get("meaning", "오늘 멋진 하루 보내세요!")
            closing_val = item.get("closing", "오늘도 평안한 하루 보내세요.")
            return {
                "id": int(now_kst.timestamp()),
                "date": today_str,
                "title": item.get("title", "오늘의 아침 이야기"),
                "body": item.get("body", ""),
                "closing": closing_val,
                "situation": item.get("situation", "여행 · 일상 회화"),
                "eng": eng_val,
                "pron": pron_val,
                "meaning": meaning_val,
                "dialogue": item.get("dialogue", ""),
                "clip_title": item.get("clip_title", f"오늘 아침 한 문장 · {item.get('title', '하루편지')}"),
                "clip_script": item.get(
                    "clip_script",
                    f"[0~3초] {closing_val}\n[4~12초] {eng_val}\n{pron_val} ({meaning_val})\n[13~18초] 저장해 두고 여행 갈 때 바로 써보세요!"
                ),
                "clip_desc": item.get(
                    "clip_desc",
                    f"매일 아침 9시, 따뜻한 이야기와 실생활 여행 영어 한 문장을 배달합니다.\n🔊 원어민 발음 듣기와 오늘의 편지 전문은 프로필 링크 '하루편지'에서 확인하세요!"
                ),
                "clip_tags": item.get(
                    "clip_tags",
                    "#하루편지 #아침편지 #여행영어 #생활영어 #영어회화 #좋은글 #아침인사 #오늘의영어"
                )
            }
        except urllib.error.HTTPError as e:
            err_body = e.read().decode("utf-8", errors="ignore")
            print(f"Model {model_name} HTTP {e.code}: {err_body[:200]}")
            last_error = e
            if e.code in (400, 404):
                continue
            raise

    raise last_error or RuntimeError("사용 가능한 Gemini 모델을 찾지 못했습니다.")

def send_telegram_if_configured(letter):
    bot_token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat_id = os.environ.get("TELEGRAM_CHAT_ID", "").strip()
    site_url = os.environ.get("SITE_URL", "").strip()
    if not bot_token or not chat_id:
        return

    text = (
        f"🌅 [하루편지 · {letter['date']}]\n\n"
        f"■ {letter['title']}\n\n"
        f"{letter['body']}\n\n"
        f"✈️ 오늘의 여행·일상 영어 ({letter['situation']})\n"
        f"• {letter['eng']}\n"
        f"• {letter['pron']}\n"
        f"• {letter['meaning']}"
    )
    if site_url:
        text += f"\n\n🔊 원어민 발음 듣기 & 보관함:\n{site_url}"

    tg_url = f"[https://api.telegram.org/bot](https://api.telegram.org/bot){bot_token}/sendMessage"
    tg_payload = json.dumps({"chat_id": chat_id, "text": text}).encode("utf-8")
    req = urllib.request.Request(tg_url, data=tg_payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            print("Telegram sent:", r.status)
    except Exception as e:
        print("Telegram optional send skipped/failed:", e)

def main():
    letters = load_letters()
    force = os.environ.get("FORCE_RUN", "").lower() == "true"
    if not force and any(item.get("date") == today_str for item in letters):
        print(f"Already generated for {today_str}. Skipping.")
        return

    existing_titles = [item.get("title", "") for item in letters]
    new_letter = generate_with_gemini(existing_titles)

    updated = [new_letter] + [item for item in letters if item.get("date") != today_str]
    updated = updated[:90]

    with open(LETTERS_PATH, "w", encoding="utf-8") as f:
        json.dump(updated, f, ensure_ascii=False, indent=2)

    print("Successfully generated new letter:", new_letter["title"])
    send_telegram_if_configured(new_letter)

if __name__ == "__main__":
    main()

          
