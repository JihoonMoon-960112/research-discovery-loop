---
name: research-discovery-loop
description: "연구 목적/가설을 입력받아 문헌조사(인용추적)→gap 분석·데이터셋 확인→가설 수립→분야 대가 검증→최단 검증실험+readout 설계→통계분석·그림코드 생성까지 한 사이클로 수행하는 학술연구 발견 오케스트레이터. literature-scout/gap-hunter/hypothesis-architect/domain-luminary/experiment-designer + 기존 research-advisor/reviewer-rigor/bioinformatics-analyst/expert-* 팀을 3단계로 재구성해 조율한다. '연구 시작', '가설 검증해줘', '이 목적으로 연구 설계', '문헌부터 실험까지', '연구 루프', 'research loop', 'gap 찾아줘', '대가 검증', 'idea-to-experiment' 요청 시 반드시 사용. 다시 실행·재실행·업데이트·부분 수정(특정 단계만 다시)·이전 결과 기반 개선 요청도 처리. 단순 문헌 1건 검색이나 단일 분석은 개별 스킬로."
---

# Research Discovery Loop — 학술연구 발견 오케스트레이터

연구 목적/가설 한 줄에서 출발해 **문헌→gap→가설→대가검증→실험→통계코드**를 한 사이클로 도는 오케스트레이터. 산출물은 `_workspace/research_loop/`에 단계별로 누적된다.

## 실행 모드: 하이브리드 + 수렴 루프 (Hermes식 자율 통신)

6단계를 3개 팀으로 묶되, **단방향 파이프라인이 아니라 피드백이 도는 루프**다. 팀원은 `SendMessage`로 peer-to-peer 통신하며 자체 조율하고(리더는 작업 분배·모니터만), 하류 팀이 상류 결함을 발견하면 **loop-back**으로 되돌아가 재구성한다. 한 사이클은 가설이 수렴 기준을 만족할 때 종료된다.

**왜 루프인가:** 실제 연구는 직선이 아니다. 실험 설계 단계에서 "이 가설은 현재 데이터로 구별 불가"가 드러나면 가설/​gap으로 돌아가야 한다. 이 되돌림을 자동화한 것이 발견 루프의 핵심.

**Hermes식 통신:** OMC 팀 프리미티브(`TeamCreate`+`SendMessage`+`TaskCreate`)가 Hermes의 에이전트 간 메시징에 해당한다. 팀원은 리더를 거치지 않고 서로 직접 메시지를 주고받으며, 발견·이견·보완 요청을 실시간 교환한다. 팀 간에는 파일(`_workspace/research_loop/`)로 상태를 넘긴다.

| 팀 | 멤버 | 단계 | 산출물 |
|----|------|------|--------|
| **A. Discovery** | literature-scout, gap-hunter, research-advisor | 1) 문헌·인용추적 2) gap·데이터셋 | `01_literature/`, `02_gap/` |
| **B. Hypothesis & Validation** | hypothesis-architect, domain-luminary, research-advisor | 3) 가설 4) 대가 검증 | `03_hypothesis/`, `04_validation/` |
| **C. Experiment & Analysis** | experiment-designer, reviewer-rigor, bioinformatics-analyst, figure-critic | 5) 실험·readout 6) 통계·그림(critic-refine) | `05_experiment/`, `06_analysis/` |

splicing/RNA 도메인이면 Team B에서 domain-luminary가 expert-burge/ule/blencowe/valcarcel를 위임 호출한다(별도 팀원 추가 대신 sub-agent 위임).

**모델 티어링(비용 효율):** 판단 핵심(gap·가설·대가검증·rigor·실험설계·figure 시각판단·PI)은 **opus**, 검색·추출(literature-scout)·코드 생성(bioinformatics-analyst)처럼 모델 천장이 덜 중요한 단계는 **sonnet**. 품질 손실 없이 비용↓.

## Phase 0: 컨텍스트 확인 (필수)

워크플로우 시작 시 `_workspace/research_loop/` 상태로 실행 모드를 결정한다:
- **미존재** → 초기 실행 (전체 6단계)
- **존재 + 사용자가 부분 수정 요청**(예: "가설만 다시", "실험 설계 보강") → **부분 재실행**: 해당 단계 팀만 재구성, 이전 단계 산출물을 입력으로 읽음
- **존재 + 새 목적 입력** → 새 실행: 기존 `_workspace/research_loop/`를 `_workspace/research_loop_prev_{date}/`로 이동 후 초기 실행

