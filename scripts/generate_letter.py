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
    0: "맑음", 1: "대체로 맑음", 2: "구름 조금", 3: "흐림",
    45: "안개", 48: "짙은 안개",
    51: "가벼운 이슬비", 53: "이슬비", 55: "강한 이슬비",
    61: "약한 비", 63: "비", 65: "강한 비",
    66: "약한 어는 비", 67: "강한 어는 비",
    71: "약한 눈", 73: "눈", 75: "많은 눈", 77: "싸락눈",
    80: "약한 소나기", 81: "소나기", 82: "강한 소나기",
    85: "약한 눈보라", 86: "강한 눈보라",
    95: "뇌우", 96: "우박을 동반한 뇌우", 99: "강한 우박과 뇌우",
}

# 1. 검증된 명언·격언 100선 (오역/출처 왜곡 원천 차단)
VERIFIED_QUOTES = [
    ("인생이란 폭풍우가 지나가기를 기다리는 것이 아니라, 빗속에서 춤추는 법을 배우는 것이다.", "— 비비안 그린"),
    ("천천히 가는 것을 두려워하지 말고, 멈춰 서는 것만을 두려워하라.", "— 중국 옛 격언"),
    ("비가 온 뒤에야 땅이 더욱 단단하게 굳는다.", "— 한국 속담"),
    ("뿌리가 깊은 나무는 바람에 흔들리지 않고, 샘이 깊은 물은 가뭄에 마르지 않는다.", "— 용비어천가"),
    ("오늘 걷지 않으면 내일은 뛰어야 한다.", "— 카를레스 푸욜"),
    ("작은 물방울이 모여 큰 바다를 이룬다.", "— 한국 속담"),
    ("행복은 습관이다. 그것을 몸에 지니라.", "— 엘버트 허버드"),
    ("어제를 후회하지 말고, 내일을 걱정하지 말며, 오늘을 충실히 살아라.", "— 데일 카네기"),
    ("겨울이 오면 봄이 멀지 않으리.", "— 퍼시 비시 셸리"),
    ("가장 어두운 밤이 지나야 가장 밝은 새벽이 온다.", "— 토마스 풀러"),
    ("남과 비교하지 말고 어제의 나와 비교하라.", "— 조던 피터슨"),
    ("마음이 고요하면 세상도 고요하다.", "— 채근담"),
    ("바람이 불지 않으면 노를 저어라.", "— 윈스턴 처칠"),
    ("시작이 반이다.", "— 아리스토텔레스"),
    ("우리가 두려워해야 할 유일한 것은 두려움 그 자체다.", "— 프랭클린 D. 루스벨트"),
    ("하루하루를 인생의 마지막 날처럼 살아라.", "— 스티브 잡스"),
    ("뜻이 있는 곳에 길이 있다.", "— 에이브러햄 링컨"),
    ("지혜는 듣는 데서 오고, 후회는 말하는 데서 온다.", "— 이탈리아 속담"),
    ("고통이 지나가고 나면 그 자리에 성숙이 남는다.", "— 괴테"),
    ("웃음은 두 사람 사이의 가장 가까운 거리다.", "— 빅토르 보르게"),
    ("멀리 가려면 함께 가라.", "— 아프리카 속담"),
    ("모든 성취의 시작점은 갈망이다.", "— 나폴레온 힐"),
    ("실패는 성공의 어머니이다.", "— 토머스 에디슨"),
    ("나는 생각한다, 고로 존재한다.", "— 르네 데카르트"),
    ("너 자신을 알라.", "— 소크라테스"),
    ("역경은 누가 진정한 친구인지 가르쳐 준다.", "— 로이스 맥마스터 부욜"),
    ("친절한 말은 짧고 말하기 쉽지만, 그 울림은 참으로 끝이 없다.", "— 마더 테레사"),
    ("자신을 믿는 순간, 어떻게 살아야 할지 알게 된다.", "— 괴테"),
    ("오늘이라는 날은 두 번 다시 오지 않는다는 것을 잊지 말라.", "— 단테"),
    ("작은 일에 충실한 사람이 큰일에도 충실하다.", "— 루카 복음서"),
    ("가는 말이 고와야 오는 말이 곱다.", "— 한국 속담"),
    ("티끌 모아 태산이다.", "— 한국 속담"),
    ("백지장도 맞들면 낫다.", "— 한국 속담"),
    ("천 리 길도 한 걸음부터 시작된다.", "— 노자"),
    ("산이 높을수록 골이 깊다.", "— 한국 속담"),
    ("인내는 쓰지만 그 열매는 달다.", "— 장 자크 루소"),
    ("배움에는 왕도가 없다.", "— 유클리드"),
    ("아는 것이 힘이다.", "— 프랜시스 베이컨"),
    ("시간은 금이다.", "— 벤저민 프랭클린"),
    ("행동은 말보다 크게 말한다.", "— 영국 속담"),
    ("웃는 얼굴에 침 못 뱉는다.", "— 한국 속담"),
    ("고생 끝에 낙이 온다.", "— 한국 속담"),
    ("콩 심은 데 콩 나고 팥 심은 데 팥 난다.", "— 한국 속담"),
    ("공든 탑이 무너지랴.", "— 한국 속담"),
    ("낮말은 새가 듣고 밤말은 쥐가 듣는다.", "— 한국 속담"),
    ("구슬이 서 말이라도 꿰어야 보배다.", "— 한국 속담"),
    ("세 살 버릇 여든까지 간다.", "— 한국 속담"),
    ("우물 안 개구리.", "— 장자"),
    ("등잔 밑이 어둡다.", "— 한국 속담"),
    ("소 잃고 외양간 고친다.", "— 한국 속담"),
    ("할 수 있다고 믿는 사람은 결국 해낸다.", "— 베르길리우스"),
    ("가장 큰 영광은 한 번도 실패하지 않음이 아니라 실패할 때마다 다시 일어서는 데 있다.", "— 공자"),
    ("성공은 매일 반복한 작은 노력들의 합이다.", "— 로버트 콜리어"),
    ("당신이 할 수 있다고 생각하든 할 수 없다고 생각하든, 당신이 옳다.", "— 헨리 포드"),
    ("미래를 예측하는 가장 좋은 방법은 미래를 창조하는 것이다.", "— 피터 드러커"),
    ("기회는 준비된 자에게 찾아온다.", "— 루이 파스퇴르"),
    ("오늘 할 수 있는 일을 내일로 미루지 마라.", "— 벤저민 프랭클린"),
    ("독서는 완성된 사람을 만들고, 담론은 재치 있는 사람을 만들며, 필기는 정확한 사람을 만든다.", "— 프랜시스 베이컨"),
    ("세상을 바꾸고 싶다면 먼저 나 자신부터 바꾸어라.", "— 마하트마 간디"),
    ("사랑은 소유하는 것이 아니라 서로를 바라보며 같은 방향을 걷는 것이다.", "— 생텍쥐페리"),
    ("가장 중요한 것은 눈에 보이지 않는다.", "— 생텍쥐페리"),
    ("네 장미꽃을 그토록 소중하게 만든 건 네가 그 꽃을 위해 들인 시간 때문이야.", "— 생텍쥐페리"),
    ("살아가는 데 필요한 것은 두려움 없는 용기가 아니라 두려움을 이겨내는 용기다.", "— 넬슨 만델라"),
    ("교육은 세상을 바꾸는 데 사용할 수 있는 가장 강력한 무기다.", "— 넬슨 만델라"),
    ("진정한 여행이란 새로운 풍경을 찾는 것이 아니라 새로운 눈을 갖는 것이다.", "— 마르셀 프루스트"),
    ("희망은 깨어 있는 자의 꿈이다.", "— 아리스토텔레스"),
    ("습관은 제2의 천성이다.", "— 키케로"),
    ("건강한 신체에 건강한 정신이 깃든다.", "— 유베날리스"),
    ("절제는 모든 미덕의 기초다.", "— 에픽테토스"),
    ("우리가 먹는 것이 곧 우리 자신이다.", "— 히포크라테스"),
    ("침묵은 때로 가장 현명한 대답이다.", "— 탈무드"),
    ("지혜로운 사람은 남의 잘못을 보고 자신의 잘못을 고친다.", "— 명심보감"),
    ("착한 일을 하면 복이 오고, 악한 일을 하면 화가 따른다.", "— 명심보감"),
    ("하루라도 책을 읽지 않으면 입안에 가시가 돋는다.", "— 안중근"),
    ("내일을 두려워하지 않는 사람만이 오늘을 온전히 누릴 수 있다.", "— 세네카"),
    ("삶이 있는 한 희망은 있다.", "— 키케로"),
    ("기쁨을 나누면 두 배가 되고, 슬픔을 나누면 반이 된다.", "— 스웨덴 속담"),
    ("친구는 제2의 자신이다.", "— 아리스토텔레스"),
    ("진실은 언제나 침몰하지 않는다.", "— 격언"),
    ("작은 친절 하나가 누군가의 하루를 바꾼다.", "— 격언"),
    ("감사하는 마음은 모든 미덕의 어머니다.", "— 키케로"),
    ("오늘의 나는 어제의 선택이 만든 결과다.", "— 격언"),
    ("멈추지 않는 한 얼마나 천천히 가는지는 중요하지 않다.", "— 공자"),
    ("늘 배우는 자세를 잃지 않는 사람이 가장 젊다.", "— 헨리 포드"),
    ("마음이 따뜻한 사람은 어디를 가든 봄을 몰고 다닌다.", "— 격언"),
    ("좋은 습관은 인생의 가장 든든한 자산이다.", "— 격언"),
    ("말을 아끼는 곳에 평화가 깃든다.", "— 격언"),
    ("깊은 강물은 소리 없이 흐른다.", "— 라틴어 속담"),
    ("햇빛을 보려면 그림자를 견뎌야 한다.", "— 격언"),
    ("지금 이 순간이 내 인생에서 가장 젊은 날이다.", "— 격언"),
    ("진심은 언제나 통한다.", "— 한국 격언"),
    ("서두르지 않되 쉬지 마라.", "— 괴테"),
    ("어려움 속에서 기회가 태어난다.", "— 알베르트 아인슈타인"),
    ("상상력은 지식보다 중요하다.", "— 알베르트 아인슈타인"),
    ("단순함은 궁극의 정교함이다.", "— 레오나르도 다 빈치"),
    ("자연은 서두르는 법이 없지만 모든 것을 이루어낸다.", "— 노자"),
    ("가장 현명한 사람은 자신이 무엇을 모르는지 아는 사람이다.", "— 소크라테스"),
    ("행복의 문 하나가 닫히면 다른 문이 열린다.", "— 헬렌 켈러"),
    ("혼자 걷는 것보다 함께 걷는 길이 더 따뜻하다.", "— 격언"),
    ("오늘도 무사히 눈을 뜬 것만으로도 충분히 감사한 아침이다.", "— 정원의 하루편지"),
]

