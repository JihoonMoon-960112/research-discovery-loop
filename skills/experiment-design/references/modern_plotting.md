# Modern Plotting — ggplot2 이후 생명과학 그림 라이브러리 (2020~2025)

생명과학 실험데이터 그림은 ggplot2(2007) 이후 "publication-ready + 통계주석 + 복제구조 표현"을 코드 최소화로 달성하는 방향으로 진화했다. bioinformatics-analyst가 그림 코드를 생성할 때 이 카탈로그에서 목적에 맞는 도구를 선택한다.

## R 생태계

| 패키지 | 무엇 | 언제 쓰나 | 출시/근거 |
|--------|------|----------|----------|
| **tidyplots** | ggplot2와 다른 **새 grammar**(`add_*`/`remove_*`/`adjust_*` 파이프 verb). 50+ add 함수, 코드량 ↓↓, 생명과학 전용 설계 | 1순위 권장 — bar/point/box/violin + mean±SD/SEM + 통계 + 개별점을 몇 줄로. raw data + 통계 동시 표현 | Engler 2025 *iMeta*; bioRxiv 2024 |
| **ggpubr** | ggplot2 위 publication 테마 + `stat_compare_means()` p-value 주석 | 그룹 비교 + 유의성 막대를 ggplot 문법 유지하며 | 성숙·표준 |
| **ggstatsplot** | 통계검정 결과(효과크기·CI·p)를 **그림 안에** 자동 삽입 | 검정 결과를 그림 하나로 투명하게 보고 | 행동·생명과학 |
| **rstatix** | 파이프 친화 통계(t/anova/wilcox + 보정) → ggpubr 주석 입력 | 검정→주석 연결 | — |
| **ggprism** | GraphPad **Prism** 외형 테마/팔레트 | Prism 익숙한 wet-lab 리뷰어 눈높이 | — |
| **ggsci** | 저널 색팔레트(`npg`=Nature, `aaas`=Science, `lancet`, `nejm`, `jco`) | 저널 제출 색 일관성 | — |
| **ggbeeswarm** | 점 겹침 회피(벌떼 분포) | n 작은 실험의 개별점 표시(필수) | — |
| **ggrepel** | 라벨 겹침 자동 회피 | 유전자/샘플 라벨 | — |
| **patchwork** | 멀티패널 조합(`p1 + p2 / p3`) + 절대 크기 | Figure 패널 레이아웃 | — |
| **ggrastr** | 점 많은 레이어 래스터화(벡터 용량↓) | scatter 수만점 PDF | — |
| **ComplexHeatmap** | 다중주석 히트맵 | omics 히트맵 | Gu 2016 |

### SuperPlots (★ rigor 필수)
**Lord et al. 2020 *JCB* "SuperPlots: Communicating reproducibility and variability in cell biology."** 기술반복을 생물반복처럼 그려 **pseudoreplication**으로 p값을 부풀리는 실수를 막는다. 복제(실험일/배치)별로 색·모양을 분리하고, 복제 평균에 통계를 적용한다. reviewer-rigor가 정확히 이 지점을 공격하므로, 생물반복이 있는 실험은 SuperPlot 스타일을 기본으로 한다. tidyplots/ggpubr + `ggbeeswarm`으로 구현.

## Python 생태계

| 패키지 | 무엇 | 언제 쓰나 |
|--------|------|----------|
| **seaborn.objects** (`import seaborn.objects as so`) | seaborn 0.12+(2022) **grammar-of-graphics** 새 API. `so.Plot().add()` 레이어 구성 | ggplot 스타일을 Python에서, 통계 레이어 조합 |
| **statannotations** | seaborn 플롯에 검정 자동 수행 + 유의성 주석(`Annotator`) | seaborn 막대/박스에 p-value 막대 (2025 active) |
| **plotnine** | ggplot2 문법 그대로 Python 이식 | R 문법 선호 + Python 파이프라인 |
| **PyComplexHeatmap** | ComplexHeatmap의 Python판 | omics 히트맵 |
| **lets-plot** | grammar-of-graphics, 인터랙티브 | 노트북 탐색 |

## 선택 가이드 (bioinformatics-analyst용)

1. **wet-lab 실험 그래프(bar/box + n작음 + 유의성)**: R이면 **tidyplots**(1순위) 또는 ggpubr+ggbeeswarm+ggsci; 복제구조 있으면 **SuperPlot**. Python이면 seaborn.objects + statannotations.
2. **FACS/luciferase scaled-value 막대**: 기존 `facs-graph` 스킬 우선(이미 Nature 스타일·대조군 좌측·유의성 내장).
3. **omics(히트맵/볼케이노/PCA)**: `bioinformatics-analysis` 스킬 + ComplexHeatmap/seaborn.
4. **개념 도식**: `paper-banana`.
5. 색은 **ggsci 저널 팔레트**로 통일, 멀티패널은 **patchwork**.

핵심 원칙: 코드 최소(tidyplots) + 통계 투명(ggstatsplot/statannotations) + 복제구조 정직(SuperPlots) + 저널 색(ggsci). 그림은 reviewer-rigor 검토를 전제로 생성한다.
