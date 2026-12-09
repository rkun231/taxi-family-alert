"""한글화된 `/docs` (Swagger UI) 화면 생성기.

새 패키지를 설치하지 않고 FastAPI 기본 Swagger UI CDN(swagger-ui-dist@5)을 그대로 쓰면서,
화면의 영어 단추·제목·안내 문구를 작은 스크립트와 스타일로 쉬운 한국어로 바꾼다.
"""

from __future__ import annotations

import json

SWAGGER_JS_URL = "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js"
SWAGGER_CSS_URL = "https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css"
SWAGGER_FAVICON_URL = "https://fastapi.tiangolo.com/img/favicon.png"


def render_korean_swagger_ui_html(
    *,
    openapi_url: str,
    title: str,
) -> str:
    """사용자가 영어 없이 읽고 눌러 볼 수 있는 한글 `/docs` HTML을 만든다."""
    safe_openapi_url = json.dumps(openapi_url, ensure_ascii=False)
    safe_title = (
        title.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )

    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link type="text/css" rel="stylesheet" href="{SWAGGER_CSS_URL}">
  <link rel="shortcut icon" href="{SWAGGER_FAVICON_URL}">
  <title>{safe_title}</title>
  <style>
    body {{
      margin: 0;
      background: #fafafa;
      font-family: "Malgun Gothic", "맑은 고딕", "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
    }}
    .ko-guide-wrap {{
      max-width: 1460px;
      margin: 16px auto 0;
      padding: 0 20px;
      box-sizing: border-box;
    }}
    .ko-easy-banner {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      background: #1d4ed8;
      color: #ffffff;
      border-radius: 10px;
      padding: 14px 18px;
      margin-bottom: 12px;
      box-shadow: 0 4px 12px rgba(29, 78, 216, 0.18);
    }}
    .ko-easy-banner-text {{
      margin: 0;
      font-size: 15px;
      font-weight: 700;
      line-height: 1.45;
    }}
    .ko-easy-banner-sub {{
      display: block;
      font-size: 13px;
      font-weight: 400;
      opacity: 0.92;
      margin-top: 2px;
    }}
    .ko-easy-ui-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 10px 16px;
      border-radius: 8px;
      background: #ffffff;
      color: #1d4ed8;
      text-decoration: none;
      font-size: 14px;
      font-weight: 800;
      white-space: nowrap;
      box-shadow: 0 2px 6px rgba(15, 23, 42, 0.14);
    }}
    .ko-easy-ui-btn:hover {{
      background: #eff6ff;
      color: #1e3a8a;
    }}
    .ko-guide-box {{
      background: #f0f7ff;
      border: 1px solid #b6d4fe;
      border-radius: 10px;
      padding: 16px 20px;
      color: #1e293b;
      line-height: 1.65;
      font-size: 14px;
    }}
    .ko-guide-title {{
      margin: 0 0 8px;
      font-size: 16px;
      font-weight: 700;
      color: #0b4a9f;
    }}
    .ko-guide-steps {{
      margin: 0;
      padding-left: 20px;
    }}
    .ko-guide-steps li {{
      margin-bottom: 4px;
    }}
    .ko-guide-note {{
      margin: 10px 0 0;
      padding-top: 8px;
      border-top: 1px dashed #b6d4fe;
      font-size: 13px;
      color: #334155;
    }}
    .ko-badge {{
      display: inline-block;
      padding: 1px 6px;
      border-radius: 4px;
      background: #ffffff;
      border: 1px solid #93c5fd;
      font-weight: 600;
      color: #1d4ed8;
      font-size: 12px;
    }}
    .swagger-ui,
    .swagger-ui .info .title,
    .swagger-ui .opblock-tag,
    .swagger-ui .opblock .opblock-summary-description,
    .swagger-ui .btn,
    .swagger-ui table thead tr th,
    .swagger-ui .markdown p,
    .swagger-ui .renderedMarkdown p {{
      font-family: "Malgun Gothic", "맑은 고딕", "Apple SD Gothic Neo", "Noto Sans KR", sans-serif;
    }}
    .swagger-ui .opblock .opblock-summary-method {{
      min-width: 118px;
      font-size: 13px;
      white-space: nowrap;
    }}
    .swagger-ui .parameter__name.required:after {{
      content: "필수" !important;
      font-size: 11px !important;
    }}
    .swagger-ui .opblock-description-wrapper p,
    .swagger-ui .opblock-external-docs-wrapper p {{
      font-size: 14px;
      line-height: 1.65;
    }}
  </style>
