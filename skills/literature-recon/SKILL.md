---
name: literature-recon
description: "biorxiv/arxiv/PubMed/Europe PMC 문헌 검색과 인용그래프(references/cited-by) 추적, 연구흐름 지도화, 공개 데이터셋(GEO/SRA/ENA) 확인을 수행하는 스킬. 무료 public REST API(Europe PMC, Semantic Scholar Graph, OpenAlex, arXiv, bioRxiv) 사용법과 인용 계보 추적·gap 탐지 방법론을 제공한다. 문헌조사, 인용 추적, 연구흐름 파악, 데이터셋 확인, gap 분석이 필요할 때 반드시 사용. literature-scout/gap-hunter 에이전트가 참조."
---

# Literature Recon — 문헌 정찰 & 인용 추적

연구 목적/가설에서 출발해 다중 소스 문헌을 검색하고, 인용관계를 타고 연구흐름을 복원하며, gap과 데이터셋을 확인하는 방법론. 모든 도구는 **무료·키 불필요**(curl/WebFetch).

## MCP 우선 사용

전용 MCP가 연결되어 있으면 REST보다 우선한다(rate limit·파싱 부담↓). 사용 가능 시 후보: Semantic Scholar MCP, OpenAlex MCP, PubMed/NCBI MCP, `mcp__bgpt__search_papers`(BiomedGPT). MCP가 없으면 아래 REST API로 진행한다. ToolSearch로 `paper`/`pubmed`/`arxiv`/`scholar` 키워드를 한 번 확인한 뒤 폴백.

## 1. 검색 — 소스별 엔드포인트

| 소스 | 커버리지 | 엔드포인트 |
|------|---------|-----------|
| **Europe PMC** | PubMed + PMC + 프리프린트(bioRxiv/medRxiv) 통합, 인용 지원 | `https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=...&format=json&resultType=core` |
| **Semantic Scholar** | 전분야 + 인용그래프 + 저자지표 | `https://api.semanticscholar.org/graph/v1/paper/search?query=...&fields=title,year,citationCount,authors,externalIds` |
| **OpenAlex** | 전분야, works/authors, 무제한(메일 권장) | `https://api.openalex.org/works?search=...&sort=cited_by_count:desc` |
| **arXiv** | CS/물리/수학/통계/q-bio | `https://export.arxiv.org/api/query?search_query=all:...&sortBy=relevance` |
| **bioRxiv/medRxiv** | 생명·의학 프리프린트 | `https://api.biorxiv.org/details/biorxiv/{DOI}` (DOI별), 검색은 Europe PMC가 우월 |

검색 전략:
- 동의어·약어·MeSH를 확장한 OR 쿼리를 구성한다. 실제 쿼리 문자열을 산출물에 기록(재현성).
- 최소 2개 소스 교차. 생의학은 Europe PMC 主, 전분야 인용은 Semantic Scholar 主.
- 인용수 desc 정렬로 seminal 포착 + 최근 2년 필터로 frontier 포착, 양쪽 모두 수집.

예시(Europe PMC, JSON):
```bash
curl -s 'https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=HNRNPC%20alternative%20splicing&format=json&pageSize=25&resultType=core' \
 | python3 -c "import sys,json;[print(f\"{r.get('citedByCount',0)}\t{r.get('pubYear')}\t{r.get('authorString','')[:40]}\t{r.get('title','')[:80]}\t{r.get('doi','')}\") for r in json.load(sys.stdin)['resultList']['result']]"
```

## 2. 인용그래프 추적 (연구흐름 복원의 핵심)

seminal 논문에서 양방향으로 타고 들어간다:
- **references (과거 계보):** 이 논문이 무엇 위에 섰는가
- **citations / cited-by (미래 영향):** 이 논문에서 무엇이 파생됐는가

Semantic Scholar (paperId는 DOI/arXiv/PMID 접두 허용: `DOI:10.x`, `arXiv:1234`, `PMID:123`):
```bash
# cited-by (이 논문을 인용한 후속 연구)
curl -s 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1038/nature11233/citations?fields=title,year,citationCount&limit=50'
# references (이 논문이 인용한 선행 연구)
curl -s 'https://api.semanticscholar.org/graph/v1/paper/DOI:10.1038/nature11233/references?fields=title,year,citationCount&limit=50'
```
Europe PMC 인용(생의학):
```bash
curl -s 'https://www.ebi.ac.uk/europepmc/webservices/rest/MED/{PMID}/citations?format=json'
curl -s 'https://www.ebi.ac.uk/europepmc/webservices/rest/MED/{PMID}/references?format=json'
```

추적 절차:
1. 목적 키워드로 top-cited 3~5편을 seed로 선정.
2. 각 seed의 references에서 반복 등장하는 foundational 논문 = 분야의 뿌리.
3. 각 seed의 cited-by에서 최근·고인용 논문 = 현재 frontier.
4. 노드(논문)+엣지(인용)를 `citation_graph.md`에 기록. 반복 등장 저자 = 주요 그룹.
5. 번들 스크립트 `scripts/trace_citations.py`로 seed DOI 리스트의 그래프를 자동 수집 가능.

