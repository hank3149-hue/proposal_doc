# 51 · Pickle — next-generation agent architecture

**피클(Pickle) 차세대 에이전트 아키텍처 제안 — 온디바이스 앱 실행 · 개인 격리 스킬 · 크로스 디바이스 · MCP · 제로 리크 보안**

| | |
|---|---|
| **Recipient** | 피클(Pickle) 제품·플랫폼·보안·개인정보 담당팀 |
| **Documents** | [`Pickle_Architecture_Upgrade_Proposal_KO.pdf`](./Pickle_Architecture_Upgrade_Proposal_KO.pdf) — 37 pages (redacted public copy; see the privacy note) |
| **Date** | 1 December 2026 |
| **Submitted** | 2026-12-01 17:06 KST |
| **Language** | Korean |
| **Type** | External architecture proposal / request for comments (not commissioned; no internal code or system prompt was requested or used) |
| **Submission record** | Emailed 1 December 2026, 17:06 KST, to `contact@pickle.com` with the subject *[기능 건의] 피클(Pickle) 차세대 에이전트 아키텍처 제안 — 온디바이스 앱 실행 · 개인 격리 스킬 · 크로스 디바이스 · MCP · 제로 리크 보안 (A4 37쪽)*, as `Pickle_Architecture_Upgrade_Proposal.pdf` (365,568 bytes). |

## The question the document answers

The question is one: what is needed for a personal assistant to handle even app-only services *without* the user handing over a password? The first answer is where execution happens. Move execution onto the device and give each app a three-step permission (Read / Prepare / Commit), and credentials never travel. But that structure alone does not make a personal assistant: the user still receives the same assistant as everyone else, phone and PC live in different worlds, attaching a tool means staying inside a list the company built in advance, and the basis for entrusting personal data is the word "trust us".

The proposal fills those four gaps on top of one execution layer, and treats each axis as a problem of its own rather than a convenience feature: personalisation is a problem of user data accumulating on company servers; cross-device is a problem of trust between devices; MCP is a problem of granting authority to third-party code; security is the premise of all three.

## The five axes

1. **Personal, isolated skills · plugins · instructions.** The user uploads `.skill` packages, `.md` workflows, plugins, personal instructions and their reference files. Uploaded assets work only inside that user's account and devices: not exposed to other users, not auto-shared to a marketplace, not used for shared model training. Context priority and token budget are specified across instructions, skills, tool descriptions and observations.
2. **Cross-device.** A Windows/macOS desktop client joins the phone through end-to-end encrypted device messaging; work is handed over under a single-writer lease per task, so the same task is never executed twice.
3. **MCP as a first-class citizen.** Local stdio, remote Streamable HTTP and legacy SSE servers, OAuth 2.1 resource-server behaviour, and tool annotations mapped to permission levels — trusting upward, never downward.
4. **Zero-leak security as invariants, not an aspiration.** Four invariants (Z1–Z4) define what "zero leak" means, enforced through hardware keystore, end-to-end encryption, outbound DLP, skill sandboxing and a local hash-chain audit log, then checked by a red-team exercise that must return zero findings.
5. **A permission model in one language.** Four axes of authority expressed once across apps, skills, MCP tools and devices, with the server–client boundary carrying only ciphertext and code.

## What the document refuses to claim

Each axis states what it guarantees, what it does not guarantee, and **which condition, if broken, turns the feature off**. The document is explicitly not a business proposal premised on adoption: its stated purpose is to start a falsification-capable engineering review within two weeks. It does not ask for internal code or system prompts, and it asks for four 60-minute reviews (or two combined) plus joint threat-modelling and privacy-impact work.

## Structure

| Section | Page |
|---|---|
| 1 이 문서가 요청하는 결정 | 4 |
| 2 문제 정의: 다섯 개의 간극 | 4 |
| 3 설계 원칙 | 6 |
| 4 시스템 아키텍처 | 7 |
| 5 개인 단위 스킬·플러그인·지침: 사용자가 자기 비서를 고도화한다 | 9 |
| 6 크로스 디바이스: 폰과 데스크톱을 하나의 비서로 | 15 |
| 7 MCP 광범위 지원: 표준으로 도구를 연결하되, 권한은 우리가 정한다 | 18 |
| 8 제로 리크 보안 아키텍처: 주장을 불변식으로 바꾼다 | 21 |
| 9 권한 모델: 네 개의 축, 하나의 언어 | 25 |
| 10 서버–클라이언트 경계: 암호문과 코드만 오간다 | 27 |
| 11 대표 시나리오: 다섯 개의 흐름 | 28 |
| 12 평가지표와 중단 조건 | 29 |
| 13 로드맵: 다섯 갈래를 병렬로, 게이트는 하나씩 | 29 |
| 14 정책·법규 검토 항목 | 31 |
| 15 자체 반증: 이 제안이 틀릴 수 있는 지점 | 32 |
| 16 요청사항 정리와 제안자 소개 | 33 |
| 부록 A–E (온디바이스 실행 계층 상세, 스킬 매니페스트 필드, 격리·누출 레드팀 체크리스트, 통제 매트릭스, MCP 도구 권한 매핑) | 34–36 |
| 참고문헌 및 근거 문서 | 36 |

## 요약 (KO)

사용자가 비밀번호를 넘기지 않고도 앱 전용 서비스까지 개인 비서가 대신 다루게 하려면 무엇이 필요한가 — 이 문서의 질문은 하나입니다. 실행을 기기 안으로 옮기고 앱마다 Read/Prepare/Commit 3단계 권한을 두면 자격증명은 이동하지 않지만, 그것만으로는 개인 비서가 되지 않습니다. 그래서 하나의 실행 계층 위에 네 개의 축을 더합니다. 사용자가 직접 .skill 패키지·.md 워크플로·플러그인과 개인 지침을 올려 자기 비서를 고도화하되 업로드 자산은 그 사용자의 계정·기기 범위에서만 동작하고 마켓 자동 공유·공용 학습에 쓰이지 않게 하고, Windows·macOS 데스크톱과 폰을 종단간 암호화 기기 메시로 묶어 작업 단위 단일 작성자 임차로 핸드오버하며, MCP를 로컬 stdio·원격 Streamable HTTP·레거시 SSE까지 1급으로 지원하되 도구 주석을 권한 단계로 매핑하고, 제로 리크를 네 가지 불변식(Z1–Z4)으로 정의해 하드웨어 키스토어·E2EE·아웃바운드 DLP·스킬 샌드박스·로컬 해시체인 감사로 집행한 뒤 레드팀으로 0건을 확인합니다. 각 축마다 무엇을 보장하고 무엇을 보장하지 못하며 어떤 조건이 깨지면 그 기능을 끄는지를 함께 적었고, 채택을 전제한 사업 제안이 아니라 2주 안에 반증 가능한 공학적 검토를 시작하는 것을 목적으로 합니다.

## Privacy note

The submitted file contained the author's mobile number printed in two places — the cover contact row and the contact line of §16.3. **This public copy has those two occurrences removed and nothing else changed**; the email address (hank3149@gmail.com) and the Pickle ID (@hank3149) are kept, the body, table of contents and footers are unchanged, and the page count remains 37. The document otherwise contains only the author's name (최한길 / Hankil Choi), degree (서강대학교 가상융합전문대학원 석사) and email — no home address, resident registration number, date of birth, account number, device identifier or any other person's data. No internal Pickle code, system prompt or non-public material appears in it.
