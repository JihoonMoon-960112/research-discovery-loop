# 연구 발견 루프 보고서
## 양자컴퓨팅+AI 기반, 특허 회피, FDA 약물 반응 RNA aptamer/kissing-loop 유전자 발현 스위치

작성: research-discovery-loop 오케스트레이터 / 환경일자 2026-06-17 / 1 사이클(수렴) 완료.
팀: literature-scout → gap-hunter → hypothesis-architect → domain-luminary → experiment-designer → reviewer-rigor → (통계) bioinformatics 코드. 산출물 누적: `_workspace/research_loop/`.

---

## 0. Executive Summary (가능성 검토 + 전략 한눈에)

| 축 | Feasibility 판정 | 근거 |
|----|------------------|------|
| A. small-molecule riboswitch/aptamer | **높음 (성숙)** | tet/theophylline aptamer 구조·작동 20년 축적 (Suess 계보) |
| B. kissing-loop tertiary 스위치 | **중간 (신규·고난도)** | 부품 성숙, 그러나 ligand-커플링 KL은 미점유(=신규성) |
| C. in silico aptamer 설계 | **중간 (생성 가능·정량 약함)** | 후보 생성 OK, 친화 정량 예측 미성숙 → bench 검증 필수 |
| D. **양자컴퓨팅** RNA/결합 예측 | **낮음 — 현 단계 hype** | quantum advantage 입증 논문 0건; method 토대 부적격 → framing으로 강등 |
| E. 특허 회피 | **유리하나 변리 검토 필요** | tet aptamer riboswitch는 prior art(만료); 단백질 Tet-On과 메커니즘 단절로 회피 가능성↑. acyclovir device(Jaffrey)가 직접 경쟁 IP |

**전략 결론:** "양자컴퓨팅"은 정직하게 future-work로 두고, **AI=고전 ML/물리기반(docking + RNA foundation model + MD)**으로 재정의. 핵심 신규 가설 = **ligand-반응 aptamer를 kissing-loop tertiary 상호작용과 커플링해 단일 aptamer riboswitch보다 낮은 누설·높은 dynamic range를 달성**(H1). 최단 검증 = in silico 설계 → in-line probing 분자게이트 → 포유류 dual-luciferase dose-response. 핵심 endpoint = **DR 비율(aptamer–KL / 단일 aptamer) ≥ 3배**.

---

## 1. 연구흐름 요약 (seminal → frontier)

- **축 A (riboswitch):** Berens 2001 최초 tetracycline aptamer SELEX → Suess 2003/2004 인공 riboswitch(번역수준) → Xiao/Ferré-D'Amaré 2008 결정구조 → An & Yokobayashi 2006 포유류 적용 → frontier(2024–26): multivalent·ligand engineering·NAND로 **누설/DR 개선 시도 = 미해결 자백**. 중심 그룹: **Beatrix Suess**(TU Darmstadt).
- **축 B (kissing-loop):** HIV-1 DIS loop-loop 이량체화(Paillart 1996) → RNA nanotech 자기조립(Guo 2010) → toehold switch(Green/Collins 2014, trans-RNA 입력). 중심: Guo, Collins/Green.
- **축 C (aptamer 설계):** SELEX therapeutics(Keefe/Ellington 2010) → 형광 aptamer 도구(Jaffrey Spinach/Broccoli) → acyclovir aptamer 존재 확인(Ren 2021) + acyclovir gene-control device(Jaffrey 2024/25).
- **축 D (양자):** RNA 2차구조 QUBO+어닐링 노드 소수 존재(인용 ~0), **3차구조·ligand 결합 적용 0, quantum advantage 0**.

상세: `01_literature/flow_map.md`, `citation_graph.md`, `papers.csv`(57편).

---

## 2. 식별된 Gap (우선순위) · 데이터셋

