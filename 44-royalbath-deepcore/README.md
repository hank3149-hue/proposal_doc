# 44 · Royal & Company (로얄앤컴퍼니) — DeepCore urinal

**DeepCore — 초심도 유도형 저비산 남성 소변기 설계 제안 / A deep-capture, tangential-flow urinal concept for splashback suppression**

| | |
|---|---|
| **Recipient** | 로얄앤컴퍼니(주) · Royal & Company Co., Ltd. — 위생도기 연구개발·제품개발·디자인·상품기획 담당 부서 |
| **Documents** | [`DeepCore_Urinal_Design_Proposal_KO.pdf`](./DeepCore_Urinal_Design_Proposal_KO.pdf) — 28 pages (front matter in roman numerals, 20 numbered) |
| **Date** | 13 September 2026 |
| **Submitted** | 2026-09-13 13:08 KST |
| **Language** | Korean |
| **Type** | Technical design proposal for a product concept (not commissioned, not a patent filing) |
| **Submission record** | Emailed 13 September 2026, 13:08 KST, to `shop@iroyalbath.com` with the subject *[기술·제품개발 제안] 초저비산 남성 소변기 DeepCore 설계 제안 – 최한길*, as `deepcore_royalbath_proposal.pdf` (2,363,375 bytes). The accompanying mail asked that it reach the sanitary-ware R&D, product development, design or product planning team. |

## The situation

Splashback from urinals is normally managed by the user's aim and by cleaning routines, not by the shape of the fixture. A 2025 *PNAS Nexus* study by Thurairajah et al. showed theoretically and experimentally that splash is markedly suppressed when the fluid hits a surface at a low incidence angle (about 30° or less), and that a shape applying the principle recorded roughly 1.4% of the splash mass of commercial comparison fixtures.

The document takes that result as a starting point and then attacks the obvious misreading of it. Depth alone is not enough: a deeper capture chamber can increase the falling speed and create secondary splash at the bottom. What matters is that the final impact point is removed and that the flow stays attached to a curved surface, tangentially, all the way into the drain.

## Proposed concept

**DeepCore = Deep Capture + Tangential Guidance + Anti-Rebound Pocket + Hidden Offset Drain**, built from five subsystems:

1. a high front splash shield that blocks the steep-angle view and impact;
2. a seamless continuous inner surface so the stream is not scattered by seams;
3. a long descending guidance ramp that carries the flow downward over a long distance;
4. an ultra-deep capture chamber that receives the liquid without a flat floor impact;
5. an anti-rebound curved pocket plus an indirect, hidden offset drain, so the last collision point and the visible drain both disappear — a shape that also reads as cleaner and more private.

Every dimension and figure in the document is stated as a **design target and initial verification range**, not as a performance claim or certification value.

## Engineering and evidence discipline

- **Fluid-dynamics basis:** jet trajectory and local incidence angle, normal velocity and impact energy, the Weber number and the "normal impact component" — with a worked explanation of why "make it deeper" fails on its own.
- **Failure modes first:** an FMEA that removes failure modes (splash at the bottom, pooling, cleaning access, drain clogging) before optimising the target metric.
- **Prior art:** existing patents on concave rear walls and vertical ridges (US7992231B2) and on splash-prevention apparatus (US10612226B2) are acknowledged, with an explicit FTO (freedom-to-operate) review required before commercialisation.
- **Verification plan in three phases:** Phase 1 CFD/VOF shape optimisation; Phase 2 transparent prototype with high-speed camera; Phase 3 quantitative splash-mass and droplet-distribution measurement with a stated statistical design.
- **Manufacturability as a design input:** ceramic forming and firing, cleaning-water design, cleanability ("the deeper it gets, the simpler it must be"), two installation platforms, and KS L 1551 sanitary-ware scope.
- **Commercial realism:** product positioning inside Royal's line-up, a 12-month recommended roadmap, and decision gates at which the project can be stopped.

## Structure

| Section | Page |
|---|---|
| 제안 요약 | i |
| 1 문제 정의와 제안 목적 (왜 기존 소변기는 튀는가 · 제안 적합성 · 설계 목표) | 1 |
| 2 유체역학적 설계 근거 (제트 궤적, 법선 속도·충돌 에너지, Weber 수, "더 깊게"의 한계) | 3 |
| 3 DeepCore 제안 구조 (5개 핵심 서브시스템, 개념 렌더링, 초기 아이디어에서의 수정점) | 6 |
| 4 형상 설계 요구 조건 (설계 변수, 표면 처리, 비가시 배수부, 2개 설치 플랫폼) | 9 |
| 5 비교 평가와 실패 모드 분석 (기존형·단순 심도형·DeepCore, FMEA, 특허 선행기술) | 11 |
| 6 검증 계획: CFD에서 실물까지 (Phase 1–3, 통계 설계) | 13 |
| 7 제조·세정·설치 관점의 현실화 | 15 |
| 8 Royal 제품 전략과 개발 로드맵 (포지셔닝, 12개월 로드맵, 의사결정 게이트) | 16 |
| 9 결론 및 제안 사항 | 18 |
| A 개념 요구사항 추적표 | 19 |
| B 참고용 계산표 | 20 |

## 요약 (KO)

소변기 비산은 지금까지 사용자의 조준 습관과 청소 주기로 관리되어 왔습니다. 2025년 *PNAS Nexus*의 splash-free urinal 연구는 충돌각이 약 30도 이하일 때 비산이 현저히 줄고, 그 원리를 적용한 형상이 상용 비교군 대비 약 1.4% 수준의 비산량을 기록했음을 보였습니다. 이 제안은 그 근거를 출발점으로 삼되, 깊은 포집 공간이 오히려 낙하 속도를 높여 최하부에서 2차 비산을 만들 수 있다는 실패 모드까지 설계에 포함합니다. 핵심은 깊은 포집(Deep Capture) + 접선 유도(Tangential Guidance) + 반발 억제 포켓(Anti-Rebound Pocket) + 비가시 오프셋 배수(Hidden Offset Drain)의 결합이며, 전면 스플래시 실드·매끄러운 연속 내면·장거리 하향 유도 램프·초심도 포집 챔버·반발 억제 포켓과 간접 배수로의 다섯 서브시스템으로 구성됩니다. 문서의 수치와 치수는 성능 주장이 아니라 검증용 초기 범위이며, CFD(VOF) → 투명 시제품·고속 촬영 → 정량 비산 질량·방울 분포 시험의 3단계 검증과 도기 성형·소성·세정·설치성, 선행 특허 FTO 검토, 12개월 로드맵과 의사결정 게이트를 함께 제시했습니다.

## Privacy note

Contains the author's name (최한길 / Hankil Choi), email address (hank3149@gmail.com), degree (서강대학교 가상융합전문대학원 석사) and a short professional background line (3D/2D graphic designer, former TA/RA/PA, former CDO, founder/planner). No phone number, home address, resident registration number, date of birth, account number, or device identifier. The two embedded images are a product concept rendering and a side-view diagram; no personal photograph or location metadata is included.
