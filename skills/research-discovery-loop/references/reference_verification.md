# Reference Verification Gate — 보고서 레퍼런스 검증

LLM은 그럴듯하지만 **존재하지 않거나(78~90% 조작 가능), 저자·연도·DOI가 바뀌었거나, 주장과 무관한** 인용을 만든다. NeurIPS 2025에서도 조작 citation이 peer review를 통과했다. 그래서 REPORT.md를 확정하기 전, 사용한 모든 레퍼런스를 검증한다. [scite.ai](https://scite.ai), [SemanticCite](https://arxiv.org/abs/2511.16198), [CiteAudit](https://arxiv.org/abs/2602.23452) 방법을 4계층으로 적용한다.

## 4계층 검증 (CiteAudit식 파이프라인)

| 계층 | 무엇을 확인 | 방법 | 실패 시 |
|------|-----------|------|--------|
| **L1 존재** | DOI/PMID가 실재하는가 | `scripts/verify_references.py` (Crossref + Europe PMC) | `NOT_FOUND` → **삭제**(조작) |
| **L2 메타데이터 일치** | 인용한 제목/저자/연도가 식별자와 맞는가 | 동 스크립트(title 유사도) | `TITLE_MISMATCH` → 식별자·인용 수정 |
| **L3 무결성** | 철회/정정되지 않았는가 | 동 스크립트(retraction 플래그) + [Retraction Watch] | `RETRACTED` → **삭제** |
| **L4 근거(grounding)** | 그 논문이 우리 주장을 *실제로 뒷받침*하는가 | **에이전트가 full-text/abstract 읽고 판정** | `unsupported` → 주장 수정/삭제 |

L1–L3는 스크립트로 자동, **L4는 LLM이 직접 읽어야 한다**(존재 확인≠내용 확인). SemanticCite식 4분류로 라벨: `supported / partially_supported / unsupported / uncertain`.

## 절차

1. REPORT.md의 모든 in-text citation을 추출해 `_workspace/research_loop/_refs.csv`(컬럼 `id,title`)로 모은다. `id`=DOI/`PMID:n`/`arXiv:n`.
2. `python3 scripts/verify_references.py _refs.csv > _ref_audit.json` 실행 → L1~L3 자동 판정.
3. `NOT_FOUND`·`RETRACTED`는 보고서에서 **제거**, `TITLE_MISMATCH`는 식별자/문장 수정.
4. L4: 살아남은 각 인용에 대해, 그 주장을 뒷받침하는 구절을 원문에서 확인(literature-recon §6 RCS 재사용). `unsupported`면 주장을 약화/삭제, `uncertain`이면 보고서에 한계로 명시.
5. REPORT.md 말미에 **레퍼런스 검증 표**를 첨부: 각 인용 → `VERIFIED / 수정됨 / 제거됨` + L4 라벨. 검증 안 된 주장은 본문에 남기지 않는다.

## 원칙
- **존재 확인만으로 끝내지 않는다.** DOI가 resolve돼도 그 논문이 우리 주장을 말하지 않으면 무효(L4).
- 프리프린트·arXiv는 스크립트가 자동 확정 못 하므로(`MANUAL_ARXIV`) 수동 확인.
- 검증 비용보다 조작 인용 1건이 보고서 신뢰를 무너뜨리는 비용이 크다. 게이트는 생략하지 않는다.
- 이 게이트는 literature-recon §6(retraction)과 중복 점검이다 — 수집 시 1차, 보고 시 최종, 이중 안전망.

[Retraction Watch]: https://retractionwatch.com
