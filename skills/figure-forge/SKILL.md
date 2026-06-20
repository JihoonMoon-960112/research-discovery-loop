---
name: figure-forge
description: "출판용 그림을 Generate→critic 채점(0-10)→Refine 루프로 다듬어 편집가능한 SVG(+PNG)로 산출하는 스킬. AutoFigure(ICLR 2026)식 dual-agent 반복 정제를 데이터 플롯과 개념 도식 둘 다에 적용한다. figure 생성, 그림 다듬기, publication-ready figure, SVG 도식, 그림 critic 루프, 논문 그림 반복 개선 요청 시 반드시 사용. bioinformatics-analyst(생성)+figure-critic(평가)이 참조."
---

# Figure Forge — 그림 생성·정제 루프

그림을 한 번에 그리고 끝내지 않는다. **생성 → 채점 → 보정**을 임계 점수까지 반복한다. 출처: [AutoFigure (ICLR 2026)](https://github.com/ResearAI/AutoFigure) — Generation+Evaluation dual-agent + iterative refine, SVG/mxGraph 편집가능 출력.

## 핵심 루프 (Generate → Critic → Refine)

```
1. Generate  — 데이터 플롯(matplotlib/R/tidyplots) 또는 개념 도식(SVG)을 생성
2. Critic    — figure-critic이 0-10 채점 + 좌표별 보완점 (생성자와 분리!)
3. Refine    — 보완점 반영해 재생성
   → 점수 ≥ 8/10 또는 max 3회까지 반복
```
**왜 분리하나:** 그림 만든 에이전트가 자기 그림을 평가하면 mediocre여도 통과시킨다. 생성(bioinformatics-analyst)과 평가(figure-critic)를 물리적으로 분리하는 것이 품질 레버.

**verification-grounding (Fable5):** critic은 **코드/SVG 소스가 아니라 실제 렌더된 PNG를 직접 본다**(이미지 Read). 정적 점검은 "well-formed"만 — well-formed ≠ correct. 1회 clean 관측이면 종료(무결 산출물 반복 렌더 금지). 렌더러가 없으면 "관측 미완"을 한계로 명시. 상세: research-discovery-loop `references/fable5_thinking.md` §5.

## 두 종류

| 종류 | 생성 방식 | 예 |
|------|----------|-----|
| **데이터 플롯** | 코드(matplotlib/seaborn.objects/R tidyplots·ggpubr) → PNG, 가능하면 SVG | dose-response, SuperPlot, heatmap, volcano |
| **개념 도식** | SVG 직접 생성(편집가능) 또는 draw.io mxGraph XML | 파이프라인·메커니즘·모델 도식 |

데이터 플롯의 시각 표준(tidyplots·ggsci·SuperPlots·대조군 좌측)은 `experiment-design/references/modern_plotting.md`를 따른다. figure-forge는 그 위에 **critic 루프**를 얹는다.

## 채점 Rubric (figure-critic 사용, 각 0-점)

| 차원 | 만점 | 감점 트리거 |
|------|:---:|-----------|
| 메시지 명확성 | 2 | 한눈에 결론이 안 보임 |
| 축·라벨·단위 | 1.5 | 단위·n·스케일 누락, 잘못된 축 |
| 색·접근성 | 1.5 | 색맹 비친화, 의미 없는 색남발 |
| **데이터 정직성** | 2 | SuperPlot 미적용·pseudoreplication·cherry-picked 범위 (치명) |
| 통계 주석 | 1 | 유의성·CI·검정·n 표기 없음 |
| 레이아웃 | 1 | 정렬·여백·겹침 문제 |
| 저널 규격 | 1 | 저해상도·비벡터·폰트 미임베드 |

**임계 8/10.** 데이터 정직성(SuperPlot/복제구조)은 reviewer-rigor 공격점과 동일 — 최우선.

## 산출물

- `_workspace/research_loop/06_analysis/figures/{name}.svg` (편집가능) + `.png`
- `_workspace/research_loop/06_analysis/figure_review_{n}.md` (차수별 채점)
- 최종: 통과 점수 + 반복 횟수 기록

## 출력 형식 가이드

- **편집가능 우선:** 도식은 SVG로(텍스트·좌표 수정 가능). draw.io 호환이 필요하면 mxGraph XML.
- 데이터 플롯은 matplotlib `savefig(..., format="svg")` 또는 R `ggsave(".svg")`로 벡터 출력. 래스터가 불가피하면 dpi≥300.
- 폰트는 시스템 가용 폰트로(SVG에 임베드 안 되면 PowerPoint/브라우저 치환됨 명시).

## 연결

- 생성 = `bioinformatics-analyst`(데이터) / 도식 = `paper-banana` 또는 직접 SVG.
- 평가 = `figure-critic`(분리된 critic).
- research-discovery-loop Phase 6에서 이 루프를 돌려 통과한 그림만 보고서·PPT에 삽입한다.

## 참고

- AutoFigure 구조: generator·judge·extractor·enhancer (paper→figure 추출 + 미화 후처리). 우리는 generator=분석가, judge=figure-critic로 매핑.
- 텍스트/논문에서 도식 자동 추출이 필요하면 PDF/MD의 methodology를 입력으로 받아 SVG 도식 초안 생성 후 critic 루프.
