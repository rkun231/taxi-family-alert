"""닐슨의 사용성 휴리스틱 10원칙을 반영한 전용 한글 웹 화면(`GET /`) 생성기.

외부 CDN이나 추가 패키지 없이 자체 HTML/CSS/JS만으로 즉시 렌더링되며,
기존 FastAPI 엔드포인트(`/families`, `/notify`, `/notifications`, `/health`)를 그대로 호출한다.
"""

from __future__ import annotations


def render_easy_web_ui_html() -> str:
    """초등학생·비전공자·면접관도 10초 안에 이해하고 체험할 수 있는 한글 웹 UI를 반환한다."""
    return r"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>병원택시 가족 알림 체험관 — 무료 시험판</title>
  <style>
    :root {
      --bg: #f4f7fb;
      --surface: #ffffff;
      --surface-soft: #f8fafc;
      --border: #dce4f0;
      --border-strong: #bfd0e6;
      --text: #0f172a;
      --text-muted: #475569;
      --text-subtle: #64748b;
      --primary: #1d4ed8;
      --primary-hover: #1e40af;
      --primary-soft: #eff6ff;
      --primary-border: #bfdbfe;
      --amber: #d97706;
      --amber-hover: #b45309;
      --amber-soft: #fffbeb;
      --amber-border: #fde68a;
      --green: #15803d;
      --green-soft: #dcfce7;
      --green-border: #86efac;
      --red: #b91c1c;
      --red-hover: #991b1b;
      --red-soft: #fee2e2;
      --red-border: #fca5a5;
      --gray-badge-bg: #f1f5f9;
      --gray-badge-text: #475569;
      --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.05);
      --shadow-md: 0 6px 20px rgba(15, 23, 42, 0.06);
      --radius-lg: 16px;
      --radius-md: 12px;
      --radius-sm: 8px;
    }

    * {
      box-sizing: border-box;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font-family: "Malgun Gothic", "맑은 고딕", "Apple SD Gothic Neo", "Noto Sans KR", system-ui, -apple-system, sans-serif;
      font-size: 15px;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
    }

    .page-wrap {
      max-width: 1200px;
      margin: 0 auto;
      padding: 20px 20px 56px;
    }

    /* 상단 헤더 */
    .hero {
      background: linear-gradient(135deg, #ffffff 0%, #f0f6ff 100%);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 22px 24px;
      box-shadow: var(--shadow-sm);
      margin-bottom: 16px;
    }

    .hero-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 16px;
      flex-wrap: wrap;
    }

    .hero-title-row {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .hero h1 {
      margin: 0;
      font-size: 24px;
      line-height: 1.3;
      color: #0f2957;
      letter-spacing: -0.02em;
    }

    .free-pill {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 4px 11px;
      border-radius: 999px;
      background: var(--green-soft);
      color: var(--green);
      border: 1px solid var(--green-border);
      font-size: 12.5px;
      font-weight: 700;
    }

    .hero-subtitle {
      margin: 8px 0 0;
      color: var(--text-muted);
      font-size: 15px;
    }

    .docs-link-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 9px 14px;
      border-radius: var(--radius-sm);
      background: #ffffff;
      border: 1px solid var(--border-strong);
      color: var(--text-muted);
      text-decoration: none;
      font-size: 13.5px;
      font-weight: 600;
      transition: all 0.15s ease;
      white-space: nowrap;
    }

    .docs-link-btn:hover {
      background: var(--primary-soft);
      border-color: var(--primary);
      color: var(--primary);
    }

    /* 상태 요약 카드 3개 (원칙 1: 시스템 상태 가시성) */
    .status-strip {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 12px;
      margin-top: 18px;
    }

    .stat-card {
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 13px 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
    }

    .stat-label {
      font-size: 13px;
      color: var(--text-subtle);
      font-weight: 600;
    }

    .stat-value {
      font-size: 19px;
      font-weight: 800;
      color: var(--text);
      margin-top: 2px;
    }

    .stat-sub {
      font-size: 12px;
      color: var(--text-subtle);
      margin-top: 2px;
    }

    .status-dot {
      display: inline-block;
      width: 10px;
      height: 10px;
      border-radius: 50%;
      background: #22c55e;
      box-shadow: 0 0 0 4px rgba(34, 197, 94, 0.18);
      margin-right: 6px;
      vertical-align: middle;
    }

    .status-dot.offline {
      background: #ef4444;
      box-shadow: 0 0 0 4px rgba(239, 68, 68, 0.18);
    }

    /* 4단계 체험 체크리스트 (원칙 7: 유연성과 효율성) */
    .guide-bar {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 16px 20px;
      margin-bottom: 18px;
      box-shadow: var(--shadow-sm);
    }

    .guide-head {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 12px;
    }

    .guide-title {
      font-size: 15px;
      font-weight: 800;
      color: #0f2957;
      margin: 0;
    }

    .guide-progress-text {
      font-size: 13px;
      font-weight: 700;
      color: var(--primary);
      background: var(--primary-soft);
      padding: 3px 10px;
      border-radius: 999px;
    }

    .guide-progress-text.all-done {
      background: var(--green-soft);
      color: var(--green);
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
      padding: 10px 12px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border);
      background: var(--surface-soft);
      cursor: pointer;
      text-align: left;
      transition: all 0.18s ease;
      font-family: inherit;
      width: 100%;
    }

    .check-step:hover {
      border-color: var(--primary-border);
      background: var(--primary-soft);
    }

    .check-step.active {
      border-color: var(--primary);
      background: var(--primary-soft);
      box-shadow: 0 0 0 2px rgba(29, 78, 216, 0.12);
    }

    .check-step.done {
      border-color: var(--green-border);
      background: #f0fdf4;
    }

    .step-circle {
      width: 26px;
      height: 26px;
      border-radius: 50%;
      flex-shrink: 0;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      font-size: 13px;
      font-weight: 800;
      background: #e2e8f0;
      color: #334155;
    }

    .check-step.active .step-circle {
      background: var(--primary);
      color: #ffffff;
    }

    .check-step.done .step-circle {
      background: var(--green);
      color: #ffffff;
    }

    .step-text-main {
      display: block;
      font-size: 13.5px;
      font-weight: 700;
      color: var(--text);
      line-height: 1.3;
    }

    .step-text-sub {
      display: block;
      font-size: 12px;
      color: var(--text-subtle);
      margin-top: 2px;
      line-height: 1.3;
    }

    /* 메인 2컬럼 레이아웃 */
    .main-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.06fr) minmax(0, 0.94fr);
      gap: 18px;
      align-items: start;
    }

    .col-stack {
      display: flex;
      flex-direction: column;
      gap: 18px;
    }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 20px 22px;
      box-shadow: var(--shadow-md);
    }

    .section-badge {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 3px 10px;
      border-radius: 999px;
      background: var(--primary-soft);
      color: var(--primary);
      font-size: 12.5px;
      font-weight: 800;
      margin-bottom: 8px;
    }

    .card h2 {
      margin: 0;
      font-size: 19px;
      color: #0f172a;
      line-height: 1.35;
    }

    .card-desc {
      margin: 6px 0 16px;
      font-size: 14px;
      color: var(--text-muted);
    }

    /* 빠른 예시 버튼 바 (원칙 5 & 7) */
    .quick-fill-bar {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      background: var(--surface-soft);
      border: 1px dashed var(--border-strong);
      border-radius: var(--radius-md);
      padding: 10px 12px;
      margin-bottom: 16px;
    }

    .quick-fill-label {
      font-size: 13px;
      font-weight: 700;
      color: var(--text-muted);
      margin-right: 2px;
    }

    /* 버튼 공통 스타일 (원칙 4: 일관성과 표준) */
    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 7px;
      border-radius: var(--radius-sm);
      border: 1px solid transparent;
      padding: 10px 16px;
      font-size: 14.5px;
      font-weight: 700;
      font-family: inherit;
      cursor: pointer;
      transition: all 0.15s ease;
      line-height: 1.3;
    }

    .btn:disabled {
      opacity: 0.55;
      cursor: not-allowed;
    }

    .btn-sm {
      padding: 7px 12px;
      font-size: 13px;
    }

    .btn-primary {
      background: var(--primary);
      color: #ffffff;
    }

    .btn-primary:hover:not(:disabled) {
      background: var(--primary-hover);
    }

    .btn-secondary {
      background: #ffffff;
      color: var(--text);
      border-color: var(--border-strong);
    }

    .btn-secondary:hover:not(:disabled) {
      background: var(--surface-soft);
      border-color: #94a3b8;
    }

    .btn-chip {
      background: #ffffff;
      color: var(--primary);
      border-color: var(--primary-border);
      padding: 6px 11px;
      font-size: 13px;
    }

    .btn-chip:hover:not(:disabled) {
      background: var(--primary-soft);
      border-color: var(--primary);
    }

    .btn-danger-outline {
      background: #ffffff;
      color: var(--red);
      border-color: var(--red-border);
    }

    .btn-danger-outline:hover:not(:disabled) {
      background: var(--red-soft);
      border-color: var(--red);
    }

    .btn-danger {
      background: var(--red);
      color: #ffffff;
    }

    .btn-danger:hover:not(:disabled) {
      background: var(--red-hover);
    }

    /* 폼 요소 */
    .field {
      margin-bottom: 14px;
    }

    .field label {
      display: block;
      font-size: 14px;
      font-weight: 700;
      margin-bottom: 6px;
      color: var(--text);
    }

    .input-text {
      width: 100%;
      padding: 11px 13px;
      border-radius: var(--radius-sm);
      border: 1.5px solid var(--border-strong);
      font-size: 15px;
      font-family: inherit;
      color: var(--text);
      background: #ffffff;
      transition: border-color 0.15s ease, box-shadow 0.15s ease;
    }

    .input-text:focus {
      outline: none;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.14);
    }

    .input-text:disabled {
      background: #f1f5f9;
      color: #94a3b8;
      cursor: not-allowed;
    }

    .input-text.is-valid {
      border-color: #22c55e;
    }

    .input-text.is-invalid {
      border-color: #ef4444;
    }

    .field-hint {
      margin-top: 5px;
      font-size: 13px;
      color: var(--text-subtle);
      min-height: 20px;
    }

    .field-hint.ok {
      color: var(--green);
      font-weight: 600;
    }

    .field-hint.warn {
      color: var(--red);
      font-weight: 600;
    }

    /* 동의 여부 선택 카드 */
    .consent-choice-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 10px;
    }

    .choice-card {
      position: relative;
      display: flex;
      align-items: flex-start;
      gap: 9px;
      padding: 11px 12px;
      border: 1.5px solid var(--border);
      border-radius: var(--radius-md);
      background: var(--surface-soft);
      cursor: pointer;
      transition: all 0.15s ease;
    }

    .choice-card:hover {
      border-color: var(--primary-border);
    }

    .choice-card.selected-yes {
      border-color: var(--green);
      background: #f0fdf4;
    }

    .choice-card.selected-no {
      border-color: #64748b;
      background: #f1f5f9;
    }

    .choice-card input[type="radio"] {
      margin-top: 3px;
      accent-color: var(--primary);
      width: 16px;
      height: 16px;
      flex-shrink: 0;
    }

    .choice-title {
      display: block;
      font-size: 14px;
      font-weight: 700;
      color: var(--text);
    }

    .choice-sub {
      display: block;
      font-size: 12.5px;
      color: var(--text-muted);
      margin-top: 2px;
      line-height: 1.4;
    }

    .form-actions {
      display: flex;
      gap: 10px;
      align-items: center;
      flex-wrap: wrap;
      margin-top: 14px;
    }

    /* 인라인 피드백·오류 복구 박스 (원칙 1 & 9) */
    .inline-feedback {
      display: none;
      margin-top: 12px;
      padding: 12px 14px;
      border-radius: var(--radius-md);
      font-size: 14px;
      line-height: 1.55;
    }

    .inline-feedback.show {
      display: block;
    }

    .inline-feedback.success {
      background: #f0fdf4;
      border: 1px solid var(--green-border);
      color: #14532d;
    }

    .inline-feedback.info {
      background: var(--primary-soft);
      border: 1px solid var(--primary-border);
      color: #1e3a8a;
    }

    .inline-feedback.error {
      background: #fef2f2;
      border: 1px solid var(--red-border);
      color: #7f1d1d;
    }

    .feedback-title {
      font-weight: 800;
      margin-bottom: 3px;
    }

    .feedback-fix {
      margin-top: 6px;
      font-size: 13.5px;
    }

    .feedback-actions {
      margin-top: 8px;
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    /* 등록된 가족 목록 (원칙 6: 회상보다 인식) */
    .divider {
      height: 1px;
      background: var(--border);
      margin: 20px 0 16px;
    }

    .subhead-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 12px;
    }

    .subhead-row h3 {
      margin: 0;
      font-size: 16px;
      color: var(--text);
    }

    .family-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .family-item {
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 15px;
      background: var(--surface-soft);
      transition: all 0.2s ease;
    }

    .family-item.highlight {
      border-color: var(--primary);
      background: var(--primary-soft);
    }

    .family-top {
      display: flex;
      justify-content: space-between;
      align-items: flex-start;
      gap: 10px;
      flex-wrap: wrap;
    }

    .family-name-group {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .family-name {
      font-size: 16.5px;
      font-weight: 800;
      color: var(--text);
    }

    /* 상태 배지 (원칙 4: 일관성과 표준) */
    .badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 3px 10px;
      border-radius: 999px;
      font-size: 12.5px;
      font-weight: 800;
    }

    .badge-consented {
      background: var(--green-soft);
      color: var(--green);
      border: 1px solid var(--green-border);
    }

    .badge-pending {
      background: var(--gray-badge-bg);
      color: var(--gray-badge-text);
      border: 1px solid #cbd5e1;
    }

    .badge-revoked {
      background: var(--red-soft);
      color: var(--red);
      border: 1px solid var(--red-border);
    }

    .badge-hospital {
      background: #dbeafe;
      color: #1e40af;
    }

    .badge-home {
      background: #fef3c7;
      color: #92400e;
    }

    .family-meta {
      margin-top: 6px;
      font-size: 13.5px;
      color: var(--text-muted);
      display: flex;
      flex-wrap: wrap;
      gap: 6px 14px;
    }

    .family-actions {
      margin-top: 10px;
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .inline-panel {
      margin-top: 10px;
      padding: 12px 13px;
      border-radius: var(--radius-sm);
      background: #ffffff;
      border: 1px solid var(--border-strong);
    }

    .inline-panel.danger {
      border-color: var(--red-border);
      background: #fff5f5;
    }

    .inline-panel-title {
      font-size: 13.5px;
      font-weight: 800;
      margin: 0 0 6px;
    }

    .inline-panel p {
      margin: 0 0 10px;
      font-size: 13px;
      color: var(--text-muted);
    }

    /* 2단계: 할머니 택시 호출 큰 버튼 */
    .recipient-preview {
      padding: 11px 14px;
      border-radius: var(--radius-md);
      background: var(--surface-soft);
      border: 1px solid var(--border);
      font-size: 14px;
      margin-bottom: 14px;
      color: var(--text-muted);
    }

    .recipient-preview.ready {
      background: #f0fdf4;
      border-color: var(--green-border);
      color: #14532d;
    }

    .taxi-btn-grid {
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
      margin-top: 10px;
    }

    .taxi-big-btn {
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 20px 14px;
      border-radius: 14px;
      border: 2px solid transparent;
      cursor: pointer;
      font-family: inherit;
      transition: transform 0.12s ease, box-shadow 0.15s ease, background 0.15s ease;
      text-align: center;
    }

    .taxi-big-btn:hover:not(:disabled) {
      transform: translateY(-2px);
      box-shadow: 0 8px 18px rgba(15, 23, 42, 0.12);
    }

    .taxi-big-btn:active:not(:disabled) {
      transform: translateY(0);
    }

    .taxi-big-btn:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }

    .taxi-big-btn.hospital {
      background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
      color: #ffffff;
    }

    .taxi-big-btn.home {
      background: linear-gradient(135deg, #f59e0b 0%, #d97706 100%);
      color: #ffffff;
    }

    .taxi-emoji {
      font-size: 28px;
      line-height: 1;
    }

    .taxi-btn-label {
      font-size: 17px;
      font-weight: 800;
      letter-spacing: -0.01em;
    }

    .taxi-btn-sub {
      font-size: 12.5px;
      opacity: 0.92;
      font-weight: 600;
    }

    /* 3단계: 알림 기록 리스트 */
    .log-list {
      display: flex;
      flex-direction: column;
      gap: 10px;
      max-height: 440px;
      overflow-y: auto;
      padding-right: 2px;
    }

    .log-item {
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 12px 14px;
      background: var(--surface-soft);
    }

    .log-item.newest {
      border-color: var(--primary-border);
      background: #f8fbff;
    }

    .log-top {
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
      margin-bottom: 6px;
    }

    .log-who {
      font-size: 14.5px;
      font-weight: 800;
      color: var(--text);
    }

    .log-time {
      font-size: 12.5px;
      color: var(--text-subtle);
    }

    .log-msg {
      margin: 0;
      font-size: 14px;
      color: var(--text);
      background: #ffffff;
      border: 1px solid var(--border);
      border-radius: var(--radius-sm);
      padding: 9px 11px;
    }

    .log-foot {
      margin-top: 6px;
      font-size: 12.5px;
      color: var(--text-subtle);
      display: flex;
      gap: 12px;
      flex-wrap: wrap;
    }

    .empty-box {
      text-align: center;
      padding: 26px 16px;
      border-radius: var(--radius-md);
      border: 1.5px dashed var(--border-strong);
      background: var(--surface-soft);
      color: var(--text-muted);
      font-size: 14px;
    }

    /* 하단 개인정보 보호 & 연락처 수첩 차단 시연 (원칙 10: 도움말과 문서화) */
    .privacy-card {
      margin-top: 18px;
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius-lg);
      padding: 18px 22px;
      box-shadow: var(--shadow-sm);
    }

    .privacy-grid {
      display: grid;
      grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
      gap: 18px;
      align-items: start;
    }

    details.privacy-details summary {
      cursor: pointer;
      font-size: 16px;
      font-weight: 800;
      color: #0f2957;
      list-style: none;
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 4px 0;
    }

    details.privacy-details summary::-webkit-details-marker {
      display: none;
    }

    .summary-hint {
      font-size: 12.5px;
      font-weight: 600;
      color: var(--primary);
    }

    .rule-list {
      margin: 12px 0 0;
      padding-left: 18px;
      color: var(--text-muted);
      font-size: 14px;
    }

    .rule-list li {
      margin-bottom: 6px;
    }

    .block-test-box {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: var(--radius-md);
      padding: 14px 16px;
    }

    .block-test-title {
      margin: 0 0 6px;
      font-size: 15px;
      font-weight: 800;
      color: #0f172a;
    }

    .block-test-desc {
      margin: 0 0 12px;
      font-size: 13.5px;
      color: var(--text-muted);
    }

    /* 하단 고정 토스트 — 최대 2개만 표시해 상단 현황·체크리스트를 가리지 않음 (원칙 1 & 8) */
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
      border-radius: 12px;
      padding: 11px 15px;
      font-size: 13.5px;
      font-weight: 600;
      box-shadow: 0 12px 28px rgba(15, 23, 42, 0.24);
      border-left: 5px solid #3b82f6;
      animation: toastIn 0.2s ease;
    }

    .toast.success {
      border-left-color: #22c55e;
    }

    .toast.error {
      border-left-color: #ef4444;
    }

    .toast.info {
      border-left-color: #f59e0b;
    }

    @keyframes toastIn {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    @media (max-width: 960px) {
      .main-grid,
      .privacy-grid {
        grid-template-columns: 1fr;
      }
      .checklist {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
      .status-strip {
        grid-template-columns: 1fr;
      }
    }

    @media (max-width: 560px) {
      .page-wrap {
        padding: 12px 12px 44px;
      }
      .checklist,
      .consent-choice-grid,
      .taxi-btn-grid {
        grid-template-columns: 1fr;
      }
      .hero h1 {
        font-size: 20px;
      }
    }
  </style>
</head>
<body>
  <div id="toast-region" class="toast-region" aria-live="polite"></div>

  <div class="page-wrap">
    <!-- 상단 헤더 & 실시간 요약 (원칙 1, 2, 7) -->
    <header class="hero">
      <div class="hero-top">
        <div>
          <div class="hero-title-row">
            <h1>🚕 병원택시 가족 알림 체험관</h1>
            <span class="free-pill">무료 모의 발송 · 실제 문자 안 나감</span>
          </div>
          <p class="hero-subtitle">
            할머니가 병원 택시를 부르면 <strong>미리 동의한 가족에게만</strong> 알림이 가는 흐름을 클릭만으로 쉽게 체험해 보세요.
          </p>
        </div>
        <a href="/docs" class="docs-link-btn" title="개발자·면접관용 API 명세 및 테스트 화면으로 이동">
          ⚙️ 개발자용 API 문서 (/docs) →
        </a>
      </div>

      <div class="status-strip" aria-label="실시간 서버 현황">
        <div class="stat-card">
          <div>
            <div class="stat-label">서버 상태</div>
            <div class="stat-value" id="stat-server">
              <span class="status-dot" id="server-dot"></span><span id="server-text">확인 중...</span>
            </div>
            <div class="stat-sub">로컬 무료 모의 발송 모드</div>
          </div>
        </div>
        <div class="stat-card">
          <div>
            <div class="stat-label">지금 알림 받는 가족</div>
            <div class="stat-value"><span id="stat-consented">0</span>명</div>
            <div class="stat-sub" id="stat-total-families">전체 등록 0명</div>
          </div>
        </div>
        <div class="stat-card">
          <div>
            <div class="stat-label">보낸 가짜 알림</div>
            <div class="stat-value"><span id="stat-logs">0</span>건</div>
            <div class="stat-sub">실제 요금 0원 · 기록만 저장</div>
          </div>
        </div>
      </div>
    </header>

    <!-- 1분 따라 해 보기 4단계 체크리스트 (원칙 1, 7) -->
    <section class="guide-bar" aria-label="1분 따라 해 보기 체크리스트">
      <div class="guide-head">
        <h2 class="guide-title">🧭 1분 따라 해 보기 — 아래 4단계를 순서대로 눌러 보세요</h2>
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

    <!-- 메인 3단계 영역 -->
    <main class="main-grid">
      <!-- 왼쪽 열: 1단계 가족 등록 및 동의 관리 -->
      <section class="card" id="section-family">
        <span class="section-badge">1단계 · 가족 화면</span>
        <h2>가족 등록·동의 관리</h2>
        <p class="card-desc">
          알림을 받고 싶은 가족 본인이 직접 호칭과 번호를 등록합니다. <strong>동의하지 않으면 번호를 저장하지 않아요.</strong>
        </p>

        <!-- 원클릭 예시 채우기 (원칙 5 & 7) -->
        <div class="quick-fill-bar">
          <span class="quick-fill-label">빠른 예시 채우기:</span>
          <button type="button" class="btn btn-chip" id="btn-fill-daughter">
            ✨ 둘째 딸(동의) 넣기
          </button>
          <button type="button" class="btn btn-chip" id="btn-fill-neighbor">
            ✨ 이웃(미동의) 넣기
          </button>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-reset-form">
            입력 초기화
          </button>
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
              class="input-text"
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
            <button type="submit" class="btn btn-primary" id="btn-submit-family">
              가족 등록하기
            </button>
          </div>

          <!-- 버튼 바로 근처 결과/오류 복구 영역 (원칙 1 & 9) -->
          <div id="family-feedback" class="inline-feedback" role="status"></div>
        </form>

        <div class="divider" id="family-list-anchor"></div>

        <div class="subhead-row">
          <h3>등록된 가족 목록 (<span id="family-list-count">0</span>명)</h3>
          <button type="button" class="btn btn-secondary btn-sm" id="btn-refresh-families">
            새로 고침
          </button>
        </div>

        <div id="family-list" class="family-list">
          <div class="empty-box">등록된 가족을 불러오는 중...</div>
        </div>
      </section>

      <!-- 오른쪽 열: 2단계 택시 호출 + 3단계 알림 기록 -->
      <div class="col-stack">
        <section class="card" id="section-taxi">
          <span class="section-badge">2단계 · 할머니 폰 시험</span>
          <h2>할머니 택시 호출 시험</h2>
          <p class="card-desc">
            할머니가 택시 부르기 버튼을 누른 상황을 시험합니다. <strong>현재 알림 받는 중인 가족에게만</strong> 가짜 알림이 기록돼요.
          </p>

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
              <span class="taxi-emoji">🏥</span>
              <span class="taxi-btn-label">병원 갈 때 택시 부르기</span>
              <span class="taxi-btn-sub">동의한 가족에게 가짜 알림 전송</span>
            </button>
            <button type="button" class="taxi-big-btn home" id="btn-call-home">
              <span class="taxi-emoji">🏠</span>
              <span class="taxi-btn-label">집에 올 때 택시 부르기</span>
              <span class="taxi-btn-sub">동의한 가족에게 가짜 알림 전송</span>
            </button>
          </div>

          <!-- 호출 즉시 결과 배너 (원칙 1 & 9) -->
          <div id="notify-feedback" class="inline-feedback" role="status"></div>
        </section>

        <section class="card" id="section-logs">
          <div class="subhead-row" style="margin-bottom: 6px;">
            <div>
              <span class="section-badge">3단계 · 발송 확인</span>
              <h2>보낸 가짜 알림 기록</h2>
            </div>
            <button type="button" class="btn btn-secondary btn-sm" id="btn-refresh-logs">
              새로 고침
            </button>
          </div>
          <p class="card-desc" style="margin-bottom: 14px;">
            가장 최근에 보낸 가짜 알림부터 보입니다. 개인정보 보호를 위해 가운데 4자리는 항상 <code>****</code>로 가려집니다.
          </p>

          <div id="log-list" class="log-list">
            <div class="empty-box">알림 기록을 불러오는 중...</div>
          </div>
        </section>
      </div>
    </main>

    <!-- 하단 도움말 & 연락처 수첩 차단 시연 (원칙 10: 도움말과 문서화) -->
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
          <button type="button" class="btn btn-secondary" id="btn-test-contact-block">
            🛡️ 할머니 폰 연락처 수첩 차단(422) 직접 시험해 보기
          </button>
          <div id="block-test-feedback" class="inline-feedback" role="status"></div>
        </div>
      </div>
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
      };

      const el = {
        toastRegion: document.getElementById('toast-region'),
        serverDot: document.getElementById('server-dot'),
        serverText: document.getElementById('server-text'),
        statConsented: document.getElementById('stat-consented'),
        statTotalFamilies: document.getElementById('stat-total-families'),
        statLogs: document.getElementById('stat-logs'),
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
        return { ok: true, empty: false, msg: '✓ 올바른 휴대폰 번호 형식입니다.' };
      }

      // 이미 동의 중인 가족 번호와 겹치지 않는 다음 가짜 번호 추천 (원칙 5: 오류 예방)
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

      // 서버 오류를 쉬운 말과 다음 행동으로 변환 (원칙 9: 오류 인식·진단·복구)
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
            phoneDesc = `${fam.masked_phone || '010-****-****'} (가운데 자리 가림)`;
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
              <button type="button" class="btn btn-primary btn-sm" data-open-consent="${fam.id}">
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
                    class="input-text"
                    style="max-width:220px; padding:8px 11px; font-size:14px;"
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
              <div class="family-top">
                <div class="family-name-group">
                  <span class="family-name">${escapeHtml(fam.name)}</span>
                  <span class="badge ${badgeClass}">${badgeLabel}</span>
                </div>
                <span class="log-time">${escapeHtml(timeDesc)}</span>
              </div>
              <div class="family-meta">
                <span>📱 ${escapeHtml(phoneDesc)}</span>
              </div>
              <div class="family-actions">${actionButtons}</div>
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
              위에서 <strong>🏥 병원 갈 때 택시 부르기</strong> 버튼을 눌러 보세요!
            </div>
          `;
          return;
        }

        el.logList.innerHTML = state.logs.map((item, idx) => {
          const isHospital = item.direction === 'to_hospital';
          const dirBadge = isHospital
            ? '<span class="badge badge-hospital">🏥 병원 갈 때</span>'
            : '<span class="badge badge-home">🏠 집에 올 때</span>';

          return `
            <article class="log-item ${idx === 0 ? 'newest' : ''}">
              <div class="log-top">
                <div style="display:flex; align-items:center; gap:8px; flex-wrap:wrap;">
                  ${dirBadge}
                  <span class="log-who">${escapeHtml(item.family_name)}</span>
                  <span class="log-time">${escapeHtml(item.masked_phone)}</span>
                </div>
                <span class="log-time">${escapeHtml(formatKstTime(item.sent_at))}</span>
              </div>
              <p class="log-msg">${escapeHtml(item.message)}</p>
              <div class="log-foot">
                <span>📩 가짜 문자 (실제 발송 안 됨)</span>
                <span>기록 번호 #${escapeHtml(item.id)}</span>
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
          el.serverDot.classList.remove('offline');
          el.serverText.textContent = data.status === 'ok' ? '정상 작동 중' : '확인 필요';
        } catch (_) {
          el.serverDot.classList.add('offline');
          el.serverText.textContent = '연결 끊김';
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

      // 1단계: 가족 등록 처리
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

      // 원클릭 복구 버튼 (오류 박스 내부)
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

      // 가족 카드 내부 버튼 (동의 취소 / 다시 켜기 / 확인 / 돌아가기)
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

      // 인라인 재동의 번호 자동 하이픈
      el.familyList.addEventListener('input', (evt) => {
        if (evt.target && evt.target.id && evt.target.id.startsWith('reconsent-phone-')) {
          evt.target.value = formatPhoneDigits(evt.target.value);
        }
      });

      // 2단계: 할머니 택시 호출 시험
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

      // 10원칙: 할머니 폰 연락처 수첩 차단(422) 원클릭 시험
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

      // 원클릭 예시 채우기 & 초기화 (원칙 3, 5, 7)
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

      // 입력 실시간 포맷 & 안내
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

      // 체크리스트 클릭 시 해당 섹션으로 부드럽게 이동
      document.querySelectorAll('[data-scroll-target]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const targetId = btn.getAttribute('data-scroll-target');
          const target = targetId ? document.getElementById(targetId) : null;
          if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }
        });
      });

      // 초기 로드
      syncConsentUi();
      fetchHealth();
      refreshAll();
    })();
  </script>
</body>
</html>
"""
