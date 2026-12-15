# 55 · Parsec — Secure mobile hosting (attended, Android-first)

**A consent-first design for attended desktop-to-smartphone sessions — an enrolled Android phone as a host in the existing desktop roster, with operating-system approval per session, application-scoped input that fails closed, and five conditions that end the work before it starts**

| | |
|---|---|
| **Recipient** | Parsec — Product, Engineering, Security and Trust teams |
| **Documents** | [`Parsec_Mobile_Host_Proposal_v1.0.pdf`](./Parsec_Mobile_Host_Proposal_v1.0.pdf) — 49 pages |
| **Date** | 15 December 2026 |
| **Submitted** | 2026-12-15 — both of Parsec's official channels were used on the author's instruction: support form at 18:21 KST, `security@parsec.app` at 18:22 KST (see [Submission route](#submission-route-as-verified-on-15-december-2026)) |
| **Length** | 49 pages · B5/JIS 182 × 257 mm · 25 tables · 2 figures · 3 equations · 36 references |
| **Language** | English |
| **Type** | Independent engineering feature proposal, technical-paper format — not commissioned, not affiliated |
| **Author** | Hankil Choi (Hank Choi), Master of Science, Sogang University Graduate School of Virtual Convergence |
| **Status** | Independent. Not affiliated with, requested by or endorsed by Parsec, Unity, Sogang University or MIT. Stated on the first page of the document. |
| **Submission record** | 1) Support form `support.parsec.app/hc/en-us/requests/new` — *Get Help with Parsec Free*, category *General Inquiries*, subject “Independent feature proposal — attended Android mobile hosting (G0 feasibility review)”, attachment `Parsec_Mobile_Host_Proposal_v1.0.pdf` (198,483 bytes); the site returned “Your request was successfully submitted.” at 18:21 KST. The ticket auto-reply “We received your Parsec support ticket” arrived at 18:21:33 KST with **ticket number 3728904**. 2) Mail to `security@parsec.app` at 18:22 KST — subject “Security & Trust pre-review request — independent proposal for attended Android mobile hosting”, same attachment; Gmail message id `1a2790252e98f661`, confirmed in Sent with that recipient and the 198,483-byte attachment. No bounce and no reply at the time of writing. |

## The proposal in one sentence

Give Parsec one narrow reversal of direction — an enrolled Android handset that its owner makes available explicitly, approves per session, and can stop instantly — as a free personal-plan capability, decided by a two-week G0 feasibility review rather than by a shipping commitment.

## Summary (EN)

Parsec's Android application is a client and nothing else. The installation article says so plainly — hosting on Android is not supported — and the host feature matrix lists only Windows and macOS. The asymmetry that follows is that a user can reach a workstation from a phone but not a phone from a workstation, and the tool they reach for instead is a free one they learned in the same mental slot Parsec occupies.

The document asks for one direction only, in the narrowest case it can argue: a phone its owner enrolled, in a session the owner starts and can stop, with input scoped to an application the owner chose. It asks Parsec to decide whether that idea survives a two-week feasibility review (G0) with three permitted outcomes — an Android spike including a view-only prototype, view-only only pending a Play policy position on interactive control, or a recorded decline.

**Design.** An enrolled handset appears in the existing desktop roster. Selecting it *requests* a session rather than starting one, and the owner approves screen capture through the operating system's own per-session dialog. Nothing can be requested at all unless a prominent Mobile Host switch on the handset is on: off by default, restored to off after reboot and after the idle period, and turned on only with the owner's biometric or device credential bound to a keystore key, where a lockout or a biometric re-enrolment leaves availability off and the host key unusable (R15, R16). Turning availability on never yields frames without the separate capture dialog.

Control is a separate grant from capture, enforced locally on the handset and failing closed: if the handset cannot confirm which application is in front, or that application is outside the approved scope, input stops and the desktop shows why. A persistent on-device banner names the controller, and the local stop works without a network path to Parsec.

