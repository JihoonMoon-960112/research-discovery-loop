# Experiment Templates — 가설 유형별 재사용 실험 scaffold

[AI-Scientist](https://github.com/SakanaAI/AI-Scientist)는 분야별 실험 **템플릿**(고정 scaffold + 교체 슬롯)으로 매번 처음부터 설계하지 않고 검증된 골격을 재사용한다. experiment-designer는 채택 가설의 유형을 판정해 아래 템플릿을 고른 뒤, 슬롯(굵게)을 가설에 맞게 채운다. 각 템플릿은 **1차 readout·대조군·n·통계·그림**을 이미 포함한다.

## 선택 규칙
가설 형태 → 템플릿: "A가 B를 조절" → T1/T2 · "A가 표현형 유발" → T3 · "A가 C에 결합" → T4 · "A 수준이 결과와 연관(코호트)" → T5 · "용량 의존" → T6 · 순수 재분석으로 답 가능 → **T0 우선(최단)**.

---

## T0 — In silico 재분석 (최단 경로, 항상 먼저 검토)
- **질문:** 공개 데이터만으로 가설을 구별할 수 있는가
- **설계:** gap-hunter가 확인한 **{accession}** 재분석. 가설 참/거짓이 갈리는 **{지표}**를 사전 정의
- **1차 readout:** **{DEG log2FC / 결합 enrichment / 생존 HR …}**, 사전 등록된 컷오프
- **대조군:** 데이터 내 **{대조 그룹}**; 가능하면 독립 코호트로 재현
- **n / 검정력:** 기존 샘플 수; post-hoc power 보고
- **통계:** **{DESeq2 / 혼합모형 / Cox}** + 다중검정 보정(BH)
- **그림:** 볼케이노 / forest / KM (ggsci 색)
- **turnaround:** 수일

## T1 — Loss-of-function (knockdown/KO)
- **설계:** siRNA/shRNA/CRISPR로 **{유전자}** 억제 vs 비표적 대조
- **1차 readout:** **{표적 하류 분자/표현형}** 정량, 처리 후 **{시점}**
- **대조군:** non-targeting sgRNA/scramble; knockdown 효율(QPCR/WB) 확인; rescue로 특이성
- **n:** 생물반복 ≥3 (배치 분리 → **SuperPlot**)
- **통계:** 정규성 확인 → t/Mann-Whitney; 복제 평균에 검정
- **그림:** SuperPlot bar+점 (modern_plotting.md)

## T2 — Gain-of-function (overexpression)
- T1과 대칭. **{유전자}** 과발현 vs empty vector. dose 가능하면 T6 결합. rescue/대조 동일.

## T3 — Perturbation → 표현형
- **설계:** **{조작}** 후 **{세포/개체}** 표현형(증식/이동/사멸/분화) 측정
- **readout:** **{assay}** (예: viability, transwell, FACS apoptosis). floor/ceiling 사전 점검
- **대조군:** vehicle + 양성대조; blinding; 기술반복 내 생물반복
- **통계/그림:** 동일(SuperPlot, 적절 검정)

## T4 — 결합/상호작용 (binding)
- **설계:** **{단백질/RBP}** ↔ **{표적}** 결합 — CLIP/ChIP/EMSA/co-IP
- **readout:** enrichment over input/IgG; motif/peak; 정량 fold
- **대조군:** IgG/input, 결합부위 변이체(음성), 경쟁 결합
- **통계:** peak caller FDR; 반복 간 IDR. **그림:** metagene/track/heatmap

## T5 — 코호트 연관 (association)
- **설계:** **{노출/바이오마커}** ↔ **{결과}** 관찰 코호트(공개 우선)
- **readout:** 효과추정치(OR/HR/β) + 95% CI
- **교란:** 사전 지정 공변량 보정, 민감도 분석; **연관≠인과** 명시
- **통계:** 회귀/Cox + 보정. **그림:** forest/KM

## T6 — 용량-반응 (dose-response)
- **설계:** **{인자}** ≥5 용량 + vehicle
- **readout:** EC50/IC50 (4-parameter logistic 적합)
- **대조군:** vehicle, 양성대조, 적합도 R²
- **그림:** 용량-반응 곡선(log x)

---

## 모든 템플릿 공통 (rigor 선제 방어 — reviewer-rigor 검토 전제)
- 1차 readout **1개**로 못 박기(p-hacking 방지), 보조는 secondary 분리
- **음성 + 양성 대조** 둘 다, 정규화 기준 명시
- 생물반복 ≥3, 기술반복과 구분(pseudoreplication 금지 → **SuperPlot**)
- effect size로 **사전 n 산정**(experiment-design 본문)
- 통계 검정·보정·가정 점검을 설계 단계에 명시(분석가가 코드로 직역 가능하게)
- discriminating power: 경쟁가설 H1/H2를 readout이 실제로 가르는지 확인
