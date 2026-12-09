"""토스(Toss) 디자인 언어 + 닐슨 사용성 10원칙을 반영한 전용 한글 웹 화면(`GET /`) 생성기.

외부 CDN이나 추가 패키지 없이 자체 HTML/CSS/JS만으로 즉시 렌더링되며,
기존 FastAPI 엔드포인트(`/families`, `/notify`, `/notifications`, `/health`)를 그대로 호출한다.
"""

from __future__ import annotations


def render_easy_web_ui_html() -> str:
    """토스 감성의 둥근 무테두리 카드와 절제된 블루 팔레트로 구성한 쉬운 한글 웹 UI를 반환한다."""
    return r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>병원택시 가족 알림 체험관</title>
  <script>
    (function () {
      try {
        if (localStorage.getItem('taxi-ui-theme') === 'dark') {
          document.documentElement.setAttribute('data-theme', 'dark');
        }
      } catch (_) {}
    })();
  </script>
  <style>
    :root {
      --bg: #F2F4F6;
      --card: #FFFFFF;
      --fill: #F2F4F6;
      --fill-hover: #E5E8EB;
      --hairline: #F2F4F6;
      --text-strong: #191F28;
      --text-body: #4E5968;
      --text-muted: #8B95A1;
      --blue: #3182F6;
      --blue-hover: #1B64DA;
      --blue-soft: #E8F3FF;
      --blue-text: #1B64DA;
      --green: #00B27B;
      --green-soft: #E6F8F2;
      --green-text: #027A54;
      --red: #F04452;
      --red-hover: #D93341;
      --red-soft: #FFEBEE;
      --red-text: #D93341;
      /* 할머니 실제 병원택시 앱(Taxi-helper) 호출 버튼 대표 색상 */
      --taxi-go: #0F6E56;
      --taxi-go-hover: #0C5A46;
      --taxi-go-soft: #E6F4F0;
      --taxi-home: #C2541F;
      --taxi-home-hover: #A84618;
      --taxi-home-soft: #FBECE5;
      --radius-card: 24px;
      --radius-btn: 16px;
      --radius-input: 14px;
      --radius-chip: 10px;
      --font-sans: "Pretendard", "Apple SD Gothic Neo", "Malgun Gothic", "맑은 고딕", "Noto Sans KR", system-ui, -apple-system, sans-serif;
      --font-mono: "Cascadia Mono", "Consolas", "D2Coding", ui-monospace, SFMono-Regular, monospace;
    }

    html[data-theme="dark"] {
      --bg: #101012;
      --card: #1C1C1F;
      --fill: #2C2C30;
      --fill-hover: #38383E;
      --hairline: #27272B;
      --text-strong: #F9FAFB;
      --text-body: #C9CDD4;
      --text-muted: #8B95A1;
      --blue: #3182F6;
      --blue-hover: #4B93FA;
      --blue-soft: rgba(49, 130, 246, 0.16);
      --blue-text: #74B0FF;
      --green: #00C48C;
      --green-soft: rgba(0, 196, 140, 0.15);
      --green-text: #5CE1B8;
      --red: #F04452;
      --red-hover: #FF5C6A;
      --red-soft: rgba(240, 68, 82, 0.15);
      --red-text: #FF838E;
      --taxi-go: #0F6E56;
      --taxi-go-hover: #148569;
      --taxi-go-soft: rgba(15, 110, 86, 0.24);
      --taxi-home: #C2541F;
      --taxi-home-hover: #D9652C;
      --taxi-home-soft: rgba(194, 84, 31, 0.24);
    }

    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }

    body {
      margin: 0;
      background: var(--bg);
      color: var(--text-strong);
      font-family: var(--font-sans);
      font-size: 15px;
      line-height: 1.55;
      -webkit-font-smoothing: antialiased;
      transition: background-color 0.2s ease, color 0.2s ease;
    }

    .page {
      max-width: 1020px;
      margin: 0 auto;
      padding: 20px 20px 56px;
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    /* 상단 미니멀 내비게이션 바 */
    .topbar {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      padding: 2px 4px;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .brand-mark {
      width: 34px;
      height: 34px;
      border-radius: 12px;
      background: var(--blue);
      color: #FFFFFF;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .brand-title {
      font-size: 17px;
      font-weight: 800;
      letter-spacing: -0.03em;
      color: var(--text-strong);
    }

    .status-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 5px 11px;
      border-radius: 999px;
      background: var(--card);
      color: var(--text-body);
      font-size: 12.5px;
      font-weight: 600;
    }

    .status-dot {
      width: 7px;
      height: 7px;
      border-radius: 50%;
      background: var(--green);
      display: inline-block;
      flex-shrink: 0;
    }

    .status-dot.offline { background: var(--red); }

    .topbar-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .pill-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 8px 14px;
      border-radius: 12px;
      border: none;
      background: var(--card);
      color: var(--text-body);
      font-size: 13px;
      font-weight: 700;
      font-family: inherit;
      text-decoration: none;
      cursor: pointer;
      white-space: nowrap;
      transition: background-color 0.15s ease, color 0.15s ease;
    }

    .pill-btn:hover {
      background: var(--fill-hover);
      color: var(--text-strong);
    }

    /* 토스 기본 무테두리 둥근 흰색 카드 */
    .toss-card {
      background: var(--card);
      border: none;
      border-radius: var(--radius-card);
      padding: 26px 28px;
      transition: background-color 0.2s ease;
    }

    /* 히어로 카드 (토스 2번째 화면 감성: 굵은 제목 + 토스 블루 핵심 숫자) */
    .hero-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }

    .hero-title {
      margin: 0;
      font-size: 24px;
      font-weight: 800;
      letter-spacing: -0.03em;
      line-height: 1.32;
      color: var(--text-strong);
    }

    .hero-metrics {
      margin: 10px 0 0;
      font-size: 15px;
      color: var(--text-body);
      line-height: 1.7;
    }

    .hero-metrics .num {
      color: var(--blue);
      font-weight: 800;
      font-variant-numeric: tabular-nums;
    }

    .hero-free-chip {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 13px;
      border-radius: 12px;
      background: var(--blue-soft);
      color: var(--blue-text);
      font-size: 13px;
      font-weight: 700;
      white-space: nowrap;
    }

    /* 1분 따라 해 보기 4단계 (무테두리 연회색/블루틴트 칩) */
    .guide-wrap {
      margin-top: 22px;
      padding-top: 20px;
      border-top: 1px solid var(--hairline);
    }

    .guide-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }

    .guide-title {
      margin: 0;
      font-size: 14.5px;
      font-weight: 700;
      color: var(--text-body);
    }

    .guide-progress-text {
      font-size: 13px;
      font-weight: 700;
      color: var(--blue-text);
      background: var(--blue-soft);
      padding: 4px 11px;
      border-radius: 999px;
    }

    .guide-progress-text.all-done {
      background: var(--green-soft);
      color: var(--green-text);
    }

    .checklist {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 10px;
    }

    .check-step {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 12px 14px;
      border-radius: 16px;
      border: none;
      background: var(--fill);
      cursor: pointer;
      text-align: left;
      font-family: inherit;
      width: 100%;
      transition: background-color 0.16s ease, transform 0.12s ease;
    }

    .check-step:hover { background: var(--fill-hover); }
    .check-step.active { background: var(--blue-soft); }
    .check-step.done { background: var(--green-soft); }

    .step-circle {
      width: 24px;
      height: 24px;
      border-radius: 50%;
      flex-shrink: 0;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 12px;
      font-weight: 800;
      background: var(--card);
      color: var(--text-muted);
    }

    .check-step.active .step-circle {
      background: var(--blue);
      color: #FFFFFF;
    }

    .check-step.done .step-circle {
      background: var(--green);
      color: #FFFFFF;
    }

    .step-text-main {
      display: block;
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text-strong);
      line-height: 1.25;
    }

    .step-text-sub {
      display: block;
      font-size: 11.5px;
      color: var(--text-muted);
      margin-top: 2px;
      line-height: 1.25;
    }

    /* 본문 2단 균형 레이아웃 */
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.02fr) minmax(0, 0.98fr);
      gap: 18px;
      align-items: start;
    }

    .col-stack {
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    .card-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 12px;
      margin-bottom: 16px;
    }

    .card-title {
      margin: 0;
      font-size: 19px;
      font-weight: 800;
      letter-spacing: -0.025em;
      color: var(--text-strong);
    }

    .card-sub {
      margin: 5px 0 0;
      font-size: 13.5px;
      color: var(--text-muted);
    }

    .text-action-btn {
      border: none;
      background: transparent;
      color: var(--text-muted);
      font-size: 13px;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      padding: 6px 8px;
      border-radius: 8px;
      white-space: nowrap;
      flex-shrink: 0;
      transition: background-color 0.14s ease, color 0.14s ease;
    }

    .text-action-btn:hover {
      background: var(--fill);
      color: var(--text-strong);
    }

    /* 빠른 예시 채우기 칩 (무테두리) */
    .quick-row {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 16px;
    }

    .chip-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 5px;
      padding: 8px 13px;
      border-radius: var(--radius-chip);
      border: none;
      background: var(--fill);
      color: var(--text-body);
      font-size: 13px;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      white-space: nowrap;
      transition: background-color 0.14s ease, color 0.14s ease;
    }

    .chip-btn:hover:not(:disabled) {
      background: var(--fill-hover);
      color: var(--text-strong);
    }

    .chip-btn.blue {
      background: var(--blue-soft);
      color: var(--blue-text);
    }

    .chip-btn.blue:hover:not(:disabled) {
      filter: brightness(0.96);
    }

    .chip-btn.danger {
      background: var(--red-soft);
      color: var(--red-text);
    }

    .chip-btn:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }

    /* 토스 채움 둥근 입력칸 (테두리 박스 제거) */
    .field { margin-bottom: 15px; }

    .field label {
      display: block;
      font-size: 13px;
      font-weight: 700;
      color: var(--text-body);
      margin-bottom: 7px;
    }

    .toss-input {
      width: 100%;
      height: 48px;
      padding: 0 16px;
      border-radius: var(--radius-input);
      border: 2px solid transparent;
      background: var(--fill);
      color: var(--text-strong);
      font-size: 15px;
      font-weight: 600;
      font-family: inherit;
      transition: background-color 0.15s ease, border-color 0.15s ease;
    }

    .toss-input::placeholder {
      color: var(--text-muted);
      font-weight: 500;
    }

    .toss-input:focus {
      outline: none;
      background: var(--card);
      border-color: var(--blue);
    }

    .toss-input:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }

    .toss-input.is-valid { border-color: var(--green); }
    .toss-input.is-invalid { border-color: var(--red); }

    .field-hint {
      margin-top: 6px;
      font-size: 12.5px;
      color: var(--text-muted);
      min-height: 18px;
    }

    .field-hint.ok { color: var(--green-text); font-weight: 600; }
    .field-hint.warn { color: var(--red-text); font-weight: 600; }

    /* 동의 여부 선택 (토스 세그먼트/타일 감성) */
    .consent-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    .choice-tile {
      display: flex;
      align-items: flex-start;
      gap: 9px;
      padding: 13px 14px;
      border-radius: var(--radius-input);
      border: 2px solid transparent;
      background: var(--fill);
      cursor: pointer;
      transition: background-color 0.15s ease, border-color 0.15s ease;
    }

    .choice-tile.selected-yes {
      background: var(--blue-soft);
      border-color: rgba(49, 130, 246, 0.45);
    }

    .choice-tile.selected-no {
      background: var(--fill-hover);
      border-color: transparent;
    }

    .choice-tile input[type="radio"] {
      margin-top: 3px;
      accent-color: var(--blue);
      width: 16px;
      height: 16px;
      flex-shrink: 0;
    }

    .choice-title {
      display: block;
      font-size: 14px;
      font-weight: 700;
      color: var(--text-strong);
    }

    .choice-sub {
      display: block;
      font-size: 12px;
      color: var(--text-muted);
      margin-top: 2px;
      line-height: 1.35;
    }

    /* 토스 주 버튼 (시작하기 버튼 감성) */
    .toss-cta {
      width: 100%;
      height: 52px;
      border: none;
      border-radius: var(--radius-btn);
      background: var(--blue);
      color: #FFFFFF;
      font-size: 16px;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      transition: background-color 0.15s ease, transform 0.1s ease;
    }

    .toss-cta:hover:not(:disabled) { background: var(--blue-hover); }
    .toss-cta:active:not(:disabled) { transform: scale(0.99); }
    .toss-cta:disabled { opacity: 0.55; cursor: not-allowed; }

    .toss-cta-sm {
      height: 40px;
      width: auto;
      padding: 0 16px;
      font-size: 13.5px;
      border-radius: 12px;
    }

    .toss-cta-danger {
      background: var(--red);
    }

    .toss-cta-danger:hover:not(:disabled) { background: var(--red-hover); }

    /* 인라인 피드백 (무테두리 부드러운 틴트 카드) */
    .inline-feedback {
      display: none;
      margin-top: 14px;
      padding: 14px 16px;
      border-radius: 16px;
      font-size: 13.5px;
      line-height: 1.55;
    }

    .inline-feedback.show { display: block; }
    .inline-feedback.success { background: var(--green-soft); color: var(--green-text); }
    .inline-feedback.info { background: var(--blue-soft); color: var(--blue-text); }
    .inline-feedback.error { background: var(--red-soft); color: var(--red-text); }

    .feedback-title { font-weight: 800; margin-bottom: 3px; }
    .feedback-fix { margin-top: 6px; font-size: 13px; }
    .feedback-actions { margin-top: 10px; display: flex; gap: 8px; flex-wrap: wrap; }

    /* 토스 계좌 목록형 리스트 (가족 목록 & 알림 기록 — 테두리 박스 없음!) */
    .toss-list {
      display: flex;
      flex-direction: column;
    }

    .toss-row-wrap {
      padding: 13px 0;
      border-bottom: 1px solid var(--hairline);
    }

    .toss-row-wrap:first-child { padding-top: 4px; }
    .toss-row-wrap:last-child { border-bottom: none; padding-bottom: 2px; }

    .toss-row-wrap.highlight {
      background: var(--blue-soft);
      margin: 4px 0;
      padding: 13px 14px;
      border-radius: 16px;
      border-bottom-color: transparent;
    }

    .toss-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
    }

    .toss-row-left {
      display: flex;
      align-items: center;
      gap: 13px;
      min-width: 0;
    }

    .avatar-circle {
      width: 42px;
      height: 42px;
      border-radius: 50%;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
      font-size: 15px;
      font-weight: 800;
    }

    .avatar-blue { background: var(--blue-soft); color: var(--blue); }
    .avatar-gray { background: var(--fill); color: var(--text-muted); }
    .avatar-red { background: var(--red-soft); color: var(--red); }
    .avatar-go { background: var(--taxi-go-soft); color: var(--taxi-go); }
    .avatar-home { background: var(--taxi-home-soft); color: var(--taxi-home); }
    html[data-theme="dark"] .avatar-go { color: #4FD1A5; }
    html[data-theme="dark"] .avatar-home { color: #F59A6E; }

    .row-texts {
      min-width: 0;
    }

    .row-sub {
      font-size: 12.5px;
      color: var(--text-muted);
      line-height: 1.35;
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .row-main {
      font-size: 16px;
      font-weight: 800;
      color: var(--text-strong);
      letter-spacing: -0.02em;
      margin-top: 2px;
      line-height: 1.35;
    }

    .row-msg {
      margin: 6px 0 0;
      font-size: 13px;
      color: var(--text-body);
      line-height: 1.45;
    }

    .dot-tag {
      font-weight: 700;
    }
    .dot-tag.ok { color: var(--blue); }
    .dot-tag.pending { color: var(--text-muted); }
    .dot-tag.revoked { color: var(--red); }

    .mono-num {
      font-family: var(--font-mono);
      font-size: 12.5px;
    }

    /* 인라인 확인/재동의 트레이 (무테두리 채움 영역) */
    .inline-tray {
      margin-top: 12px;
      padding: 15px 16px;
      border-radius: 16px;
      background: var(--fill);
    }

    .inline-tray.danger { background: var(--red-soft); }

    .inline-tray-title {
      margin: 0 0 5px;
      font-size: 14px;
      font-weight: 800;
      color: var(--text-strong);
    }

    .inline-tray p {
      margin: 0 0 11px;
      font-size: 13px;
      color: var(--text-body);
    }

    /* 2단계: 할머니 택시 호출 */
    .recipient-banner {
      padding: 13px 16px;
      border-radius: 14px;
      background: var(--fill);
      color: var(--text-body);
      font-size: 13.5px;
      margin-bottom: 14px;
    }

    .recipient-banner.ready {
      background: var(--blue-soft);
      color: var(--blue-text);
    }

    .taxi-btn-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin-top: 10px;
    }

    .taxi-btn {
      display: flex;
      flex-direction: column;
      align-items: flex-start;
      justify-content: center;
      gap: 4px;
      padding: 16px 18px;
      border-radius: 18px;
      border: none;
      cursor: pointer;
      font-family: inherit;
      text-align: left;
      transition: transform 0.12s ease, background-color 0.15s ease;
    }

    .taxi-btn:active:not(:disabled) { transform: scale(0.985); }
    .taxi-btn:disabled { opacity: 0.55; cursor: not-allowed; }

    .taxi-btn.hospital {
      background: var(--taxi-go);
      color: #FFFFFF;
    }

    .taxi-btn.hospital:hover:not(:disabled) { background: var(--taxi-go-hover); }

    .taxi-btn.home {
      background: var(--taxi-home);
      color: #FFFFFF;
    }

    .taxi-btn.home:hover:not(:disabled) { background: var(--taxi-home-hover); }

    .note-label-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      margin-bottom: 7px;
    }

    .note-label-row label {
      margin-bottom: 0;
    }

    .note-mode-tag {
      font-size: 12px;
      font-weight: 700;
      color: var(--blue-text);
      background: var(--blue-soft);
      padding: 2px 8px;
      border-radius: 999px;
      border: none;
      font-family: inherit;
      cursor: default;
    }

    .note-mode-tag.clickable {
      cursor: pointer;
    }

    .note-mode-tag.clickable:hover {
      filter: brightness(0.95);
    }

    .taxi-btn-label {
      font-size: 15.5px;
      font-weight: 800;
      letter-spacing: -0.02em;
    }

    .taxi-btn-sub {
      font-size: 12px;
      opacity: 0.84;
      font-weight: 600;
    }

    /* 알림 기록 스크롤 영역 */
    .log-list {
      max-height: 390px;
      overflow-y: auto;
    }

    .empty-state {
      text-align: center;
      padding: 28px 16px;
      border-radius: 16px;
      background: var(--fill);
      color: var(--text-muted);
      font-size: 13.5px;
    }

    /* 하단 토스 방패 신뢰 카드 (토스 2번째 화면 하단 '개인 정보 보호 모드 작동 중' 감성) */
    .shield-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
    }

    .shield-badge-row {
      display: flex;
      align-items: center;
      gap: 10px;
    }

    .shield-title {
      font-size: 15.5px;
      font-weight: 800;
      color: var(--text-strong);
      letter-spacing: -0.02em;
    }

    .shield-sub {
      font-size: 13px;
      color: var(--text-muted);
      margin-top: 2px;
    }

    details.privacy-details {
      margin-top: 16px;
      padding-top: 14px;
      border-top: 1px solid var(--hairline);
    }

    details.privacy-details summary {
      cursor: pointer;
      font-size: 14px;
      font-weight: 700;
      color: var(--text-body);
      list-style: none;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    details.privacy-details summary::-webkit-details-marker { display: none; }

    .summary-hint {
      font-size: 12.5px;
      font-weight: 700;
      color: var(--blue);
    }

    .rule-list {
      margin: 12px 0 0;
      padding-left: 18px;
      color: var(--text-body);
      font-size: 13.5px;
      line-height: 1.65;
    }

    .rule-list li { margin-bottom: 5px; }

    .rule-list code,
    .card-sub code {
      font-family: var(--font-mono);
      font-size: 12px;
      background: var(--fill);
      color: var(--blue-text);
      padding: 2px 6px;
      border-radius: 6px;
    }

    /* 하단 고정 토스트 (최대 2개) */
    .toast-region {
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      gap: 8px;
      max-width: 360px;
      pointer-events: none;
    }

    .toast {
      pointer-events: auto;
      cursor: pointer;
      background: #191F28;
      color: #FFFFFF;
      border-radius: 14px;
      padding: 12px 16px;
      font-size: 13.5px;
      font-weight: 600;
      box-shadow: 0 12px 28px rgba(0, 0, 0, 0.18);
      animation: toastIn 0.2s ease;
    }

    html[data-theme="dark"] .toast {
      background: #2C2C30;
      color: #F9FAFB;
    }

    @keyframes toastIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    @media (max-width: 880px) {
      .main-grid { grid-template-columns: 1fr; }
      .checklist { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 560px) {
      .page { padding: 14px 14px 44px; }
      .toss-card { padding: 20px; border-radius: 20px; }
      .checklist, .consent-grid, .taxi-btn-grid { grid-template-columns: 1fr; }
      .hero-title { font-size: 21px; }
    }
  </style>
</head>
<body>
  <div id="toast-region" class="toast-region" aria-live="polite"></div>

  <div class="page">
    <!-- 상단 미니멀 바 -->
    <header class="topbar">
      <div class="brand">
        <span class="brand-mark" aria-hidden="true">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">
            <path d="M5 17h14M6 12l2-5h8l2 5M4 12h16v5H4z"></path>
          </svg>
        </span>
        <span class="brand-title">병원택시 가족 알림 체험관</span>
        <span class="status-pill">
          <span class="status-dot" id="server-dot"></span>
          <span id="kpi-server-text">확인 중...</span>
        </span>
      </div>

      <div class="topbar-actions">
        <button type="button" class="pill-btn" id="btn-theme-toggle" aria-pressed="false" title="다크 모드와 라이트 모드를 전환합니다">🌙 다크 모드</button>
        <a href="/docs" class="pill-btn" title="개발자·면접관용 API 명세 및 테스트 화면으로 이동">개발자 API (/docs)</a>
      </div>
    </header>

    <!-- 히어로 신뢰 카드 (토스 2번째 화면 감성 + 1분 따라 해 보기) -->
    <section class="toss-card">
      <div class="hero-head">
        <div>
          <h1 class="hero-title">할머니 병원택시 알림,<br>동의한 가족에게만 간편하게</h1>
          <p class="hero-metrics">
            실제 문자는 나가지 않는 무료 모의 발송 서버입니다.<br>
            알림 받는 가족 <span class="num"><span id="stat-consented">0</span>명</span> (<span id="stat-total-families">전체 등록 0명</span>),
            보낸 가짜 알림 <span class="num"><span id="stat-logs">0</span>건</span>,
            수첩 차단 보호 <span class="num" id="stat-block-status">작동 중</span>
          </p>
        </div>
        <span class="hero-free-chip">무료 모의 발송 · 요금 0원</span>
      </div>

      <div class="guide-wrap" aria-label="1분 따라 해 보기 체크리스트">
        <div class="guide-head">
          <h2 class="guide-title">1분 따라 해 보기</h2>
          <span class="guide-progress-text" id="guide-progress-text">0 / 4 완료</span>
        </div>
        <div class="checklist">
          <button type="button" class="check-step active" id="check-step-1" data-scroll-target="section-family">
            <span class="step-circle" id="step-icon-1">1</span>
            <span>
              <span class="step-text-main">가족 등록</span>
              <span class="step-text-sub">예시 버튼으로 동의 등록</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-2" data-scroll-target="section-taxi">
            <span class="step-circle" id="step-icon-2">2</span>
            <span>
              <span class="step-text-main">택시 호출 시험</span>
              <span class="step-text-sub">병원 / 집 버튼 누르기</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-3" data-scroll-target="family-list-anchor">
            <span class="step-circle" id="step-icon-3">3</span>
            <span>
              <span class="step-text-main">동의 취소</span>
              <span class="step-text-sub">번호 즉시 삭제 확인</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-4" data-scroll-target="section-taxi">
            <span class="step-circle" id="step-icon-4">4</span>
            <span>
              <span class="step-text-main">취소 후 재호출</span>
              <span class="step-text-sub">알림 0건 확인</span>
            </span>
          </button>
        </div>
      </div>
    </section>

    <!-- 본문 2단 균형 카드 -->
    <main class="main-grid">
      <!-- 왼쪽 열: 가족 등록 + 토스 계좌형 가족 목록 -->
      <div class="col-stack">
        <section class="toss-card" id="section-family">
          <div class="card-top">
            <div>
              <h2 class="card-title">가족 등록·동의 관리</h2>
              <p class="card-sub">동의한 가족의 번호만 저장하고, 미동의 시 저장하지 않아요.</p>
            </div>
          </div>

          <div class="quick-row">
            <button type="button" class="chip-btn blue" id="btn-fill-daughter">둘째 딸(동의) 채우기</button>
            <button type="button" class="chip-btn" id="btn-fill-neighbor">이웃(미동의) 채우기</button>
            <button type="button" class="text-action-btn" id="btn-reset-form">초기화</button>
          </div>

          <form id="family-form" novalidate>
            <div class="field">
              <label for="input-name">가족 호칭</label>
              <input
                type="text"
                id="input-name"
                class="toss-input"
                maxlength="30"
                placeholder="예: 둘째 딸, 큰아들"
                autocomplete="off"
              >
              <div class="field-hint" id="hint-name">알림을 받을 가족 이름을 편하게 적어 주세요.</div>
            </div>

            <div class="field">
              <label>알림 받기 동의 여부</label>
              <div class="consent-grid">
                <label class="choice-tile selected-yes" id="card-consent-yes">
                  <input type="radio" name="consent" value="true" id="radio-consent-yes" checked>
                  <span>
                    <span class="choice-title">알림 받기에 동의</span>
                    <span class="choice-sub">번호를 저장하고 알림 받기</span>
                  </span>
                </label>
                <label class="choice-tile" id="card-consent-no">
                  <input type="radio" name="consent" value="false" id="radio-consent-no">
                  <span>
                    <span class="choice-title">동의 없이 이름만</span>
                    <span class="choice-sub">번호 미저장 · 알림 안 감</span>
                  </span>
                </label>
              </div>
            </div>

            <div class="field" id="phone-field-wrap">
              <label for="input-phone">휴대폰 번호 (시험용 가짜 번호 권장)</label>
              <input
                type="tel"
                id="input-phone"
                class="toss-input mono-num"
                maxlength="13"
                inputmode="numeric"
                placeholder="예: 010-0000-0001"
                autocomplete="off"
              >
              <div class="field-hint" id="hint-phone">
                숫자만 입력해도 하이픈(-)이 자동으로 붙어요.
              </div>
            </div>

            <button type="submit" class="toss-cta" id="btn-submit-family">동의하고 가족 등록하기</button>

            <div id="family-feedback" class="inline-feedback" role="status"></div>
          </form>
        </section>

        <!-- 토스 계좌 목록 스타일 가족 리스트 카드 -->
        <section class="toss-card" id="family-list-anchor">
          <div class="card-top">
            <div>
              <h2 class="card-title">등록된 가족 <span style="color:var(--blue);" id="family-list-count">0</span>명</h2>
              <p class="card-sub">동의 취소 시 저장된 번호가 즉시 지워집니다.</p>
            </div>
            <button type="button" class="text-action-btn" id="btn-refresh-families">새로 고침</button>
          </div>

          <div id="family-list" class="toss-list">
            <div class="empty-state">등록된 가족을 불러오는 중...</div>
          </div>
        </section>
      </div>

      <!-- 오른쪽 열: 할머니 택시 호출 + 토스 활동형 알림 기록 -->
      <div class="col-stack">
        <section class="toss-card" id="section-taxi">
          <div class="card-top">
            <div>
              <h2 class="card-title">할머니 택시 호출 시험</h2>
              <p class="card-sub">지금 알림 받는 중인 가족에게만 가짜 알림이 기록돼요.</p>
            </div>
          </div>

          <div id="recipient-preview" class="recipient-banner">
            지금 동의한 가족을 확인하는 중...
          </div>

          <div class="field">
            <div class="note-label-row">
              <label for="input-caller-note">간단한 메모 (선택)</label>
              <button type="button" class="note-mode-tag" id="btn-note-auto-mode">상황별 자동 입력</button>
            </div>
            <input
              type="text"
              id="input-caller-note"
              class="toss-input"
              maxlength="100"
              value="전남광역이동지원센터 호출"
              placeholder="버튼에 따라 호출 센터 이름이 자동 입력돼요"
            >
            <div class="field-hint" id="hint-caller-note">
              버튼에 따라 전남광역이동지원센터 / 광주광역시교통약자이동지원센터 호출로 자동 바뀌어요.
            </div>
          </div>

          <div class="taxi-btn-grid">
            <button type="button" class="taxi-btn hospital" id="btn-call-hospital">
              <span class="taxi-btn-label">병원 갈 때 택시 부르기</span>
              <span class="taxi-btn-sub">집에서 병원으로 · 전남 센터</span>
            </button>
            <button type="button" class="taxi-btn home" id="btn-call-home">
              <span class="taxi-btn-label">집에 올 때 택시 부르기</span>
              <span class="taxi-btn-sub">병원에서 집으로 · 광주 센터</span>
            </button>
          </div>

          <div id="notify-feedback" class="inline-feedback" role="status"></div>
        </section>

        <section class="toss-card" id="section-logs">
          <div class="card-top">
            <div>
              <h2 class="card-title">보낸 가짜 알림 기록</h2>
              <p class="card-sub">가운데 4자리는 항상 <code>****</code>로 가려 기록돼요.</p>
            </div>
            <button type="button" class="text-action-btn" id="btn-refresh-logs">새로 고침</button>
          </div>

          <div id="log-list" class="toss-list log-list">
            <div class="empty-state">알림 기록을 불러오는 중...</div>
          </div>
        </section>
      </div>
    </main>

    <!-- 하단 토스 방패 신뢰 카드 (개인 정보 보호 모드 작동 중 + 422 차단 시험) -->
    <section class="toss-card" id="section-privacy">
      <div class="shield-header">
        <div class="shield-badge-row">
          <svg width="26" height="26" viewBox="0 0 24 24" fill="none" aria-hidden="true">
            <path d="M12 2.5L4.5 5.8v5.7c0 5.1 3.2 9.5 7.5 10.9 4.3-1.4 7.5-5.8 7.5-10.9V5.8L12 2.5z" fill="#3182F6"/>
            <path d="M9.2 12.2l1.9 1.9 3.8-4" stroke="#FFFFFF" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
          <div>
            <div class="shield-title">개인 정보 보호 모드 작동 중</div>
            <div class="shield-sub">할머니 폰 연락처 수첩(contacts)이 함께 들어오면 서버가 422로 즉시 막아요.</div>
          </div>
        </div>

        <button type="button" class="chip-btn blue" id="btn-test-contact-block">
          할머니 폰 연락처 수첩 차단(422) 직접 시험해 보기
        </button>
      </div>

      <div id="block-test-feedback" class="inline-feedback" role="status"></div>

      <details class="privacy-details">
        <summary>
          <span>개인정보 보호 원칙 4가지 자세히 보기</span>
          <span class="summary-hint">펼치기 / 접기</span>
        </summary>
        <ul class="rule-list">
          <li><strong>100% 무료 모의 발송</strong>: 실제 문자를 보내지 않고 화면과 로컬 기록에만 남겨 요금이 들지 않습니다.</li>
          <li><strong>동의한 동안만 번호 보관</strong>: 동의 없이 이름만 등록하면 휴대폰 번호를 서버에 아예 저장하지 않습니다.</li>
          <li><strong>동의 취소 즉시 번호 삭제</strong>: 가족 목록에서 '알림 끄기'를 누르면 DB의 전화번호가 그 자리에서 즉시 지워집니다.</li>
          <li><strong>할머니 폰 연락처 수첩 원천 차단</strong>: 할머니 앱이 실수로 주소록(<code>contacts</code>)을 함께 보내도 서버가 <code>422</code>로 요청 자체를 거절합니다.</li>
        </ul>
      </details>
    </section>
  </div>

  <script>
    (function () {
      const state = {
        families: [],
        logs: [],
        activeRevokeId: null,
        activeConsentId: null,
        lastHighlightedFamilyId: null,
        didRegisterConsented: false,
        didNotifyWithRecipients: false,
        didRevoke: false,
        didNotifyAfterRevoke: false,
        blockedTestCount: 0,
        isCustomNote: false,
      };

      // 실제 할머니 앱(Taxi-helper) 및 포트폴리오 기준 이동 상황별 공식 센터 이름
      const AUTO_CALLER_NOTES = {
        to_hospital: '전남광역이동지원센터 호출',
        to_home: '광주광역시교통약자이동지원센터 호출',
      };

      const el = {
        toastRegion: document.getElementById('toast-region'),
        serverDot: document.getElementById('server-dot'),
        kpiServerText: document.getElementById('kpi-server-text'),
        statConsented: document.getElementById('stat-consented'),
        statTotalFamilies: document.getElementById('stat-total-families'),
        statLogs: document.getElementById('stat-logs'),
        statBlockStatus: document.getElementById('stat-block-status'),
        guideProgressText: document.getElementById('guide-progress-text'),
        form: document.getElementById('family-form'),
        inputName: document.getElementById('input-name'),
        hintName: document.getElementById('hint-name'),
        radioConsentYes: document.getElementById('radio-consent-yes'),
        radioConsentNo: document.getElementById('radio-consent-no'),
        cardConsentYes: document.getElementById('card-consent-yes'),
        cardConsentNo: document.getElementById('card-consent-no'),
        inputPhone: document.getElementById('input-phone'),
        hintPhone: document.getElementById('hint-phone'),
        btnSubmitFamily: document.getElementById('btn-submit-family'),
        btnFillDaughter: document.getElementById('btn-fill-daughter'),
        btnFillNeighbor: document.getElementById('btn-fill-neighbor'),
        btnResetForm: document.getElementById('btn-reset-form'),
        familyFeedback: document.getElementById('family-feedback'),
        familyList: document.getElementById('family-list'),
        familyListCount: document.getElementById('family-list-count'),
        btnRefreshFamilies: document.getElementById('btn-refresh-families'),
        recipientPreview: document.getElementById('recipient-preview'),
        inputCallerNote: document.getElementById('input-caller-note'),
        btnNoteAutoMode: document.getElementById('btn-note-auto-mode'),
        hintCallerNote: document.getElementById('hint-caller-note'),
        btnCallHospital: document.getElementById('btn-call-hospital'),
        btnCallHome: document.getElementById('btn-call-home'),
        notifyFeedback: document.getElementById('notify-feedback'),
        logList: document.getElementById('log-list'),
        btnRefreshLogs: document.getElementById('btn-refresh-logs'),
        btnTestContactBlock: document.getElementById('btn-test-contact-block'),
        blockTestFeedback: document.getElementById('block-test-feedback'),
        btnThemeToggle: document.getElementById('btn-theme-toggle'),
      };

      function escapeHtml(text) {
        return String(text ?? '')
          .replace(/&/g, '&amp;')
          .replace(/</g, '&lt;')
          .replace(/>/g, '&gt;')
          .replace(/"/g, '&quot;')
          .replace(/'/g, '&#39;');
      }

      function formatKstTime(iso) {
        if (!iso) return '-';
        const m = String(iso).match(/^(\d{4})-(\d{2})-(\d{2})T(\d{2}):(\d{2}):(\d{2})/);
        if (!m) return String(iso);
        return `${m[2]}/${m[3]} ${m[4]}:${m[5]}:${m[6]}`;
      }

      function formatPhoneDigits(raw) {
        const digits = String(raw || '').replace(/\D/g, '').slice(0, 11);
        if (digits.length <= 3) return digits;
        if (digits.length <= 7) return `${digits.slice(0, 3)}-${digits.slice(3)}`;
        return `${digits.slice(0, 3)}-${digits.slice(3, 7)}-${digits.slice(7)}`;
      }

      function checkPhoneValidity(raw) {
        const digits = String(raw || '').replace(/\D/g, '');
        if (!digits) {
          return { ok: false, empty: true, msg: '휴대폰 번호를 입력해 주세요. (예: 010-0000-0001)' };
        }
        if (!digits.startsWith('010')) {
          return { ok: false, empty: false, msg: '010으로 시작하는 휴대폰 번호만 넣을 수 있어요. (예: 010-0000-0001)' };
        }
        if (digits.length < 11) {
          return { ok: false, empty: false, msg: `010으로 시작하는 11자리 숫자가 필요해요 (현재 ${digits.length}자리)` };
        }
        return { ok: true, empty: false, msg: '올바른 휴대폰 번호 형식입니다.' };
      }

      function recommendNextFakePhone() {
        const usedTails = new Set();
        state.families.forEach((f) => {
          if (f.status === 'consented' && f.masked_phone) {
            const parts = String(f.masked_phone).split('-');
            if (parts.length === 3) usedTails.add(parts[2]);
          }
        });
        for (let i = 1; i <= 9999; i++) {
          const tail = String(i).padStart(4, '0');
          if (!usedTails.has(tail)) {
            return `010-0000-${tail}`;
          }
        }
        return '010-0000-0001';
      }

      function recommendNextDaughterName() {
        const candidates = ['둘째 딸', '큰아들', '막내딸', '큰딸', '작은아들'];
        const activeNames = new Set(
          state.families.filter((f) => f.status === 'consented').map((f) => f.name)
        );
        for (const name of candidates) {
          if (!activeNames.has(name)) return name;
        }
        return `가족 ${state.families.length + 1}`;
      }

      function showToast(message) {
        while (el.toastRegion.children.length >= 2) {
          el.toastRegion.firstElementChild.remove();
        }
        const node = document.createElement('div');
        node.className = 'toast';
        node.textContent = message;
        node.title = '눌러서 닫기';
        node.addEventListener('click', () => node.remove());
        el.toastRegion.appendChild(node);
        setTimeout(() => {
          if (!node.isConnected) return;
          node.style.opacity = '0';
          node.style.transition = 'opacity 0.25s ease';
          setTimeout(() => node.remove(), 260);
        }, 3000);
      }

      function showInlineFeedback(container, { type, title, detail, fix, fixLabel, actionHtml }) {
        const label = fixLabel || (type === 'error' ? '해결 방법' : '다음 안내');
        container.className = `inline-feedback show ${type}`;
        container.innerHTML = `
          <div class="feedback-title">${escapeHtml(title)}</div>
          ${detail ? `<div>${escapeHtml(detail)}</div>` : ''}
          ${fix ? `<div class="feedback-fix"><strong>${escapeHtml(label)}:</strong> ${escapeHtml(fix)}</div>` : ''}
          ${actionHtml ? `<div class="feedback-actions">${actionHtml}</div>` : ''}
        `;
      }

      function hideInlineFeedback(container) {
        container.className = 'inline-feedback';
        container.innerHTML = '';
      }

      function applyTheme(theme, announce) {
        const isDark = theme === 'dark';
        if (isDark) {
          document.documentElement.setAttribute('data-theme', 'dark');
        } else {
          document.documentElement.removeAttribute('data-theme');
        }
        try {
          localStorage.setItem('taxi-ui-theme', isDark ? 'dark' : 'light');
        } catch (_) {}
        if (el.btnThemeToggle) {
          el.btnThemeToggle.textContent = isDark ? '☀️ 라이트 모드' : '🌙 다크 모드';
          el.btnThemeToggle.setAttribute('aria-pressed', isDark ? 'true' : 'false');
        }
        if (announce) {
          showToast(isDark ? '다크 모드로 전환했어요.' : '라이트 모드로 전환했어요.');
        }
      }

      function diagnoseApiError(statusCode, data, context) {
        if (statusCode === 409) {
          const nextFake = recommendNextFakePhone();
          return {
            title: '이미 알림을 받고 있는 전화번호예요',
            detail: typeof data?.detail === 'string'
              ? data.detail
              : '같은 번호로 이미 알림 받기에 동의한 가족이 있습니다.',
            fix: `다른 가짜 번호(${nextFake})로 바꾸거나, 아래 목록에서 기존 가족의 동의를 먼저 취소해 보세요.`,
            actionHtml: context === 'register'
              ? `<button type="button" class="chip-btn blue" data-quick-fix-phone="${escapeHtml(nextFake)}">다른 가짜 번호(${escapeHtml(nextFake)})로 바꾸기</button>`
              : '',
          };
        }
        if (statusCode === 404) {
          return {
            title: '해당 가족 정보를 찾지 못했어요',
            detail: typeof data?.detail === 'string' ? data.detail : '목록이 오래되었을 수 있습니다.',
            fix: '가족 목록을 새로 고친 뒤 다시 시도해 주세요.',
            actionHtml: '',
          };
        }
        if (statusCode === 422) {
          const firstMsg = Array.isArray(data?.detail) && data.detail[0]?.msg
            ? data.detail[0].msg
            : '입력한 내용을 다시 확인해 주세요.';
          return {
            title: '입력한 내용을 한 번만 확인해 주세요',
            detail: firstMsg,
            fix: '호칭이 비어 있지 않은지, 동의할 때 휴대폰 번호가 010으로 시작하는 11자리인지 확인해 주세요.',
            actionHtml: '',
          };
        }
        return {
          title: '서버와 통신하는 중 문제가 생겼어요',
          detail: typeof data?.detail === 'string' ? data.detail : '잠시 후 다시 시도해 주세요.',
          fix: '서버가 켜져 있는지 확인한 뒤 새로 고침을 눌러 주세요.',
          actionHtml: '',
        };
      }

      function syncConsentUi() {
        const isConsent = el.radioConsentYes.checked;
        el.cardConsentYes.classList.toggle('selected-yes', isConsent);
        el.cardConsentNo.classList.toggle('selected-no', !isConsent);
        el.inputPhone.disabled = !isConsent;

        if (!isConsent) {
          el.inputPhone.value = '';
          el.inputPhone.classList.remove('is-valid', 'is-invalid');
          el.hintPhone.className = 'field-hint';
          el.hintPhone.textContent = '동의하지 않으면 번호를 입력하지 않으며, 서버에도 저장하지 않아요.';
          el.btnSubmitFamily.textContent = '동의 없이 이름만 등록하기';
        } else {
          el.btnSubmitFamily.textContent = '동의하고 가족 등록하기';
          updatePhoneHint();
        }
      }

      function updatePhoneHint() {
        if (!el.radioConsentYes.checked) return;
        const val = el.inputPhone.value;
        if (!val.trim()) {
          el.inputPhone.classList.remove('is-valid', 'is-invalid');
          el.hintPhone.className = 'field-hint';
          el.hintPhone.textContent = '숫자만 입력해도 하이픈(-)이 자동으로 붙어요.';
          return;
        }
        const check = checkPhoneValidity(val);
        el.inputPhone.classList.toggle('is-valid', check.ok);
        el.inputPhone.classList.toggle('is-invalid', !check.ok);
        el.hintPhone.className = check.ok ? 'field-hint ok' : 'field-hint warn';
        el.hintPhone.textContent = check.msg;
      }

      function updateChecklist() {
        const consentedCount = state.families.filter((f) => f.status === 'consented').length;
        const revokedCount = state.families.filter((f) => f.status === 'revoked').length;

        const done1 = state.didRegisterConsented || consentedCount > 0 || state.logs.length > 0;
        const done2 = state.didNotifyWithRecipients || state.logs.length > 0;
        const done3 = state.didRevoke || revokedCount > 0;
        const done4 = state.didNotifyAfterRevoke;

        const flags = [done1, done2, done3, done4];
        const doneCount = flags.filter(Boolean).length;
        const firstIncomplete = flags.findIndex((x) => !x);

        flags.forEach((isDone, idx) => {
          const stepEl = document.getElementById(`check-step-${idx + 1}`);
          const iconEl = document.getElementById(`step-icon-${idx + 1}`);
          if (!stepEl || !iconEl) return;
          stepEl.classList.toggle('done', isDone);
          stepEl.classList.toggle('active', !isDone && idx === firstIncomplete);
          iconEl.textContent = isDone ? '✓' : String(idx + 1);
        });

        if (doneCount === 4) {
          el.guideProgressText.textContent = '4 / 4 모두 체험 완료';
          el.guideProgressText.classList.add('all-done');
        } else {
          el.guideProgressText.textContent = `${doneCount} / 4 완료`;
          el.guideProgressText.classList.remove('all-done');
        }
      }

      function renderStatsAndRecipientPreview() {
        const consentedList = state.families.filter((f) => f.status === 'consented');
        el.statConsented.textContent = String(consentedList.length);
        el.statTotalFamilies.textContent = `전체 등록 ${state.families.length}명`;
        el.statLogs.textContent = String(state.logs.length);
        el.familyListCount.textContent = String(state.families.length);

        if (consentedList.length > 0) {
          const names = consentedList.map((f) => f.name).join(', ');
          el.recipientPreview.className = 'recipient-banner ready';
          el.recipientPreview.innerHTML =
            `지금 누르면 <strong>${consentedList.length}명 (${escapeHtml(names)})</strong>에게 가짜 알림이 기록돼요.`;
        } else {
          el.recipientPreview.className = 'recipient-banner';
          el.recipientPreview.innerHTML =
            '지금 알림 받는 가족이 <strong>0명</strong>이에요. 왼쪽에서 가족을 등록한 뒤 눌러 보세요.';
        }
      }

      function renderFamilies() {
        if (!state.families.length) {
          el.familyList.innerHTML = `
            <div class="empty-state">
              아직 등록된 가족이 없어요.<br>
              위에서 <strong>둘째 딸(동의) 채우기</strong>를 눌러 바로 체험해 보세요.
            </div>
          `;
          return;
        }

        el.familyList.innerHTML = state.families.map((fam) => {
          let avatarClass = 'avatar-gray';
          let dotClass = 'pending';
          let statusLabel = '동의 대기';
          let phoneDesc = '저장된 번호 없음';
          let timeDesc = formatKstTime(fam.created_at);

          if (fam.status === 'consented') {
            avatarClass = 'avatar-blue';
            dotClass = 'ok';
            statusLabel = '알림 받는 중';
            phoneDesc = fam.masked_phone || '010-****-****';
            timeDesc = formatKstTime(fam.consented_at || fam.created_at);
          } else if (fam.status === 'revoked') {
            avatarClass = 'avatar-red';
            dotClass = 'revoked';
            statusLabel = '동의 취소 · 번호 삭제됨';
            phoneDesc = '번호 즉시 삭제됨';
            timeDesc = formatKstTime(fam.revoked_at || fam.created_at);
          }

          const initial = (fam.name || '?').trim().slice(0, 1);
          const isHighlighted = state.lastHighlightedFamilyId === fam.id;
          const isRevokeOpen = state.activeRevokeId === fam.id;
          const isConsentOpen = state.activeConsentId === fam.id;
          const suggestedFake = recommendNextFakePhone();

          const actionBtn = fam.status === 'consented'
            ? `<button type="button" class="chip-btn" data-open-revoke="${fam.id}">알림 끄기</button>`
            : `<button type="button" class="chip-btn blue" data-open-consent="${fam.id}">${fam.status === 'revoked' ? '다시 켜기' : '동의 켜기'}</button>`;

          let inlineTray = '';
          if (isRevokeOpen) {
            inlineTray = `
              <div class="inline-tray danger">
                <p class="inline-tray-title">${escapeHtml(fam.name)}님의 알림 동의를 취소할까요?</p>
                <p>저장된 휴대폰 번호가 서버에서 <strong>그 자리에서 즉시 지워지며</strong>, 앞으로 택시를 불러도 알림이 가지 않아요.</p>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                  <button type="button" class="toss-cta toss-cta-sm toss-cta-danger" data-confirm-revoke="${fam.id}">
                    번호 지우고 동의 취소
                  </button>
                  <button type="button" class="chip-btn" data-close-panels="true">돌아가기</button>
                </div>
              </div>
            `;
          } else if (isConsentOpen) {
            inlineTray = `
              <div class="inline-tray">
                <p class="inline-tray-title">${escapeHtml(fam.name)}님 알림 다시 켜기</p>
                <p>시험용 가짜 번호를 확인하고 동의를 확정해 주세요.</p>
                <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                  <input
                    type="tel"
                    class="toss-input mono-num"
                    style="max-width:200px; height:40px; font-size:14px; background:var(--card);"
                    maxlength="13"
                    inputmode="numeric"
                    id="reconsent-phone-${fam.id}"
                    value="${escapeHtml(suggestedFake)}"
                    placeholder="010-0000-0002"
                  >
                  <button type="button" class="toss-cta toss-cta-sm" data-confirm-consent="${fam.id}">동의 확정</button>
                  <button type="button" class="chip-btn" data-close-panels="true">취소</button>
                </div>
                <div class="field-hint" id="reconsent-hint-${fam.id}" style="margin-top:6px;">
                  겹치지 않는 가짜 번호를 미리 넣어 두었어요.
                </div>
              </div>
            `;
          }

          return `
            <article class="toss-row-wrap ${isHighlighted ? 'highlight' : ''}" data-family-id="${fam.id}">
              <div class="toss-row">
                <div class="toss-row-left">
                  <span class="avatar-circle ${avatarClass}">${escapeHtml(initial)}</span>
                  <div class="row-texts">
                    <div class="row-sub">
                      <span class="dot-tag ${dotClass}">${statusLabel}</span>
                      <span class="mono-num">${escapeHtml(phoneDesc)}</span>
                    </div>
                    <div class="row-main">${escapeHtml(fam.name)}</div>
                  </div>
                </div>
                ${actionBtn}
              </div>
              ${inlineTray}
            </article>
          `;
        }).join('');
      }

      function renderLogs() {
        if (!state.logs.length) {
          el.logList.innerHTML = `
            <div class="empty-state">
              아직 보낸 알림 기록이 없어요.<br>
              위에서 <strong>병원 갈 때 택시 부르기</strong>를 눌러 보세요.
            </div>
          `;
          return;
        }

        el.logList.innerHTML = state.logs.map((item, idx) => {
          const isHospital = item.direction === 'to_hospital';
          const iconSvg = isHospital
            ? '<svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3"><path d="M12 6v12M6 12h12"/></svg>'
            : '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M3 10.5L12 3l9 7.5"/><path d="M5 9.5V20h14V9.5"/></svg>';
          const dirTitle = isHospital ? '병원 갈 때 택시 호출' : '집에 올 때 택시 호출';

          return `
            <article class="toss-row-wrap ${idx === 0 ? 'highlight' : ''}">
              <div class="toss-row" style="align-items:flex-start;">
                <div class="toss-row-left" style="align-items:flex-start;">
                  <span class="avatar-circle ${isHospital ? 'avatar-go' : 'avatar-home'}">${iconSvg}</span>
                  <div class="row-texts">
                    <div class="row-sub">
                      <span>${escapeHtml(item.family_name)}</span>
                      <span class="mono-num">${escapeHtml(item.masked_phone)}</span>
                      <span>${escapeHtml(formatKstTime(item.sent_at))}</span>
                    </div>
                    <div class="row-main">${dirTitle}</div>
                    <p class="row-msg">${escapeHtml(item.message)}</p>
                  </div>
                </div>
                <span class="chip-btn" style="cursor:default; pointer-events:none; font-size:11.5px; padding:5px 9px;">가짜 발송</span>
              </div>
            </article>
          `;
        }).join('');
      }

      async function fetchHealth() {
        try {
          const res = await fetch('/health');
          if (!res.ok) throw new Error('health not ok');
          const data = await res.json();
          const ok = data.status === 'ok';
          el.serverDot.classList.remove('offline');
          el.kpiServerText.textContent = ok ? '정상 가동' : '확인 필요';
        } catch (_) {
          el.serverDot.classList.add('offline');
          el.kpiServerText.textContent = '연결 끊김';
        }
      }

      async function refreshAll() {
        try {
          const [famRes, logRes] = await Promise.all([
            fetch('/families'),
            fetch('/notifications?limit=50'),
          ]);
          if (famRes.ok) {
            state.families = await famRes.json();
          }
          if (logRes.ok) {
            const logData = await logRes.json();
            state.logs = Array.isArray(logData.items) ? logData.items : [];
          }
          renderStatsAndRecipientPreview();
          renderFamilies();
          renderLogs();
          updateChecklist();
        } catch (_) {
          showToast('서버에서 최신 목록을 불러오지 못했어요.');
        }
      }

      el.form.addEventListener('submit', async (evt) => {
        evt.preventDefault();
        hideInlineFeedback(el.familyFeedback);

        const name = el.inputName.value.trim();
        const consent = el.radioConsentYes.checked;
        const phone = el.inputPhone.value.trim();

        if (!name) {
          el.inputName.classList.add('is-invalid');
          el.hintName.className = 'field-hint warn';
          el.hintName.textContent = '가족 호칭을 먼저 입력해 주세요. (예: 둘째 딸)';
          showInlineFeedback(el.familyFeedback, {
            type: 'error',
            title: '가족 호칭이 비어 있어요',
            detail: '알림을 받을 가족 이름(호칭)을 적어 주세요.',
            fix: '직접 적거나 위의 [둘째 딸(동의) 채우기]를 눌러 보세요.',
          });
          el.inputName.focus();
          return;
        }

        el.inputName.classList.remove('is-invalid');
        el.hintName.className = 'field-hint';
        el.hintName.textContent = '알림을 받을 가족 이름을 편하게 적어 주세요.';

        if (consent) {
          const check = checkPhoneValidity(phone);
          if (!check.ok) {
            el.inputPhone.classList.add('is-invalid');
            el.hintPhone.className = 'field-hint warn';
            el.hintPhone.textContent = check.msg;
            showInlineFeedback(el.familyFeedback, {
              type: 'error',
              title: '휴대폰 번호 형식을 확인해 주세요',
              detail: check.msg,
              fix: `시험용 가짜 번호(${recommendNextFakePhone()})를 넣거나 010으로 시작하는 11자리 숫자를 입력해 주세요.`,
              actionHtml: `<button type="button" class="chip-btn blue" data-quick-fix-phone="${escapeHtml(recommendNextFakePhone())}">가짜 번호(${escapeHtml(recommendNextFakePhone())}) 바로 넣기</button>`,
            });
            el.inputPhone.focus();
            return;
          }
        }

        const payload = consent ? { name, phone, consent: true } : { name, consent: false };
        el.btnSubmitFamily.disabled = true;
        const prevLabel = el.btnSubmitFamily.textContent;
        el.btnSubmitFamily.textContent = '등록하는 중...';

        try {
          const res = await fetch('/families', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(payload),
          });
          const data = await res.json().catch(() => ({}));

          if (!res.ok) {
            const diag = diagnoseApiError(res.status, data, 'register');
            showInlineFeedback(el.familyFeedback, { type: 'error', ...diag });
            showToast(diag.title);
            return;
          }

          state.lastHighlightedFamilyId = data.id;
          state.activeRevokeId = null;
          state.activeConsentId = null;
          if (data.consented) state.didRegisterConsented = true;

          showInlineFeedback(el.familyFeedback, {
            type: data.consented ? 'success' : 'info',
            title: data.consented
              ? `'${data.name}' 가족을 등록했어요 (알림 받는 중)`
              : `'${data.name}' 이름만 등록했어요 (번호 저장 안 함)`,
            detail: data.note,
            fix: data.consented
              ? '오른쪽에서 [병원 갈 때 택시 부르기]를 눌러 보세요.'
              : '동의하지 않았으므로 알림이 가지 않아요. 아래 목록에서 언제든 켤 수 있어요.',
          });
          showToast(
            data.consented
              ? `${data.name} 등록 완료! 택시 호출을 시험해 보세요.`
              : `${data.name} 등록 완료 (미동의 · 번호 미저장)`
          );

          el.inputName.value = '';
          el.inputPhone.value = '';
          el.inputPhone.classList.remove('is-valid', 'is-invalid');
          syncConsentUi();
          await refreshAll();
        } catch (_) {
          showInlineFeedback(el.familyFeedback, {
            type: 'error',
            title: '서버에 연결하지 못했어요',
            detail: '로컬 서버가 잠시 꺼졌을 수 있습니다.',
            fix: '서버가 켜져 있는지 확인한 뒤 다시 눌러 주세요.',
          });
        } finally {
          el.btnSubmitFamily.disabled = false;
          el.btnSubmitFamily.textContent = prevLabel;
          syncConsentUi();
        }
      });

      el.familyFeedback.addEventListener('click', (evt) => {
        const fixBtn = evt.target.closest('[data-quick-fix-phone]');
        if (!fixBtn) return;
        const nextPhone = fixBtn.getAttribute('data-quick-fix-phone');
        el.radioConsentYes.checked = true;
        syncConsentUi();
        el.inputPhone.value = nextPhone;
        updatePhoneHint();
        hideInlineFeedback(el.familyFeedback);
        el.inputPhone.focus();
        showToast(`가짜 번호 ${nextPhone}으로 바꿨어요.`);
      });

      el.familyList.addEventListener('click', async (evt) => {
        const openRevoke = evt.target.closest('[data-open-revoke]');
        if (openRevoke) {
          state.activeRevokeId = Number(openRevoke.getAttribute('data-open-revoke'));
          state.activeConsentId = null;
          renderFamilies();
          return;
        }

        const openConsent = evt.target.closest('[data-open-consent]');
        if (openConsent) {
          state.activeConsentId = Number(openConsent.getAttribute('data-open-consent'));
          state.activeRevokeId = null;
          renderFamilies();
          const input = document.getElementById(`reconsent-phone-${state.activeConsentId}`);
          if (input) input.focus();
          return;
        }

        const closeBtn = evt.target.closest('[data-close-panels]');
        if (closeBtn) {
          state.activeRevokeId = null;
          state.activeConsentId = null;
          renderFamilies();
          return;
        }

        const confirmRevoke = evt.target.closest('[data-confirm-revoke]');
        if (confirmRevoke) {
          const familyId = Number(confirmRevoke.getAttribute('data-confirm-revoke'));
          confirmRevoke.disabled = true;
          confirmRevoke.textContent = '번호 지우는 중...';
          try {
            const res = await fetch(`/families/${familyId}/revoke`, { method: 'POST' });
            const data = await res.json().catch(() => ({}));
            if (!res.ok) {
              const diag = diagnoseApiError(res.status, data, 'revoke');
              showToast(diag.title);
              confirmRevoke.disabled = false;
              confirmRevoke.textContent = '번호 지우고 동의 취소';
              return;
            }
            state.activeRevokeId = null;
            state.lastHighlightedFamilyId = data.id;
            state.didRevoke = true;
            showToast(`'${data.name}' 동의 취소 완료 — 저장된 번호가 즉시 지워졌어요.`);
            showInlineFeedback(el.familyFeedback, {
              type: 'info',
              title: `'${data.name}' 동의를 취소하고 번호를 즉시 삭제했어요`,
              detail: data.note,
              fix: '오른쪽에서 택시 부르기를 다시 눌러 알림이 0건인지 확인해 보세요.',
            });
            await refreshAll();
          } catch (_) {
            showToast('동의 취소 중 연결 오류가 났어요.');
            confirmRevoke.disabled = false;
            confirmRevoke.textContent = '번호 지우고 동의 취소';
          }
          return;
        }

        const confirmConsent = evt.target.closest('[data-confirm-consent]');
        if (confirmConsent) {
          const familyId = Number(confirmConsent.getAttribute('data-confirm-consent'));
          const phoneInput = document.getElementById(`reconsent-phone-${familyId}`);
          const hintEl = document.getElementById(`reconsent-hint-${familyId}`);
          const rawPhone = phoneInput ? phoneInput.value.trim() : '';
          const check = checkPhoneValidity(rawPhone);
          if (!check.ok) {
            if (hintEl) {
              hintEl.className = 'field-hint warn';
              hintEl.textContent = check.msg;
            }
            if (phoneInput) phoneInput.focus();
            return;
          }

          confirmConsent.disabled = true;
          confirmConsent.textContent = '처리 중...';
          try {
            const res = await fetch(`/families/${familyId}/consent`, {
              method: 'POST',
              headers: { 'Content-Type': 'application/json' },
              body: JSON.stringify({ phone: rawPhone, consent: true }),
            });
            const data = await res.json().catch(() => ({}));
            if (!res.ok) {
              const diag = diagnoseApiError(res.status, data, 'reconsent');
              if (hintEl) {
                hintEl.className = 'field-hint warn';
                hintEl.textContent = `${diag.title} — ${diag.fix}`;
              }
              showToast(diag.title);
              confirmConsent.disabled = false;
              confirmConsent.textContent = '동의 확정';
              return;
            }
            state.activeConsentId = null;
            state.lastHighlightedFamilyId = data.id;
            state.didRegisterConsented = true;
            showToast(`'${data.name}' 알림이 다시 켜졌어요.`);
            await refreshAll();
          } catch (_) {
            showToast('동의 처리 중 연결 오류가 났어요.');
            confirmConsent.disabled = false;
            confirmConsent.textContent = '동의 확정';
          }
        }
      });

      el.familyList.addEventListener('input', (evt) => {
        if (evt.target && evt.target.id && evt.target.id.startsWith('reconsent-phone-')) {
          evt.target.value = formatPhoneDigits(evt.target.value);
        }
      });

      function syncAutoNoteUi() {
        if (!el.btnNoteAutoMode || !el.hintCallerNote) return;
        if (state.isCustomNote) {
          el.btnNoteAutoMode.textContent = '자동 메모로 되돌리기';
          el.btnNoteAutoMode.classList.add('clickable');
          el.hintCallerNote.textContent = '직접 적은 메모를 그대로 보내요. 비우거나 위 버튼을 누르면 자동 전환돼요.';
        } else {
          el.btnNoteAutoMode.textContent = '상황별 자동 입력';
          el.btnNoteAutoMode.classList.remove('clickable');
          el.hintCallerNote.textContent = '버튼에 따라 전남광역이동지원센터 / 광주광역시교통약자이동지원센터 호출로 자동 바뀌어요.';
        }
      }

      function previewAutoNote(direction) {
        if (state.isCustomNote) return;
        const nextNote = AUTO_CALLER_NOTES[direction];
        if (nextNote && el.inputCallerNote) {
          el.inputCallerNote.value = nextNote;
        }
      }

      async function triggerTaxiCall(direction) {
        if (!state.isCustomNote || !el.inputCallerNote.value.trim()) {
          state.isCustomNote = false;
          el.inputCallerNote.value = AUTO_CALLER_NOTES[direction] || '';
          syncAutoNoteUi();
        }
        const noteVal = el.inputCallerNote.value.trim();
        const body = noteVal ? { direction, caller_note: noteVal } : { direction };
        el.btnCallHospital.disabled = true;
        el.btnCallHome.disabled = true;

        try {
          const res = await fetch('/notify', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(body),
          });
          const data = await res.json().catch(() => ({}));
          if (!res.ok) {
            const diag = diagnoseApiError(res.status, data, 'notify');
            showInlineFeedback(el.notifyFeedback, { type: 'error', ...diag });
            showToast(diag.title);
            return;
          }

          if (data.sent_count > 0) {
            state.didNotifyWithRecipients = true;
            if (state.didRevoke) state.didNotifyAfterRevoke = true;
            const names = (data.deliveries || []).map((d) => d.family_name).join(', ');
            showInlineFeedback(el.notifyFeedback, {
              type: 'success',
              title: `'${data.direction_label}' 호출 완료 (${data.sent_count}명에게 가짜 알림 기록)`,
              detail: `수신 가족: ${names} · 실제 문자는 나가지 않고 아래 기록에만 남았어요.`,
              fix: !state.didRevoke
                ? '왼쪽 가족 목록에서 [알림 끄기]를 눌러 번호가 지워지는 것도 시험해 보세요.'
                : '',
            });
            showToast(`'${data.direction_label}' 가짜 알림 ${data.sent_count}건 기록 완료`);
          } else {
            if (state.didRevoke || state.families.some((f) => f.status === 'revoked')) {
              state.didNotifyAfterRevoke = true;
            }
            showInlineFeedback(el.notifyFeedback, {
              type: 'info',
              title: `'${data.direction_label}' 호출 완료 — 보낸 알림 0건`,
              detail: '지금 알림 받기에 동의한 가족이 없어서 아무에게도 알림을 보내지 않았어요.',
              fix: state.didRevoke
                ? '동의를 취소한 가족에게는 알림이 가지 않는 규칙이 정상 작동했어요.'
                : '왼쪽에서 동의한 가족을 등록한 뒤 다시 눌러 보세요.',
            });
            showToast('동의한 가족이 없어 알림을 보내지 않았어요 (0건).');
          }

          await refreshAll();
        } catch (_) {
          showInlineFeedback(el.notifyFeedback, {
            type: 'error',
            title: '택시 호출 시험에 실패했어요',
            detail: '서버와 연결할 수 없습니다.',
            fix: '서버가 켜져 있는지 확인한 뒤 다시 눌러 주세요.',
          });
        } finally {
          el.btnCallHospital.disabled = false;
          el.btnCallHome.disabled = false;
        }
      }

      el.btnCallHospital.addEventListener('mouseenter', () => previewAutoNote('to_hospital'));
      el.btnCallHospital.addEventListener('focus', () => previewAutoNote('to_hospital'));
      el.btnCallHome.addEventListener('mouseenter', () => previewAutoNote('to_home'));
      el.btnCallHome.addEventListener('focus', () => previewAutoNote('to_home'));
      el.btnCallHospital.addEventListener('click', () => triggerTaxiCall('to_hospital'));
      el.btnCallHome.addEventListener('click', () => triggerTaxiCall('to_home'));

      el.inputCallerNote.addEventListener('input', () => {
        const cur = el.inputCallerNote.value.trim();
        const isPreset = cur === AUTO_CALLER_NOTES.to_hospital || cur === AUTO_CALLER_NOTES.to_home;
        state.isCustomNote = Boolean(cur) && !isPreset;
        syncAutoNoteUi();
      });

      if (el.btnNoteAutoMode) {
        el.btnNoteAutoMode.addEventListener('click', () => {
          if (!state.isCustomNote) return;
          state.isCustomNote = false;
          el.inputCallerNote.value = AUTO_CALLER_NOTES.to_hospital;
          syncAutoNoteUi();
          showToast('상황별 자동 메모로 되돌렸어요.');
        });
      }

      el.btnTestContactBlock.addEventListener('click', async () => {
        el.btnTestContactBlock.disabled = true;
        const prevText = el.btnTestContactBlock.textContent;
        el.btnTestContactBlock.textContent = '차단 규칙 시험 중...';

        try {
          const res = await fetch('/notify', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              direction: 'to_hospital',
              contacts: [{ name: '이웃', phone: '010-0000-9999' }],
            }),
          });
          const data = await res.json().catch(() => ({}));

          if (res.status === 422) {
            state.blockedTestCount += 1;
            if (el.statBlockStatus) {
              el.statBlockStatus.textContent = `${state.blockedTestCount}건 차단됨`;
            }
            const serverMsg = Array.isArray(data?.detail) && data.detail[0]?.msg
              ? data.detail[0].msg
              : '허용되지 않은 연락처 수첩 항목이 차단되었습니다.';
            showInlineFeedback(el.blockTestFeedback, {
              type: 'success',
              title: '차단 성공 (서버가 422 오류로 즉시 거절)',
              detail: `할머니 폰 연락처 수첩(contacts)을 함께 보내 보았지만 서버가 막았습니다. 서버 안내: "${serverMsg}"`,
              fixLabel: '확인된 규칙',
              fix: '할머니 폰의 연락처 전체는 절대 서버에 올라오거나 저장되지 않아요.',
            });
            showToast('연락처 수첩 차단(422) 정상 작동 확인!');
          } else {
            showInlineFeedback(el.blockTestFeedback, {
              type: 'error',
              title: `예상과 다른 응답(${res.status})이 왔어요`,
              detail: '서버 규칙을 다시 점검해 주세요.',
            });
          }
        } catch (_) {
          showInlineFeedback(el.blockTestFeedback, {
            type: 'error',
            title: '서버에 연결하지 못했어요',
            detail: '서버가 켜져 있는지 확인해 주세요.',
          });
        } finally {
          el.btnTestContactBlock.disabled = false;
          el.btnTestContactBlock.textContent = prevText;
        }
      });

      el.btnFillDaughter.addEventListener('click', () => {
        hideInlineFeedback(el.familyFeedback);
        el.inputName.value = recommendNextDaughterName();
        el.radioConsentYes.checked = true;
        syncConsentUi();
        el.inputPhone.value = recommendNextFakePhone();
        updatePhoneHint();
        showToast(`예시 채움: ${el.inputName.value} (${el.inputPhone.value})`);
      });

      el.btnFillNeighbor.addEventListener('click', () => {
        hideInlineFeedback(el.familyFeedback);
        el.inputName.value = '이웃';
        el.radioConsentNo.checked = true;
        syncConsentUi();
        showToast('예시 채움: 이웃(미동의 · 번호 저장 안 함)');
      });

      el.btnResetForm.addEventListener('click', () => {
        el.inputName.value = '';
        el.inputPhone.value = '';
        el.radioConsentYes.checked = true;
        el.inputName.classList.remove('is-invalid');
        el.inputPhone.classList.remove('is-valid', 'is-invalid');
        hideInlineFeedback(el.familyFeedback);
        syncConsentUi();
        showToast('입력 칸을 비웠어요.');
      });

      el.inputName.addEventListener('input', () => {
        if (el.inputName.value.trim()) {
          el.inputName.classList.remove('is-invalid');
          el.hintName.className = 'field-hint';
          el.hintName.textContent = '알림을 받을 가족 이름을 편하게 적어 주세요.';
        }
      });

      el.inputPhone.addEventListener('input', () => {
        el.inputPhone.value = formatPhoneDigits(el.inputPhone.value);
        updatePhoneHint();
      });

      document.addEventListener('keydown', (evt) => {
        if (evt.key === 'Escape' && (state.activeRevokeId !== null || state.activeConsentId !== null)) {
          state.activeRevokeId = null;
          state.activeConsentId = null;
          renderFamilies();
        }
      });

      el.radioConsentYes.addEventListener('change', syncConsentUi);
      el.radioConsentNo.addEventListener('change', syncConsentUi);

      el.btnRefreshFamilies.addEventListener('click', async () => {
        await refreshAll();
        showToast('가족 목록을 새로 불러왔어요.');
      });

      el.btnRefreshLogs.addEventListener('click', async () => {
        await refreshAll();
        showToast('알림 기록을 새로 불러왔어요.');
      });

      document.querySelectorAll('[data-scroll-target]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const targetId = btn.getAttribute('data-scroll-target');
          const target = targetId ? document.getElementById(targetId) : null;
          if (target) target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
      });

      if (el.btnThemeToggle) {
        el.btnThemeToggle.addEventListener('click', () => {
          const isCurrentlyDark = document.documentElement.getAttribute('data-theme') === 'dark';
          applyTheme(isCurrentlyDark ? 'light' : 'dark', true);
        });
      }

      applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light', false);
      syncAutoNoteUi();
      syncConsentUi();
      fetchHealth();
      refreshAll();
    })();
  </script>
</body>
</html>
"""
