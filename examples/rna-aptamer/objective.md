# 연구 목적 (objective)

## 한 줄
양자컴퓨팅 + AI로 **기존 특허를 회피**하면서, **FDA 승인 약물**(tetracycline, acyclovir 등)에 반응해 **유전자 발현을 구조적으로 정교하게 조절**하는 **RNA aptamer(및 kissing-loop 상호작용)**를 개발한다.

## 분야/도메인
RNA 합성생물학 — small-molecule-responsive riboswitch/aptamer, RNA tertiary 상호작용(kissing-loop), aptamer 설계(SELEX/in silico), 양자컴퓨팅 기반 RNA 구조·결합 예측, 특허 landscape 분석. (※ splicing 아님 → 대가 식별은 aptamer/riboswitch 분야로)

## 요청 산출물
1. **Feasibility 검토** — 각 축의 기술적 실현 가능성 (현 SOTA 대비)
2. **개발 전략 수립** — 채택 가설 + 최단 검증 경로 + readout + 통계/그림 계획

## 핵심 축 (분해)
- A. small-molecule-responsive riboswitch/aptamer 합성생물학 (ligand→구조변화→발현조절)
- B. kissing-loop tertiary 상호작용 기반 정교한 스위칭 설계
- C. SELEX / in silico aptamer 설계 (FDA 약물 ligand 대상)
- D. 양자컴퓨팅 기반 RNA 2차/3차 구조·ligand 결합 예측 (QC가 고전 대비 이득 있는가?)
- E. 특허 landscape 회피 (tet-riboswitch 등 기존 IP 우회 가능 여부)

## 제약/메모
- 약물은 **이미 FDA 승인** (tetracycline=항생제, acyclovir=항바이러스) → 인체 적용 시 안전성·약동학 알려짐 (장점)
- "구조적으로 매우 정교한 조절" = dose-dependent, 빠른 동역학, 낮은 누설(leakage), 높은 dynamic range
- readout 선호: 미정 (experiment-designer가 제안 — luciferase/형광 reporter 유력)
- 자체 데이터: 없음 → 공개 데이터/in silico 우선

## 수렴 기준 (Phase 4.5)
채택 가설이 분야 대가 통과 + rigor 치명결함 없음 + 1차 readout이 경쟁가설 구별 가능 + 실행 가능 자원 존재.