부분 재실행 매핑: 문헌/gap→Team A, 가설/검증→Team B, 실험/통계→Team C. 하류 단계는 상류 변경 시 함께 갱신 제안.

## Phase 1: 입력 정리

사용자 요청에서 파악:
- 연구 목적 또는 초기 가설(필수)
- 분야/도메인(splicing 등 — 대가 식별·전문가 위임에 사용)
- 제약: 시간/예산/장비, 사용 가능한 자체 데이터, 선호 readout

작업 디렉토리 생성:
```
_workspace/research_loop/
├── 00_input/objective.md     # 목적·가설·제약 정리
├── 01_literature/            # flow_map, citation_graph, papers.csv
├── 02_gap/                   # gap_analysis, datasets
├── 03_hypothesis/            # hypotheses
├── 04_validation/            # luminary_review
├── 05_experiment/            # experiment_plan
└── 06_analysis/              # 통계 분석 + 그림 생성 코드/출력
```
목적·가설·제약을 `00_input/objective.md`에 저장.

## Phase 1.5: Align 게이트 (Fable5 — 행동 전 의도 정렬)

발견 루프에 들어가기 전, **모호함을 0으로**. (우리 6축 약점=계획 보강.) `references/fable5_thinking.md` §1~2를 따른다.
1. **탐색 먼저:** 목적의 분야·핵심개념·기존접근을 literature-recon으로 가볍게 정찰(짐작 금지). 문헌이 답할 질문은 사용자에 묻지 않는다.
2. **모호함만 질문:** 탐색으로도 못 메우는 빈칸(목적의 우선순위, 1차 ligand/모델 선택, 제약, 선호 readout)만 AskUserQuestion으로 확정.
3. **handoff + forge:** `00_input/handoff.md`에 {의도 · 확정 범위(in/out) · **수렴기준을 명령→예상결과 쌍(forge)으로**} 기록. 이 수렴기준이 Phase 4.5 게이트의 통과 조건이 된다.

handoff 없이 Team A로 가지 마라. (forge를 거친 경우 Phase 4.5 기준을 재해석할 필요 없이 그대로 쓴다.)

> **모든 에이전트 공통 규율:** `references/fable5_thinking.md` — 맥락→분해(짐작 금지), 증거 없는 완료 거부, 렌더 산출물은 직접 관측(§5). 각 팀 프롬프트는 이 규율을 전제한다.

## Phase 2: Team A — Discovery

```
TeamCreate(team_name: "discovery", members: [
  { name: "literature-scout", agent_type: "literature-scout", model: "sonnet",  // 검색·추출 — 판단경량
    prompt: "literature-recon 스킬을 참조. 목적: _workspace/research_loop/00_input/objective.md.
             다중 소스 검색 + 인용그래프 추적으로 flow_map/citation_graph/papers.csv 작성.
             완료 시 gap-hunter에게 SendMessage." },
  { name: "gap-hunter", agent_type: "gap-hunter", model: "opus",
    prompt: "literature-recon 스킬을 참조. scout의 산출물 수신 후 gap 4유형 분류 + 가짜공백 제거 +
             우선순위화 + 데이터셋 확인. gap_analysis/datasets 작성. 필요 시 scout에 deeper dive 요청.
             research-advisor에게 검토 요청." },
  { name: "research-advisor", agent_type: "research-advisor", model: "opus",
    prompt: "research-advisor 스킬을 참조. PI로서 gap 우선순위와 목적 정합성을 검토하고
             다음 단계로 넘길 gap을 승인." }
])
TaskCreate([
  { title: "다중소스 문헌검색+인용추적", assignee: "literature-scout" },
  { title: "gap 분석+가짜공백 제거+우선순위", assignee: "gap-hunter", depends_on:["다중소스 문헌검색+인용추적"] },
  { title: "데이터셋 가용성 확인", assignee: "gap-hunter", depends_on:["다중소스 문헌검색+인용추적"] },
  { title: "gap 우선순위 PI 검토·승인", assignee: "research-advisor", depends_on:["gap 분석+가짜공백 제거+우선순위"] }
])
```
완료 후 산출물 확인 → `TeamDelete("discovery")`.

## Phase 3: Team B — Hypothesis & Validation

