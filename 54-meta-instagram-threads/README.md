# 54 · Meta — Instagram / Threads: Governing the Social Graph of Public Accounts

| | |
|---|---|
| **Recipient** | Meta — Instagram and Threads Product, Trust & Safety, Privacy, and leadership |
| **Documents** | [`Meta_Public_Account_Privacy_Control_Proposal_EN.pdf`](./Meta_Public_Account_Privacy_Control_Proposal_EN.pdf) · [`Meta_Public_Account_Privacy_Control_Proposal_KO.pdf`](./Meta_Public_Account_Privacy_Control_Proposal_KO.pdf) |
| **Date** | 12 December 2026 |
| **Submitted** | 2026-12-12 (documents completed and archived; channel submission status in the Submission record below) |
| **Length** | 15 pages (EN) · 17 pages (KO) |
| **Language** | English and Korean editions of the same paper |
| **Type** | Independent product and policy proposal, technical-paper format |
| **Status** | Independent. Not affiliated with, requested by, or endorsed by Meta, Instagram, or Threads. Stated on the first page of both editions. |
| **Submission record** | See [Submission record](#submission-record) below. |

## The proposal in one sentence

Give public accounts two independent three-tier visibility controls — one for the follower and following lists, one for the list of accounts that liked a post — so that a creator can keep publishing publicly while protecting the relationships around their content, with every default equal to current behaviour.

## Summary (EN)

Instagram and Threads expose two different things through a single switch: the **content** a user publishes (posts, reels, threads) and the **social graph** around it (whom the user follows, who follows them, which posts they reacted to). A user who wants public posts but private relationships has no setting that expresses that preference, so they either go private and lose distribution, or toggle between the two states around every post. Toggling is friction for the user and a quiet loss for the platform, because a private account's posts drop out of recommendations, search and Explore.

The paper restates the privacy problem as measurable supply — public-to-private conversion, public posts per account, public retention — and proposes two visibility controls that are independent of the account-level public/private switch and of each other:

- **Control A — Follower & Following List Visibility** (profile → followers / following): *Everyone · Followers only · Only me*
- **Control B — Post Likert List Visibility** (post → like list): *Everyone · Followers only · Only me*

Both are confined to the rendering layer: one rendering gate, two stored fields and one settings screen, with no change to the existing data model. Posts, counts, search presence and ranking signals are untouched, trust-and-safety and law-enforcement access are unaffected, and every setting is reversible with the current state summarised in one line.

It then states the five objections Meta reviewers are most likely to raise — discovering less through following lists, weakened bot detection and external transparency, implementation and UX complexity, added policy and regulatory burden, and advertising impact — and answers each with an argument, a mitigation, and a test that could falsify it. Adoption is left to a pre-registered 2 × 2 factorial experiment with decision and stopping rules, followed by a five-stage Go/No-Go gate and a roadmap.

## 요약 (KO)

Instagram과 Threads의 공개 계정은 게시물과 사회적 그래프 — 팔로우·팔로잉 목록, 게시물에 좋아요를 누른 계정 목록 — 를 하나의 스위치로 공개합니다. 게시물은 공개하고 싶지만 관계 목록은 지키고 싶은 사용자에게는 이를 분리할 수단이 없어, 비공개로 되돌리거나 게시 직전에만 공개로 전환하는 '토글'을 택합니다. 본 문서는 이 문제를 플랫폼이 이미 관측할 수 있는 신호(공개→비공개 전환율, 계정당 공개 게시물 수, 공개 유지율)로 정의하고, 계정 공개 설정과 독립된 두 개의 3단계 가시성 제어(팔로워·팔로잉 목록, 게시물 좋아요 목록)를 제안합니다. 구현은 렌더링 계층에 한정된 설정 화면 1개·저장 필드 2개·서버 측 렌더링 게이트 1개이며, 기존 데이터 모델을 바꾸지 않고 모든 기본값을 현행과 동일한 Everyone으로 두어 아무것도 바꾸지 않은 사용자의 경험을 그대로 보존합니다. 이어서 발견성·탐지·구현·규제·사업의 다섯 내부 반론에 대한 방어 논리와, 각 반론을 반증할 실험을 함께 설계했고, 채택 여부는 2 × 2 요인 설계와 사전 등록된 Go/No-Go 게이트로 판단하도록 구성했습니다. 확인되지 않은 시장 수치나 외부 연구 인용은 사용하지 않았습니다.

## Structure

| Section | EN page | KO page |
|---|---|---|
| Abstract / 초록 | 1 | 1 |
| I. Introduction — the forced trade, contributions, structure | 1 | 1 |
| II. Problem Definition — three states of a binary switch, the half-kept like-count promise, why relationships are more sensitive than posts, targeting and harassment path, cost structure | 2 | 2 |
| III. Proposed Architecture — five design principles, three layers and two controls, three tiers, invariants, UI specification, edge cases | 5 | 6 |
| IV. Counter-arguments — five objections with argument, mitigation and falsifying test | 8 | 10 |
| V. Experimental Design — causal path, metrics, 2 × 2 factorial design, Go/No-Go gates, roadmap | 10 | 12 |
| VI. Conclusion | 13 | 14 |
| References / 참고문헌 | 14 | 15 |
| Appendix A. Paste-ready summary for the in-app feedback form | 14 | 16 |
| Appendix B. User interface copy (EN / KO) | 15 | 16 |
| Appendix C. Metric definitions | 15 | 17 |

## Figures and tables

Two figures (the three visibility layers and the control points; the causal path and the metric that tests each step) and eighteen tables covering the three user states, inferred attributes of a following list, the attack path, cost allocation, design principles, tiers and their edge cases, objection defences, metrics, the factorial design and the gates.

## What the document deliberately does not do

- It does not propose hiding posts, counts, search presence or ranking signals — only the two relationship/engagement lists.
- It does not weaken trust-and-safety, child-safety, or law-enforcement access; those signals are unaffected by visibility.
- It makes no claim about Meta's internal metrics or about how many users want this. Every quantity is labelled a hypothesis and paired with the signal that would falsify it.
- It cites only four sources, each actually verified: the original in-app proposal, Adweek's report on hiding like and view counts (2021), LinkedIn's connection-visibility help page, and Meta's Bullying and Harassment Community Standard.

## Privacy note

The documents identify the author as "a creator running public brand accounts on Instagram and Threads". They contain no real name, phone number, home address, identification number, account identifier, or device identifier.

## Submission record

Submitted as a feature and policy proposal through Meta's public feedback channels with a link to this folder. Channel-by-channel results are listed below.

| Channel | Route used | Result |
|---|---|---|
| Instagram | Instagram Help Center — report a problem / feature feedback form | See note below |
| Threads | Threads / Instagram Help Center feedback path | See note below |
| Facebook | Facebook Help & Support → Give feedback | See note below |
| Meta | Meta Help Center / privacy feedback path | See note below |

The proposal's Appendix A is written to be pasted into a single in-app feedback text field, so the archive copy and the text actually submitted say the same thing.
