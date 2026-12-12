# 09 · Upwork — Connects-based pay-to-apply reform

**Toward a Success-Aligned, AI-Resilient Freelancer Marketplace — a mechanism-design and systems-engineering proposal to reform Upwork's Connects architecture**

| | |
|---|---|
| **Recipient** | Upwork — Product, Marketplace, Trust & Safety, Growth, Economics and Leadership teams |
| **Documents** | [`Upwork_Connects_Reform_Proposal_v3.0_EN.pdf`](./Upwork_Connects_Reform_Proposal_v3.0_EN.pdf) — 23 pages (19 numbered; cover, front matter, appendices) |
| **Date** | 27 September 2026 |
| **Submitted** | 2026-09-27 18:49 KST |
| **Language** | English |
| **Type** | Independent marketplace engineering and product-policy proposal (non-confidential, not commissioned) |
| **Submission record** | Emailed 27 September 2026, 18:49 KST, to `support@upwork.com` and `press@upwork.com` with the subject *Formal Product Feedback: Connects Reform Proposal and Broken Feedback Submission Path*, as `Upwork_Connects_Success_Aligned_Marketplace_Proposal_v3.0.pdf` (366,312 bytes) together with three screenshots documenting a failure in Upwork's own feedback-submission path. |

## The situation

A verified freelancer with no revenue has to spend money to fail repeatedly before earning anything. Connects cost USD 0.15 each, the number required for a proposal varies by job and can change while the job is open, and they are generally not returned when the client rejects the proposal, hires another freelancer, the job expires without a hire, or the freelancer withdraws. They are returned only when the client cancels before a contract is formed, or Upwork removes the posting for a Terms-of-Service violation.

The document's framing is narrower than a complaint about price. It applies a mechanism-design test: *what observable marketplace outcome justifies consuming pre-revenue proposal capacity, and who should bear the risk when no transaction occurs?* It also takes Upwork's strongest counter-argument seriously — a structural surplus of talent relative to actively hiring clients in most categories, so proposal congestion and client attention are real constraints — and designs inside it rather than around it.

## What the document establishes from public material

- The Connects price, the variable requirement per job, and the refund rules above are taken from Upwork's own published help material and marked as verified facts.[1]
- The 2026 onboarding screen offers paid Connect bundles — Freelancer Plus at USD 9.99 for the first month (USD 19.99 after), 100 Connects monthly plus 50 immediately, or a 100-Connect starter pack at USD 15 — before the new freelancer has bid on anything. The first economic decision the product asks for is spending, not earning.
- Zero-Connect and outcome-linked matching already exist inside Upwork, and outcome-linked Connect rewards are already used, so a success-aligned mechanism extends what exists rather than importing something foreign.
- Price for access to scarce client attention is defensible; price on failure itself is the part that is not.

## Proposed intervention

**Success-Aligned Connects 3.0** — a ten-layer architecture built on one principle: a verified freelancer should have a non-cash path to minimum viable participation, and the platform should monetise primarily when meaningful marketplace value is created. Layers include risk-aware proposal pricing, a no-hire refund path, outcome-contingent charging that resists gaming, and symmetric client-seriousness controls (so that publishing client risk, not only applicant price, is possible).

The proposal keeps what must be kept: proposal scarcity as a signal, client attention, anti-spam control, marketplace liquidity and platform economics. It then supplies the tests a platform team would need before trying it:

- nine concrete economic cases (cost sensitivity to Connect requirements, fee stacking across attempts, the no-hire externality, cold-start asymmetry against invitation economics, conditional "free" Connects, and the arithmetic of spending 54 Connects to possibly earn 12);
- a scenario-network map with a 4D cross-check across monetization intensification, abolition of proposal cost, and a success-aligned hybrid;
- a failure-mode analysis of the current design (one-sided failed-demand cost, coupled cold-start acquisition and reputation);
- an outcome matrix and a new marketplace health metric;
- a state machine for the proposed mechanism;
- six adversarial objections answered one by one, including spam, revenue destruction, freelancer oversupply, deterrence of unserious applicants, refunds making applications free in practice, and gaming;
- a pre-registered experiment with primary metrics and guardrails, a break-even business case, a recommended policy stack, a risk register, an implementation roadmap, and an explicit list of what would falsify the proposal;
- Appendix A: a submission-ready executive feedback letter; Appendix B: evidence classification and limitations; Appendix C: references.

## Structure

| Section | Page |
|---|---|
| Socratic preface: three lines before the argument | 2 |
| The premise that must be abandoned before criticising Connects | 1 |
| Capitalist discipline: price the scarcity, not the failure | 1 |
| Current mechanism: verified facts and important distinctions | 2 |
| Observed onboarding case: the first economic decision is pre-revenue | 2 |
| Concrete economic cases (A–I) | 3 |
| Concrete policy tensions inside the current system | 6 |
| Comparative mechanism benchmarks: alternatives exist | 6 |
| Demand constraint: what the first version underestimated | 7 |
| AI changes the congestion problem | 7 |
| Scenario network mapping: past, present and future (A/B/C, 4D cross-check) | 8 |
| Failure modes in the current design | 8 |
| Success-Aligned Connects 3.0: full architecture (10 layers) | 10 |
| Outcome matrix and a new health metric | 11 |
| State machine for the proposed mechanism | 12 |
| Adversarial objections and answers (6) | 12 |
| Experimental design and falsification criteria | 12 |
| Business case: break-even logic | 14 |
| Recommended policy stack · Risk register · Implementation roadmap | 14–15 |
| What would falsify this proposal? · Conclusion | 15 |
| Appendix A: submission-ready executive feedback letter | 17 |
| Appendix B: evidence classification and limitations | 18 |
| Appendix C: references | 18 |

*(Page numbers follow the document's own numbering.)*

## 요약 (KO)

Connects는 개당 0.15달러이고, 제안 한 건에 필요한 개수는 공고마다 다르며, 고객이 거절하거나 다른 프리랜서를 채용하거나 공고가 채용 없이 만료되거나 지원자가 철회하면 돌려받지 못합니다. 매출이 없는 검증된 프리랜서는 벌기 전에 실패에 비용을 내야 하고, 2026년 에이전트 AI 환경에서는 제안 생성의 한계비용이 낮아져 현금 장벽이 스팸 방지 수단으로서도 약해지고 접근 장벽으로서도 더 역진적이 됩니다. 문서는 "무료 제안이 스팸을 늘린다"는 반론부터 "수익이 구조적으로 중요하다"는 반론까지 여섯 가지를 각각 정면으로 다루고, 사전 등록된 지표·가드레일과 손익분기 계산, 10단계 정책 스택, 리스크 등록부, 로드맵, 그리고 이 제안을 반증할 조건 목록을 함께 제시합니다. 인재 공급 과잉과 고객 관심이라는 실제 제약은 인정하되, 실패 자체를 과금 대상으로 삼지 않고 성과가 발생할 때 수익을 얻는 구조를 설계했습니다.

## Privacy note

Contains the author's name (Hankil Choi) only. No phone number, email address, home address, resident registration number, account number, Upwork account identifier, or device identifier. The one interface image is a product onboarding screen with stock avatars; no client, freelancer or account data appears in the document, and no non-public Upwork material was used.