```
TeamCreate(team_name: "hypothesis-validation", members: [
  { name: "hypothesis-architect", agent_type: "hypothesis-architect", model: "opus",
    prompt: "02_gap/ 와 01_literature/ 읽고 우선순위 gap에서 경쟁가설(최대 3) 수립.
             각 가설에 메커니즘·1차예측·반증조건·예상 effect size·필요 readout 명시. hypotheses.md.
             domain-luminary에게 검증 요청." },
  { name: "domain-luminary", agent_type: "domain-luminary", model: "opus",
    prompt: "papers.csv 저자 인용집계 + Semantic Scholar/OpenAlex로 분야 top-cited 대가 2~4인 식별.
             그 관점에서 각 가설 비판·판정. splicing 도메인이면 expert-burge/ule/blencowe/valcarcel를
             Agent 도구로 위임 호출. luminary_review.md + 채택 가설 1개 권고." },
  { name: "research-advisor", agent_type: "research-advisor", model: "opus",
    prompt: "가설의 과학적 타당성·논리 검토, 전문가 이견 중재." }
])
TaskCreate([
  { title: "경쟁가설 수립", assignee: "hypothesis-architect" },
  { title: "분야 대가 식별+가설 검증", assignee: "domain-luminary", depends_on:["경쟁가설 수립"] },
  { title: "가설 타당성 PI 검토", assignee: "research-advisor", depends_on:["경쟁가설 수립"] },
  { title: "채택 가설 확정", assignee: "domain-luminary", depends_on:["분야 대가 식별+가설 검증","가설 타당성 PI 검토"] }
])
```
완료 후 채택 가설 확인 → `TeamDelete("hypothesis-validation")`.

## Phase 4: Team C — Experiment & Analysis

```
TeamCreate(team_name: "experiment-analysis", members: [
  { name: "experiment-designer", agent_type: "experiment-designer", model: "opus",
    prompt: "experiment-design 스킬을 참조. 04_validation/ 채택 가설에 대해 최단 검증경로(in silico→bench)
             + 1차 readout 정밀정의 + 대조군 + n수/검정력 + 통계 분석계획. experiment_plan.md.
             reviewer-rigor에게 검토 요청." },
  { name: "reviewer-rigor", agent_type: "reviewer-rigor", model: "opus",
    prompt: "실험 설계의 대조군·confounder·정규화·n수·검정 적정성을 Reviewer 2 관점으로 공격.
             치명적 결함은 experiment-designer에 수정 요청." },
  { name: "bioinformatics-analyst", agent_type: "bioinformatics-analyst", model: "sonnet",  // 코드 생성 — 판단경량
    prompt: "bioinformatics-analysis 스킬을 참조. 확정된 통계 분석계획을 실행 가능한 코드로 작성
             (검정·보정·효과크기). 그림은 figure-forge 스킬의 Generate→critic→refine 루프로 생성:
             코드/SVG로 그린 뒤 figure-critic에게 0-10 채점 요청 → 보완 → ≥8/10 또는 3회까지 반복.
             편집가능 SVG 우선. 06_analysis/figures/에 통과본+figure_review 저장." },
  { name: "figure-critic", agent_type: "figure-critic", model: "opus",
    prompt: "figure-forge rubric으로 0-10 채점(데이터 정직성=SuperPlot/복제구조 최우선) + 좌표별 보완점.
             **verification-grounding(fable5_thinking §5): 코드가 아니라 렌더된 PNG를 직접 본다(Read 이미지). well-formed≠correct.**
             bioinformatics-analyst와 분리된 평가자. 임계 8/10, 1회 clean 관측이면 종료, 최대 3회." }
])
TaskCreate([
  { title: "최단 검증실험+readout 설계", assignee: "experiment-designer" },
  { title: "실험설계 rigor 검증", assignee: "reviewer-rigor", depends_on:["최단 검증실험+readout 설계"] },
  { title: "설계 보강", assignee: "experiment-designer", depends_on:["실험설계 rigor 검증"] },
  { title: "통계분석+그림 생성(figure-forge 루프)", assignee: "bioinformatics-analyst", depends_on:["설계 보강"] },
  { title: "그림 critic 채점·refine(≥8/10)", assignee: "figure-critic", depends_on:["통계분석+그림 생성(figure-forge 루프)"] }
])
```
완료 후 → `TeamDelete("experiment-analysis")`.

## Phase 4.5: 수렴 판정 & Loop-back (루프의 심장)

각 팀 종료 시 **수렴 기준**을 평가한다. 미달이면 결함 원천 팀으로 되돌아가 해당 단계만 재구성(부분 재실행)한다. 무한루프 방지: **최대 3 사이클**, 도달 시 현 최선안 + 한계를 보고하고 종료.

