# 08 · NC AI — VARCO 3D production-pipeline quality

**VARCO 3D의 제작 공정 품질 고도화를 위한 검증 기반 기술 제안 — 형상·재질·토폴로지의 병목 진단에서 엔진 반입 성공률과 아티스트 작업 시간까지**

| | |
|---|---|
| **Recipient** | NC AI — VARCO 3D 연구·개발 및 제품 담당팀 |
| **Documents** | [`VARCO_3D_Proposal_v3.0_KO.pdf`](./VARCO_3D_Proposal_v3.0_KO.pdf) — 15 pages |
| **Date** | 1 December 2026 |
| **Submitted** | 2026-12-01 11:00 KST |
| **Language** | Korean |
| **Type** | External, research-based engineering proposal (not commissioned) |
| **Submission record** | Emailed 1 December 2026, 11:00 KST, to `varco-3d@ncsoft.com` with the subject *[사용자·연구자 건의 제안서] VARCO 3D 2.0 실무 파이프라인(Unity·Unreal 반입) 활용성 관련 의견 드립니다*, as `VARCO_3D_Proposal_v3_0.pdf` (218,266 bytes). No reply was requested; the document asks only that the two-page executive summary be read. |

## The situation

Generated-3D quality is decided in production, not on a leaderboard. Whether an asset survives depends on shape fidelity, relightable material, editable topology, UV and rigging, stable engine import, and the artist's manual repair time. The author's 2026 master's thesis measured 40 render pairs — five characters × four commercial engines (Meshy, Tripo, Hunyuan, Varco) × two output stages — and had 11 experts review five representative character types twice. Under identical character conditions, Tripo's overall means were SSIM 0.818 / LPIPS 0.094 against Varco's 0.801 / 0.136. Public arena pages point the same direction (Geometry ELO 924 vs 1,063; overall win rate 44.1% vs 75.3%).

None of that shows *where* the failure happens: generation, post-processing, or export. The document therefore treats those numbers as a reason to look, not as proof of a cause, and says so on every page where they appear.

## What the document deliberately does not claim

- It does not re-propose features VARCO has already shipped. Pipeline separation, MCP integration, AI Unwrap improvement and shape-then-texture generation are treated as released work, and the proposal states that re-proposing them as new development would be inappropriate.
- It does not claim the arena's ELO or win-rate gaps are effect sizes: samples, vote counts and input protocols differ, so they are read as directional signals only.
- It does not treat SSIM/LPIPS as a proxy for what artists prefer, and it does not merge the quantitative and qualitative studies, whose character sets differ.

## Proposed intervention

The decision order is fixed: cross-model blind evaluation → failure localisation → low-risk improvement experiments → expensive representation-layer R&D only if field failures prove to be representation limits.

1. **Opt-in production mode.** Keep the 2.5-minute fast path as the default for concept and blockout users, and apply an Export Contract — spec, normal map, ORM packing, topology checks — only when the user chooses production output. The v3.0 revision adds this after attacking its own earlier assumption that all users want a heavy quality gate.
2. **Edge–cloud hybrid QA.** Run the deterministic format, normal and ORM-packing check on the client (local NPU / WebGPU / CPU) in under 0.1 s, before a cloud retry consumes a credit.
3. **A 30-minute pilot on the public web UI.** Compare 12 baselines without internal code, credentials or an NDA, so that the first step costs the recipient almost nothing.

Supporting sections: a 4D ontology that tracks structure, time, perspective and causality together; SNM (scenario-network mapping) with four competing scenarios and conditional investment decisions; a distinction between large generative models and lightweight quality verification on the NPU axis; a reproducible comparison-experiment design; a roadmap with roles and decision gates; a cooperation structure designed to minimise burden on NC AI; and a self-refutation review that lists ten attacks on the proposal's own premises, including the ten it must survive.

## Structure

| Section | Page |
|---|---|
| 요청사항: 무엇을 먼저 결정해 주기를 바라는가 | 4 |
| 문제 정의와 2026년 연구·공개 근거의 분리 | 4 |
| 검증 가능한 연구 가설: 기술을 원인으로 미리 확정하지 않는다 | 6 |
| 4D Ontology: 구조·시간·관점·인과를 동시에 추적 | 7 |
| SNM: 네 가지 경쟁 시나리오와 조건부 투자 결정 | 7 |
| NPU 관점: 대규모 생성 모델과 경량 품질 검증을 구분 | 9 |
| 후속 검증을 위한 재현 가능한 비교 실험 설계 | 9 |
| 제안 기술: 검증이 선행되는 세 갈래 개선 | 11 |
| 제품 구현: 엔진 반입을 품질 게이트로 만들기 | 12 |
| 실행 로드맵, 담당 역할, 판정 게이트 | 12 |
| 제안 방식: NC AI에 부담을 덜 주는 협업 구조 | 13 |
| 자체 반증 심사: 가장 위험한 전제를 먼저 공격한다 | 14 |
| 연구 윤리, 해석 한계와 최종 제언 | 14 |
| 참고문헌 및 출처 | 15 |

## 요약 (KO)

생성형 3D의 경쟁력은 단일 렌더 인상이 아니라 엔진 반입 성공률과 아티스트 재작업 시간(TTUA)에서 갈립니다. 제안자는 2026년 석사학위 연구에서 상용 생성 엔진 네 종·캐릭터 다섯 종·산출 단계 두 종으로 40개 렌더 쌍을 비교했고, 그 결과와 공개 아레나 지표가 같은 방향을 가리킨다는 점을 출발점으로 삼았습니다. 다만 그 수치가 병목의 위치(생성·후처리·내보내기)를 알려주지는 않으므로, 문서는 공개적으로 확인된 기능과 미검증 원인을 분리하고 교차 모델 블라인드 평가 → 실패 지점 국소화 → 저위험 개선 실험 → 고비용 표현계 R&D의 조건부 결정 순서를 제시합니다. v3.0에서는 모든 사용자가 무거운 게이트를 원한다는 전제를 스스로 반증해, 빠른 2.5분 프로토타이핑을 기본값으로 두고 프로덕션을 선택한 사용자에게만 Export Contract를 적용하는 Opt-in 방식을 제안합니다. 클라우드 재시도 크레딧을 쓰기 전에 클라이언트(로컬 NPU·WebGPU·CPU)에서 0.1초 안에 규격·노멀·ORM 패킹을 결정론적으로 사전 검증하는 Edge–Cloud 하이브리드 QA와, 내부 코드·NDA 없이 공개 웹 UI 기준 12종 비교로 시작하는 30분 파일럿도 함께 담았습니다.

## Privacy note

Contains the author's name (최한길 / Hankil Choi) and degree (서강대학교 가상융합전문대학원 석사). No phone number, email address, home address, resident registration number, date of birth, account number, or device identifier. The embedded PDF metadata carries only the document title, author and subject. Every company and product named is public; no internal NC AI material was used, and the document states that explicitly.
