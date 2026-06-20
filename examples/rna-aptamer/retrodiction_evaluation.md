# Retrodiction 외부타당도 — 통합 (N=11, 독립 2세트)

**프로토콜:** held-out 2026 논문(knowledge cutoff 이후, 코퍼스 외)의 *동기만* blinded 입력 → 우리 파이프라인 예측 → 실제 대조. 같은 논문으로 **생성자 단독(②) vs +평가자(③)** 비교 = Gen≠Eval ablation. rubric HIT 1 / PARTIAL 0.5 / MISS 0.

## 핵심 결과 — 평가자 효과 (독립 2세트 재현)

| 세트 | 생성자 단독 ② | +평가자 ③ | **평가자 효과** |
|------|:----:|:----:|:----:|
| 파일럿 N=3 (3차원: gap·approach·hyp) | 50% (4.5/9) | 83% (7.5/9) | **+33** |
| 신규 N=8 (approach 전용, 더 깨끗) | 69% (5.5/8) | **94%** (7.5/8) | **+25** |

**→ 평가자 추가 = +25~33점, 2세트 독립 재현.** 생성자 단독은 과확신해 정답을 직접 기각, 독립 평가자가 복원하면 83~94%로 회복.

## N=8 평가자가 복원한 정답 (모두 실제와 일치)
- **E5**(theophylline DR↑): 생성자=re-SELEX 1순위 → 평가자="ligand structure-based 개조를 1순위로" → **실제=합성 4-quinazolinone ligand.** ✓
- **E6**(mammalian tet 민감도): 생성자=aptazyme/RBS → 평가자="-1PRF 결합 복원" → **실제=tet aptamer+-1PRF.** ✓
- **E8**(T-box antibacterial): 생성자=FBDD 소분자(펩티드 기각) → 평가자="polyamine 펩티드 복원" → **실제=polycationic 펩티드.** ✓
- (E2·E3·E4·E7은 생성자 단독으로 이미 HIT.)

## 평가자 메타진단 → 적용한 보완
체계적 약점: 생성자(hypothesis-architect)가 **RNA측 engineering(re-SELEX·domain-swap·pocket변이)을 1순위로 과대평가, ligand/chemistry측 handle 과소평가** → E5·E8에서 정답(ligand·peptide) 기각. **반영(agents/hypothesis-architect.md):**
1. 과확신 금지 — 경쟁접근을 domain-luminary 검증 전 기각 금지, confidence 표기 + 차순위 유지.
2. RNA측 vs ligand/chemistry측 **항상 병렬 평가** — 검증된 aptamer asset 재진화 전 ligand-side 합리설계 먼저 소진.

## 정직한 한계
- N=11·단일 도메인(RNA synbio)·채점자 비독립(rubric 명시). "구조적 신호"이지 정밀 벤치마크 아님.
- 파일럿 N=3에 memorization 1건(P3) 플래그. N=8은 특정논문 인용 금지 + 코퍼스 외로 통제(오염 신호 없음).
- ②는 "1순위 단일 못박기" 채점이라 approach 다수성에 불리한 면 있음 — 그래서 ③(평가자 복원)이 공정한 파이프라인 성능.

## 결론
**우리 하네스의 핵심 설계(생성과 평가의 물리적 분리)가 held-out 외부 데이터 N=11에서 +25~33점의 측정 가능한 가치를 가짐.** 평가가 동시에 생성자의 체계적 편향(ligand측 과소평가)을 드러냈고, 그 보완을 에이전트에 반영함. 다음: N=20+·다도메인·독립 채점자로 정밀화.
