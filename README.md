# Proposal Archive — Hankil Choi

**Independent engineering, policy, and product proposals submitted to platforms and institutions.**
Eleven documents, six projects, 199 pages — written in English and Korean.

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

Folder names carry the sequence number; each folder has its own README with metadata, section map, and submission record.

---

## What these documents have in common

The six projects address unrelated domains — subscription economics, social-graph privacy, authentication, runtime security, field operations, speech pipelines, admission policy — but they are built on the same five commitments.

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

---

## Status

Documents are archived as submitted; they are not maintained as living specifications. Corrections, questions, and requests for the source (LaTeX) are welcome at hank3149@gmail.com.

© Hankil Choi. All documents are provided for reading and reference. Please ask before redistributing or citing at length.
