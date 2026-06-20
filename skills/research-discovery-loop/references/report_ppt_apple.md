# Report PPT — Apple DESIGN.md 스타일 요약 덱

연구 발견 루프 REPORT.md를 깔끔한 요약 PPT로 정리할 때의 디자인 스펙. [getdesign.md](https://getdesign.md)의 [Apple DESIGN.md](https://github.com/VoltAgent/awesome-design-md/blob/main/design-md/apple/DESIGN.md) 토큰을 따른다. **로고는 생성하지 않고 텍스트 placeholder `[LOGO]`로 표시**(사용자가 직접 이미지 삽입).

## 미감 원칙 (Apple)
사진 우선·미술관 갤러리. edge-to-edge 타일이 밝은/어두운 캔버스를 번갈아. SF Pro 헤드라인 + 음수 자간. **단 하나의 강조색 Action Blue**. 장식 그라디언트·chrome 그림자 없음, 여백이 말하게 한다.

## 토큰

**색**
| 역할 | HEX |
|------|-----|
| accent (Action Blue) | `#0066cc` (focus `#0071e3`) |
| accent on dark | `#2997ff` |
| ink (본문/제목) | `#1d1d1f` |
| ink muted | `#7a7a7a` |
| canvas (밝은) | `#ffffff` |
| canvas parchment | `#f5f5f7` |
| surface dark tile | `#1d1d1f` / `#000000` |
| body on dark | `#ffffff` |
| hairline (구분선) | `#e0e0e0` |

**타이포** (SF Pro Display/Text — 미설치 시 PowerPoint가 system-ui로 치환; fallback Helvetica Neue/Arial)
| 스타일 | px | weight | 자간 |
|--------|----|--------|------|
| hero-display | 56 | 600 | -0.28 |
| display-lg | 40 | 600 | 0 |
| display-md | 34 | 600 | -0.37 |
| lead | 28 | 400 | +0.20 |
| tagline | 21 | 600 | +0.23 |
| body-strong | 17 | 600 | -0.37 |
| body | 17 | 400 | -0.37 |
| caption | 14 | 400 | -0.22 |

**간격** xxs4 · xs8 · sm12 · md17 · lg24 · xl32 · xxl48 · **section80** (슬라이드 여백은 넉넉히, section 단위)
**모서리** sm8 · md11 · lg18 · pill9999 (버튼=pill, 카드=lg)

## 슬라이드 맵 (REPORT.md → 덱)
16:9. 각 슬라이드 좌상단에 `[LOGO]` 텍스트 placeholder.

| # | 슬라이드 | 캔버스 | 내용 |
|---|---------|--------|------|
| 1 | **Title** | parchment | 연구 목적(hero-display) + 한 줄 부제(lead, muted) + `[LOGO]` |
| 2 | **연구 흐름** | white | seminal→frontier 타임라인, 주요 그룹 (caption 인용수) |
| 3 | **Gap & 데이터** | dark tile | 우선순위 gap(accent on dark) + 사용 가능 데이터셋 |
| 4 | **가설** | white | 채택 가설(display-md) + 경쟁가설 H1/H2 + 반증조건 |
| 5 | **대가 검증** | parchment | 식별 전문가 + 판정(통과/조건부) |
| 6 | **검증 실험** | white | 1차 readout + 경로(in silico→bench) + n/검정력 |
| 7 | **통계 & 그림** | dark tile | 분석 계획 + 대표 figure(있으면 삽입) |
| 8 | **레퍼런스 검증** | white | N건 중 VERIFIED/제거 요약 (신뢰 신호) |
| 9 | **한계 · 다음 사이클** | parchment | 한계 + loop-back 제안 |

밝은/어두운 슬라이드를 번갈아 배치(Apple 교차 리듬). 한 슬라이드 = 한 메시지, bullet ≤5, 여백 우선.

## 생성 방법
**기본: `anthropic-skills:pptx`(Claude 공식 pptx 스킬)로 생성** — Claude가 직접 디자인·레이아웃·이미지 삽입. 아래 슬라이드 맵·로고 규칙·Apple 토큰을 *디자인 지침*으로 전달한다.
1. REPORT_final 핵심을 슬라이드 맵으로 정리(아래 9슬라이드)
2. `anthropic-skills:pptx` 호출 → `_workspace/research_loop/REPORT_summary.pptx`
3. figure는 figure-forge 통과본(SVG/PNG) 삽입
4. **로고는 절대 생성하지 않는다.** 각 슬라이드 `[LOGO]` 자리만 남기고 사용자가 교체

**폴백(오프라인·결정적 빌드):** `_ppt_slides.json` 추출 후 `python3 scripts/build_report_ppt.py _ppt_slides.json out.pptx`(Apple 토큰, python-pptx). Claude pptx 스킬을 못 쓸 때만.

## 원칙
- 강조색은 **Action Blue 하나만**. 색으로 장식하지 말 것.
- 정보 밀도보다 **여백·대비**. 한 슬라이드 한 주장.
- figure는 modern_plotting(ggsci 색)으로 만든 것을 그대로 삽입 — 덱 색과 충돌 안 함.
