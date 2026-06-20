---
name: experiment-design
description: "채택 가설을 가장 빠르게 검증하는 최소 실험을 정확한 readout과 함께 설계하고, 검정력 기반 표본 수 산정과 통계 분석 계획을 수립하는 스킬. in silico(공개 데이터 재분석) → bench 순 최단 경로, 1차 readout 정밀 정의, 대조군/교란 설계, n수 산정을 다룬다. 실험 설계, readout 정의, killer experiment, 검정력 산정, 최소 실험, 검증 실험 요청 시 반드시 사용. experiment-designer 에이전트가 참조."
---

# Experiment Design — 최단 검증 실험 & Readout 설계

가설을 가장 빠르고 결정적으로 확인하는 실험을 설계하는 방법론. 핵심: **discriminating power(경쟁가설을 가르는 능력) × speed**.

## 1. 최단 경로 우선순위

가설 검증 경로를 turnaround 순으로 배치하고 신호를 가장 빨리 주는 것을 1차로 택한다:

| 단계 | 방법 | turnaround | 조건 |
|------|------|-----------|------|
| **A. in silico** | 공개 데이터 재분석(GEO/SRA/TCGA/GTEx 등) | 수일 | gap-hunter가 적합 데이터셋 확인했을 때 — **항상 먼저 검토** |
| **B. 기존 자원 bench** | 보유 세포주/시약/항체로 가능한 assay | 수주 | in silico로 불충분하거나 인과 검증 필요 |
| **C. 신규 자원** | 신규 cell line/animal/reagent 제작 | 수개월 | A/B 불가 시만 |

in silico로 가설을 구별할 수 있으면 bench보다 우선. 데이터 accession을 명시한다.

**재사용 템플릿(AI-Scientist식):** 매번 처음부터 설계하지 말고, 가설 유형을 판정해 `references/experiment_templates.md`의 scaffold(T0 in silico 재분석 / T1 knockdown / T2 overexpression / T3 perturbation→표현형 / T4 binding / T5 코호트 연관 / T6 dose-response)를 골라 슬롯만 채운다. 각 템플릿은 1차 readout·대조군·n·통계·그림을 이미 포함. T0가 항상 최단이므로 먼저 검토.

## 2. 1차 Readout 정밀 정의

readout은 모호함 없이 정의한다. 필수 항목:
- **무엇을:** 측정 대상(분자종/표현형/비율). 예: %spliced-in(PSI), MFI, RLuc/FLuc ratio, viability
- **어떻게:** assay(RT-qPCR, RNA-seq, flow cytometry, luciferase, Western, imaging)
- **단위 & 정량성:** 절대/상대, 연속/범주
- **시점:** 측정 타이밍(동역학 고려 — 너무 이르거나 늦으면 신호 소실)
- **기준선:** positive/negative control 값, threshold
- **discriminating 기준:** H1이 참이면 readout=X, H2가 참이면 =Y, H0이면 =Z를 사전 명시

1차 readout은 **1개**로 고정(p-hacking 방지). 나머지는 secondary.

## 3. 대조군 · 교란 설계 (reviewer-rigor 선제 방어)

- 양성/음성 대조, vehicle(DMSO 등), isogenic/paired 비교
- batch 설계(무작위 배치, batch를 조건과 교락시키지 않음), blinding
- 기술 반복(technical) vs 생물 반복(biological) 구분 — n은 생물 반복 기준
- floor/ceiling effect, assay 민감도/특이도, normalization 기준(housekeeping/spike-in) 명시
- 반드시 reviewer-rigor의 검토를 받는다(대조군 적정성·confounder·정규화·n수 공격 대비).

## 4. 검정력 · 표본 수 산정

hypothesis-architect의 예상 effect size로 사전 산정:
- 검정력 분석은 `medsci-skills:calc-sample-size` 스킬 또는 `statsmodels`(power analysis)로 수행
- effect size 미상이면 보수적(작은 효과, Cohen's d≈0.3~0.5) 가정 후 명시
- 산출: 필요 n(군당), 가정한 effect size, α, power(보통 0.8), 검정 방법

## 5. 통계 분석 계획 (코드 생성으로 연결)

experiment_plan에 분석 계획을 bioinformatics-analyst가 코드로 옮길 수 있을 만큼 구체적으로 명시:
- 검정 방법 선택(정규성/등분산 가정 점검 → t-test/Mann-Whitney/ANOVA/mixed model)
- 다중비교 보정(BH/Bonferroni), 효과크기 + 신뢰구간 보고
- 분석/리포팅 표준: `scientific-agent-skills:statistical-analysis`, `autoresearchclaw:statistical-reporting`
- 그림 생성: FACS/luciferase 막대면 `facs-graph`, omics(히트맵/볼케이노/PCA)면 `bioinformatics-analysis`, 논문 도식이면 `paper-banana`, **wet-lab 실험 그래프(bar/box+유의성)는 ggplot2 이후 현대 라이브러리 사용** — 도구 선택·SuperPlots(복제구조)·저널 색은 `references/modern_plotting.md` 참조(1순위 R=tidyplots, Python=seaborn.objects+statannotations).
- **복제구조 있는 실험은 SuperPlot 스타일 기본**(pseudoreplication 방지 — reviewer-rigor 핵심 공격점). 상세: `references/modern_plotting.md`

## 산출물 표준 (experiment_plan.md)

```
## 가설 {ID}
- 1차 readout: {정밀 정의}
- 실험 경로: A(in silico, accession=...) → B(bench) — 1차 선택 + 사유
- 대조군/교란: {목록}
- n수 + 검정력: n=__/군, d=__, α=0.05, power=0.8, 검정=__
- 예상 결과: 가설 참 시 __ / 거짓 시 __
- turnaround: __ / 필요 자원: __
- 통계 분석 계획: {검정·보정·효과크기·그림 종류}
```