**수렴 기준 (모두 충족해야 사이클 종료):**
- 채택 가설이 domain-luminary **통과**(조건부 이상) + research-advisor 타당성 승인
- 실험설계가 reviewer-rigor **치명결함 없음** 판정
- 1차 readout이 경쟁가설을 **구별 가능**(discriminating) + 실행 가능한 데이터/자원 존재

**Loop-back 라우팅 (결함 → 되돌아갈 팀):**
| 발견된 결함 | 원천 | 되돌아갈 팀 |
|------------|------|------------|
| 가설이 이미 답해짐 / gap이 가짜공백 | gap-hunter 누락 | Team A (gap 재분석) |
| 문헌 근거 부족 / 인용맥락 오독 | scout 누락 | Team A (추가 검색) |
| 가설 반증불가 / 메커니즘 약함 | hypothesis | Team B (가설 재설계) |
| 대가가 치명적 반박 | luminary | Team B (차순위 gap 가설로) |
| readout이 가설 구별 못함 / 데이터 부재 | experiment | Team B→C (가설 또는 readout 교체) |
| 대조군·n수·교란 결함 | rigor | Team C (설계 보강) |

loop-back 시 해당 팀을 `TeamCreate`로 재구성하되, **이전 사이클 산출물 + 결함 메모(`_workspace/research_loop/_loopback_{n}.md`)를 입력으로 전달**해 같은 실수를 반복하지 않게 한다. 사이클 카운트를 `_workspace/research_loop/_cycle.txt`에 기록.

## Phase 5: 통합 보고서

산출물 수집 후 `_workspace/research_loop/REPORT.md` 작성:
```markdown
# 연구 발견 루프 보고서: {목적}
## 1. 연구흐름 요약 (seminal→frontier, 주요 그룹)
## 2. 식별된 Gap (우선순위 + 근거) · 사용 가능 데이터셋
## 3. 가설 (채택 + 경쟁가설) · 메커니즘·반증조건
## 4. 대가 검증 결과 (식별 전문가 + 판정 + 보강)
## 5. 검증 실험 설계 (1차 readout · 경로 · n수/검정력 · 대조군)
## 6. 통계 분석 계획 + 그림 생성 코드 경로
## 7. 레퍼런스 검증 표 (필수)
## 한계 · 다음 사이클 제안
```

### Phase 5 게이트: 레퍼런스 검증 (REPORT.md 확정 전 필수)
LLM은 존재하지 않거나(78~90% 조작 가능)·메타데이터가 틀리거나·철회된·주장과 무관한 인용을 만든다. 보고서를 내보내기 전 사용한 **모든 레퍼런스를 검증**한다(scite/SemanticCite/CiteAudit식 4계층). 절차:
1. 본문 in-text citation을 `_workspace/research_loop/_refs.csv`(`id,title`)로 추출
2. `python3 scripts/verify_references.py _refs.csv > _ref_audit.json` 실행 (L1 존재 + L2 메타 + L3 retraction 자동)
3. `NOT_FOUND`·`RETRACTED` → 본문에서 **제거**, `TITLE_MISMATCH` → 식별자/문장 수정, `CHECK_ERROR` → 재실행(조작으로 오판 금지)
4. **L4 근거(grounding):** 살아남은 각 인용을 원문(literature-recon §6 RCS)으로 읽어 주장 뒷받침 여부를 `supported/partial/unsupported/uncertain`로 판정. `unsupported`는 주장 삭제
5. REPORT.md §7에 검증 표 첨부(각 인용 → VERIFIED/수정/제거 + L4 라벨). 검증 안 된 주장은 남기지 않는다
> 상세: `references/reference_verification.md`

### Phase 5 게이트+: manuscript review → revise → finalize (경량)
레퍼런스 검증 후, REPORT를 초안으로 보고 **2단계 review → revision patch(≤2) → 최종 무결성** 게이트를 통과시켜 `REPORT_final.md`로 잠근다. 재사용: reviewer-rigor·domain-luminary(평가), verify_references.py(무결성). 논문 전체 작성은 하지 않는다.
> 상세: `references/manuscript_gates.md` (academic-research-skills 흡수)