| Gap | 유형 | 점수 | 판정 |
|-----|------|:---:|------|
| **B1** ligand→aptamer→kissing-loop 캐스케이드 | white space | 37.5 | **TOP1 채택** |
| **A1+A2** 포유류 저누설·고DR 정밀조절 | 방법론 한계 | 26.7 | TOP2 (B1과 결합) |
| C2 in silico de novo 소분자 aptamer | white space | 16.0 | 보조(후보 생성 엔진) |
| ~~D~~ 양자 RNA 결합 예측 | 가짜(hype) | 4.0 | **기각/강등** |

**가짜공백 제거(검색 증명):** "acyclovir aptamer 신규 발견"(Ren 2021 선점), "acyclovir gene-control device 최초"(Jaffrey 2024/25 선점) → 둘 다 기각, 차별화는 "**kissing-loop 메커니즘으로 더 정밀하게**"로 흡수. ligand-coupled kissing-loop 스위치는 직접 매칭 0건 = 진짜 white space.

**데이터셋:** tet/theophylline aptamer 구조(PDB 3EGZ 등), 포유류 작동 서열(An 2006), in silico 설계 도구(NUPACK, pseudoknot-aware, MD, RNA foundation model). 자체 데이터 불요 — in silico 선검증 자원 충분. 상세 `02_gap/`.

---

## 3. 가설 (채택 + 경쟁)

- **H1 (채택):** ligand-반응 aptamer–kissing-loop 협동 스위치는 단일 aptamer riboswitch보다 **낮은 누설 + sigmoidal dose-response(n_H>1.5) + 높은 DR**을 준다. 메커니즘: ligand 결합 → aptamer 구조전이 → kissing-loop tertiary 형성/해제가 리보솜 접근을 협동적으로 잠금.
- **H2 (경쟁/귀무):** 단일 aptamer sequestration만으로 충분(KL 불필요, DR 비율 ≤1.5배).
- **H0 (음성):** 응답이 ligand 무관 구조노이즈.
- **H3 (후속):** tetracycline 모듈을 acyclovir로 교체해도 스위칭 보존(직교 일반화) — H1 통과 후 순연.

1차 예측: DR(aptamer–KL) / DR(aptamer–KLmut) ≥ 3배. 상세 `03_hypothesis/hypotheses.md`.

---

## 4. 대가 검증 결과

식별 대가(OpenAlex 인용 라이브 확인): **Breaker**(39,459/h106), **Suess**(5,071/h42), **Smolke**(11,076/h54), 보조 **Jaffrey**(44,865/h86). (splicing 아닌 RNA 합성생물학 분야 대가 동적 식별.)

