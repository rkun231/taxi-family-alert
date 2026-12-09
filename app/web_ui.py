"""닐슨의 사용성 휴리스틱 10원칙 + 모던 라이트 클린 옵스 대시보드(시안 2)를 반영한 전용 한글 웹 화면(`GET /`) 생성기.

외부 CDN이나 추가 패키지 없이 자체 HTML/CSS/JS만으로 즉시 렌더링되며,
기존 FastAPI 엔드포인트(`/families`, `/notify`, `/notifications`, `/health`)를 그대로 호출한다.
"""

from __future__ import annotations


def render_easy_web_ui_html() -> str:
    """초등학생·비전공자·면접관도 10초 안에 이해하고 체험할 수 있는 모던 라이트 옵스 한글 웹 UI를 반환한다."""
    return r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>병원택시 가족 알림 체험관 — 모던 라이트 옵스 콘솔</title>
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
      --bg-app: #f8fafc;
      --bg-sidebar: #ffffff;
      --bg-card: #ffffff;
      --bg-subtle: #f1f5f9;
      --border: #e2e8f0;
      --border-strong: #cbd5e1;
      --text: #0f172a;
      --text-secondary: #475569;
      --text-muted: #64748b;
      --ink: #0f172a;
      --ink-hover: #1e293b;
      --blue: #2563eb;
      --blue-hover: #1d4ed8;
      --blue-soft: #eff6ff;
      --blue-border: #bfdbfe;
      --emerald: #059669;
      --emerald-dark: #065f46;
      --emerald-soft: #ecfdf5;
      --emerald-border: #a7f3d0;
      --amber: #d97706;
      --amber-soft: #fffbeb;
      --amber-border: #fde68a;
      --rose: #e11d48;
      --rose-hover: #be123c;
      --rose-soft: #fff1f2;
      --rose-border: #fecdd3;
      --radius-lg: 14px;
      --radius-md: 10px;
      --radius-sm: 7px;
      --shadow-xs: 0 1px 2px rgba(15, 23, 42, 0.04);
      --shadow-sm: 0 2px 10px rgba(15, 23, 42, 0.05);
      --font-sans: "Pretendard", "Malgun Gothic", "맑은 고딕", "Apple SD Gothic Neo", "Noto Sans KR", system-ui, -apple-system, sans-serif;
      --font-mono: "Cascadia Mono", "Consolas", "D2Coding", ui-monospace, SFMono-Regular, monospace;
    }

    html[data-theme="dark"] {
      --bg-app: #090d16;
      --bg-sidebar: #0c1220;
      --bg-card: #0f1624;
      --bg-subtle: #141d2e;
      --border: rgba(148, 163, 184, 0.16);
      --border-strong: rgba(148, 163, 184, 0.28);
      --text: #f1f5f9;
      --text-secondary: #94a3b8;
      --text-muted: #64748b;
      --ink: #2563eb;
      --ink-hover: #3b82f6;
      --blue: #60a5fa;
      --blue-hover: #3b82f6;
      --blue-soft: rgba(59, 130, 246, 0.16);
      --blue-border: rgba(96, 165, 250, 0.36);
      --emerald: #10b981;
      --emerald-dark: #6ee7b7;
      --emerald-soft: rgba(16, 185, 129, 0.13);
      --emerald-border: rgba(16, 185, 129, 0.34);
      --amber: #fbbf24;
      --amber-soft: rgba(245, 158, 11, 0.14);
      --amber-border: rgba(251, 191, 36, 0.34);
      --rose: #fb7185;
      --rose-hover: #f43f5e;
      --rose-soft: rgba(244, 63, 94, 0.14);
      --rose-border: rgba(244, 63, 94, 0.34);
      --shadow-xs: 0 1px 2px rgba(0, 0, 0, 0.35);
      --shadow-sm: 0 4px 16px rgba(0, 0, 0, 0.35);
    }

    html[data-theme="dark"] body {
      background:
        radial-gradient(900px 420px at 18% -8%, rgba(59, 130, 246, 0.11), transparent 60%),
        radial-gradient(700px 340px at 88% -8%, rgba(16, 185, 129, 0.08), transparent 60%),
        var(--bg-app);
    }

    html[data-theme="dark"] .brand-icon {
      background: linear-gradient(135deg, rgba(16, 185, 129, 0.25), rgba(59, 130, 246, 0.32));
      border: 1px solid var(--border-strong);
    }

    html[data-theme="dark"] .nav-item:hover:not(.active) {
      background: rgba(148, 163, 184, 0.08);
    }

    html[data-theme="dark"] .sidebar-status,
    html[data-theme="dark"] .check-step,
    html[data-theme="dark"] .quick-fill-bar,
    html[data-theme="dark"] .choice-card,
    html[data-theme="dark"] .family-item,
    html[data-theme="dark"] .log-item,
    html[data-theme="dark"] .empty-box,
    html[data-theme="dark"] .block-test-box {
      background: #141d2e;
    }

    html[data-theme="dark"] .check-step.active,
    html[data-theme="dark"] .family-item.highlight,
    html[data-theme="dark"] .log-item.newest {
      background: rgba(37, 99, 235, 0.16);
      border-color: var(--blue-border);
    }

    html[data-theme="dark"] .check-step.done,
    html[data-theme="dark"] .choice-card.selected-yes {
      background: var(--emerald-soft);
      border-color: var(--emerald-border);
    }

    html[data-theme="dark"] .step-circle {
      background: #1e293b;
      color: #cbd5e1;
    }

    html[data-theme="dark"] .btn,
    html[data-theme="dark"] .btn-secondary {
      background: #141d2e;
      color: #e2e8f0;
      border-color: var(--border-strong);
    }

    html[data-theme="dark"] .btn:hover:not(:disabled),
    html[data-theme="dark"] .btn-secondary:hover:not(:disabled) {
      background: #1c2840;
      border-color: #64748b;
    }

    html[data-theme="dark"] .btn-primary {
      background: linear-gradient(135deg, #2563eb, #1d4ed8);
      border-color: #3b82f6;
      color: #ffffff;
    }

    html[data-theme="dark"] .btn-primary:hover:not(:disabled) {
      background: linear-gradient(135deg, #3b82f6, #2563eb);
    }

    html[data-theme="dark"] .btn-chip {
      background: var(--blue-soft);
      border-color: var(--blue-border);
      color: #93c5fd;
    }

    html[data-theme="dark"] .btn-danger-outline {
      background: var(--rose-soft);
      border-color: var(--rose-border);
      color: #fda4af;
    }

    html[data-theme="dark"] .btn-danger-outline:hover:not(:disabled) {
      background: rgba(244, 63, 94, 0.24);
      color: #ffffff;
    }

    html[data-theme="dark"] .btn-emerald {
      background: var(--emerald-soft);
      border-color: var(--emerald-border);
      color: #6ee7b7;
    }

    html[data-theme="dark"] .input-text,
    html[data-theme="dark"] .log-msg,
    html[data-theme="dark"] .inline-panel {
      background: #0b111d;
      color: var(--text);
      border-color: var(--border-strong);
    }

    html[data-theme="dark"] .inline-panel.danger {
      background: rgba(136, 19, 55, 0.24);
      border-color: var(--rose-border);
    }

    html[data-theme="dark"] .input-text:disabled {
      background: #111827;
      color: #64748b;
    }

    html[data-theme="dark"] .taxi-big-btn.hospital {
      background: linear-gradient(135deg, rgba(37, 99, 235, 0.34), rgba(29, 78, 216, 0.56));
      border-color: rgba(96, 165, 250, 0.55);
      color: #eff6ff;
    }

    html[data-theme="dark"] .taxi-big-btn.home {
      background: linear-gradient(135deg, rgba(217, 119, 6, 0.26), rgba(180, 83, 9, 0.44));
      border-color: rgba(251, 191, 36, 0.50);
      color: #fffbeb;
      box-shadow: none;
    }

    html[data-theme="dark"] .taxi-big-btn.home .tile-icon {
      background: rgba(251, 191, 36, 0.18);
      color: #fcd34d;
    }

    html[data-theme="dark"] .inline-feedback.success {
      background: rgba(16, 185, 129, 0.14);
      color: #a7f3d0;
    }

    html[data-theme="dark"] .inline-feedback.info {
      background: rgba(59, 130, 246, 0.15);
      color: #bfdbfe;
    }

    html[data-theme="dark"] .inline-feedback.error {
      background: rgba(244, 63, 94, 0.15);
      color: #fecdd3;
    }

    html[data-theme="dark"] .toast {
      background: #1e293b;
      border: 1px solid var(--border-strong);
      border-left-width: 4px;
    }

    * { box-sizing: border-box; }

    html { scroll-behavior: smooth; }

    body {
      margin: 0;
      background: var(--bg-app);
      color: var(--text);
      font-family: var(--font-sans);
      font-size: 14px;
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
    }

    .app-layout {
      display: grid;
      grid-template-columns: 238px minmax(0, 1fr);
      min-height: 100vh;
    }

    /* 좌측 슬림 사이드바 (Stripe · shadcn/ui 스타일) */
    .sidebar {
      background: var(--bg-sidebar);
      border-right: 1px solid var(--border);
      padding: 18px 14px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 16px;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
    }

    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      padding: 4px 8px 14px;
      border-bottom: 1px solid var(--border);
    }

    .brand-icon {
      width: 34px;
      height: 34px;
      border-radius: 9px;
      background: var(--ink);
      color: #ffffff;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .brand-name {
      font-size: 13.5px;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text);
      line-height: 1.25;
    }

    .brand-sub {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-muted);
      margin-top: 1px;
    }

    .nav-section-title {
      font-size: 11px;
      font-weight: 700;
      color: var(--text-muted);
      letter-spacing: 0.04em;
      text-transform: uppercase;
      padding: 13px 10px 6px;
    }

    .nav-list {
      display: flex;
      flex-direction: column;
      gap: 3px;
    }

    .nav-item {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      padding: 8px 10px;
      border-radius: var(--radius-sm);
      font-size: 13px;
      font-weight: 600;
      color: var(--text-secondary);
      text-decoration: none;
      cursor: pointer;
      transition: background 0.14s ease, color 0.14s ease;
    }

    .nav-item.active {
      background: var(--bg-subtle);
      color: var(--text);
      font-weight: 700;
    }

    .nav-item:hover:not(.active) {
      background: #f8fafc;
      color: var(--text);
    }

    .nav-left {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
    }

    .nav-pill {
      font-family: var(--font-mono);
      font-size: 11px;
      padding: 1px 7px;
      border-radius: 999px;
      background: var(--bg-card);
      border: 1px solid var(--border);
      color: var(--text-secondary);
      font-variant-numeric: tabular-nums;
    }

    .sidebar-status {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 12px;
      display: flex;
      flex-direction: column;
      gap: 6px;
    }

    .status-line {
      display: flex;
      align-items: center;
      gap: 7px;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--emerald-dark);
    }

    .status-dot {
      display: inline-block;
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #10b981;
      box-shadow: 0 0 0 4px rgba(16, 185, 129, 0.16);
      flex-shrink: 0;
    }

    .status-dot.offline {
      background: #ef4444;
      box-shadow: 0 0 0 4px rgba(239, 68, 68, 0.18);
    }

    .status-meta {
      font-family: var(--font-mono);
      font-size: 11px;
      color: var(--text-muted);
      line-height: 1.5;
    }

    /* 메인 워크스페이스 */
    .main {
      padding: 18px 28px 40px;
      display: flex;
      flex-direction: column;
      gap: 14px;
      max-width: 1240px;
      width: 100%;
    }

    .page-header {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }

    .page-header h1 {
      margin: 0;
      font-size: 21px;
      font-weight: 800;
      letter-spacing: -0.025em;
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .free-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 3px 10px;
      border-radius: 999px;
      background: var(--emerald-soft);
      border: 1px solid var(--emerald-border);
      color: var(--emerald);
      font-size: 11.5px;
      font-weight: 700;
    }

    .page-sub {
      margin: 5px 0 0;
      font-size: 13.5px;
      color: var(--text-secondary);
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .header-actions .btn {
      padding: 7px 11px;
      font-size: 12.5px;
    }

    /* 버튼 공통 (원칙 4: 일관성과 표준) */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 8px 14px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-strong);
      background: #ffffff;
      color: var(--text);
      font-size: 13px;
      font-weight: 600;
      font-family: inherit;
      cursor: pointer;
      text-decoration: none;
      box-shadow: var(--shadow-xs);
      transition: all 0.14s ease;
      line-height: 1.3;
      white-space: nowrap;
      flex-shrink: 0;
    }

    .btn:hover:not(:disabled) {
      background: #f8fafc;
      border-color: #94a3b8;
    }

    .btn:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }

    .btn-sm {
      padding: 5px 10px;
      font-size: 12px;
    }

    .btn-primary {
      background: var(--ink);
      border-color: var(--ink);
      color: #ffffff;
    }

    .btn-primary:hover:not(:disabled) {
      background: var(--ink-hover);
      border-color: var(--ink-hover);
    }

    .btn-secondary {
      background: #ffffff;
      border-color: var(--border-strong);
      color: var(--text);
    }

    .btn-chip {
      background: var(--blue-soft);
      border-color: var(--blue-border);
      color: var(--blue);
      padding: 5px 10px;
      font-size: 12px;
    }

    .btn-chip:hover:not(:disabled) {
      background: #dbeafe;
      border-color: var(--blue);
    }

    .btn-danger-outline {
      background: var(--rose-soft);
      border-color: var(--rose-border);
      color: var(--rose);
    }

    .btn-danger-outline:hover:not(:disabled) {
      background: #ffe4e6;
      border-color: #fb7185;
    }

    .btn-danger {
      background: var(--rose);
      border-color: var(--rose);
      color: #ffffff;
    }

    .btn-danger:hover:not(:disabled) {
      background: var(--rose-hover);
      border-color: var(--rose-hover);
    }

    .btn-emerald {
      background: var(--emerald-soft);
      border-color: var(--emerald-border);
      color: var(--emerald-dark);
    }

    .btn-emerald:hover:not(:disabled) {
      background: #d1fae5;
      border-color: var(--emerald);
    }

    /* 상단 KPI 4카드 (원칙 1: 시스템 상태 가시성) */
    .kpi-grid {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }

    .kpi-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 13px 15px;
      box-shadow: var(--shadow-xs);
    }

    .kpi-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 6px;
      font-size: 12px;
      font-weight: 600;
      color: var(--text-muted);
    }

    .kpi-badge {
      font-family: var(--font-mono);
      font-size: 10.5px;
      padding: 2px 7px;
      border-radius: 999px;
      font-weight: 700;
      white-space: nowrap;
    }

    .kpi-badge.ok { background: var(--emerald-soft); color: var(--emerald); }
    .kpi-badge.blue { background: var(--blue-soft); color: var(--blue); }
    .kpi-badge.amber { background: var(--amber-soft); color: var(--amber); }
    .kpi-badge.rose { background: var(--rose-soft); color: var(--rose); }

    .kpi-num {
      margin-top: 6px;
      font-size: 20px;
      font-weight: 800;
      letter-spacing: -0.025em;
      font-variant-numeric: tabular-nums;
      color: var(--text);
    }

    .kpi-foot {
      margin-top: 2px;
      font-size: 11.5px;
      color: var(--text-muted);
    }

    /* 1분 따라 해 보기 4단계 체크리스트 (원칙 7: 유연성과 효율성) */
    .guide-bar {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 12px 16px;
      box-shadow: var(--shadow-xs);
    }

    .guide-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }

    .guide-title {
      font-size: 13.5px;
      font-weight: 800;
      color: var(--text);
      margin: 0;
    }

    .guide-progress-text {
      font-size: 12px;
      font-weight: 700;
      color: var(--blue);
      background: var(--blue-soft);
      border: 1px solid var(--blue-border);
      padding: 2px 10px;
      border-radius: 999px;
    }

    .guide-progress-text.all-done {
      background: var(--emerald-soft);
      border-color: var(--emerald-border);
      color: var(--emerald-dark);
    }

    .checklist {
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 8px;
    }

    .check-step {
      display: flex;
      align-items: center;
      gap: 9px;
      padding: 8px 11px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border);
      background: #f8fafc;
      cursor: pointer;
      text-align: left;
      transition: all 0.16s ease;
      font-family: inherit;
      width: 100%;
    }

    .check-step:hover {
      border-color: var(--blue-border);
      background: var(--blue-soft);
    }

    .check-step.active {
      border-color: var(--blue);
      background: var(--blue-soft);
      box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.10);
    }

    .check-step.done {
      border-color: var(--emerald-border);
      background: var(--emerald-soft);
    }

    .step-circle {
      width: 22px;
      height: 22px;
      border-radius: 50%;
      flex-shrink: 0;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 11.5px;
      font-weight: 800;
      background: #e2e8f0;
      color: #334155;
    }

    .check-step.active .step-circle {
      background: var(--blue);
      color: #ffffff;
    }

    .check-step.done .step-circle {
      background: var(--emerald);
      color: #ffffff;
    }

    .step-text-main {
      display: block;
      font-size: 12.5px;
      font-weight: 700;
      color: var(--text);
      line-height: 1.25;
    }

    .step-text-sub {
      display: block;
      font-size: 11px;
      color: var(--text-muted);
      margin-top: 2px;
      line-height: 1.25;
    }

    /* 메인 2컬럼 레이아웃 */
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.02fr) minmax(0, 0.98fr);
      gap: 16px;
      align-items: start;
    }

    .col-stack {
      display: flex;
      flex-direction: column;
      gap: 14px;
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 18px 20px;
      box-shadow: var(--shadow-sm);
    }

    .card-head {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
      margin-bottom: 12px;
    }

    .section-badge {
      display: inline-flex;
      align-items: center;
      padding: 2px 9px;
      border-radius: 999px;
      background: var(--bg-subtle);
      color: var(--text-secondary);
      font-size: 11px;
      font-weight: 700;
      margin-bottom: 5px;
    }

    .card h2 {
      margin: 0;
      font-size: 16.5px;
      font-weight: 800;
      letter-spacing: -0.02em;
      color: var(--text);
    }

    .card-desc {
      margin: 3px 0 0;
      font-size: 12.5px;
      color: var(--text-secondary);
    }

    .endpoint-tag {
      font-family: var(--font-mono);
      font-size: 11px;
      padding: 2px 8px;
      border-radius: 6px;
      background: var(--bg-subtle);
      color: var(--text-secondary);
      border: 1px solid var(--border);
      white-space: nowrap;
    }

    /* 빠른 예시 버튼 바 (원칙 5 & 7) */
    .quick-fill-bar {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-wrap: wrap;
      background: #f8fafc;
      border: 1px dashed var(--border-strong);
      border-radius: var(--radius-md);
      padding: 8px 11px;
      margin-bottom: 13px;
    }

    .quick-fill-label {
      font-size: 12px;
      font-weight: 700;
      color: var(--text-muted);
    }

    /* 폼 요소 */
    .field {
      margin-bottom: 12px;
    }

    .field label {
      display: block;
      font-size: 12.5px;
      font-weight: 700;
      margin-bottom: 5px;
      color: var(--text-secondary);
    }

    .input-text {
      width: 100%;
      padding: 9px 12px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-strong);
      font-size: 14px;
      font-family: inherit;
      color: var(--text);
      background: #ffffff;
      transition: border-color 0.14s ease, box-shadow 0.14s ease;
    }

    .input-text.mono {
      font-family: var(--font-mono);
    }

    .input-text:focus {
      outline: none;
      border-color: var(--blue);
      box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
    }

    .input-text:disabled {
      background: var(--bg-subtle);
      color: #94a3b8;
      cursor: not-allowed;
    }

    .input-text.is-valid { border-color: var(--emerald); }
    .input-text.is-invalid { border-color: var(--rose); }

    .field-hint {
      margin-top: 4px;
      font-size: 12px;
      color: var(--text-muted);
      min-height: 18px;
    }

    .field-hint.ok { color: var(--emerald-dark); font-weight: 600; }
    .field-hint.warn { color: var(--rose); font-weight: 600; }

    /* 동의 여부 선택 카드 */
    .consent-choice-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 9px;
    }

    .choice-card {
      display: flex;
      align-items: flex-start;
      gap: 8px;
      padding: 10px 11px;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      background: #f8fafc;
      cursor: pointer;
      transition: all 0.14s ease;
    }

    .choice-card:hover { border-color: var(--border-strong); }

    .choice-card.selected-yes {
      border-color: var(--emerald);
      background: var(--emerald-soft);
    }

    .choice-card.selected-no {
      border-color: #64748b;
      background: var(--bg-subtle);
    }

    .choice-card input[type="radio"] {
      margin-top: 3px;
      accent-color: var(--emerald);
      width: 15px;
      height: 15px;
      flex-shrink: 0;
    }

    .choice-title {
      display: block;
      font-size: 13px;
      font-weight: 700;
      color: var(--text);
    }

    .choice-sub {
      display: block;
      font-size: 11.5px;
      color: var(--text-secondary);
      margin-top: 2px;
      line-height: 1.35;
    }

    .form-actions {
      display: flex;
      gap: 8px;
      align-items: center;
      flex-wrap: wrap;
      margin-top: 12px;
    }

    /* 인라인 피드백·오류 복구 박스 (원칙 1 & 9) */
    .inline-feedback {
      display: none;
      margin-top: 11px;
      padding: 11px 13px;
      border-radius: var(--radius-md);
      font-size: 13px;
      line-height: 1.5;
    }

    .inline-feedback.show { display: block; }

    .inline-feedback.success {
      background: var(--emerald-soft);
      border: 1px solid var(--emerald-border);
      color: var(--emerald-dark);
    }

    .inline-feedback.info {
      background: var(--blue-soft);
      border: 1px solid var(--blue-border);
      color: #1e3a8a;
    }

    .inline-feedback.error {
      background: var(--rose-soft);
      border: 1px solid var(--rose-border);
      color: #881337;
    }

    .feedback-title { font-weight: 800; margin-bottom: 2px; }
    .feedback-fix { margin-top: 5px; font-size: 12.5px; }
    .feedback-actions { margin-top: 8px; display: flex; gap: 8px; flex-wrap: wrap; }

    /* 가족 목록 영역 (원칙 6: 회상보다 인식) */
    .divider {
      height: 1px;
      background: var(--border);
      margin: 16px 0 13px;
    }

    .subhead-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 10px;
    }

    .subhead-row h3 {
      margin: 0;
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text);
    }

    .family-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
    }

    .family-item {
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 12px 14px;
      background: #f8fafc;
      transition: border-color 0.16s ease, background 0.16s ease;
    }

    .family-item.highlight {
      border-color: var(--blue);
      background: #f8fbff;
    }

    .family-row-main {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .family-identity {
      display: flex;
      flex-direction: column;
      gap: 3px;
    }

    .family-name-group {
      display: flex;
      align-items: center;
      gap: 7px;
      flex-wrap: wrap;
    }

    .family-name {
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text);
    }

    .family-meta {
      font-size: 12px;
      color: var(--text-secondary);
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .mono-num {
      font-family: var(--font-mono);
      font-size: 12px;
      color: var(--text-secondary);
    }

    /* 상태 배지 (원칙 4: 일관성과 표준) */
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 4px;
      padding: 2px 8px;
      border-radius: 999px;
      font-size: 11.5px;
      font-weight: 700;
      white-space: nowrap;
    }

    .badge-consented {
      background: var(--emerald-soft);
      color: var(--emerald-dark);
      border: 1px solid var(--emerald-border);
    }

    .badge-pending {
      background: var(--bg-subtle);
      color: var(--text-secondary);
      border: 1px solid var(--border-strong);
    }

    .badge-revoked {
      background: var(--rose-soft);
      color: var(--rose);
      border: 1px solid var(--rose-border);
    }

    .badge-hospital {
      background: var(--blue-soft);
      color: var(--blue);
    }

    .badge-home {
      background: var(--amber-soft);
      color: var(--amber);
    }

    .inline-panel {
      margin-top: 10px;
      padding: 11px 13px;
      border-radius: var(--radius-sm);
      background: #ffffff;
      border: 1px solid var(--border-strong);
    }

    .inline-panel.danger {
      border-color: var(--rose-border);
      background: var(--rose-soft);
    }

    .inline-panel-title {
      font-size: 13px;
      font-weight: 800;
      margin: 0 0 5px;
    }

    .inline-panel p {
      margin: 0 0 9px;
      font-size: 12.5px;
      color: var(--text-secondary);
    }

    /* 2단계: 할머니 택시 호출 (Toss 스타일 깔끔한 액션 타일) */
    .recipient-preview {
      padding: 9px 12px;
      border-radius: var(--radius-sm);
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      font-size: 13px;
      margin-bottom: 11px;
      color: var(--text-secondary);
    }

    .recipient-preview.ready {
      background: var(--emerald-soft);
      border-color: var(--emerald-border);
      color: var(--emerald-dark);
    }

    .taxi-btn-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
      margin-top: 8px;
    }

    .taxi-big-btn {
      display: flex;
      align-items: center;
      gap: 11px;
      padding: 14px 15px;
      border-radius: var(--radius-md);
      border: 1.5px solid transparent;
      cursor: pointer;
      font-family: inherit;
      text-align: left;
      transition: transform 0.12s ease, box-shadow 0.15s ease, background 0.15s ease;
    }

    .taxi-big-btn:hover:not(:disabled) {
      transform: translateY(-1px);
      box-shadow: 0 8px 18px rgba(15, 23, 42, 0.09);
    }

    .taxi-big-btn:disabled {
      opacity: 0.58;
      cursor: not-allowed;
    }

    .taxi-big-btn.hospital {
      background: var(--blue);
      color: #ffffff;
    }

    .taxi-big-btn.hospital:hover:not(:disabled) {
      background: var(--blue-hover);
    }

    .taxi-big-btn.home {
      background: #ffffff;
      border-color: #f59e0b;
      color: var(--text);
      box-shadow: inset 0 0 0 1px rgba(245, 158, 11, 0.20);
    }

    .taxi-big-btn.home:hover:not(:disabled) {
      background: var(--amber-soft);
    }

    .tile-icon {
      width: 38px;
      height: 38px;
      border-radius: 9px;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }

    .taxi-big-btn.hospital .tile-icon {
      background: rgba(255, 255, 255, 0.18);
      color: #ffffff;
    }

    .taxi-big-btn.home .tile-icon {
      background: var(--amber-soft);
      color: var(--amber);
    }

    .taxi-btn-label {
      display: block;
      font-size: 14.5px;
      font-weight: 800;
      letter-spacing: -0.015em;
    }

    .taxi-btn-sub {
      display: block;
      font-size: 11.5px;
      opacity: 0.85;
      margin-top: 2px;
      font-weight: 600;
    }

    /* 3단계: 실시간 알림 타임라인 */
    .log-list {
      display: flex;
      flex-direction: column;
      gap: 9px;
      max-height: 380px;
      overflow-y: auto;
      padding-right: 2px;
    }

    .log-item {
      display: grid;
      grid-template-columns: 10px minmax(0, 1fr);
      gap: 11px;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 11px 13px;
      background: #f8fafc;
    }

    .log-item.newest {
      border-color: var(--blue-border);
      background: #f8fbff;
    }

    .tl-dot {
      width: 8px;
      height: 8px;
      border-radius: 50%;
      margin-top: 6px;
      background: var(--blue);
    }

    .tl-dot.amber { background: var(--amber); }

    .log-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 5px;
    }

    .log-who {
      font-size: 13.5px;
      font-weight: 800;
      color: var(--text);
    }

    .log-time {
      font-family: var(--font-mono);
      font-size: 11.5px;
      color: var(--text-muted);
    }

    .log-msg {
      margin: 0;
      font-size: 13px;
      color: var(--text);
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      padding: 8px 10px;
    }

    .log-foot {
      margin-top: 5px;
      font-size: 11.5px;
      color: var(--text-muted);
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }

    .empty-box {
      text-align: center;
      padding: 22px 14px;
      border-radius: var(--radius-md);
      border: 1px dashed var(--border-strong);
      background: #f8fafc;
      color: var(--text-muted);
      font-size: 13px;
    }

    /* 하단 개인정보 보호 & 연락처 수첩 차단 시연 (원칙 10) */
    .privacy-card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 16px 20px;
      box-shadow: var(--shadow-xs);
    }

    .privacy-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
      gap: 16px;
      align-items: start;
    }

    details.privacy-details summary {
      cursor: pointer;
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text);
      list-style: none;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 3px 0;
    }

    details.privacy-details summary::-webkit-details-marker { display: none; }

    .summary-hint {
      font-size: 12px;
      font-weight: 600;
      color: var(--blue);
    }

    .rule-list {
      margin: 10px 0 0;
      padding-left: 18px;
      color: var(--text-secondary);
      font-size: 13px;
    }

    .rule-list li { margin-bottom: 5px; }

    .rule-list code,
    .card-desc code {
      font-family: var(--font-mono);
      font-size: 11.5px;
      background: var(--rose-soft);
      color: var(--rose);
      padding: 1px 5px;
      border-radius: 4px;
    }

    .block-test-box {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 13px 15px;
    }

    .block-test-title {
      margin: 0 0 4px;
      font-size: 14px;
      font-weight: 800;
      color: var(--text);
    }

    .block-test-desc {
      margin: 0 0 10px;
      font-size: 12.5px;
      color: var(--text-secondary);
    }

    /* 우측 하단 고정 토스트 — 최대 2개 (원칙 1 & 8) */
    .toast-region {
      position: fixed;
      bottom: 20px;
      right: 20px;
      z-index: 9999;
      display: flex;
      flex-direction: column;
      gap: 8px;
      max-width: 380px;
      pointer-events: none;
    }

    .toast {
      pointer-events: auto;
      cursor: pointer;
      background: #0f172a;
      color: #ffffff;
      border-radius: 10px;
      padding: 10px 14px;
      font-size: 13px;
      font-weight: 600;
      box-shadow: 0 12px 28px rgba(15, 23, 42, 0.22);
      border-left: 4px solid #3b82f6;
      animation: toastIn 0.2s ease;
    }

    .toast.success { border-left-color: #10b981; }
    .toast.error { border-left-color: #f43f5e; }
    .toast.info { border-left-color: #f59e0b; }

    @keyframes toastIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    @media (max-width: 1080px) {
      .app-layout { grid-template-columns: 1fr; }
      .sidebar {
        position: static;
        height: auto;
        border-right: none;
        border-bottom: 1px solid var(--border);
        padding: 12px 16px;
      }
      .nav-section-title,
      .sidebar-status { display: none; }
      .nav-list { flex-direction: row; flex-wrap: wrap; gap: 6px; }
      .brand { border-bottom: none; padding-bottom: 6px; }
      .main { padding: 16px; }
      .kpi-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
      .main-grid, .privacy-grid { grid-template-columns: 1fr; }
      .checklist { grid-template-columns: repeat(2, minmax(0, 1fr)); }
    }

    @media (max-width: 600px) {
      .kpi-grid, .checklist, .consent-choice-grid, .taxi-btn-grid {
        grid-template-columns: 1fr;
      }
    }
  </style>
</head>
<body>
  <div id="toast-region" class="toast-region" aria-live="polite"></div>

  <div class="app-layout">
    <!-- 좌측 슬림 사이드바 -->
    <aside class="sidebar">
      <div>
        <div class="brand">
          <span class="brand-icon" aria-hidden="true">
            <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1">
              <rect x="3" y="4" width="18" height="6" rx="2"></rect>
              <rect x="3" y="14" width="18" height="6" rx="2"></rect>
              <circle cx="7" cy="7" r="1" fill="#34d399" stroke="none"></circle>
              <circle cx="7" cy="17" r="1" fill="#60a5fa" stroke="none"></circle>
            </svg>
          </span>
          <div>
            <div class="brand-name">병원택시 알림 서버</div>
            <div class="brand-sub">taxi-family-alert</div>
          </div>
        </div>

        <div class="nav-section-title">운영 메뉴</div>
        <nav class="nav-list" aria-label="화면 바로가기">
          <a class="nav-item active" href="#top">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="3" width="7" height="7" rx="1"></rect><rect x="3" y="14" width="7" height="7" rx="1"></rect><rect x="14" y="14" width="7" height="7" rx="1"></rect></svg>
              운영 대시보드
            </span>
          </a>
          <a class="nav-item" href="#section-family">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M22 21v-2a4 4 0 0 0-3-3.87"></path></svg>
              가족 동의 관리
            </span>
            <span class="nav-pill" id="nav-family-count">0</span>
          </a>
          <a class="nav-item" href="#section-taxi">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 12h-4l-3 9L9 3l-3 9H2"></path></svg>
              택시 호출 시험
            </span>
          </a>
          <a class="nav-item" href="#section-logs">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h10"></path></svg>
              보낸 가짜 알림 기록
            </span>
            <span class="nav-pill" id="nav-log-count">0</span>
          </a>
        </nav>

        <div class="nav-section-title">보안 및 API</div>
        <nav class="nav-list">
          <a class="nav-item" href="#section-privacy">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 3l7 3v6c0 5-3.5 8-7 9-3.5-1-7-4-7-9V6l7-3z"></path></svg>
              개인정보 422 차단
            </span>
            <span class="kpi-badge rose">ON</span>
          </a>
          <a class="nav-item" href="/docs" title="개발자·면접관용 API 명세 및 테스트 화면으로 이동">
            <span class="nav-left">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="16 18 22 12 16 6"></polyline><polyline points="8 6 2 12 8 18"></polyline></svg>
              개발자 API (/docs)
            </span>
            <span style="font-size:11px; color:#94a3b8;">↗</span>
          </a>
        </nav>
      </div>

      <div class="sidebar-status">
        <div class="status-line">
          <span class="status-dot" id="server-dot"></span>
          <span id="server-text">확인 중...</span>
        </div>
        <div class="status-meta">
          FastAPI · SQLite<br>
          로컬 무료 모의 발송 모드<br>
          실제 문자 미발송 · 요금 0원
        </div>
      </div>
    </aside>

    <!-- 메인 워크스페이스 -->
    <main class="main" id="top">
      <header class="page-header">
        <div>
          <h1>
            병원택시 가족 알림 체험관
            <span class="free-pill">● 무료 모의 발송 · 실제 문자 안 나감</span>
          </h1>
          <p class="page-sub">
            할머니가 병원 택시를 부르면 <strong>미리 동의한 가족에게만</strong> 알림이 가는 흐름을 클릭만으로 쉽게 체험해 보세요.
          </p>
        </div>
        <div class="header-actions">
          <button type="button" class="btn" id="btn-theme-toggle" aria-pressed="false" title="다크 모드와 라이트 모드를 전환합니다">🌙 다크 모드</button>
          <a href="#section-privacy" class="btn btn-danger-outline">개인정보 422 차단 시험</a>
          <a href="/docs" class="btn" title="개발자·면접관용 API 명세 및 테스트 화면으로 이동">개발자용 API 문서 (/docs) ↗</a>
        </div>
      </header>

      <!-- 상단 KPI 4카드 -->
      <section class="kpi-grid" aria-label="실시간 서버 현황">
        <div class="kpi-card">
          <div class="kpi-top">
            <span>서버 상태</span>
            <span class="kpi-badge ok" id="kpi-health-badge">GET /health</span>
          </div>
          <div class="kpi-num" id="kpi-server-text">확인 중...</div>
          <div class="kpi-foot">로컬 무료 모의 발송 모드</div>
        </div>

        <div class="kpi-card">
          <div class="kpi-top">
            <span>지금 알림 받는 가족</span>
            <span class="kpi-badge blue">CONSENTED</span>
          </div>
          <div class="kpi-num"><span id="stat-consented">0</span>명</div>
          <div class="kpi-foot" id="stat-total-families">전체 등록 0명</div>
        </div>

        <div class="kpi-card">
          <div class="kpi-top">
            <span>보낸 가짜 알림</span>
            <span class="kpi-badge amber">MOCK 0원</span>
          </div>
          <div class="kpi-num"><span id="stat-logs">0</span>건</div>
          <div class="kpi-foot">실제 요금 0원 · 마스킹 저장</div>
        </div>

        <div class="kpi-card">
          <div class="kpi-top">
            <span>연락처 수첩 차단</span>
            <span class="kpi-badge rose">HTTP 422</span>
          </div>
          <div class="kpi-num" id="stat-block-status">정책 활성</div>
          <div class="kpi-foot">주소록(contacts) 원천 거절</div>
        </div>
      </section>

      <!-- 1분 따라 해 보기 4단계 체크리스트 -->
      <section class="guide-bar" aria-label="1분 따라 해 보기 체크리스트">
        <div class="guide-head">
          <h2 class="guide-title">1분 따라 해 보기 — 아래 4단계를 순서대로 눌러 보세요</h2>
          <span class="guide-progress-text" id="guide-progress-text">0 / 4 완료</span>
        </div>
        <div class="checklist">
          <button type="button" class="check-step active" id="check-step-1" data-scroll-target="section-family">
            <span class="step-circle" id="step-icon-1">1</span>
            <span>
              <span class="step-text-main">가족 등록 (동의)</span>
              <span class="step-text-sub">예시 버튼으로 가짜 번호 등록</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-2" data-scroll-target="section-taxi">
            <span class="step-circle" id="step-icon-2">2</span>
            <span>
              <span class="step-text-main">택시 호출 시험</span>
              <span class="step-text-sub">병원 갈 때 / 집에 올 때 클릭</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-3" data-scroll-target="family-list-anchor">
            <span class="step-circle" id="step-icon-3">3</span>
            <span>
              <span class="step-text-main">동의 취소 (번호 삭제)</span>
              <span class="step-text-sub">가족 카드에서 번호 즉시 삭제</span>
            </span>
          </button>
          <button type="button" class="check-step" id="check-step-4" data-scroll-target="section-taxi">
            <span class="step-circle" id="step-icon-4">4</span>
            <span>
              <span class="step-text-main">취소 후 다시 호출</span>
              <span class="step-text-sub">알림이 안 가는 것(0건) 확인</span>
            </span>
          </button>
        </div>
      </section>

      <!-- 메인 2컬럼 영역 -->
      <section class="main-grid">
        <!-- 왼쪽: 1단계 가족 등록 및 동의 목록 -->
        <section class="card" id="section-family">
          <div class="card-head">
            <div>
              <span class="section-badge">1단계 · 가족 화면</span>
              <h2>가족 등록·동의 관리</h2>
              <p class="card-desc">
                알림을 받고 싶은 가족 본인이 직접 호칭과 번호를 등록합니다. <strong>동의하지 않으면 번호를 저장하지 않아요.</strong>
              </p>
            </div>
            <span class="endpoint-tag">POST /families</span>
          </div>

          <div class="quick-fill-bar">
            <span class="quick-fill-label">빠른 예시 채우기:</span>
            <button type="button" class="btn btn-chip" id="btn-fill-daughter">✨ 둘째 딸(동의) 넣기</button>
            <button type="button" class="btn btn-chip" id="btn-fill-neighbor">✨ 이웃(미동의) 넣기</button>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-reset-form">입력 초기화</button>
          </div>

          <form id="family-form" novalidate>
            <div class="field">
              <label for="input-name">가족 호칭</label>
              <input
                type="text"
                id="input-name"
                class="input-text"
                maxlength="30"
                placeholder="예: 둘째 딸, 큰아들"
                autocomplete="off"
              >
              <div class="field-hint" id="hint-name">누구에게 알림을 보내는지 알아보기 쉬운 이름을 적어 주세요.</div>
            </div>

            <div class="field">
              <label>알림 받기 동의 여부</label>
              <div class="consent-choice-grid">
                <label class="choice-card selected-yes" id="card-consent-yes">
                  <input type="radio" name="consent" value="true" id="radio-consent-yes" checked>
                  <span>
                    <span class="choice-title">알림 받기에 동의</span>
                    <span class="choice-sub">휴대폰 번호를 저장하고 알림을 받아요</span>
                  </span>
                </label>
                <label class="choice-card" id="card-consent-no">
                  <input type="radio" name="consent" value="false" id="radio-consent-no">
                  <span>
                    <span class="choice-title">동의 없이 이름만</span>
                    <span class="choice-sub">번호를 저장하지 않고 알림도 안 가요</span>
                  </span>
                </label>
              </div>
            </div>

            <div class="field" id="phone-field-wrap">
              <label for="input-phone">휴대폰 번호 (시험용 가짜 번호 권장)</label>
              <input
                type="tel"
                id="input-phone"
                class="input-text mono"
                maxlength="13"
                inputmode="numeric"
                placeholder="예: 010-0000-0001"
                autocomplete="off"
              >
              <div class="field-hint" id="hint-phone">
                숫자만 입력해도 하이픈(-)이 자동으로 붙습니다. 시험할 때는 가짜 번호(010-0000-0001)를 써 주세요.
              </div>
            </div>

            <div class="form-actions">
              <button type="submit" class="btn btn-primary" id="btn-submit-family">동의하고 가족 등록하기</button>
            </div>

            <div id="family-feedback" class="inline-feedback" role="status"></div>
          </form>

          <div class="divider" id="family-list-anchor"></div>

          <div class="subhead-row">
            <h3>등록된 가족 목록 (<span id="family-list-count">0</span>명)</h3>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-refresh-families">새로 고침</button>
          </div>

          <div id="family-list" class="family-list">
            <div class="empty-box">등록된 가족을 불러오는 중...</div>
          </div>
        </section>

        <!-- 오른쪽: 2단계 택시 호출 + 3단계 실시간 알림 타임라인 -->
        <div class="col-stack">
          <section class="card" id="section-taxi">
            <div class="card-head">
              <div>
                <span class="section-badge">2단계 · 할머니 폰 시험</span>
                <h2>할머니 택시 호출 시험</h2>
                <p class="card-desc">
                  할머니가 택시 부르기 버튼을 누른 상황을 시험합니다. <strong>현재 알림 받는 중인 가족에게만</strong> 가짜 알림이 기록돼요.
                </p>
              </div>
              <span class="endpoint-tag">POST /notify</span>
            </div>

            <div id="recipient-preview" class="recipient-preview">
              지금 동의한 가족을 확인하는 중...
            </div>

            <div class="field" style="margin-bottom: 10px;">
              <label for="input-caller-note">간단한 메모 (선택 · 비워 둬도 됨)</label>
              <input
                type="text"
                id="input-caller-note"
                class="input-text"
                maxlength="100"
                value="전남 광역이동지원센터 호출"
                placeholder="예: 전남 광역이동지원센터 호출"
              >
            </div>

            <div class="taxi-btn-grid">
              <button type="button" class="taxi-big-btn hospital" id="btn-call-hospital">
                <span class="tile-icon" aria-hidden="true">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                    <path d="M12 6v12M6 12h12"></path>
                    <rect x="3" y="3" width="18" height="18" rx="4"></rect>
                  </svg>
                </span>
                <span>
                  <span class="taxi-btn-label">병원 갈 때 택시 부르기</span>
                  <span class="taxi-btn-sub">동의한 가족에게 가짜 알림 전송</span>
                </span>
              </button>

              <button type="button" class="taxi-big-btn home" id="btn-call-home">
                <span class="tile-icon" aria-hidden="true">
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                    <path d="M3 10.5L12 3l9 7.5"></path>
                    <path d="M5 9.5V20h14V9.5"></path>
                  </svg>
                </span>
                <span>
                  <span class="taxi-btn-label">집에 올 때 택시 부르기</span>
                  <span class="taxi-btn-sub">동의한 가족에게 가짜 알림 전송</span>
                </span>
              </button>
            </div>

            <div id="notify-feedback" class="inline-feedback" role="status"></div>
          </section>

          <section class="card" id="section-logs">
            <div class="card-head">
              <div>
                <span class="section-badge">3단계 · 발송 확인</span>
                <h2>보낸 가짜 알림 기록</h2>
                <p class="card-desc">
                  가장 최근에 보낸 가짜 알림부터 보입니다. 개인정보 보호를 위해 가운데 4자리는 항상 <code>****</code>로 가려집니다.
                </p>
              </div>
              <button type="button" class="btn btn-secondary btn-sm" id="btn-refresh-logs">새로 고침</button>
            </div>

            <div id="log-list" class="log-list">
              <div class="empty-box">알림 기록을 불러오는 중...</div>
            </div>
          </section>
        </div>
      </section>

      <!-- 하단 도움말 & 연락처 수첩 차단 시연 (원칙 10) -->
      <section class="privacy-card" id="section-privacy">
        <div class="privacy-grid">
          <details class="privacy-details">
            <summary>
              <span>🔒 개인정보 보호 원칙 4가지 (눌러서 자세히 보기)</span>
              <span class="summary-hint">펼치기 / 접기</span>
            </summary>
            <ul class="rule-list">
              <li><strong>100% 무료 모의 발송</strong>: 실제 문자를 보내지 않고 화면과 로컬 기록에만 남겨 요금이 들지 않습니다.</li>
              <li><strong>동의한 동안만 번호 보관</strong>: 동의 없이 이름만 등록하면 휴대폰 번호를 서버에 아예 저장하지 않습니다.</li>
              <li><strong>동의 취소 즉시 번호 삭제</strong>: 가족 카드에서 '동의 취소'를 누르면 DB의 전화번호가 그 자리에서 즉시 지워집니다.</li>
              <li><strong>할머니 폰 연락처 수첩 원천 차단</strong>: 할머니 앱이 실수로 주소록(<code>contacts</code>)을 함께 보내도 서버가 <code>422</code>로 요청 자체를 거절합니다.</li>
            </ul>
          </details>

          <div class="block-test-box">
            <h3 class="block-test-title">🛡️ 개인정보 차단 규칙 직접 시험</h3>
            <p class="block-test-desc">
              할머니 폰의 연락처 수첩을 몰래 함께 보내면 서버가 어떻게 막는지 버튼 한 번으로 시험해 보세요.
            </p>
            <button type="button" class="btn btn-danger-outline" id="btn-test-contact-block">
              🛡️ 할머니 폰 연락처 수첩 차단(422) 직접 시험해 보기
            </button>
            <div id="block-test-feedback" class="inline-feedback" role="status"></div>
          </div>
        </div>
      </section>
    </main>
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
      };

      const el = {
        toastRegion: document.getElementById('toast-region'),
        serverDot: document.getElementById('server-dot'),
        serverText: document.getElementById('server-text'),
        kpiServerText: document.getElementById('kpi-server-text'),
        kpiHealthBadge: document.getElementById('kpi-health-badge'),
        statConsented: document.getElementById('stat-consented'),
        statTotalFamilies: document.getElementById('stat-total-families'),
        statLogs: document.getElementById('stat-logs'),
        statBlockStatus: document.getElementById('stat-block-status'),
        navFamilyCount: document.getElementById('nav-family-count'),
        navLogCount: document.getElementById('nav-log-count'),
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
        btnCallHospital: document.getElementById('btn-call-hospital'),
        btnCallHome: document.getElementById('btn-call-home'),
        notifyFeedback: document.getElementById('notify-feedback'),
        logList: document.getElementById('log-list'),
        btnRefreshLogs: document.getElementById('btn-refresh-logs'),
        btnTestContactBlock: document.getElementById('btn-test-contact-block'),
        blockTestFeedback: document.getElementById('block-test-feedback'),
        btnThemeToggle: document.getElementById('btn-theme-toggle'),
      };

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
          showToast(isDark ? '🌙 다크 모드로 바꿨어요.' : '☀️ 라이트 모드로 바꿨어요.', 'info');
        }
      }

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
        return { ok: true, empty: false, msg: '✓ 올바른 휴대폰 번호 형식입니다.' };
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

      function showToast(message, type = 'success') {
        while (el.toastRegion.children.length >= 2) {
          el.toastRegion.firstElementChild.remove();
        }
        const node = document.createElement('div');
        node.className = `toast ${type}`;
        node.textContent = message;
        node.title = '눌러서 닫기';
        node.addEventListener('click', () => node.remove());
        el.toastRegion.appendChild(node);
        setTimeout(() => {
          if (!node.isConnected) return;
          node.style.opacity = '0';
          node.style.transition = 'opacity 0.25s ease';
          setTimeout(() => node.remove(), 260);
        }, 3200);
      }

      function showInlineFeedback(container, { type, title, detail, fix, fixLabel, actionHtml }) {
        const label = fixLabel || (type === 'error' ? '해결 방법' : '다음 안내');
        container.className = `inline-feedback show ${type}`;
        container.innerHTML = `
          <div class="feedback-title">${escapeHtml(title)}</div>
          ${detail ? `<div>${escapeHtml(detail)}</div>` : ''}
          ${fix ? `<div class="feedback-fix">👉 <strong>${escapeHtml(label)}:</strong> ${escapeHtml(fix)}</div>` : ''}
          ${actionHtml ? `<div class="feedback-actions">${actionHtml}</div>` : ''}
        `;
      }

      function hideInlineFeedback(container) {
        container.className = 'inline-feedback';
        container.innerHTML = '';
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
              ? `<button type="button" class="btn btn-chip" data-quick-fix-phone="${escapeHtml(nextFake)}">다른 가짜 번호(${escapeHtml(nextFake)})로 바로 바꾸기</button>`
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
          el.hintPhone.textContent = '동의하지 않으면 번호를 입력하지 않으며, 서버에도 저장하지 않습니다.';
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
          el.hintPhone.textContent = '숫자만 입력해도 하이픈(-)이 자동으로 붙습니다. 시험용 가짜 번호를 권장해요.';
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
          el.guideProgressText.textContent = '🎉 4 / 4 모두 체험 완료!';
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
        if (el.navFamilyCount) el.navFamilyCount.textContent = String(state.families.length);
        if (el.navLogCount) el.navLogCount.textContent = String(state.logs.length);

        if (consentedList.length > 0) {
          const names = consentedList.map((f) => f.name).join(', ');
          el.recipientPreview.className = 'recipient-preview ready';
          el.recipientPreview.innerHTML =
            `🔔 지금 버튼을 누르면 알림 받는 가족 <strong>${consentedList.length}명 (${escapeHtml(names)})</strong>에게 가짜 알림이 기록됩니다.`;
        } else {
          el.recipientPreview.className = 'recipient-preview';
          el.recipientPreview.innerHTML =
            'ℹ️ 지금 알림 받는 중인 가족이 <strong>0명</strong>입니다. 버튼을 눌러도 알림이 나가지 않아요. (왼쪽 1단계에서 가족을 등록해 보세요)';
        }
      }

      function renderFamilies() {
        if (!state.families.length) {
          el.familyList.innerHTML = `
            <div class="empty-box">
              아직 등록된 가족이 없습니다.<br>
              위에서 <strong>✨ 둘째 딸(동의) 넣기</strong> 버튼을 눌러 바로 체험해 보세요!
            </div>
          `;
          return;
        }

        el.familyList.innerHTML = state.families.map((fam) => {
          let badgeClass = 'badge-pending';
          let badgeLabel = '동의 대기';
          let phoneDesc = '저장된 번호 없음';
          let timeDesc = `등록 ${formatKstTime(fam.created_at)}`;

          if (fam.status === 'consented') {
            badgeClass = 'badge-consented';
            badgeLabel = '알림 받는 중';
            phoneDesc = fam.masked_phone || '010-****-****';
            timeDesc = `동의 ${formatKstTime(fam.consented_at || fam.created_at)}`;
          } else if (fam.status === 'revoked') {
            badgeClass = 'badge-revoked';
            badgeLabel = '동의 취소 · 번호 삭제됨';
            phoneDesc = '서버에서 번호 즉시 삭제됨';
            timeDesc = `취소 ${formatKstTime(fam.revoked_at || fam.created_at)}`;
          }

          const isHighlighted = state.lastHighlightedFamilyId === fam.id;
          const isRevokeOpen = state.activeRevokeId === fam.id;
          const isConsentOpen = state.activeConsentId === fam.id;
          const suggestedFake = recommendNextFakePhone();

          let actionButtons = '';
          if (fam.status === 'consented') {
            actionButtons = `
              <button type="button" class="btn btn-danger-outline btn-sm" data-open-revoke="${fam.id}">
                동의 취소 (번호 즉시 삭제)
              </button>
            `;
          } else {
            const btnText = fam.status === 'revoked' ? '다시 알림 켜기 (동의)' : '알림 동의하고 번호 등록';
            actionButtons = `
              <button type="button" class="btn btn-emerald btn-sm" data-open-consent="${fam.id}">
                ${btnText}
              </button>
            `;
          }

          let inlinePanel = '';
          if (isRevokeOpen) {
            inlinePanel = `
              <div class="inline-panel danger">
                <p class="inline-panel-title">⚠️ ${escapeHtml(fam.name)}님의 동의를 정말 취소할까요?</p>
                <p>저장된 휴대폰 번호가 서버에서 <strong>그 자리에서 즉시 지워지며</strong>, 앞으로 할머니가 택시를 불러도 알림이 가지 않습니다.</p>
                <div style="display:flex; gap:8px; flex-wrap:wrap;">
                  <button type="button" class="btn btn-danger btn-sm" data-confirm-revoke="${fam.id}">
                    예, 번호 지우고 동의 취소하기
                  </button>
                  <button type="button" class="btn btn-secondary btn-sm" data-close-panels="true">
                    돌아가기
                  </button>
                </div>
              </div>
            `;
          } else if (isConsentOpen) {
            inlinePanel = `
              <div class="inline-panel">
                <p class="inline-panel-title">🔔 ${escapeHtml(fam.name)}님의 알림 받기 동의</p>
                <p>알림을 받을 휴대폰 번호(시험용 가짜 번호)를 입력하고 동의를 확정해 주세요.</p>
                <div style="display:flex; gap:8px; flex-wrap:wrap; align-items:center;">
                  <input
                    type="tel"
                    class="input-text mono"
                    style="max-width:210px; padding:7px 10px; font-size:13.5px;"
                    maxlength="13"
                    inputmode="numeric"
                    id="reconsent-phone-${fam.id}"
                    value="${escapeHtml(suggestedFake)}"
                    placeholder="010-0000-0002"
                  >
                  <button type="button" class="btn btn-primary btn-sm" data-confirm-consent="${fam.id}">
                    동의하고 알림 켜기
                  </button>
                  <button type="button" class="btn btn-secondary btn-sm" data-close-panels="true">
                    취소
                  </button>
                </div>
                <div class="field-hint" id="reconsent-hint-${fam.id}" style="margin-top:6px;">
                  겹치지 않는 가짜 번호를 미리 넣어 두었습니다.
                </div>
              </div>
            `;
          }

          return `
            <article class="family-item ${isHighlighted ? 'highlight' : ''}" data-family-id="${fam.id}">
              <div class="family-row-main">
                <div class="family-identity">
                  <div class="family-name-group">
                    <span class="family-name">${escapeHtml(fam.name)}</span>
                    <span class="badge ${badgeClass}">${badgeLabel}</span>
                  </div>
                  <div class="family-meta">
                    <span class="mono-num">${escapeHtml(phoneDesc)}</span>
                    <span>${escapeHtml(timeDesc)}</span>
                  </div>
                </div>
                <div>${actionButtons}</div>
              </div>
              ${inlinePanel}
            </article>
          `;
        }).join('');
      }

      function renderLogs() {
        if (!state.logs.length) {
          el.logList.innerHTML = `
            <div class="empty-box">
              아직 보낸 알림 기록이 없습니다.<br>
              위에서 <strong>병원 갈 때 택시 부르기</strong> 버튼을 눌러 보세요!
            </div>
          `;
          return;
        }

        el.logList.innerHTML = state.logs.map((item, idx) => {
          const isHospital = item.direction === 'to_hospital';
          const dirBadge = isHospital
            ? '<span class="badge badge-hospital">병원 갈 때</span>'
            : '<span class="badge badge-home">집에 올 때</span>';

          return `
            <article class="log-item ${idx === 0 ? 'newest' : ''}">
              <span class="tl-dot ${isHospital ? '' : 'amber'}"></span>
              <div>
                <div class="log-top">
                  <div style="display:flex; align-items:center; gap:7px; flex-wrap:wrap;">
                    <span class="log-who">${escapeHtml(item.family_name)}</span>
                    <span class="mono-num">${escapeHtml(item.masked_phone)}</span>
                    ${dirBadge}
                  </div>
                  <span class="log-time">${escapeHtml(formatKstTime(item.sent_at))}</span>
                </div>
                <p class="log-msg">${escapeHtml(item.message)}</p>
                <div class="log-foot">
                  <span>가짜 문자 (실제 발송 안 됨)</span>
                  <span>기록 #${escapeHtml(item.id)}</span>
                </div>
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
          el.serverText.textContent = ok ? '서버 정상 작동 중' : '확인 필요';
          el.kpiServerText.textContent = ok ? '정상 가동' : '확인 필요';
          el.kpiHealthBadge.textContent = ok ? '200 OK' : 'CHECK';
        } catch (_) {
          el.serverDot.classList.add('offline');
          el.serverText.textContent = '연결 끊김';
          el.kpiServerText.textContent = '연결 끊김';
          el.kpiHealthBadge.textContent = 'OFFLINE';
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
          showToast('서버에서 최신 목록을 불러오지 못했습니다.', 'error');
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
            fix: '직접 적거나 위의 [✨ 둘째 딸(동의) 넣기] 버튼을 눌러 보세요.',
          });
          el.inputName.focus();
          return;
        }

        el.inputName.classList.remove('is-invalid');
        el.hintName.className = 'field-hint';
        el.hintName.textContent = '누구에게 알림을 보내는지 알아보기 쉬운 이름을 적어 주세요.';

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
              actionHtml: `<button type="button" class="btn btn-chip" data-quick-fix-phone="${escapeHtml(recommendNextFakePhone())}">가짜 번호(${escapeHtml(recommendNextFakePhone())}) 바로 넣기</button>`,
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
            showToast(diag.title, 'error');
            return;
          }

          state.lastHighlightedFamilyId = data.id;
          state.activeRevokeId = null;
          state.activeConsentId = null;
          if (data.consented) {
            state.didRegisterConsented = true;
          }

          showInlineFeedback(el.familyFeedback, {
            type: data.consented ? 'success' : 'info',
            title: data.consented
              ? `✅ '${data.name}' 가족을 등록했어요 (알림 받는 중)`
              : `ℹ️ '${data.name}' 이름만 등록했어요 (번호 저장 안 함)`,
            detail: data.note,
            fix: data.consented
              ? '이제 오른쪽 2단계에서 [병원 갈 때 택시 부르기] 큰 버튼을 눌러 보세요!'
              : '동의하지 않았으므로 택시를 불러도 알림이 가지 않습니다. 아래 카드에서 언제든 동의를 켤 수 있어요.',
          });
          showToast(
            data.consented
              ? `${data.name} 등록 완료! 이제 택시 호출을 시험해 보세요.`
              : `${data.name} 등록 완료 (미동의 · 번호 미저장)`,
            data.consented ? 'success' : 'info'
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
        showToast(`가짜 번호 ${nextPhone}으로 바꿨어요. 등록 버튼을 눌러 주세요!`, 'info');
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
              showToast(diag.title, 'error');
              confirmRevoke.disabled = false;
              confirmRevoke.textContent = '예, 번호 지우고 동의 취소하기';
              return;
            }
            state.activeRevokeId = null;
            state.lastHighlightedFamilyId = data.id;
            state.didRevoke = true;
            showToast(`'${data.name}' 동의 취소 완료 — 저장된 번호가 즉시 지워졌습니다.`, 'info');
            showInlineFeedback(el.familyFeedback, {
              type: 'info',
              title: `🗑️ '${data.name}' 동의를 취소하고 번호를 즉시 삭제했어요`,
              detail: data.note,
              fix: '오른쪽 2단계에서 택시 부르기를 다시 눌러 알림이 가지 않는지(0건) 확인해 보세요!',
            });
            await refreshAll();
          } catch (_) {
            showToast('동의 취소 중 연결 오류가 났습니다.', 'error');
            confirmRevoke.disabled = false;
            confirmRevoke.textContent = '예, 번호 지우고 동의 취소하기';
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
          confirmConsent.textContent = '동의 처리 중...';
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
              showToast(diag.title, 'error');
              confirmConsent.disabled = false;
              confirmConsent.textContent = '동의하고 알림 켜기';
              return;
            }
            state.activeConsentId = null;
            state.lastHighlightedFamilyId = data.id;
            state.didRegisterConsented = true;
            showToast(`'${data.name}' 알림이 다시 켜졌습니다!`, 'success');
            await refreshAll();
          } catch (_) {
            showToast('동의 처리 중 연결 오류가 났습니다.', 'error');
            confirmConsent.disabled = false;
            confirmConsent.textContent = '동의하고 알림 켜기';
          }
        }
      });

      el.familyList.addEventListener('input', (evt) => {
        if (evt.target && evt.target.id && evt.target.id.startsWith('reconsent-phone-')) {
          evt.target.value = formatPhoneDigits(evt.target.value);
        }
      });

      async function triggerTaxiCall(direction) {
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
            showToast(diag.title, 'error');
            return;
          }

          if (data.sent_count > 0) {
            state.didNotifyWithRecipients = true;
            if (state.didRevoke) {
              state.didNotifyAfterRevoke = true;
            }
            const names = (data.deliveries || []).map((d) => d.family_name).join(', ');
            showInlineFeedback(el.notifyFeedback, {
              type: 'success',
              title: `✅ '${data.direction_label}' 호출 완료! (${data.sent_count}명에게 가짜 알림 기록)`,
              detail: `수신 가족: ${names} · 실제 문자는 나가지 않고 아래 3단계 기록에만 남았습니다.`,
              fix: !state.didRevoke
                ? '왼쪽 가족 카드에서 [동의 취소 (번호 즉시 삭제)]를 눌러 번호가 지워지는 것도 시험해 보세요!'
                : '',
            });
            showToast(`'${data.direction_label}' 가짜 알림 ${data.sent_count}건 기록 완료!`, 'success');
          } else {
            if (state.didRevoke || state.families.some((f) => f.status === 'revoked')) {
              state.didNotifyAfterRevoke = true;
            }
            showInlineFeedback(el.notifyFeedback, {
              type: 'info',
              title: `ℹ️ '${data.direction_label}' 호출 완료 — 보낸 알림 0건`,
              detail: '지금 알림 받기에 동의한 가족이 없어서 아무에게도 알림을 보내지 않았습니다.',
              fix: state.didRevoke
                ? '동의를 취소한 가족에게는 알림이 가지 않는 규칙이 정상 작동했습니다!'
                : '왼쪽 1단계에서 동의한 가족을 등록한 뒤 다시 눌러 보세요.',
            });
            showToast('동의한 가족이 없어 알림을 보내지 않았습니다 (0건).', 'info');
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

      el.btnCallHospital.addEventListener('click', () => triggerTaxiCall('to_hospital'));
      el.btnCallHome.addEventListener('click', () => triggerTaxiCall('to_home'));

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
              title: '🛡️ 차단 성공! (서버가 422 오류로 즉시 거절)',
              detail: `할머니 폰 연락처 수첩(contacts)을 함께 보내 보았지만 서버가 받아들이지 않고 막았습니다. 서버 안내: "${serverMsg}"`,
              fixLabel: '확인된 규칙',
              fix: '이처럼 할머니 폰의 연락처 전체는 절대 서버에 올라오거나 저장되지 않습니다.',
            });
            showToast('🛡️ 연락처 수첩 차단(422) 정상 작동 확인!', 'success');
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
        showToast(`예시 채움: ${el.inputName.value} (${el.inputPhone.value}) — 등록 버튼을 눌러 보세요!`, 'info');
      });

      el.btnFillNeighbor.addEventListener('click', () => {
        hideInlineFeedback(el.familyFeedback);
        el.inputName.value = '이웃';
        el.radioConsentNo.checked = true;
        syncConsentUi();
        showToast('예시 채움: 이웃(동의 없음 · 번호 저장 안 함) — 등록 버튼을 눌러 보세요!', 'info');
      });

      el.btnResetForm.addEventListener('click', () => {
        el.inputName.value = '';
        el.inputPhone.value = '';
        el.radioConsentYes.checked = true;
        el.inputName.classList.remove('is-invalid');
        el.inputPhone.classList.remove('is-valid', 'is-invalid');
        hideInlineFeedback(el.familyFeedback);
        syncConsentUi();
        showToast('입력 칸을 처음 상태로 비웠어요.', 'info');
      });

      el.inputName.addEventListener('input', () => {
        if (el.inputName.value.trim()) {
          el.inputName.classList.remove('is-invalid');
          el.hintName.className = 'field-hint';
          el.hintName.textContent = '누구에게 알림을 보내는지 알아보기 쉬운 이름을 적어 주세요.';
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
        showToast('가족 목록을 새로 불러왔어요.', 'info');
      });

      el.btnRefreshLogs.addEventListener('click', async () => {
        await refreshAll();
        showToast('알림 기록을 새로 불러왔어요.', 'info');
      });

      document.querySelectorAll('[data-scroll-target]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const targetId = btn.getAttribute('data-scroll-target');
          const target = targetId ? document.getElementById(targetId) : null;
          if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        });
      });

      if (el.btnThemeToggle) {
        el.btnThemeToggle.addEventListener('click', () => {
          const isCurrentlyDark = document.documentElement.getAttribute('data-theme') === 'dark';
          applyTheme(isCurrentlyDark ? 'light' : 'dark', true);
        });
      }

      applyTheme(document.documentElement.getAttribute('data-theme') === 'dark' ? 'dark' : 'light', false);
      syncConsentUi();
      fetchHealth();
      refreshAll();
    })();
  </script>
</body>
</html>
"""
