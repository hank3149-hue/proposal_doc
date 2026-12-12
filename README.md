# Proposal Archive — Hankil Choi

**Independent engineering, policy, and product proposals submitted to platforms and institutions.**
Sixteen documents, twelve projects, 337 pages — written in English and Korean.

[한국어 버전은 여기 →](README.ko.md)

---

## Author

**Hankil Choi (최한길), M.S.**
Graduate School of Virtual Convergence, Sogang University — generative AI 3D character assets and pipelines (M.S. thesis / KCI paper)

Independent AI systems researcher and developer. Background across 3D content production, publishing, and platform operations; founder and operator of Passionz (2016–2026), columnist for Case News and Brand News, and author of several books on AI. Contact: hank3149@gmail.com · GitHub [@hank3149-hue](https://github.com/hank3149-hue)

Every document here was written and submitted on my own initiative. None of them is commissioned, endorsed by, or affiliated with the recipient organization, and each states that explicitly on its first page.

---

## Archive

| # | Target | Core problem addressed | Proposed architecture / intervention | Pages · language | Document |
|---|--------|------------------------|--------------------------------------|------------------|----------|
| 01 | **OpenAI** — ChatGPT subscription policy | Plus subscribers spend a single shared token allowance on everything, so human-paced Medium and High reasoning depletes a balance and the user cannot plan around it | Separate *entitlement* from *budget*: Advanced Chat becomes a rate-based, published fair-use ceiling outside the allowance; Work, Codex, premium models and credits keep explicit budgeting. Includes service contract, engineering architecture, economic model, scenario analysis, roadmap, acceptance criteria | 21 p · EN | [PDF](01-openai-chatgpt-plus/Protected_Advanced_Chat_Policy_Proposal.pdf) |
| 02 | **Meta** — Instagram / Threads | A public account exposes its content and its social graph through one switch, so a creator who wants public posts but private relationships must either go private and lose distribution or toggle public/private around every post; and hiding like counts left the list of accounts that liked a post fully visible | Two three-tier visibility controls independent of the account switch and of each other — follower/following list, and post liker list — each *Everyone · Followers only · Only me* with the default equal to current behaviour; one rendering gate, two stored fields, one settings screen; five objections answered with falsifying tests, a pre-registered 2 × 2 experiment and five-stage Go/No-Go gates | 15 p + 17 p · EN/KO | [PDF](02-meta-instagram-threads/Meta_Public_Account_Privacy_Control_Proposal_EN.pdf) · [PDF](02-meta-instagram-threads/Meta_Public_Account_Privacy_Control_Proposal_KO.pdf) |
| 03 | **Lulu Press, Inc.** — account security & creator UX (Support Ticket 964666) | Lulu publishes an MFA recommendation but the platform authenticates with an email address and one password; the publishing flow is a six-step wizard that never tells the author where the book actually stands | Four authentication modules inside the existing Keycloak realm (TOTP, WebAuthn/passkeys, recovery codes, session management) aligned to NIST SP 800-63B and OWASP ASVS, plus a status-first publishing interface; threat model, cost/return, risk table, configuration sketch | 27 p · EN | [PDF](03-lulu-account-security/Lulu_2FA_and_Creator_UX_Proposal_EN.pdf) |
| 04 | **Lovable** — runtime vulnerability assurance | A full-stack application platform cannot answer, within hours, whether a newly disclosed runtime or dependency vulnerability exists anywhere in its build system, managed backend, connector layer, or deployed applications — or prove remediation reached the running workload | Integrate with the existing scanner instead of adding tools: deployment mode becomes part of security state, rollback stops being treated as automatically safe, SBOM and connector-supply-chain assurance, runtime attestation pipeline, detection and incident-response loop with regression permanence. Uses the October 2026 PHP critical-RCE disclosures as a stress test, not as a claim about Lovable | 18 p · EN | [PDF](04-lovable-runtime-assurance/Lovable_Runtime_Vulnerability_Assurance_Proposal_EN.pdf) |
| 05 | **SOCAR (쏘카)** — vehicle-handler (핸들러) operations | Handlers front parking costs from their own pocket, field exceptions (full lots, blocked access, location mismatch) run through long support paths, displayed drive time differs from real time invested, and app or photo-upload failures escalate into settlement disputes | Treat costs, exceptions, mission information, and settlement evidence as one operating flow: widen the existing fuel card's mandate before adding any new card, classify repeat exceptions by cause, verify progress by mission state instead of a timer, confirm server receipt rather than photo capture, show refund status. 90-day limited pilot gated on internal cost data | 16 p + 25 p · KO | [PDF](05-socar-handler-operations/SOCAR_Handler_Operations_Improvement_KO.pdf) · [PDF](05-socar-handler-operations/SOCAR_Handler_Day_Route_Orchestration_KO.pdf) |
| 06 | **VLLO (Vimosoft)** — AI auto-caption engine | Auto Caption is a single transcription function; accuracy, contextual correction, direct translation, timing alignment, uncertainty review, and transparency about external AI processing are not designed as one production system | A staged engine — audio/VAD → language identification and code-switching → capability-based ASR routing → independent timestamp and diarization → confidence/disagreement gate — with constrained LLM correction instead of free rewriting, EN/JA→KO direct translation, glossary and user correction memory, segmentation/timeline optimization, and release gates set against measured baseline | 19 p + 20 p · EN/KO | [PDF](06-vllo-ai-subtitles/VLLO_AI_Subtitle_Proposal_EN_v1.1.pdf) · [PDF](06-vllo-ai-subtitles/VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf) |
| 07 | **Sogang University** — refugee admission track & Francis Scholarship policy | Before the November application window, "documents only", "no admission cap", and "eight semesters fully funded" circulated without the selection path or criteria being explained; the university had accumulated little public, institution-voiced explanation | Change nothing that disadvantages applicants mid-cycle, and instead repair explanation, principle, and protection: institution-issued statement and one-page fact sheet before applications open, minimum-standard principle for document review and a funding principle that does not draw down existing scholarships, identity protection and a dedicated channel for admitted students, and codification in the 2028 admission guidelines. Includes Q&A, response-scenario comparison, priority table, overseas cases | 20 p + 1 p · KO | [PDF](07-sogang-scholarship-policy/Sogang_Refugee_Admission_Policy_Proposal_KO.pdf) · [PDF](07-sogang-scholarship-policy/Sogang_Refugee_Admission_Summary_1p_KO.pdf) |
| 08 | **NC AI** — VARCO 3D production pipeline | Arena rankings and single-render SSIM/LPIPS scores do not say where a generated asset actually fails — generation, post-processing, or engine export — so a team cannot tell which investment removes the bottleneck it sees in production | Keep the 2.5-minute fast path as the default and add an opt-in production mode whose Export Contract applies only when the user asks for engine-ready output; verify spec, normal and ORM packing on the client in under 0.1 s before a cloud retry is spent; begin with a 30-minute, 12-baseline pilot on the public web UI without internal code or NDA. Separates the author's 2026 thesis measurements (SSIM 0.818 vs 0.801, LPIPS 0.094 vs 0.136) and arena signals from unverified causes, and closes with a ten-point self-refutation review | 15 p · KO | [PDF](08-ncai-varco-3d/VARCO_3D_Proposal_v3.0_KO.pdf) |
| 09 | **Upwork** — Connects pay-to-apply | A verified freelancer with no revenue must pay to fail repeatedly before earning, and Connects are not returned when the client rejects, hires elsewhere, the job expires, or the freelancer withdraws; as proposal generation becomes cheap, cash friction gets weaker as anti-spam and more regressive as access control | Mechanism-design reform rather than a price complaint: a non-cash path to minimum viable participation, risk-aware pricing, no-hire refunds, outcome-contingent charging and symmetric client-seriousness controls, all kept inside the real constraint of scarce client attention. Nine economic cases, scenario network with a 4D cross-check, six adversarial objections answered, pre-registered experiment, break-even case, policy stack, risk register, falsification list | 23 p · EN | [PDF](09-upwork-connects/Upwork_Connects_Reform_Proposal_v3.0_EN.pdf) |
| 10 | **Royal & Company (로얄앤컴퍼니)** — sanitary ware | Urinal splashback is managed by the user's aim and by cleaning rather than by the shape of the fixture; the 2025 *PNAS Nexus* result that low impact angles suppress splash invites "make it deeper", which raises impact speed and creates secondary splash at the bottom | DeepCore: deep capture + tangential guidance + anti-rebound pocket + hidden offset drain in five subsystems, every dimension stated as a verification target rather than a performance claim, an FMEA ahead of optimisation, acknowledged prior art (US7992231B2, US10612226B2) with a required FTO review, and three-phase verification from CFD/VOF through a transparent prototype to quantitative splash-mass testing | 28 p · KO | [PDF](10-royalbath-deepcore/DeepCore_Urinal_Design_Proposal_KO.pdf) |
| 11 | **Sogang University** — integrated-login incident | After the 14 August 2026 disclosure of roughly 180,000 leaked login records, public material could not establish the attack type, the nature of the stored password, the gap between occurrence and detection, privileged-account separation or bulk-export traceability — the items that decide which controls come first | Separates public fact from inference, lists seven items only the institution can confirm, sets the PIPA and security-standard baseline, designs IAM / phishing-resistant MFA / PAM / DB audit / SIEM with a threat-to-test traceability table, governs AI-assisted operations on an A0–A5 autonomy ladder, maps to NIST CSF 2.0, and runs a 100-day, seven-gate roadmap with a Day-100 scorecard | 35 p · KO | [PDF](11-sogang-security-upgrade/Sogang_Security_Upgrade_Proposal_v4.6_KO.pdf) |
| 12 | **Pickle** — personal AI agent architecture | Moving execution onto the device frees the user from handing over passwords, but it does not make a personal assistant: everyone still receives the same assistant, phone and desktop stay separate, attaching a tool means staying inside a list the company built, and personal data rests on "trust us" — while personalisation, cross-device and MCP each create a trust problem of their own | Four axes on one execution layer: per-user `.skill`, plugin and instruction packages that run only inside that user's account and devices and are never marketplace-shared or used for shared training; end-to-end encrypted cross-device handover under a single-writer lease; MCP as a first-class citizen with tool annotations mapped upward to permission levels; zero-leak defined as four invariants and enforced with a hardware keystore, E2EE, outbound DLP, skill sandboxing and a local hash-chain audit, then checked by red team. Each axis states what it does not guarantee and which condition disables it | 37 p · KO | [PDF](12-pickle-agent-architecture/Pickle_Architecture_Upgrade_Proposal_KO.pdf) |

Folder names carry the sequence number; each folder has its own README with metadata, section map, and submission record.

---

## What these documents have in common

The twelve projects address unrelated domains — subscription economics, social-graph privacy, authentication, runtime security, field operations, speech pipelines, admission policy, generative-3D production quality, marketplace mechanism design, industrial product design, security after an incident, and personal agent architecture — but they are built on the same five commitments.

**1. Evidence discipline before persuasion.**
Each document separates what is officially verifiable, what is inferred from it, and what only the recipient can confirm. Appendix-level source logs, an explicit "claims this proposal does not make" section, and a stated evidence cut-off date. Where public data cannot settle a question, the document says so instead of estimating silently.

**2. Constraint-first design: extend what exists.**
The Lulu proposal adds modules inside the realm the platform already runs; the SOCAR proposal asks first whether the fuel card already mounted in every vehicle can absorb business parking; the Lovable proposal integrates with the existing scanner rather than proposing a parallel program. New spend has to be justified against work already being done by hand.

**3. A falsifiable value hypothesis and a cheap way to break it.**
Every proposal carries its own refutation conditions: offline simulation on historical mission data before any development, dismissal conditions per stage, rollback paths, control-group comparison instead of screen-usage metrics, and release criteria stated as improvement over measured baseline rather than an arbitrary absolute score.

**4. Security and privacy as design inputs, not compliance appendices.**
Data minimization, pseudonymized or grid-aggregated analytics, envelope-encrypted token storage confined to a single adapter, Google ID token `sub` instead of email as identifier, no automatic account merging, identity non-disclosure for admitted students, and disclosed external-AI processing in the subtitle pipeline.

**5. The human keeps the decision.**
Handlers accept or decline missions themselves; the system only proposes routes that respect existing schedules. Uncertain subtitle segments are surfaced for review instead of being silently rewritten. The author is told the true state of a book rather than a progress animation. Policy changes that would disadvantage applicants mid-cycle are explicitly rejected.

---

## Reading order

- **Shortest path to the method:** 04 (Lovable) — the most compressed statement of the evidence discipline.
- **Deepest systems engineering:** 01 (OpenAI) — contract, architecture, economics, objections and replies.
- **Security architecture:** 03 (Lulu) — the most concrete, configuration-level proposal.
- **Operations and field reality:** 05 (SOCAR) — cost, exceptions, and evidence in one flow.
- **Product and ML pipeline:** 06 (VLLO) — capability decomposition and acceptance gates.
- **Public policy and institutional communication:** 07 (Sogang) — turning a reputational problem into a procedure.
- **Evidence discipline in a technical dispute:** 08 (NC AI) — a proposal that attacks its own premises before proposing anything.
- **Platform economics and mechanism design:** 09 (Upwork) — a fee reform argued inside the platform's own constraints.
- **Product and industrial design:** 10 (Royal & Company) — turning a physics result into a verifiable product concept.
- **Security after an incident:** 11 (Sogang) — what an outside observer can and cannot establish, and what to do first.
- **Personal agent architecture:** 12 (Pickle) — turning "zero leak" and personalisation from claims into invariants with off-switches.

---

## Status

Documents are archived as submitted; they are not maintained as living specifications. Corrections, questions, and requests for the source (LaTeX) are welcome at hank3149@gmail.com.

© Hankil Choi. All documents are provided for reading and reference. Please ask before redistributing or citing at length.