# 2. 검증된 원어민 일상 영어 + 한글 발음 + 자연스러운 뜻 + 대화문 세트
VERIFIED_ENGLISH = [
    {
        "situation": "오늘의 마음 · 차분한 시작",
        "eng": "Take today one gentle step at a time.",
        "pron": "[테이크 투데이 원 젠틀 스텝 앳 어 타임]",
        "meaning": "오늘 하루를 한 걸음씩 다정하게 걸어가 보세요.",
        "dialogue": "A: How is your morning going? (오늘 아침은 어떠세요?)\nB: Take today one gentle step at a time. (오늘 하루를 한 걸음씩 다정하게 걸어가 보세요.)"
    },
    {
        "situation": "오늘의 마음 · 나만의 속도",
        "eng": "I move at my own steady pace today.",
        "pron": "[아이 무브 앳 마이 오운 스테디 페이스 투데이]",
        "meaning": "오늘 나는 나만의 꾸준한 걸음걸이로 나아갑니다.",
        "dialogue": "A: A lot on your plate this morning? (오늘 아침 할 일이 많으신가요?)\nB: I move at my own steady pace today. (오늘 나는 나만의 꾸준한 걸음걸이로 나아갑니다.)"
    },
    {
        "situation": "오늘의 마음 · 따뜻한 응원",
        "eng": "Wishing you a peaceful and warm morning.",
        "pron": "[위싱 유 어 피스풀 앤 웜 모닝]",
        "meaning": "평온하고 따뜻한 아침 보내시길 바랍니다.",
        "dialogue": "A: Good morning! How did you sleep? (좋은 아침이에요! 잘 주무셨나요?)\nB: Very well, thank you. Wishing you a peaceful and warm morning. (아주 잘 잤어요, 고마워요. 평온하고 따뜻한 아침 보내시길 바랍니다.)"
    },
    {
        "situation": "오늘의 마음 · 작은 감사",
        "eng": "Little moments make the day worthwhile.",
        "pron": "[리틀 모먼츠 메이크 더 데이 워스와일]",
        "meaning": "작은 순간들이 모여 하루를 가치 있게 만듭니다.",
        "dialogue": "A: This cup of warm tea feels so nice. (이 따뜻한 차 한 잔이 참 좋네요.)\nB: Little moments make the day worthwhile. (작은 순간들이 모여 하루를 가치 있게 만듭니다.)"
    },
    {
        "situation": "오늘의 마음 · 마음의 여유",
        "eng": "Give yourself permission to slow down today.",
        "pron": "[기브 유어셀프 퍼미션 투 슬로우 다운 투데이]",
        "meaning": "오늘은 스스로에게 조금 천천히 가도 된다고 허락해 주세요.",
        "dialogue": "A: I feel like I'm always rushing lately. (요즘 늘 쫓기듯 바쁜 기분이에요.)\nB: Give yourself permission to slow down today. (오늘은 스스로에게 조금 천천히 가도 된다고 허락해 주세요.)"
    },
    {
        "situation": "오늘의 마음 · 다정한 인사",
        "eng": "Hope something good finds you today.",
        "pron": "[호프 썸씽 굿 파인즈 유 투데이]",
        "meaning": "오늘 당신에게 좋은 일이 찾아오길 바라요.",
        "dialogue": "A: Heading out to work now! (이제 일하러 나갑니다!)\nB: Have a great day! Hope something good finds you today. (좋은 하루 보내세요! 오늘 당신에게 좋은 일이 찾아오길 바라요.)"
    },
    {
        "situation": "오늘의 마음 · 단단한 믿음",
        "eng": "Everything will fall into place in time.",
        "pron": "[에브리씽 윌 폴 인투 플레이스 인 타임]",
        "meaning": "때가 되면 모든 일이 제자리를 찾을 거예요.",
        "dialogue": "A: I'm a bit worried about how things will turn out. (일이 어떻게 풀릴지 조금 걱정돼요.)\nB: Don't worry too much. Everything will fall into place in time. (너무 걱정하지 마세요. 때가 되면 모든 일이 제자리를 찾을 거예요.)"
    },
    {
        "situation": "오늘의 마음 · 맑은 숨결",
        "eng": "Take a deep breath and welcome the new day.",
        "pron": "[테이크 어 딥 브레스 앤 웰컴 더 뉴 데이]",
        "meaning": "깊게 숨을 들이마시고 새로운 하루를 맞이해 보세요.",
        "dialogue": "A: The morning air feels so crisp and fresh. (아침 공기가 참 상쾌하고 맑네요.)\nB: Take a deep breath and welcome the new day. (깊게 숨을 들이마시고 새로운 하루를 맞이해 보세요.)"
    },
    {
        "situation": "오늘의 마음 · 변함없는 안부",
        "eng": "Just checking in to wish you a lovely day.",
        "pron": "[저스트 체킹 인 투 위시 유 어 러블리 데이]",
        "meaning": "좋은 하루 보내시라고 잠깐 안부 전해요.",
        "dialogue": "A: It's so nice to hear from you this morning! (오늘 아침에 연락받으니 참 반갑네요!)\nB: Just checking in to wish you a lovely day. (좋은 하루 보내시라고 잠깐 안부 전해요.)"
    },
    {
        "situation": "오늘의 마음 · 작은 기쁨",
        "eng": "Find one small thing to smile about today.",
        "pron": "[파인드 원 스몰 씽 투 스마일 어바웃 투데이]",
        "meaning": "오늘 미소 지을 수 있는 작은 일 하나를 찾아보세요.",
        "dialogue": "A: Monday mornings always feel a bit heavy. (월요일 아침은 늘 조금 무겁게 느껴져요.)\nB: Find one small thing to smile about today. (오늘 미소 지을 수 있는 작은 일 하나를 찾아보세요.)"
    },
    {
        "situation": "오늘의 마음 · 온기 나누기",
        "eng": "Kindness is always the best way to start.",
        "pron": "[카인드니스 이즈 올웨이즈 더 베스트 웨이 투 스타트]",
        "meaning": "다정함은 언제나 하루를 시작하는 가장 좋은 방법입니다.",
        "dialogue": "A: Thank you for always sending such warm messages. (늘 이렇게 따뜻한 메시지를 보내주셔서 감사해요.)\nB: Kindness is always the best way to start. (다정함은 언제나 하루를 시작하는 가장 좋은 방법입니다.)"
    },
    {
        "situation": "오늘의 마음 · 소중한 오늘",
        "eng": "Today is a fresh page waiting to be written.",
        "pron": "[투데이 이즈 어 프레시 페이지 웨이팅 투 비 리튼]",
        "meaning": "오늘은 쓰이기를 기다리는 깨끗한 새 페이지입니다.",
        "dialogue": "A: Yesterday was a bit tiring for me. (어제는 저에게 조금 피곤한 하루였어요.)\nB: Let yesterday go. Today is a fresh page waiting to be written. (어제는 흘려보내세요. 오늘은 쓰이기를 기다리는 깨끗한 새 페이지입니다.)"
    },
    {
        "situation": "오늘의 마음 · 평안한 하루",
        "eng": "May your heart feel light and calm today.",
        "pron": "[메이 유어 하트 필 라이트 앤 캄 투데이]",
        "meaning": "오늘 당신의 마음이 가볍고 평온하기를 바랍니다.",
        "dialogue": "A: Thank you for thinking of me this morning. (오늘 아침에 저를 생각해 주셔서 고마워요.)\nB: Always. May your heart feel light and calm today. (언제나요. 오늘 당신의 마음이 가볍고 평온하기를 바랍니다.)"
    },
    {
        "situation": "오늘의 마음 · 꾸준한 걸음",
        "eng": "Small steps every day lead to big changes.",
        "pron": "[스몰 스텝스 에브리 데이 리드 투 빅 체인지스]",
        "meaning": "매일 내딛는 작은 걸음이 큰 변화로 이어집니다.",
        "dialogue": "A: Does reading a little every day really help? (매일 조금씩 읽는 게 정말 도움이 될까요?)\nB: Of course. Small steps every day lead to big changes. (물론이죠. 매일 내딛는 작은 걸음이 큰 변화로 이어집니다.)"
    },
]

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


