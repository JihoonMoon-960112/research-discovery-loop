# Manuscript Gates — review → revise → finalize (경량 흡수)

REPORT.md를 "초안"으로 보고, [academic-research-skills](https://github.com/Imbad0202/academic-research-skills)의 `academic-pipeline` 후반 게이트(review·revise·finalize)를 **경량**으로 흡수한다. 논문 전체를 쓰지는 않는다 — REPORT의 신뢰도와 완성도를 게이트로 끌어올린다.

핵심 원칙(ARS): **2단계 review + revision patch(최대 2라운드) + 최종 무결성 게이트 + 사람 확인 체크포인트.**

## 게이트 1 — 2단계 Review (two-stage)

REPORT 초안 확정 후 두 번 본다(ARS `two_stage_review_protocol`).

1. **1차 풀 리뷰:** reviewer-rigor(통계·대조군·confounder) + domain-luminary(분야 타당성)가 독립 채점. 5차원 점수 + 수정 요구. (생성자 ≠ 평가자 유지.)
2. **2차 집중 검증 리뷰:** revision 반영 후, *바뀐 부분만* 다시 확인(전체 재리뷰 아님). 1차 지적이 실제로 닫혔는지 verify.

산출: `_workspace/research_loop/07_review/review_round{1,2}.md` (차원별 점수 + must-fix/nice-to-have).

## 게이트 2 — Revision Patch 루프 (최대 2라운드)

ARS `revision_patch_protocol` + `revision_response_template`:
- 리뷰 지적을 **패치 단위**로 처리(전체 재작성 금지 — 외과적). 각 지적 → {수정 위치, 변경 내용, 근거}.
- **Reviewer response 표** 작성: 지적 | 대응(수정/반박) | 위치. 반박이면 근거 명시.
- 최대 2라운드. 2라운드 후 잔여는 "한계"로 명시(무한 루프 금지).

산출: `_workspace/research_loop/07_review/revision_response.md`.

## 게이트 3 — 최종 무결성 (finalize)

ARS `integrity_review_protocol` — **review·revise로 본문이 바뀌었으니 인용·데이터를 다시 100% 검증**한다.
1. 레퍼런스 재검증: `scripts/verify_references.py`로 (revision에서 추가/변경된 인용 포함) 전체 재실행. NOT_FOUND/RETRACTED 0 확인.
2. 데이터 정합: 본문 수치 ↔ 06_analysis 산출 일치 확인(revision 중 숫자 drift 방지).
3. claim grounding: 핵심 주장이 검증된 인용으로 뒷받침되는지(L4) 재확인.

게이트 통과 못 하면 finalize 불가 — 해당 인용/주장 제거 후 재검증.

## Finalize

- REPORT.md를 최종본으로 잠그고, `REPORT_final.md` + 검증 표(§7) 갱신.
- (선택) ARS식 **Process Record**: 이 루프의 사람-AI 협업 이력 한 페이지 요약(어느 게이트에서 무엇이 바뀌었나) → 재현성·감사.
- 그다음 Phase 5 PPT 산출(Claude pptx 스킬).

## 사람 확인 체크포인트

각 게이트 종료 시 사용자에게 1줄 보고 + 확인:
- "1차 리뷰 평균 X/5, must-fix N건 — revision 진행?"
- "최종 무결성: ref M/M VERIFIED — finalize?"
강요하지 않되 기회를 준다(ARS의 mandatory confirmation을 경량화).

## 데이터 흐름 (Phase 5 확장)

```
REPORT 초안 → [게이트1 2단계 review] → [게이트2 revision patch ≤2] → [게이트3 무결성 재검증] → REPORT_final → PPT
```
재사용: reviewer-rigor·domain-luminary(평가), verify_references.py(무결성). 신규 파일 없이 기존 자산으로 게이트만 구성.