</head>
<body>
  <div class="ko-guide-wrap">
    <div class="ko-easy-banner">
      <p class="ko-easy-banner-text">
        개발자용 화면이 어렵다면 쉬운 체험 화면을 써 보세요!
        <span class="ko-easy-banner-sub">JSON이나 가족 번호(ID)를 몰라도 버튼 클릭만으로 가족 등록·택시 호출·동의 취소를 10초 만에 체험할 수 있습니다.</span>
      </p>
      <a href="/" class="ko-easy-ui-btn">🚕 쉬운 체험 화면 열기 (/ · http://127.0.0.1:8000/) →</a>
    </div>
    <div class="ko-guide-box">
      <p class="ko-guide-title">처음 눌러 보시나요? 아래 순서대로 따라 해 보세요</p>
      <ol class="ko-guide-steps">
        <li>아래에서 <strong>가족 등록하기</strong> 칸을 눌러 펼친 뒤, <span class="ko-badge">직접 해 보기</span> → <span class="ko-badge">실행</span>을 누르세요. (가짜 번호 본보기가 이미 들어 있어 바로 누르면 됩니다.)</li>
        <li><strong>택시 호출 알림 보내기</strong> 칸에서 <span class="ko-badge">직접 해 보기</span> → <span class="ko-badge">실행</span>을 누르면, 동의한 가족에게 가짜 알림이 기록됩니다.</li>
        <li><strong>보낸 알림 기록 보기</strong> 칸을 눌러 방금 보낸 알림 기록을 확인할 수 있습니다.</li>
        <li><strong>알림 동의 취소 (번호 바로 지우기)</strong> 칸에서 가족 번호(<code>1</code>)로 실행하면 저장된 번호가 바로 지워지고, 그 뒤로는 알림이 가지 않습니다.</li>
      </ol>
      <p class="ko-guide-note">
        ※ 무료 시험용 서버이므로 <strong>실제 문자는 나가지 않습니다.</strong>
        영어 주소(<code>/families</code>, <code>/notify</code>)와 칸 이름(<code>name</code>, <code>phone</code>, <code>consent</code>, <code>direction</code>)은 나중에 할머니 앱과 연결하기 위해 그대로 두었습니다.
        (<code>to_hospital</code> = 병원 갈 때, <code>to_home</code> = 집에 올 때, <code>true</code> = 예/동의, <code>false</code> = 아니오/미동의)
      </p>
    </div>
  </div>

  <div id="swagger-ui"></div>

  <script src="{SWAGGER_JS_URL}"></script>
  <script>
    const ui = SwaggerUIBundle({{
      url: {safe_openapi_url},
      dom_id: '#swagger-ui',
      layout: 'BaseLayout',
      deepLinking: true,
      showExtensions: false,
      showCommonExtensions: false,
      docExpansion: 'list',
      defaultModelsExpandDepth: 0,
      defaultModelExpandDepth: 2,
      displayRequestDuration: true,
      presets: [
        SwaggerUIBundle.presets.apis,
        SwaggerUIBundle.SwaggerUIStandalonePreset
      ]
    }});

    (function installKoreanTranslator() {{
      const EXACT_MAP = new Map([
        ['Try it out', '직접 해 보기'],
        ['Cancel', '취소'],
        ['Execute', '실행'],
        ['Clear', '결과 지우기'],
        ['Reset', '처음 값으로'],
        ['Copy', '복사'],
        ['Copied', '복사됨'],
        ['Download', '파일로 저장'],
        ['Expand all', '모두 펼치기'],
        ['Collapse all', '모두 접기'],
        ['Parameters', '입력 항목'],
        ['No parameters', '따로 넣을 항목이 없습니다.'],
        ['Request body', '보낼 내용'],
        ['Responses', '서버 응답 안내'],
        ['Server response', '실제 서버 응답'],
        ['Response body', '응답 내용 (JSON)'],
        ['Response headers', '응답 머리글'],
        ['Request URL', '요청한 주소'],
        ['Request duration', '걸린 시간'],
        ['Curl', '명령어 (Curl)'],
        ['Example Value', '본보기 값'],
        ['Edit Value', '값 고치기'],
        ['Schema', '칸 설명'],
        ['Schemas', '주고받는 데이터 설명'],
        ['Models', '주고받는 데이터 설명'],
        ['Code', '결과 번호'],
        ['Details', '자세한 내용'],
        ['Description', '설명'],
        ['Name', '항목 이름'],
        ['Links', '연결'],
        ['No links', '없음'],
        ['Media type', '데이터 형식'],
        ['Examples', '본보기 고르기'],
        ['Examples:', '본보기 고르기:'],
        ['Example Description', '본보기 설명'],
        ['Example', '본보기'],
        ['Controls Accept header.', '응답 형식을 고릅니다.'],
        ['Servers', '서버 주소'],
        ['Loading...', '화면을 불러오는 중...'],
        ['Undocumented', '참고 응답'],
        ['required', '필수'],
        ['* required', '* 필수'],
        ['(path)', '(주소 안에 들어감)'],
        ['(query)', '(주소 뒤에 붙음)'],
        ['(header)', '(머리글)'],
        ['(cookie)', '(쿠키)'],
        ['Available values', '넣을 수 있는 값'],
        ['Available values :', '넣을 수 있는 값 :'],
        ['Default value', '기본값'],
        ['Default value :', '기본값 :'],
        ['Example :', '본보기 :'],
        ['OAS 3.1', 'API 규격 3.1'],
        ['OAS 3.0', 'API 규격 3.0'],
        ['Please correct the following validation errors and try again.', '입력한 내용에 빠지거나 잘못된 곳이 있습니다. 아래 안내를 확인한 뒤 다시 눌러 주세요.'],
        ['Required field is not provided', '꼭 넣어야 하는 칸이 비어 있습니다.'],
        ['Value must be an integer', '숫자만 넣어 주세요.'],
        ['Value must be a number', '숫자만 넣어 주세요.'],
        ['Failed to fetch.', '서버에 연결하지 못했습니다. 서버가 켜져 있는지 확인해 주세요.']
      ]);

      const METHOD_MAP = new Map([
        ['GET', '조회 (GET)'],
        ['POST', '보내기 (POST)'],
        ['PUT', '수정 (PUT)'],
        ['DELETE', '삭제 (DELETE)'],
        ['PATCH', '일부 수정 (PATCH)']
      ]);

      const TYPE_MAP = new Map([
        ['integer', '숫자'],
        ['number', '숫자'],
        ['string', '글자'],
        ['boolean', '참/거짓(true/false)'],
        ['object', '묶음'],
        ['array', '목록'],
        ['null', '비어 있음(null)']
      ]);

      const PLACEHOLDER_MAP = new Map([
        ['family_id', '가족 번호 숫자 (예: 1)'],
        ['limit', '보여 줄 개수 (기본 50)']
      ]);

      const SKIP_TAGS = new Set(['SCRIPT', 'STYLE', 'TEXTAREA', 'INPUT', 'PRE', 'CODE']);
      const SKIP_SELECTOR = [
        '.microlight',
        '.highlight-code pre',
        '.highlight-code code',
        '.curl-command pre',
        '.curl-command code',
        '.request-url pre',
        '.opblock-summary-path',
        '.opblock-summary-path__deprecated',
        '.prop-name',
        '.response-col_links pre',
        '.renderedMarkdown code'
      ].join(',');

      function translatePattern(text) {{
        let out = text;

        out = out.replace(/^For '([^']+)':\s*/, "'$1' 칸: ");
        out = out.replace(/^Value must be greater than or equal to (\d+)$/, '$1 이상의 숫자를 넣어 주세요.');
        out = out.replace(/^Value must be less than or equal to (\d+)$/, '$1 이하의 숫자를 넣어 주세요.');
        out = out.replace(/^Error:\s*response status is (\d+)$/, '오류: 서버가 $1번 오류를 돌려주었습니다.');
        out = out.replace(/^Error:\s*Unprocessable Entity$/i, '오류: 입력한 값을 다시 확인해 주세요 (422)');
        out = out.replace(/^Error:\s*Not Found$/i, '오류: 요청한 대상을 찾을 수 없습니다 (404)');
        out = out.replace(/^Error:\s*Conflict$/i, '오류: 이미 등록된 정보와 겹칩니다 (409)');
        out = out.replace(/^Error:\s*Bad Request$/i, '오류: 잘못된 요청입니다 (400)');
        out = out.replace(/^Error:\s*Internal Server Error$/i, '오류: 서버 안에서 오류가 났습니다 (500)');
        out = out.replace(/^minimum:\s*(\d+)$/i, '최솟값: $1');
        out = out.replace(/^maximum:\s*(\d+)$/i, '최댓값: $1');
        out = out.replace(/^minLength:\s*(\d+)$/i, '최소 글자 수: $1');
        out = out.replace(/^maxLength:\s*(\d+)$/i, '최대 글자 수: $1');
        out = out.replace(/^default:\s*(.+)$/i, '기본값: $1');
        out = out.replace(/^example:\s*(.+)$/i, '본보기: $1');
        out = out.replace(/^nullable:\s*true$/i, '비어 있을 수 있음');
        out = out.replace(/^additionalProperties:\s*false$/i, '정해진 칸 외 다른 항목 입력 금지');
        out = out.replace(/^Enum:\s*/i, '넣을 수 있는 값: ');
        out = out.replace(/^Array\s*\[\s*(\d+)\s*\]$/i, '목록 ($1개)');
        out = out.replace(/^(\d+)\s*ms$/, '$1 밀리초');

        return out;
      }}

      function shouldSkipElement(el) {{
        if (!el) return true;
        if (SKIP_TAGS.has(el.tagName)) return true;
        if (el.closest && el.closest(SKIP_SELECTOR)) return true;
        return false;
      }}

      function translateDom(root) {{
        if (!root) return;

        // 1) HTTP 메서드 배지, 버전 스탬프, Accept 안내 문구 번역
        root.querySelectorAll('.opblock-summary-method').forEach((el) => {{
          const raw = (el.textContent || '').trim();
          if (METHOD_MAP.has(raw)) {{
            el.textContent = METHOD_MAP.get(raw);
          }}
        }});

        root.querySelectorAll('.info .title small.version-stamp pre').forEach((el) => {{
          const raw = (el.textContent || '').trim();
          if (EXACT_MAP.has(raw)) {{
            el.textContent = EXACT_MAP.get(raw);
          }}
        }});

        root.querySelectorAll('.response-control-media-type__accept-message').forEach((el) => {{
          if ((el.textContent || '').includes('Accept')) {{
            el.textContent = '응답 형식을 고릅니다.';
          }}
        }});

        // 2) 파라미터/스키마 자료형 번역
        root.querySelectorAll('.parameter__type, .prop-type').forEach((el) => {{
          const raw = (el.textContent || '').trim();
          if (TYPE_MAP.has(raw)) {{
            el.textContent = TYPE_MAP.get(raw);
          }}
        }});

        // 3) 입력 상자 안내 문구(placeholder) 번역
        root.querySelectorAll('input[placeholder]').forEach((input) => {{
          const ph = input.getAttribute('placeholder');
          if (ph && PLACEHOLDER_MAP.has(ph)) {{
            input.setAttribute('placeholder', PLACEHOLDER_MAP.get(ph));
          }}
        }});

        // 4) 일반 텍스트 노드 번역 (JSON 코드·주소·칸 이름은 건드리지 않음)
        const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
        let node;
        while ((node = walker.nextNode())) {{
          const parent = node.parentElement;
          if (!parent || shouldSkipElement(parent)) continue;

          // 파라미터 이름 자체(family_id, limit 등)는 유지하되 'Request body' 제목은 번역
          const raw = node.nodeValue;
          if (!raw) continue;
          const trimmed = raw.trim();
          if (!trimmed) continue;

          if (parent.classList && parent.classList.contains('parameter__name') && trimmed !== 'Request body') {{
            continue;
          }}

          let replaced = null;
          if (EXACT_MAP.has(trimmed)) {{
            replaced = EXACT_MAP.get(trimmed);
          }} else {{
            const patterned = translatePattern(trimmed);
            if (patterned !== trimmed) {{
              replaced = patterned;
            }}
          }}

          if (replaced !== null && replaced !== trimmed) {{
            const lead = raw.slice(0, raw.indexOf(trimmed));
            const tail = raw.slice(raw.indexOf(trimmed) + trimmed.length);
            node.nodeValue = lead + replaced + tail;
          }}
        }}
      }}

      let scheduled = false;
      function scheduleTranslate() {{
        if (scheduled) return;
        scheduled = true;
        requestAnimationFrame(() => {{
          scheduled = false;
          const target = document.getElementById('swagger-ui');
          if (target) {{
            observer.disconnect();
            try {{
              translateDom(target);
            }} finally {{
              observer.observe(target, {{
                childList: true,
                subtree: true,
                characterData: true
              }});
            }}
          }}
        }});
      }}

      const observer = new MutationObserver(scheduleTranslate);
      const container = document.getElementById('swagger-ui');
      if (container) {{
        observer.observe(container, {{
          childList: true,
          subtree: true,
          characterData: true
        }});
      }}

      window.addEventListener('load', () => {{
        scheduleTranslate();
        setTimeout(scheduleTranslate, 400);
        setTimeout(scheduleTranslate, 1200);
      }});
    }})();
  </script>
</body>
</html>
"""