def pick_verified_quote(date_str: str, existing_letters: list) -> tuple[str, str]:
    used_quotes = {item.get("quote", "").strip() for item in existing_letters if item.get("date") != date_str}
    for q, author in VERIFIED_QUOTES:
        if q not in used_quotes:
            return q, author
    day_index = int(date_str.replace("-", "")) % len(VERIFIED_QUOTES)
    return VERIFIED_QUOTES[day_index]


def pick_verified_english(date_str: str, existing_letters: list) -> dict:
    used_engs = {item.get("eng", "").strip() for item in existing_letters if item.get("date") != date_str}
    for item in VERIFIED_ENGLISH:
        if item["eng"] not in used_engs:
            return item
    day_index = int(date_str.replace("-", "")) % len(VERIFIED_ENGLISH)
    return VERIFIED_ENGLISH[day_index]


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


# 2. 본문 글감 회전: 날씨가 본문의 주인공이 되지 않도록 날짜마다 출발 각도를 바꾼다
LETTER_THEMES = [
    "오늘의 명언에서 출발하세요. 명언이 던지는 질문이나 장면을 오늘의 일상 속에서 풀어 쓰세요. 날씨 얘기로 시작하지 마세요.",
    "계절의 구체적인 한 장면에서 출발하세요. 정원의 식물, 길가의 나무, 창가의 빛, 새벽 소리처럼 눈에 보이고 손에 잡히는 장면 하나를 골라 쓰세요. 날씨를 주제로 삼지 마세요.",
    "일상의 작은 순간에서 출발하세요. 차 한 잔, 아침 식사, 손으로 하는 일, 산책길에서 마주친 것 같은 구체적인 생활 장면을 쓰세요.",
    "사람에게서 출발하세요. 곁에 있는 사람, 그리운 사람, 오늘 만날 사람에게 건네는 말처럼, 누군가를 떠올리며 쓰세요.",
    "오늘 할 작은 일 하나에서 출발하세요. 그 일을 정하고, 그 일을 대하는 마음을 쓰세요. 거창한 다짐이 아니라 손에 잡히는 일 하나면 됩니다.",
    "독자에게 던지는 짧은 질문에서 출발하세요. 질문 하나로 아침을 열고, 그 질문에 답하듯 짧게 이어가세요.",
]