- **H1 = 조건부 통과.** 메커니즘 원리상 타당(Breaker: 구조전이 협동 가능; Ferré-D'Amaré: 자연 KL이 실제로 long-range tertiary로 OFF-잠금).
- **Suess의 핵심 반박:** "단일 aptamer도 누설 못 잡는데 tertiary 커플링은 실패모드가 곱으로 늘어난다(aptamer fold 실패 × KL 형성 실패). communication module이 모든 riboswitch가 죽는 곳."
- **보강 요구 3 (실험에 반영됨):** (1) 단일 aptamer 양성대조를 게이트 arm(≥2-fold 선통과), (2) 자연 KL 스캐폴드 차용 + de novo loop 금지 + in-line probing 분자게이트, (3) 협동성=구조전이 협동 명문화, n_H secondary.

상세 `04_validation/luminary_review.md`.

---

## 5. 검증 실험 설계 (v2 — rigor 보강)

- **1차 readout:** DR 비율 = DR(aptamer–KL)/DR(aptamer–KLmut), 사전등록 primary. 채택 임계 = **비율 ≥ 3.0 (95% CI 하한 > 1.5)**.
- **최단 경로:** Stage-A in silico(NUPACK+pseudoknot-aware+MD로 KL/KLmut/rescue 등가쌍 설계, 수일~2주) → **Gate-1 in-line probing/SHAPE**(ligand-의존 KL 형성 분자검증, 1–2주) → Stage-C 포유류 dual-luciferase dose-response(tetracycline 8-point, 3–6주).
- **대조군:** 등가쌍 사다리(KL / KLmut / compensatory-rescue / aptamer-pocket-dead=H0) + vehicle + plate reference.
- **n / 검정력:** biological replicate n=6/군(보수적 SD_log10=0.15에서 n≈3 필요 → 여유). SuperPlot(복제구조).
- **rigor must-fix 반영(v2):** M1 ligand-only reporter arm으로 tetracycline의 reporter 비대칭 교란(미토리보솜) 보정, M2 bounded activity-fraction + bootstrap CI로 fold-of-fold floor 불안정 방어, M3 RT-qPCR로 mRNA(NMD/안정성) vs 번역 분리.

상세 `05_experiment/experiment_plan.md`, `rigor_review.md`.

---

## 6. 통계 분석 + 그림 코드

- `06_analysis/analysis_stats.py` — 검정력 표, 4-param Hill fit, log10 Welch + bootstrap CI, **bounded activity-fraction metric(M2 구현)**, Gate-0.
- ⚠️ **DR 비율 4.26 (95% CI 3.44–5.34, p=2e-5)는 실측이 아니라 H1=참으로 설정한 합성데이터의 파이프라인 동작 검증값**(가설 지지 증거 아님, bench 데이터 0). bounded metric도 동일 합성에서 a(KL)=0.915 vs a(KLmut)=0.648 (Δ+0.267, CI>0)로 일치 — floor 불안정 방어(M2 실제 코드 반영, Gate-2 수정).
- `06_analysis/figures/DR_superplot_v2.svg/png` — figure-forge critic-refine 통과본(critic 7.3→보강: 유의성주석·색맹안전·n표기·범례).

---

## 7. 레퍼런스 검증 표

핵심 인용 14건을 `scripts/verify_references.py`로 자동 검증(L1 존재 + L2 메타 + L3 retraction). 결과: **14/14 VERIFIED**, 평균 title 일치도 0.966, **NOT_FOUND·RETRACTED·TITLE_MISMATCH 0건**. (조작·환각 인용 없음.)

| 항목 | 결과 |
|------|------|
| 검증 대상 | 14 (인용 상위, DOI 보유) |
| VERIFIED | 14 (100%) |
| RETRACTED / NOT_FOUND / TITLE_MISMATCH | 0 / 0 / 0 |
| title_sim | 평균 0.966 · **최소 0.71** (약한 매칭 1건) |
| L4 grounding | 핵심 주장만 수동·부분 적용(전수 아님) |
| 감사 파일 | `_ref_audit_final.json` (Gate-3 재검증) |

주의(scout 보고): Sinha/Gallivan 2010(theophylline riboswitch 응용)은 **RETRACTED** — 본 보고서 핵심 결론에 미인용(gap_analysis에 무결성 플래그로만 기록). L4 grounding: 핵심 주장(누설/DR 미해결, ligand-coupled KL 미점유)은 원문 맥락으로 뒷받침 확인됨.

---

## 한계 · 다음 사이클 제안

- **양자컴퓨팅 축은 현재 method 부적격**(advantage 미입증). 정직하게 future-work로 명시. AI는 고전 ML/물리기반으로 실현.
- **B1의 최대 리스크 = Suess의 곱셈 실패**(communication module). in silico funnel + in-line probing 게이트가 1차 방어이나, NUPACK은 KL pseudoknot ΔG를 신뢰 못 함 → pseudoknot-aware/3D MD 보강 필수.
- **특허(E)**: 학술문헌으로 회피 가능성 시사(prior art, 메커니즘 단절)이나 **실제 청구항은 Google Patents/Espacenet/USPTO 조회 = 변리 검토 이관**. acyclovir device(Weill Cornell/Jaffrey) 출원이 가장 직접적 경쟁 IP.
- **다음 사이클:** H1 in silico 설계 결과로 communication module 성공률 추정 → 실패율 높으면 자연 KL 스캐폴드 폭 확대 또는 H2(단일 aptamer 최적화)로 전환.
