# 05 · SOCAR (쏘카) — Handler Operations

Two documents submitted to SOCAR on the same day, addressing the same population (vehicle handlers, 핸들러) from two angles: the cost and friction of a handler's working day, and the relocation supply that a handler's own movement between appointments could provide.

| | |
|---|---|
| **Recipient** | SOCAR (쏘카) — operations and service planning |
| **Documents** | ① [`SOCAR_Handler_Operations_Improvement_KO.pdf`](./SOCAR_Handler_Operations_Improvement_KO.pdf) — 16 pages<br>② [`SOCAR_Handler_Day_Route_Orchestration_KO.pdf`](./SOCAR_Handler_Day_Route_Orchestration_KO.pdf) — 25 pages |
| **Date** | 26 October 2026 (both) |
| **Submitted** | 2026-10-26 14:14 KST |
| **Language** | Korean |
| **Type** | Operations improvement proposal · vehicle-operations/dispatch product proposal |

## Submission record

- **① Operations improvement** — emailed 26 October 2026 14:40 with the subject *[보완본 전달] 쏘카 핸들러 운영 효율화 및 현장 비용 처리 개선 제안*, as `[보완본] 쏘카 핸들러 운영 개선 제안서.pdf`. This is the revised edition of the proposal first sent the same day at 14:14; only the revised edition is archived here.
- **② Day Route Orchestration** — emailed 26 October 2026 16:08 with the subject *[신규 서비스·운영 개선 제안] 쏘카 핸들러 일정 기반 경로·차량 이동 오케스트레이션*, as `SOCAR_Handler_Day_Route_Orchestration_Proposal_Refined.pdf`.

## ① Handler operations improvement (16 pages)

**Diagnosis.** Handlers front business parking costs from their own money; field problems that need an instant decision (full lot, blocked access, vehicle-location or address mismatch) run through a long support path; the drive time shown on screen differs from the time actually invested; an app error or a failed photo upload turns into a settlement and liability dispute rather than an evidence problem; and electric, late-night, and high-value vehicles are not the same job at the same distance.

**Intervention, in cost order.** Ask first whether the fuel card already mounted in every vehicle can absorb business parking — before proposing any new card, considering that it may be fuel-only by contract or may not support parking-merchant approval, in which case an integrated business card, direct parking partnership, or mission-limited virtual payment follow in sequence. Then: classify repeat exceptions by cause so support load falls without adding agents; add a fast voice path for accident, breakdown, and return-blocked cases; verify progress by mission state rather than a timer so handler autonomy is preserved; show mission information close to the real workload with estimates marked as reference only; confirm **server receipt** of photos rather than capture; and show the progress of an exception refund.

**Decision framing.** What the company has to judge is total cost, not convenience — with the internal data needed to judge it named explicitly, and a 90-day limited pilot (baseline in weeks 1–2, card-extension feasibility in weeks 3–5, application only in areas with enough parking incidence in weeks 6–9, scale decision by numbers in weeks 10–13).

## ② Day Route Orchestration — Day Route Planner (25 pages)

**Hypothesis.** A handler's personal movement between the places they already have to be could be converted into vehicle-relocation supply, reducing unaccepted and expired missions, surge pricing, and manual dispatch intervention. The value is admitted only as a net increase in completed missions against a control group — never as screen usage.

**Design.** The handler enters the day's places and times, or imports them from Google Calendar; the system finds vehicle-movement missions that fit between consecutive appointments and proposes a few routes within the constraint of not being late for the next appointment. **Acceptance is always the handler's own action.** The engineering core is a resource-constrained shortest-path formalization with rolling-horizon replanning, replanning triggers and notification suppression, Google Calendar integration, and a ChatGPT/MCP integration surface that never hands a Google token to ChatGPT.

**Security and privacy.** Connection is initiated by the user inside an authenticated SOCAR session with state and PKCE; external accounts are identified by Google ID token `sub`, not email, and are never auto-merged; refresh tokens are envelope-encrypted in a store only the Calendar adapter can reach; analytics are pseudonymized and grid-aggregated so individual movement histories cannot be reconstructed; audit logs omit tokens, precise addresses, and event content. Legal review points under Korea's location-information law are flagged rather than assumed.

**Falsification first.** The first phase is not development but offline simulation on historical mission data, with a stop condition per stage and a rollback path at each step, an economics model, and a dedicated section that attempts to refute the whole proposal.

## Structure

**① Operations improvement** — 한눈에 보는 제안 (p1) · 현재 운영 구조에서 확인되는 개선 지점 (p4) · 우선 검토안: 기존 주유카드의 업무 범위 확장 (p5) · 현장 예외 처리 (p7) · 핸들러의 자율성을 해치지 않는 시간 설계 (p8) · 미션 정보 (p9) · 증빙과 정산 재작업 (p10) · 함께 검토할 운영 과제 (p10) · 총비용 판단과 내부 데이터 (p11) · 90일 제한 파일럿 (p12)

**② Day Route Orchestration** — 요약 (p1) · 가치 가설과 반증 조건 (p4) · 제품 설계 (p7) · 최적화 정식화 (p8) · Rolling Horizon 운영 (p11) · Google Calendar 연동 (p12) · ChatGPT 연동 (p13) · 시스템 아키텍처 (p15) · 보안·개인정보·남용 방지 (p17) · 시나리오 네트워크(SNM) (p18) · 4D Ontology 검토 (p20) · 경제성 모델 (p21) · 단계적 도입과 실험 설계 (p22) · 제안 전체에 대한 반증 시도 (p23) · 결론 (p24)

## 요약 (KO)

같은 날 같은 대상에게 낸 두 문서입니다. ①은 핸들러의 하루에서 새는 비용과 시간을 다룹니다. 업무상 주차비를 개인 돈으로 먼저 내고, 만차·출입불가·위치불일치 같은 즉시 판단이 필요한 문제가 긴 상담 경로를 거치고, 화면의 운전 시간과 실제 투입 시간이 다르며, 앱·사진 전송 실패가 정산·책임 분쟁으로 번집니다. 제안의 순서는 비용 순입니다 — 새 카드를 만들기 전에 **차량에 이미 비치된 주유카드**로 업무상 주차를 처리할 수 있는지 먼저 확인하고, 안 되면 통합 업무용 카드·제휴 주차·미션 한정 가상결제로 넘어갑니다. ②는 핸들러가 어차피 움직여야 하는 일정 사이의 이동을 **차량 재배치 공급**으로 바꿀 수 있는지 묻습니다. 일정을 입력하거나 Google Calendar에서 불러오면 늦지 않는 범위의 동선 몇 개를 제안하고, **수락은 언제나 핸들러가 직접** 합니다. 첫 단계는 개발이 아니라 과거 미션 데이터 오프라인 시뮬레이션이며, 단계마다 중단 조건과 롤백 경로, 그리고 제안 전체를 반증하는 절을 따로 두었습니다.

## Privacy note

Both documents carry only the author's name, degree, and a public contact address (hank3149@gmail.com); the route proposal labels the field 연락처 with that same email. No phone number, home address, identification number, bank or card number, or device identifier. Both state explicitly that they rely on public operating guides and conceptual design and do not assert SOCAR's internal systems, data, or contract terms as fact.
