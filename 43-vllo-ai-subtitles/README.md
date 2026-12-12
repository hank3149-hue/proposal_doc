# 43 · VLLO — Multilingual AI Subtitle Engine

**A Production Architecture for Accuracy, Translation, Trust, and Human-Centered Editing**

| | |
|---|---|
| **Recipient** | Vimosoft / VLLO Product & Engineering Team |
| **Documents** | [`VLLO_AI_Subtitle_Proposal_EN_v1.1.pdf`](./VLLO_AI_Subtitle_Proposal_EN_v1.1.pdf) — 19 pages · [`VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf`](./VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf) — 20 pages |
| **Date** | 10 September 2026 |
| **Submitted** | 2026-09-10 16:56 KST |
| **Version** | Proposal v1.1 (Visual Engineering Revision) |
| **Language** | English + Korean |
| **Type** | Product / AI engineering technical proposal |
| **Submission record** | Emailed 10 September 2026 to cs@vimosoft.com with the subject *[의견 및 요청 / 사용성 개선] [기능 개선 제안] VLLO 고정밀 AI 자동자막·다국어 번역 시스템 기술 제안서 전달*, as `VLLO_AI_Subtitle_Proposal_EN_v1.1.pdf` and `VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf`. |

## The problem

VLLO's Auto Caption is a single transcription function. The proposal's premise is that the feature users actually need is a production-grade multilingual subtitle system, and that the gap is architectural rather than a matter of picking a better model: accuracy, contextual correction, translation, timing alignment, uncertainty review, and transparent external-AI processing have to be designed together, or improving one degrades another.

## Proposed architecture

A staged pipeline where each stage has a defined capability and a defined failure mode:

- **Stage A —** audio extraction, normalization, and VAD (voice activity detection).
- **Stage B —** language identification and code-switching handling.
- **Stage C —** primary ASR with **capability-based routing** across engines rather than one default model.
- **Stage D —** timestamping and diarization treated as **independent capabilities**, not by-products of transcription.
- **Stage E —** a confidence and disagreement gate: two ASR candidates that disagree beyond a given edit distance, a language-detection conflict with the token distribution, a suspiciously short or long transcript, or a hit against the user's custom glossary flags the segment for review.

**The role of frontier models.** A model of the Astra class is constrained to correction — not asked to rewrite freely. Correction is bounded by the recognized evidence so the transcript cannot drift away from what was said.

**Translation.** English and Japanese into Korean, with the source transcript finalized *before* translation, and humanities-grade linguistic criteria (register, honorifics, named entities, subtitle reading speed) stated as acceptance requirements rather than left to taste.

**Subtitle segmentation and timeline optimization**, recommended user-facing modes, a project glossary and user correction memory, a data model, and an evaluation set with core metrics. **Release criteria are relative to measured baseline, not arbitrary absolute scores.**

Cost, latency, and reliability are designed explicitly (routing decisions are made on cost per accepted minute, not per request), and privacy is a design input: data minimization, local audio extraction where possible, and disclosure of external-AI processing.

## Structure

| Section | Page (EN / KO) |
|---|---|
| Executive summary | 4 / 4 |
| Problem definition and product opportunity | 4 / 4 |
| Competitive and technical reference: what can be learned from Vrew | 5 / 5 |
| Core engineering principles | 6 / 6 |
| Proposed system architecture (Stages A–E) | 6 / 6 |
| The proper role of Astra-class frontier models | 8 / 8 |
| Multilingual translation: English and Japanese into Korean | 9 / 9 |
| Subtitle segmentation and timeline optimization | 10 / 10 |
| Project glossary and user correction memory | 11 / 11 |
| Quality evaluation and acceptance gates | 11 / 11 |
| Cost, latency, and reliability | 13 / 13 |
| Privacy, security, and trust | 13 / 14 |
| Suggested data model | 14 / 14 |
| Implementation roadmap (Phase 0–4) | 15 / 15 |
| Product UX recommendation | 16 / 16 |
| Why this matters strategically for VLLO | 16 / 17 |
| Final request to the VLLO engineering team | 17 / 17 |
| References and official sources | 17 / 18 |
| Appendix A: engineering implementation checklist · Appendix B: illustrative segment object / API response | 17 / 18 |

## 요약 (KO)

VLLO의 자동자막은 단일 음성인식 기능입니다. 이 제안서의 전제는 사용자가 실제로 필요로 하는 것이 프로덕션급 다국어 자막 시스템이고, 격차가 "더 좋은 모델"의 문제가 아니라 구조의 문제라는 것입니다 — 정확도, 문맥 교정, 번역, 타임코드 정렬, 불확실성 검증, 외부 AI 처리 투명성을 함께 설계하지 않으면 하나를 올릴 때 다른 하나가 내려갑니다. 제안은 다섯 단계 파이프라인입니다: 오디오 전처리·VAD → 언어 감지·code-switching → 기능 단위 ASR 라우팅 → timestamp·diarization을 독립 capability로 취급 → confidence·disagreement gate. Astra급 프런티어 모델은 **자유 재작성이 아니라 근거에 묶인 교정**에만 쓰고, 번역은 원문을 먼저 확정한 뒤 영어·일본어에서 한국어로 직접 수행합니다. 출시 기준은 임의의 절대 점수가 아니라 측정된 현행 기준선 대비 개선으로 정의합니다.

## Privacy note

Both editions carry only the author's name, degree, and the document's own metadata. No phone number, home address, identification number, account number, or device identifier, and no VLLO confidential material — the document relies on public product documentation and states its own assumptions.
