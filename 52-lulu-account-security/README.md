# 52 · Lulu Press — Closing the Authentication Gap

**Two-Factor Authentication and a Creator-First Publishing Interface for Lulu.com**

| | |
|---|---|
| **Recipient** | Lulu Press, Inc. — Product, Platform Engineering, and Creator Experience |
| **Document** | [`Lulu_2FA_and_Creator_UX_Proposal_EN.pdf`](./Lulu_2FA_and_Creator_UX_Proposal_EN.pdf) |
| **Date** | 3 December 2026 · Version 1.0, first submission |
| **Submitted** | 2026-12-03 |
| **Length** | 27 pages |
| **Language** | English |
| **Type** | Formal author proposal: security architecture and creator experience |
| **Submission record** | Emailed 3 December 2026 in the thread *Support Ticket 964666 — Security Enhancement Request: Two-Factor Authentication (2FA), Passkeys, and Stronger Account Protection for Lulu.com*. Originally submitted as `Lulu_2FA_and_Creator_UX_Proposal_Hankil_Choi.pdf`. |
| **Author role** | Independent author publishing on Lulu |

## The gap

Lulu publishes guidance recommending multi-factor authentication and tells creators they are responsible for "any and all" activity on their account. The platform itself authenticates with an email address and one password. The publicly observable login realm advertises `authorization_code`, `client_credentials`, `refresh_token`, `password`, `device_code`, `token-exchange`, `uma-ticket` and `ciba` grants, and exposes device-authorization and CIBA endpoints — the plumbing of out-of-band and device-approved flows — with no authenticator policy enforced. Nothing in the help documentation describes a second step, a registered device, an authenticator application, or a passkey.

The second half of the document treats the publishing flow the same way: a six-step wizard that does not tell the author where the book actually stands.

## Proposed intervention

Four modules delivered as configuration inside the realm the platform already runs, not as a new identity system:

1. **TOTP** — time-based one-time passwords, the lowest-cost second factor that works for every creator without hardware.
2. **WebAuthn and FIDO2 passkeys** — phishing-resistant default for accounts that hold money or identity.
3. **Single-use recovery codes** — with a stated "lost my phone" path and a published timeline.
4. **Session and trusted-device management** — visibility and revocation, so a second factor is not a one-way door.

Sequenced by risk, with a threat model covering credential stuffing, phishing, and support-desk social engineering; the real cost of lost-device tickets acknowledged and bounded; and a configuration sketch in Appendix B. The creator-experience module replaces progress theatre with a status-first interface: the author sees the actual state of the book and the one action that moves it forward.

## Structure

| Section | Page |
|---|---|
| Executive summary | 5 |
| The policy–platform gap | 7 |
| Threat model and financial exposure | 9 |
| Engineering feasibility: four modules inside the existing realm | 12 |
| A publishing interface that tells the author the truth | 16 |
| Expected return | 21 |
| Risks and mitigations | 22 |
| Recommendations and requested actions | 23 |
| References | 24 |
| Appendix A: Evidence log | 25 |
| Appendix B: Configuration sketch | 25 |
| Appendix C: Terms used | 25 |

## 요약 (KO)

Lulu는 MFA 권고 문서를 공개하고 창작자에게 계정 활동의 "any and all" 책임을 지운다면서, 정작 로그인은 이메일과 비밀번호 하나입니다. 공개적으로 관측되는 인증 realm은 device authorization·CIBA 엔드포인트까지 노출하고 있지만 authenticator 정책은 걸려 있지 않고, 도움말 어디에도 두 번째 단계·등록 기기·인증 앱·패스키 설명이 없습니다. 문서는 여기에 그치지 않고 출간 흐름도 같은 방식으로 다룹니다: 책의 실제 상태를 알려주지 않는 6단계 마법사. 제안은 새 인증 시스템이 아니라 **이미 운영 중인 realm 안의 설정 네 모듈**(TOTP, WebAuthn·패스키, 단일 사용 복구 코드, 세션·신뢰 기기 관리)이며, 위협 모델·비용·리스크·설정 스케치를 함께 담았습니다.

## Privacy note

Contains the author's name, degree, role, and a public contact address (hank3149@gmail.com). No phone number, home address, identification number, account number, credential, or device identifier. The document deliberately names no real account, session, or token value.