**Evidence discipline.** Every platform claim comes from a primary source opened on 15 December 2026 — vendor documentation, the operating system's reference pages, the store's published policy, the standards text — and Appendix A logs each source, its date and the exact claim it supports; search-result excerpts were not treated as evidence. Each statement is graded `[verified]`, `[derived]`, `[proposed target]`, `[assumed]` or `[not run]`. Where two official Parsec pages describe peer encryption differently (DTLS 1.2 with AES-128 after a one-time token, versus end-to-end 256-bit AES for native application traffic), the disagreement is recorded rather than smoothed over, and the cipher suite becomes a G0 question instead of a repeated fact.

**Five kill conditions, stated before the design.** Google Play will not permit the accessibility usage that interactive control needs; application scope cannot be enforced well enough that accepted input is trustworthy; a confirmed abuse incident traces to the product's own invitation or approval path; verified unit costs exceed the modelled range by an order of magnitude; free mobile hosting measurably reduces paid desktop hosting without a compensating lift in team trials. K1 and K2 are decisive — if either holds, the rest is a design for something that cannot exist, and it should be closed rather than reduced.

**Excluded outright, not deferred.** Root or elevated privileges; public ADB listeners and TCP/IP debugging ports; any bypass of the lock screen, biometric prompt, passcode or an application's protected surface; capture without the operating system's per-session dialog and a visible on-device indicator; pre-authorising capture for future sessions; collecting transaction approvals, one-time codes, passwords or keystroke content; and any support mode that suppresses the banner, the controller identity or the stop control.

**Commercial placement.** The attended one-to-one case is placed in the free personal plan while every paid tier stays exactly as it is today, argued from Parsec's own licence text (personal use non-commercial; commercial use on Teams and Enterprise) and from unit economics: 1.5 Mbps is 675 MB per relayed hour, about USD 0.034 at 0.05 USD/GB, which with support gives roughly USD 0.14 per active user-month — covered by a conversion rate near 1.7% to the 8.33 USD Individual plan, or 0.46% at the 30 USD Team seat. Every commercial input is labelled an assumption for Parsec's internal data to replace, and the design caps exposure by construction: one host device per account, attended sessions only, direct peer-to-peer first, and a relay allowance.

**Boundaries the document states rather than hides.** No iOS parity: App Store guideline 4.2.7 confines remote-desktop clients that mirror specific software to a user-owned computer or console on a local or LAN-based network. No managed-device consent: `DevicePolicyManager.setScreenCaptureDisabled()` can only disable capture, so MDM cannot arrange consent for the user. And a compromised operating system defeats every control described, which the document says in the threat model instead of claiming otherwise.

## 요약 (KO)

Parsec의 Android 앱은 클라이언트 전용이며 호스트가 될 수 없습니다. 설치 안내 문서가 이를 명시하고, 호스트 기능 표에는 Windows와 macOS만 있습니다. 그 결과 컴퓨터에서 휴대폰으로는 갈 수 없고, 그 반대 방향은 늘 다른 무료 도구가 채웁니다. 본 문서는 방향을 하나만, 주장할 수 있는 가장 좁은 사례로 되돌려 달라고 요청합니다 — 소유자가 등록한 휴대폰, 소유자가 시작하고 멈출 수 있는 세션, 소유자가 고른 앱에 한정된 입력. 결정 요청도 제품 출시 약속이 아니라 2주짜리 G0 타당성 검토를 열 것인지, 그 검토가 세 가지 결과(뷰어 전용 포함 Android 스파이크 승인 / Play 정책 확인 전까지 뷰어 전용만 / 사유를 기록한 거절) 중 하나를 고르게 하는 것입니다.