## 3. 연구흐름 지도화

시간축으로 정리: **개념 등장(foundational) → 확장기(method/scale-up) → 현재 frontier → 미해결**. 각 단계에 대표 논문·그룹·전환점(turning point)을 표시. 상충 결론·재현 실패·"future work"는 gap 후보로 별도 표시.

## 4. Gap 탐지 방법론 (gap-hunter)

gap을 4유형으로 분류: (a) white space(미탐색), (b) 상충/재현실패, (c) 방법론 한계, (d) 미통합. 각 후보 gap은 3중 검증:
1. **진짜인가** — 그 질문이 이미 답해지지 않았는지 타깃 재검색(부정 검색: `"질문" NOT review`).
2. **지금 답할 수 있나** — 데이터/방법 가용성(§5).
3. **중요한가** — impact(분야 전환 가능성).

우선순위 = `impact × feasibility × 목적정합성 ÷ 경쟁강도`. 가짜 공백(이미 풀림/답 불가/무의미)은 기각 사유와 함께 제거.

## 5. 데이터셋 확인

| 리포지토리 | 용도 | 조회 |
|-----------|------|------|
| **GEO** | expression/omics 시리즈 | `https://www.ncbi.nlm.nih.gov/geo/` E-utilities `esearch?db=gds&term=...` |
| **SRA/ENA** | raw sequencing | ENA: `https://www.ebi.ac.uk/ena/portal/api/search?result=read_study&query=...` |
| **ArrayExpress/BioStudies** | functional genomics | BioStudies API |
| **Zenodo/figshare** | 일반 연구데이터 | Zenodo REST `https://zenodo.org/api/records?q=...` |
| **대형 코호트** | TCGA/GTEx/UK Biobank/ENCODE | 해당 포털 |

각 데이터셋은 accession·샘플 수·assay·메타데이터 완전성·라이선스/접근제한을 확인. 없으면 "데이터 생성 필요"로 분류하고 최소 규모를 추정.

## 6. 증거 기반 정독 & 무결성 (PaperQA2식 RAG)

검색으로 모은 논문을 *요약만 하고 끝내지 않는다.* [PaperQA2](https://github.com/Future-House/paper-qa)의 3단계를 따른다: **검색 → 증거 수집 → 답 생성**.

1. **증거 수집(RCS = Retrieval + Contextual Summarization):** 핵심 주장은 full-text(또는 abstract+figure legend)를 가져와 질문 맥락에서 청크별로 점수화·재랭킹하고, 관련 청크만 요약한다. 전체 요약보다 질문-특이적 증거를 우선한다. full-text 접근은 Europe PMC `…/{PMID}/fullTextXML`, PMC OA, Unpaywall, bioRxiv PDF.
2. **근거 부착(grounding):** 모든 주장에 in-text citation을 단다. 검색된 구절로 뒷받침되지 않는 문장은 쓰지 않는다(환각 방지). 출처 없는 일반화 금지.
3. **무결성 점검:** 핵심 인용 논문은 **retraction(철회)/correction 여부**를 확인한다(PubMed `pubtype=Retracted Publication`, Retraction Watch, Crossref `update-to`). 철회 논문 위에 가설을 세우지 않는다. 프리프린트는 peer-review·후속 출판 여부를 명시.
4. **Agentic 쿼리 정제:** 1차 검색이 부실하면 결과를 보고 쿼리를 재구성해 반복한다(동의어 추가, 상·하위 개념 이동, 인접 분야 확장). 수렴할 때까지 정제.

## 7. Novelty 체크 (AI-Scientist식, gap-hunter용)

[AI-Scientist](https://github.com/SakanaAI/AI-Scientist)는 아이디어를 좇기 전 Semantic Scholar/OpenAlex로 **중복(이미 연구됨) 여부를 먼저 검증**한다. gap-hunter는 각 후보 gap·가설에 대해 동일하게: Semantic Scholar `paper/search`로 근접 연구를 조회하고, 충분히 유사한 선행연구가 있으면 그 gap을 "가짜 공백"으로 기각하거나 차별화 지점을 명시한다. novelty는 주장하지 말고 **검색으로 증명**한다.

## 산출물 표준

- `papers.csv` 컬럼: `title,authors,year,venue,doi_or_id,citations,source,is_preprint`
- 모든 주장에 식별자+인용수: `[저자 연도, DOI/PMID/arXivID, 인용수]`
- 검색 쿼리 문자열을 산출물에 기록(재현성).

## 참고

- 인용그래프 자동 수집 스크립트: `scripts/trace_citations.py` (seed DOI 리스트 → references/cited-by JSON)
- 소스별 상세 필드·rate limit·페이지네이션: `references/api_details.md`