### Phase 5 산출: 요약 PPT — Claude 공식 pptx 스킬 (필수)
`REPORT_final.md` 확정 후 요약 덱을 생성한다. **`anthropic-skills:pptx` 스킬로 생성**(Claude가 직접 디자인·레이아웃). **로고는 텍스트 `[LOGO]` placeholder**(생성 금지, 사용자 삽입).
1. REPORT 핵심을 슬라이드 맵(Title→흐름→Gap→가설→대가→실험→통계→레퍼런스검증→한계)으로 정리
2. `anthropic-skills:pptx` 스킬을 호출해 `_workspace/research_loop/REPORT_summary.pptx` 생성
3. figure는 figure-forge 통과본(SVG/PNG)을 삽입
> 슬라이드 맵·로고 규칙: `references/report_ppt_apple.md` (디자인 토큰은 참고용; 기본 생성은 Claude pptx 스킬). 오프라인/결정적 빌드가 필요하면 `scripts/build_report_ppt.py`(Apple 토큰)를 폴백으로 사용.

중간 산출물(`_workspace/research_loop/`)은 보존(감사·재실행용). 사용자에게 REPORT_final.md + REPORT_summary.pptx 경로 + 레퍼런스 검증 요약(N건 중 X VERIFIED, Y 제거) + review/revision 라운드 수 보고.

## 데이터 흐름

```
objective.md
  → [Team A] flow_map+citation_graph+papers.csv → gap_analysis+datasets
  → [Team B] hypotheses → luminary_review(채택 가설)
  → [Team C] experiment_plan → 06_analysis/(통계+그림 코드)
  → [Phase 4.5 수렴 판정] ── 미달 ──┐ (loop-back: 결함→원천 팀, 최대 3 사이클)
        │ 충족                       │
        ↓                            └─→ Team A / B / C 재구성
  → REPORT.md
        ▲
  되돌림 시 _loopback_{n}.md(결함 메모) + _cycle.txt(카운트) 전달
```
팀 내: 메시지(peer 조율, Hermes식) + 파일(산출물). 팀 간: 파일(`_workspace/research_loop/`). 루프: 수렴 기준 충족까지 반복(상한 3).

## 에러 핸들링

| 상황 | 전략 |
|------|------|
| 문헌 소스 API 실패 | 소스 폴백(Europe PMC↔S2↔OpenAlex), 사용불가 소스 보고서 명시 |
| 모든 gap이 가짜공백 | research-advisor가 목적 재정의 제안, 사용자에 에스컬레이션 |
| 데이터셋 부재 | "데이터 생성 필요"로 분류, experiment-designer가 bench 최소실험으로 전환 |
| 전문가 극단 이견 | 양측 입장 병기, 사용자 판단에 위임 |
| 모든 가설 기각 | 차순위 gap으로 hypothesis-architect 재구성(부분 재실행) |
| rigor 치명결함 수정불가 | 한계 명시 + 차선 readout 제시 |
| 에이전트 1회 실패 | 재시도 1회 → 재실패 시 해당 산출물 없이 진행, 보고서에 누락 명시 |

## 단독 사용 (오케스트레이터 불필요)

- "이 논문 인용한 후속연구 찾아줘" → `literature-recon` 스킬 직접
- "이 가설 검증 실험만 설계" → `experiment-design` 스킬 직접
- "이 데이터 통계분석" → `bioinformatics-analysis` 스킬 직접
- "출판 적합성 심사" → `journal-review-panel` 스킬

## 테스트 시나리오

### 정상 흐름
1. 사용자: "HNRNPC가 cryptic exon 억제로 세포 증식을 조절한다는 가설로 연구 루프 돌려줘."
2. Phase 1: objective.md 작성(도메인=splicing 감지)
3. Team A: scout가 HNRNPC/cryptic exon 문헌+인용추적 → gap-hunter가 "특정 cryptic exon의 증식 영향 미검증" gap + GEO HNRNPC KD 데이터셋 확인
4. Team B: hypothesis-architect가 경쟁가설 3개 → domain-luminary가 Ule 등 식별+expert-ule 위임 검증 → 채택 가설 1개
5. Team C: experiment-designer가 "GEO 재분석(in silico)으로 PSI vs 증식마커 상관 → KD RT-qPCR 검증" 설계 → reviewer-rigor 검증 → bioinformatics-analyst가 분석/그림 코드
6. Phase 5: REPORT.md

### 에러 흐름
1. gap-hunter가 모든 후보를 가짜공백으로 기각
2. research-advisor가 목적이 과도하게 광범위함을 진단
3. 리더가 사용자에게 목적 좁히기 요청(예: 특정 유전자/세포타입 한정)
4. 재입력 후 Team A부터 부분 재실행