설계는 기존 데스크톱 목록에 등록된 휴대폰이 나타나되 선택은 세션을 *요청*할 뿐 시작하지 않고, 소유자가 운영체제의 세션별 캡처 대화상자로 승인해야 프레임이 흐릅니다. 휴대폰의 Mobile Host 스위치가 켜져 있지 않으면 요청 자체가 거부되며, 이 스위치는 기본값이 꺼짐이고 재부팅·유휴 후에도 꺼짐으로 돌아가며, 켜는 데에는 키스토어 키에 묶인 생체인증 또는 기기 자격증명이 필요합니다(R15·R16). 입력 권한은 캡처와 분리된 별도 그랜트로 휴대폰에서 로컬로 강제되고, 앞에 있는 앱을 확인할 수 없거나 승인 범위를 벗어나면 입력이 멈추고 데스크톱에 이유가 표시됩니다. 상시 표시 배너가 조종자를 밝히고, 정지 동작은 Parsec 서버 연결 없이 로컬에서 동작합니다.

근거 규율은 사실·도출·제안 목표·가정·미실행을 모두 등급으로 구분하는 방식입니다. 모든 플랫폼 주장은 2026년 12월 15일에 직접 연 공식 원문에서 가져왔고 부록 A에 출처·확인일·그 출처가 지지하는 문장을 기록했으며, 검색 요약문은 근거로 쓰지 않았습니다. Parsec의 두 공식 페이지가 피어 암호화를 다르게 설명하는 지점은 봉합하지 않고 그대로 적어 G0 질문으로 남겼습니다.

설계 전에 다섯 개의 중단 조건을 먼저 못 박습니다 — Play의 접근성 기반 제어 허용 여부, 승인된 입력을 신뢰할 수 있을 만큼 앱 범위를 강제할 수 있는지, 초대·승인 경로에서 비롯된 남용 사고, 모델 범위를 한 자릿수 이상 벗어난 실측 비용, 유료 데스크톱 호스팅을 잠식하면서 팀 전환 증가가 없는 경우. 앞의 두 개가 결정적이며, 둘 중 하나가 참이면 나머지 설계는 존재할 수 없는 것에 대한 설계이므로 축소가 아니라 종료해야 한다고 적었습니다.

무료 티어 배치는 Parsec 자체 약관(개인용 비상업, 상업용은 Teams·Enterprise)과 단위경제로 논증합니다. 1.5 Mbps는 시간당 675 MB, GB당 0.05달러 기준 약 0.034달러이며 지원 비용을 더하면 활성 사용자 1인당 월 약 0.14달러로, 8.33달러 Individual 플랜 전환율 1.7% 또는 30달러 Team 좌석 기준 0.46%면 회수됩니다. 모든 상업 입력은 가정으로 표시해 사내 데이터로 대체하도록 했고, 계정당 호스트 1대·유인 세션 한정·P2P 우선·릴레이 상한으로 노출을 설계상 제한합니다.

경계도 숨기지 않습니다. iOS 동등성은 제안하지 않습니다 — App Store 심사지침 4.2.7이 특정 소프트웨어를 미러링하는 원격 데스크톱 클라이언트를 사용자 소유 컴퓨터·콘솔의 로컬 또는 LAN 네트워크로 한정합니다. 관리기기 동의도 불가능합니다 — `DevicePolicyManager.setScreenCaptureDisabled()`는 캡처를 끌 수만 있고 켤 수는 없으므로 MDM이 사용자를 대신해 동의를 마련할 수 없습니다. 그리고 운영체제가 침해된 기기에서는 이 문서의 모든 통제가 무력하다는 사실을 위협 모델에 적었습니다.

## Structure

| Section | Page |
|---|---|
| Executive Brief — the decision, the evidence grades and the kill conditions | i |
| 1. Problem and Product Thesis | 1 |
| 2. Evidence and Alternatives | 4 |
| 3. Platform Feasibility: Android | 7 |
| 4. iOS and Managed Devices | 10 |
| 5. Requirements and Interaction | 12 |
| 6. Reference Architecture | 15 |
| 7. Session Lifecycle and Authorization | 18 |
| 8. Threat Model | 22 |
| 9. Privacy and Data Handling | 25 |
| 10. Performance Engineering | 27 |
| 11. Verification Protocol | 29 |
| 12. Release Gates and Traceability | 32 |
| 13. The Commercial Case for a Free Tier | 34 |
| 14. Steelman Objections and the Decision Request | 38 |
| A. Source Verification Log | 40 |
| References | 43 |