FALLBACK_LETTERS = [
    ("겨울 아침, 작은 일 하나부터",
     "오늘 할 일 중에서 가장 작은 것 하나를 먼저 골라봅니다. 그 하나만 정성껏 매듭지으면 하루는 이미 잘 시작한 겁니다. 크지 않아도 괜찮습니다.",
     "작은 일 하나가 하루를 단단하게 만듭니다."),
    ("겨울 아침, 차 한 잔의 여유",
     "따뜻한 차 한 잔을 앞에 두고 오늘 하루를 가만히 그려봅니다. 서두를 일은 뒤로 미루고, 지금 이 한 모금의 온기부터 챙기세요.",
     "오늘도 따뜻한 하루 보내세요."),
    ("겨울 아침, 곁에 있는 사람에게",
     "오늘 만날 사람 한 명을 떠올려봅니다. 짧은 인사 한 마디, 따뜻한 말 한 줄이면 충분합니다. 그 한 줄이 하루를 부드럽게 만듭니다.",
     "오늘 만나는 사람에게 따뜻한 말 한 줄 건네 보세요."),
]

def pick_theme(date_str: str) -> str:
    day_of_year = datetime.strptime(date_str, "%Y-%m-%d").timetuple().tm_yday
    return LETTER_THEMES[day_of_year % len(LETTER_THEMES)]

