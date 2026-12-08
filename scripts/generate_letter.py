<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <title>정원의 하루편지 · 아침글 &amp; 여행·일상 영어</title>
  <meta name="description" content="매일 오전 9시 AI가 배달하는 따뜻한 아침 이야기와 여행·일상 실생활 영어" />
  <meta name="theme-color" content="#1C2736" id="metaThemeColor" />
  <meta name="mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="정원의 하루편지" />
  <link rel="manifest" href="./manifest.json" />
  <link rel="icon" type="image/png" sizes="192x192" href="./icon-192.png" />
  <link rel="apple-touch-icon" href="./icon-192.png" />
  <style>
    :root {
      --bg: #FAF7F0;
      --paper: #FFFDF8;
      --navy: #1C2736;
      --navy-soft: #2B3B52;
      --gold: #B6842E;
      --gold-bg: #F6EEDB;
      --ink: #22252A;
      --ink-sub: #646B75;
      --rule: #DED7C8;
      --eng-bg: #F2F5F8;
      --eng-border: #CFD8E3;
      --font-scale: 1;
    }

    * {
      box-sizing: border-box;
      -webkit-tap-highlight-color: transparent;
    }

    body {
      margin: 0;
      padding: 0;
      background-color: var(--bg);
      color: var(--ink);
      font-family: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", "Malgun Gothic", sans-serif;
      font-size: calc(16px * var(--font-scale));
      line-height: 1.7;
      padding-bottom: calc(82px + env(safe-area-inset-bottom));
    }

    .masthead {
      background: var(--navy);
      color: #FAF7F0;
      padding: calc(18px + env(safe-area-inset-top)) 18px 18px;
      border-bottom: 3px solid var(--gold);
    }

    .masthead-inner {
      max-width: 520px;
      margin: 0 auto;
    }

    .masthead-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid rgba(255,255,255,0.16);
      padding-bottom: 10px;
      margin-bottom: 10px;
    }

    .edition-label {
      font-size: 11.5px;
      letter-spacing: 0.08em;
      color: #E5C47B;
      font-weight: 700;
    }

    .font-toggle {
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.25);
      color: #FAF7F0;
      border-radius: 8px;
      padding: 4px 10px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .masthead-title-row {
      display: flex;
      align-items: baseline;
      justify-content: space-between;
      gap: 8px;
    }

    .paper-name {
      font-family: "Georgia", "Batang", "AppleMyungjo", serif;
      font-size: calc(24px * var(--font-scale));
      font-weight: 800;
      letter-spacing: -0.02em;
      margin: 0;
      color: #FFFFFF;
    }

    .paper-date {
      font-size: calc(13px * var(--font-scale));
      color: #D7DEE8;
      font-weight: 600;
    }

    .app-wrap {
      max-width: 520px;
      margin: 0 auto;
      padding: 14px 16px 24px;
    }

    .day-strip {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 8px 4px 12px;
      border-bottom: 1.5px solid var(--ink);
      margin-bottom: 16px;
    }

    .strip-btn {
      background: transparent;
      border: 1px solid var(--rule);
      color: var(--ink);
      border-radius: 99px;
      padding: 5px 12px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .strip-btn:disabled {
      opacity: 0.35;
      cursor: default;
    }

    .strip-status {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--gold);
    }

    .essay-sheet {
      background: var(--paper);
      border: 1px solid var(--rule);
      border-radius: 6px;
      padding: 24px 20px;
      margin-bottom: 18px;
      box-shadow: 0 2px 10px rgba(28, 39, 54, 0.04);
    }

    .essay-kicker {
      font-size: 11.5px;
      font-weight: 800;
      letter-spacing: 0.06em;
      color: var(--gold);
      margin-bottom: 6px;
    }

    .essay-title {
      font-family: "Georgia", "Batang", "AppleMyungjo", serif;
      font-size: calc(21px * var(--font-scale));
      font-weight: 800;
      line-height: 1.4;
      color: var(--navy);
      margin: 0 0 16px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--rule);
    }

    .essay-body {
      font-size: calc(15.8px * var(--font-scale));
      line-height: 1.85;
      color: var(--ink);
      white-space: pre-line;
      margin: 0 0 18px;
    }

    .essay-signoff {
      font-size: calc(14px * var(--font-scale));
      color: var(--navy-soft);
      font-weight: 700;
      padding-top: 12px;
      border-top: 1px dashed var(--rule);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .bookmark-mini {
      background: var(--gold-bg);
      border: 1px solid var(--gold);
      color: var(--navy);
      border-radius: 99px;
      padding: 5px 12px;
      font-size: 12px;
      font-weight: 700;
      cursor: pointer;
      flex-shrink: 0;
    }

    .bookmark-mini.saved {
      background: var(--navy);
      color: #FAF7F0;
      border-color: var(--navy);
    }

    .eng-ticket {
      background: var(--eng-bg);
      border: 1.5px solid var(--eng-border);
      border-left: 5px solid var(--navy);
      border-radius: 12px;
      padding: 20px 18px;
      margin-bottom: 14px;
    }

    .eng-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 10px;
    }

    .eng-label {
      font-size: 12px;
      font-weight: 800;
      color: var(--navy);
      background: #DCE5F0;
      padding: 3px 9px;
      border-radius: 6px;
    }

    .eng-place {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--ink-sub);
    }

    .eng-phrase {
      font-size: calc(20px * var(--font-scale));
      font-weight: 800;
      color: var(--navy);
      line-height: 1.38;
      margin: 0 0 5px;
    }

    .eng-pron {
      font-size: calc(13.5px * var(--font-scale));
      color: var(--gold);
      font-weight: 700;
      margin-bottom: 4px;
    }

    .eng-kor {
      font-size: calc(15.5px * var(--font-scale));
      font-weight: 700;
      color: var(--ink);
      margin-bottom: 14px;
    }

    .audio-row {
      display: grid;
      grid-template-columns: 1.35fr 1fr;
      gap: 8px;
      margin-bottom: 14px;
    }

    .btn-listen {
      background: var(--navy);
      color: #FFFFFF;
      border: none;
      border-radius: 10px;
      padding: 12px;
      font-size: calc(14px * var(--font-scale));
      font-weight: 700;
      cursor: pointer;
    }

    .btn-listen.slow {
      background: #FFFFFF;
      color: var(--navy);
      border: 1px solid var(--eng-border);
    }

    .mini-chat {
      background: #FFFFFF;
      border: 1px solid var(--eng-border);
      border-radius: 10px;
      padding: 11px 13px;
      font-size: calc(13.5px * var(--font-scale));
      line-height: 1.6;
    }

    .mini-chat-head {
      font-size: 11.5px;
      font-weight: 700;
      color: var(--ink-sub);
      margin-bottom: 4px;
    }

    /* 클립 제작자용 서랍 */
    .clip-drawer-wrap {
      margin-top: 10px;
    }

    .clip-toggle-btn {
      width: 100%;
      background: var(--paper);
      border: 1px dashed var(--rule);
      color: var(--ink-sub);
      border-radius: 10px;
      padding: 10px 14px;
      font-size: 13px;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .clip-box {
      background: var(--paper);
      border: 1px solid var(--rule);
      border-radius: 12px;
      padding: 16px;
      margin-top: 8px;
      font-size: 13.5px;
    }

    .clip-field {
      background: var(--bg);
      border: 1px solid var(--rule);
      border-radius: 8px;
      padding: 10px 12px;
      margin-bottom: 10px;
      white-space: pre-line;
      line-height: 1.6;
      color: var(--ink);
    }

    .clip-field-label {
      font-size: 11.5px;
      font-weight: 800;
      color: var(--gold);
      margin-bottom: 4px;
    }

    .clip-btn-row {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-top: 8px;
    }

    .btn-clip-copy {
      background: var(--navy);
      color: #FAF7F0;
      border: none;
      border-radius: 8px;
      padding: 10px;
      font-size: 12.5px;
      font-weight: 700;
      cursor: pointer;
    }

    .btn-clip-copy.sub {
      background: var(--gold-bg);
      color: var(--navy);
      border: 1px solid var(--gold);
    }

    .panel {
      background: var(--paper);
      border: 1px solid var(--rule);
      border-radius: 12px;
      padding: 18px;
      margin-bottom: 14px;
    }

    .archive-row {
      padding: 13px 0;
      border-bottom: 1px solid var(--rule);
      cursor: pointer;
    }

    .archive-row:last-child {
      border-bottom: none;
    }

    .archive-top {
      display: flex;
      justify-content: space-between;
      font-size: 12px;
      color: var(--ink-sub);
    }

    .archive-heading {
      font-size: calc(15.5px * var(--font-scale));
      font-weight: 800;
      color: var(--navy);
      margin: 3px 0;
    }

    .archive-sub {
      font-size: calc(13px * var(--font-scale));
      color: var(--gold);
      font-weight: 600;
    }

    .bottom-nav {
      position: fixed;
      bottom: 0;
      left: 0;
      right: 0;
      background: var(--navy);
      display: flex;
      justify-content: center;
      padding: 8px 16px calc(8px + env(safe-area-inset-bottom));
      z-index: 40;
    }

    .nav-inner {
      max-width: 520px;
      width: 100%;
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
    }

    .nav-btn {
      border: none;
      background: transparent;
      color: #B8C2D1;
      padding: 10px 6px;
      border-radius: 10px;
      font-size: calc(14px * var(--font-scale));
      font-weight: 700;
      cursor: pointer;
    }

    .nav-btn.active {
      background: rgba(255,255,255,0.14);
      color: #FAF7F0;
    }

    .toast {
      position: fixed;
      bottom: calc(76px + env(safe-area-inset-bottom));
      left: 50%;
      transform: translateX(-50%);
      background: var(--navy);
      color: #FAF7F0;
      border: 1px solid var(--gold);
      padding: 10px 18px;
      border-radius: 99px;
      font-size: 13px;
      display: none;
      z-index: 60;
      white-space: nowrap;
    }

    .hidden {
      display: none !important;
    }
  </style>
</head>
<body>
  <header class="masthead">
    <div class="masthead-inner">
      <div class="masthead-top">
        <span class="edition-label">AI MORNING EDITION · 매일 오전 9시 자동 발행</span>
        <button class="font-toggle" id="fontBtn" type="button">글자크기 가+</button>
      </div>
      <div class="masthead-title-row">
        <h1 class="paper-name">정원의 하루편지</h1>
        <span class="paper-date" id="displayDate">오늘</span>
      </div>
    </div>
  </header>

  <main class="app-wrap">
    <!-- TAB 1: TODAY'S LETTER -->
    <div id="tabToday">
      <div class="day-strip">
        <button class="strip-btn" id="prevBtn" type="button">◀ 이전 호</button>
        <span class="strip-status" id="editionBadge">최신 발행호</span>
        <button class="strip-btn" id="nextBtn" type="button">최신 호 ▶</button>
      </div>

      <article class="essay-sheet">
        <div class="essay-kicker" id="essayDateTag">오늘의 아침 이야기</div>
        <h2 class="essay-title" id="letterTitle">불러오는 중...</h2>
        <p class="essay-body" id="letterBody">잠시만 기다려 주세요.</p>
        <div class="essay-signoff">
          <span id="letterClosing">오늘도 평안한 하루 보내세요.</span>
          <button class="bookmark-mini" id="bookmarkBtn" type="button">🔖 담아두기</button>
        </div>
      </article>

      <section class="eng-ticket">
        <div class="eng-top">
          <span class="eng-label">✈️ 오늘의 여행·일상 영어</span>
          <span class="eng-place" id="engSituation">여행·일상</span>
        </div>
        <div class="eng-phrase" id="engSentence"></div>
        <div class="eng-pron" id="engPron"></div>
        <div class="eng-kor" id="engMeaning"></div>

        <div class="audio-row">
          <button class="btn-listen" id="speakNormalBtn" type="button">🔊 원어민 발음 듣기</button>
          <button class="btn-listen slow" id="speakSlowBtn" type="button">🐢 천천히 듣기</button>
        </div>

        <div class="mini-chat">
          <div class="mini-chat-head">💬 실전 짧은 대화</div>
          <div id="engDialogue"></div>
        </div>
      </section>

      <!-- 제작자용 네이버 클립 대본·해시태그 서랍 -->
      <section class="clip-drawer-wrap">
        <button class="clip-toggle-btn" id="clipToggleBtn" type="button">
          <span>🎬 오늘의 클립 영상 대본·해시태그 보기</span>
          <span id="clipArrow">▼</span>
        </button>
        <div class="clip-box hidden" id="clipBox">
          <div class="clip-field">
            <div class="clip-field-label">📌 클립 추천 제목</div>
            <div id="clipTitleText"></div>
          </div>
          <div class="clip-field">
            <div class="clip-field-label">🎞️ 15~20초 영상 자막 대본</div>
            <div id="clipScriptText"></div>
          </div>
          <div class="clip-field">
            <div class="clip-field-label">📝 본문 설명 &amp; 해시태그</div>
            <div id="clipDescTagsText"></div>
          </div>
          <div class="clip-btn-row">
            <button class="btn-clip-copy" id="copyScriptBtn" type="button">📋 제목+자막대본 복사</button>
            <button class="btn-clip-copy sub" id="copyDescBtn" type="button">🏷️ 설명+해시태그 복사</button>
          </div>
        </div>
      </section>
    </div>

    <!-- TAB 2: ARCHIVE -->
    <div id="tabArchive" class="hidden">
      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;">
          <strong style="font-size:16px;color:var(--navy);">📚 발행된 아침편지 보관함</strong>
          <button class="strip-btn" id="filterBookmarkBtn" type="button">🔖 담아둔 글만</button>
        </div>
        <div id="archiveList"></div>
      </div>
    </div>
  </main>

  <nav class="bottom-nav">
    <div class="nav-inner">
      <button class="nav-btn active" id="navToday" type="button">📰 오늘 편지</button>
      <button class="nav-btn" id="navArchive" type="button">📚 지난 편지</button>
    </div>
  </nav>

  <div class="toast" id="toastBox">저장되었습니다</div>

  <script>
    if ('serviceWorker' in navigator) {
      window.addEventListener('load', () => {
        navigator.serviceWorker.register('./sw.js').catch(() => {});
      });
    }

    const FALLBACK_LETTERS = [
      {
        id: 1001,
        date: "오늘",
        title: "천천히 걸어야 보이는 것들",
        body: "아침에 눈을 뜨자마자 마음부터 바빠질 때가 있습니다. 오늘 처리할 일과 챙겨야 할 약속들이 머릿속을 먼저 채우기 때문입니다.\n\n하지만 따뜻한 물 한 잔을 천천히 마시는 3분만 내어주어도 하루의 결이 달라집니다. 남들보다 반 박자 느리게 걸어도 괜찮습니다. 천천히 걸어야 길가의 작은 꽃도, 곁에 있는 사람의 표정도 제대로 보이기 때문입니다.",
        closing: "한 모금의 여유로 여는 아침 되세요.",
        situation: "카페 · 테이크아웃",
        eng: "Could I get this to go, please?",
        pron: "[쿠다이 겟 디스 투 고, 플리즈?]",
        meaning: "이거 포장해 주실 수 있을까요?",
        dialogue: "A: For here or to go? (드시고 가시나요, 가져가시나요?)\nB: Could I get this to go, please? (포장해 주실 수 있을까요?)"
      }
    ];

    const STORAGE_BOOKMARKS = 'haru_auto_bookmarks_v1';
    const STORAGE_FONT = 'haru_auto_font_v1';

    let fontScale = parseFloat(localStorage.getItem(STORAGE_FONT)) || 1;
    let letters = [];
    let currentIndex = 0;
    let onlyBookmarks = false;

    function getBookmarks() {
      try {
        return JSON.parse(localStorage.getItem(STORAGE_BOOKMARKS)) || [];
      } catch {
        return [];
      }
    }

    function showToast(msg) {
      const box = document.getElementById('toastBox');
      box.textContent = msg;
      box.style.display = 'block';
      clearTimeout(window._tTimer);
      window._tTimer = setTimeout(() => { box.style.display = 'none'; }, 2400);
    }

    function copyText(text, successMsg) {
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(() => showToast(successMsg)).catch(() => fallbackCopy(text, successMsg));
      } else {
        fallbackCopy(text, successMsg);
      }
    }

    function fallbackCopy(text, successMsg) {
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.style.position = 'fixed';
      ta.style.left = '-9999px';
      document.body.appendChild(ta);
      ta.select();
      try {
        document.execCommand('copy');
        showToast(successMsg);
      } catch {
        showToast('복사에 실패했어요. 길게 눌러 복사해 주세요.');
      }
      document.body.removeChild(ta);
    }

    function applyFontScale() {
      document.documentElement.style.setProperty('--font-scale', fontScale);
    }

    document.getElementById('fontBtn').addEventListener('click', () => {
      fontScale = fontScale >= 1.2 ? 1 : Number((fontScale + 0.1).toFixed(1));
      localStorage.setItem(STORAGE_FONT, fontScale);
      applyFontScale();
    });

    function formatDateKorean(dateStr) {
      if (!dateStr || !dateStr.includes('-')) {
        const now = new Date();
        const days = ['일', '월', '화', '수', '목', '금', '토'];
        return `${now.getMonth() + 1}월 ${now.getDate()}일 (${days[now.getDay()]})`;
      }
      const [y, m, d] = dateStr.split('-').map(Number);
      const dt = new Date(y, m - 1, d);
      const days = ['일', '월', '화', '수', '목', '금', '토'];
      return `${m}월 ${d}일 (${days[dt.getDay()]})`;
    }

    async function loadLettersData() {
      try {
        const res = await fetch(`./letters.json?t=${Date.now()}`, { cache: 'no-store' });
        if (!res.ok) throw new Error('fetch failed');
        const data = await res.json();
        if (Array.isArray(data) && data.length > 0) {
          letters = data;
          return;
        }
      } catch {}
      letters = FALLBACK_LETTERS;
    }

    function getClipData(item) {
      const closing = item.closing || '오늘도 평안한 하루 보내세요.';
      const clipTitle = item.clip_title || `오늘 아침 한 문장 · ${item.title}`;
      const clipScript = item.clip_script ||
        `[0~3초] ${closing}\n[4~12초] ${item.eng}\n${item.pron}\n(${item.meaning})\n[13~18초] 저장해 두고 여행 갈 때 바로 써보세요!`;
      const clipDesc = item.clip_desc ||
        `매일 아침 9시, 따뜻한 아침 이야기와 실생활 여행 영어 한 문장을 배달합니다.\n🔊 원어민 발음 듣기와 오늘의 편지 전문은 프로필 링크 '정원의 하루편지'에서 무료로 보실 수 있어요!`;
      const clipTags = item.clip_tags ||
        `#정원의하루편지 #하루편지 #아침편지 #여행영어 #생활영어 #영어회화 #좋은글 #오늘의영어`;
      return { clipTitle, clipScript, clipDesc, clipTags };
    }

    function renderCurrent() {
      if (!letters.length) return;
      const item = letters[currentIndex];

      document.getElementById('displayDate').textContent = formatDateKorean(item.date);
      document.getElementById('editionBadge').textContent =
        currentIndex === 0 ? '오늘의 최신 발행호' : `${currentIndex + 1}번째 이전 호`;
      document.getElementById('essayDateTag').textContent = `${item.date || '오늘'} · 아침 이야기`;

      document.getElementById('prevBtn').disabled = currentIndex >= letters.length - 1;
      document.getElementById('nextBtn').disabled = currentIndex <= 0;

      document.getElementById('letterTitle').textContent = item.title;
      document.getElementById('letterBody').textContent = item.body;
      document.getElementById('letterClosing').textContent = item.closing || '오늘도 평안한 하루 보내세요.';

      document.getElementById('engSituation').textContent = item.situation || '여행·일상 회화';
      document.getElementById('engSentence').textContent = item.eng;
      document.getElementById('engPron').textContent = item.pron;
      document.getElementById('engMeaning').textContent = item.meaning;
      document.getElementById('engDialogue').innerHTML = (item.dialogue || '').replace(/\n/g, '<br>');

      const clip = getClipData(item);
      document.getElementById('clipTitleText').textContent = clip.clipTitle;
      document.getElementById('clipScriptText').textContent = clip.clipScript;
      document.getElementById('clipDescTagsText').textContent = `${clip.clipDesc}\n\n${clip.clipTags}`;

      const bms = getBookmarks();
      const bmBtn = document.getElementById('bookmarkBtn');
      const isSaved = bms.includes(item.id);
      bmBtn.classList.toggle('saved', isSaved);
      bmBtn.textContent = isSaved ? '🔖 담아둠' : '🔖 담아두기';
    }

    document.getElementById('clipToggleBtn').addEventListener('click', () => {
      const box = document.getElementById('clipBox');
      const isHidden = box.classList.toggle('hidden');
      document.getElementById('clipArrow').textContent = isHidden ? '▼' : '▲';
    });

    document.getElementById('copyScriptBtn').addEventListener('click', () => {
      const item = letters[currentIndex];
      if (!item) return;
      const clip = getClipData(item);
      copyText(`[클립 제목]\n${clip.clipTitle}\n\n[15초 자막 대본]\n${clip.clipScript}`, '제목과 자막 대본을 복사했어요!');
    });

    document.getElementById('copyDescBtn').addEventListener('click', () => {
      const item = letters[currentIndex];
      if (!item) return;
      const clip = getClipData(item);
      copyText(`${clip.clipDesc}\n\n${clip.clipTags}`, '설명글과 해시태그를 복사했어요!');
    });

    document.getElementById('prevBtn').addEventListener('click', () => {
      if (currentIndex < letters.length - 1) {
        currentIndex += 1;
        renderCurrent();
      }
    });

    document.getElementById('nextBtn').addEventListener('click', () => {
      if (currentIndex > 0) {
        currentIndex -= 1;
        renderCurrent();
      }
    });

    function speakEnglish(rate) {
      const item = letters[currentIndex];
      if (!item || !('speechSynthesis' in window)) {
        showToast('이 기기에서는 음성 듣기를 지원하지 않습니다.');
        return;
      }
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(item.eng);
      utter.lang = 'en-US';
      utter.rate = rate;
      const voices = window.speechSynthesis.getVoices();
      const enVoice = voices.find(v => v.lang.includes('en-US')) || voices.find(v => v.lang.includes('en'));
      if (enVoice) utter.voice = enVoice;
      window.speechSynthesis.speak(utter);
    }

    if ('speechSynthesis' in window) {
      window.speechSynthesis.onvoiceschanged = () => window.speechSynthesis.getVoices();
    }

    document.getElementById('speakNormalBtn').addEventListener('click', () => speakEnglish(0.95));
    document.getElementById('speakSlowBtn').addEventListener('click', () => speakEnglish(0.65));

    document.getElementById('bookmarkBtn').addEventListener('click', () => {
      const item = letters[currentIndex];
      if (!item) return;
      const bms = getBookmarks();
      const idx = bms.indexOf(item.id);
      if (idx >= 0) {
        bms.splice(idx, 1);
        showToast('보관함을 해제했어요.');
      } else {
        bms.push(item.id);
        showToast('마음에 담아두었어요!');
      }
      localStorage.setItem(STORAGE_BOOKMARKS, JSON.stringify(bms));
      renderCurrent();
    });

    function renderArchive() {
      const listEl = document.getElementById('archiveList');
      const bms = getBookmarks();
      const filtered = onlyBookmarks ? letters.filter(l => bms.includes(l.id)) : letters;

      if (filtered.length === 0) {
        listEl.innerHTML = '<p style="text-align:center;color:var(--ink-sub);font-size:14px;padding:16px 0;">아직 담아둔 편지가 없어요.</p>';
        return;
      }

      listEl.innerHTML = '';
      filtered.forEach((item) => {
        const realIdx = letters.findIndex(x => x.id === item.id);
        const div = document.createElement('div');
        div.className = 'archive-row';
        const isBm = bms.includes(item.id);
        div.innerHTML = `
          <div class="archive-top">
            <span>${item.date || ''} · ${item.situation || '아침편지'}</span>
            <span>${isBm ? '🔖 담아둠' : ''}</span>
          </div>
          <div class="archive-heading">${item.title}</div>
          <div class="archive-sub">✈️ ${item.eng} (${item.meaning})</div>
        `;
        div.addEventListener('click', () => {
          currentIndex = realIdx >= 0 ? realIdx : 0;
          renderCurrent();
          switchTab('today');
        });
        listEl.appendChild(div);
      });
    }

    document.getElementById('filterBookmarkBtn').addEventListener('click', () => {
      onlyBookmarks = !onlyBookmarks;
      document.getElementById('filterBookmarkBtn').textContent = onlyBookmarks ? '📚 전체 글 보기' : '🔖 담아둔 글만';
      renderArchive();
    });

    function switchTab(tab) {
      document.getElementById('tabToday').classList.toggle('hidden', tab !== 'today');
      document.getElementById('tabArchive').classList.toggle('hidden', tab !== 'archive');
      document.getElementById('navToday').classList.toggle('active', tab === 'today');
      document.getElementById('navArchive').classList.toggle('active', tab === 'archive');
      if (tab === 'archive') renderArchive();
    }

    document.getElementById('navToday').addEventListener('click', () => switchTab('today'));
    document.getElementById('navArchive').addEventListener('click', () => switchTab('archive'));

    (async function init() {
      applyFontScale();
      await loadLettersData();
      renderCurrent();
    })();
  </script>
</body>
</html>
 