## Figures, tables and tests

Two TikZ figures (the logical architecture; the session state model), 25 tables, and three numbered equations. Sixteen requirements (R01–R16) map to eighteen tests (T01–T18) in a one-page traceability matrix, and the tests run at named gates: G0 policy read, two weeks; G1 view-only prototype and device matrix, four weeks; G2 scoped input, transport, revocation and relay behaviour, four weeks; G3 internal alpha then opt-in pilot, four weeks; G4 conditional staged release. Mandatory criteria include a stop latency of p95 one second or better with zero accepted input after stop, 95% of eligible session attempts succeeding, and 85% first-time setup completion in the pilot.

## What the document deliberately does not do

- It does not claim a shipping commitment, a performance figure or a measured result: Chapter 11 defines every test and marks all of them `[not run]`.
- It does not claim mobile hosting is solved or uniform for competitors. The comparison covers scope and consent models, not performance, security quality or price, and it notes that TeamViewer's Android host documents manufacturer limits and that Phone Link requires pre-installed Link to Windows on the same Wi-Fi.
- It does not use any internal Parsec document, roadmap, telemetry or incident history; four questions that only Parsec can answer are listed as G0 outputs instead of assumptions inside the design.
- It does not propose unattended access, silent or hidden capture, enterprise fleet management, file transfer, clipboard, audio or camera in the first gate.
- It does not treat the author's degree as anything more than background: the first page states that the document is not a thesis and asserts no affiliation with or endorsement by Parsec, Unity, Sogang University or MIT.

## Submission route, as verified on 15 December 2026

Parsec publishes no feature-request, partnership or engineering channel. The support form at `support.parsec.app` offers exactly four plan-based request types (*Free*, *Warp*, *Teams*, *Teams Enterprise*) and nothing else; `https://parsec.app/.well-known/security.txt` returns 404; and `security@parsec.app` is documented on the official security FAQ for vulnerability reports and security concerns. The form's own note says consumer support runs through Discord and that the ticket form covers account issues, so the ticket was written as an inquiry that carries an explicit request to route it to Product, Engineering or Security and Trust.

On the author's instruction, both of those channels were used on 15 December 2026, about a minute apart, with the same document and a framing written for each audience rather than one message copied twice. The support ticket (18:21 KST) presents the proposal and asks whether a G0 feasibility review is warranted. The mail to `security@parsec.app` (18:22 KST) opens by stating that it is not a vulnerability report but a request for a security and trust pre-review of an independent design, and for that audience summarises the threat model, the two independent gates, the Play-policy position and the free-tier boundary. A third route — a named person reached through a professional network — was not pursued. The draft message and the route analysis prepared with the document stay in the working package, not in this archive.

## Privacy note

Contains the author's name (Hankil Choi), degree (Master of Science, Sogang University Graduate School of Virtual Convergence) and the contact address already published in the root README. No phone number, home address, resident registration number, date of birth, account or card number, device identifier or internal path appears in the document or in its metadata, which carries only the title, author and subject. Every company, product and standard named is public.

## Elsewhere in this archive

Other proposals to Parsec:

- [12 · An ultra-light ‘ParsecBook’](../12-parsecbook-ultralight-laptop/) — 2025-06-15
- [13 · Korean/English key switching in remote sessions](../13-parsec-korean-english-key-switch/) — 2025-07-01
- [35 · Recovering a host after a Windows Update reboot](../35-parsec-windows-update-reboot-recovery/) — 2026-05-28

This is the first Parsec proposal in this archive submitted as a PDF paper rather than as mail text, and the first that argues a commercial placement (free tier) alongside its engineering design.