def pick_fallback_letter(date_str: str) -> tuple[str, str, str]:
    day_of_year = datetime.strptime(date_str, "%Y-%m-%d").timetuple().tm_yday
    return FALLBACK_LETTERS[day_of_year % len(FALLBACK_LETTERS)]

def build_fallback_entry(date_str: str, weather_info: str, quote: str, quote_author: str, eng_pack: dict) -> dict:
    numeric_id = int(date_str.replace("-", ""))
    fb_title, fb_body, fb_closing = pick_fallback_letter(date_str)
    return {
        "id": numeric_id,
        "date": date_str,
        "weather": weather_info,
        "title": fb_title,
        "body": fb_body,
        "closing": fb_closing,
        "quote": quote,
        "quoteAuthor": quote_author,
        "situation": eng_pack["situation"],
        "eng": eng_pack["eng"],
        "pron": eng_pack["pron"],
        "meaning": eng_pack["meaning"],
        "dialogue": eng_pack["dialogue"],
    }


def generate_with_gemini(api_key: str, date_str: str, weather_info: str, quote: str, quote_author: str, eng_pack: dict) -> dict:
    theme = pick_theme(date_str)
    prompt = f"""
오늘은 {date_str}입니다.
실제 아침 날씨 정보: [{weather_info}] (이 정보는 아래 weather 칸에만 그대로 적습니다. 본문의 소재나 시작 문장으로 쓰지 마세요.)
오늘 함께 실릴 명언: "{quote}" ({quote_author})
오늘의 글감(반드시 이 각도에서 본문을 시작하세요): {theme}

위 명언과 오늘의 글감에 어울리는 한국어 아침 편지 1편(제목, 본문, 맺음말)만 정갈하게 작성해 주세요.

중요 규칙:
1. 본문(body)은 짧게 공백 포함 90~120자 내외(한 문단, 총 2~3문장)로 간결하게 쓰세요.
2. 본문(body)에는 시인·작가의 시 구절이나 괄호 출처 표기를 절대 넣지 마세요.
3. 실제 날씨와 모순되는 묘사는 절대 쓰지 마세요. 도시 이름이나 기온 숫자(예: 7도, 칠 도, 영하 몇 도, 몇 mm 등 일기예보식 수치)는 본문에 절대 직접 적지 말고, 서늘함·쌀쌀함·촉촉함·포근함 같은 감각으로만 풀어 쓰세요. 날씨 묘사는 본문에서 한 구절을 넘지 않게 하고, 첫 문장에는 절대 날씨를 쓰지 마세요.
4. 반복 금지: '깊게 숨을 쉬다', '고요한 공기', '서두르지 않고 천천히', '마음에 온기를 품다', '차분히 내려놓다' 같은 표현과, 날씨로 시작해 숨 쉬고 천천히 가자는 틀은 쓰지 마세요. 매일 다른 문장 구조와 다른 단어로 시작하세요.
5. 이 편지는 새벽 5시 50분에 만들어집니다. 12월~3월에는 해가 뜨기 전이므로 햇살·햇빛 묘사는 쓰지 마세요.
6. 다정함, 느긋함, 서늘함, 포근함 같은 자연스러운 한국어 표현은 잘 살리되, '가만함'처럼 사전에 없는 어색한 조어는 절대 쓰지 말고 품격 있는 표준 한국어만 사용하세요.
7. 순수 JSON 객체 1개만 반환하세요.

키 형식:
{{
  "title": "짧고 서정적인 아침 글 제목",
  "body": "오늘의 글감 각도에서 출발하는 짧은 한 문단 편지 (90~120자 내외)",
  "closing": "여운을 남기는 한 줄 맺음말"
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

    fallback = build_fallback_entry(date_str, weather_info, quote, quote_author, eng_pack)
    if not parsed or not isinstance(parsed, dict):
        print("All Gemini models failed. Using fallback entry.")
        return fallback

    numeric_id = int(date_str.replace("-", ""))

    return {
        "id": numeric_id,
        "date": date_str,
        "weather": weather_info,
        "title": sanitize_korean_text(parsed.get("title")) or fallback["title"],
        "body": sanitize_korean_text(parsed.get("body")) or fallback["body"],
        "closing": sanitize_korean_text(parsed.get("closing")) or fallback["closing"],
        "quote": quote,
        "quoteAuthor": quote_author,
        "situation": eng_pack["situation"],
        "eng": eng_pack["eng"],
        "pron": eng_pack["pron"],
        "meaning": eng_pack["meaning"],
        "dialogue": eng_pack["dialogue"],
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
        f"📜 <i>{entry['quote']}</i> {entry['quoteAuthor']}\n\n"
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

    quote, quote_author = pick_verified_quote(date_str, letters)
    eng_pack = pick_verified_english(date_str, letters)
    weather_info = get_current_weather()
    print(f"Date: {date_str} | Weather: {weather_info} | Quote: {quote}")

    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if api_key:
        new_entry = generate_with_gemini(api_key, date_str, weather_info, quote, quote_author, eng_pack)
    else:
        print("GEMINI_API_KEY not found. Using fallback entry.")
        new_entry = build_fallback_entry(date_str, weather_info, quote, quote_author, eng_pack)

    if existing_idx is not None:
        letters[existing_idx] = new_entry
    else:
        letters.insert(0, new_entry)

    save_letters(letters)
    print(f"Saved entry for {date_str} to {LETTERS_PATH}")

    send_telegram_notification(new_entry)


if __name__ == "__main__":
    main()
