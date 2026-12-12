# 11 · Sogang University — post-incident security upgrade

**서강대학교 통합인증·개인정보처리시스템 보안 고도화 제안서 — 2026년 8월 개인정보 유출 사고 이후의 사실 기반 보안 아키텍처 및 실행 로드맵**

| | |
|---|---|
| **Recipient** | 서강대학교 개인정보보호 담당 부서(`privacy@sogang.ac.kr`) 및 웹·정보시스템 운영 부서(`webadmin@sogang.ac.kr`) |
| **Documents** | [`Sogang_Security_Upgrade_Proposal_v4.6_KO.pdf`](./Sogang_Security_Upgrade_Proposal_v4.6_KO.pdf) — 35 pages (Version 4.6 FINAL) |
| **Date** | 16 August 2026 |
| **Submitted** | 2026-08-16 09:25 KST (v4.6 FINAL 14:05) |
| **Language** | Korean |
| **Type** | Institutional security reference proposal based on public sources (not a forensic report, legal opinion, or vendor pitch) |
| **Submission record** | Emailed 16 August 2026 with the subject *[보안 개선 참고자료] 통합 로그인 개인정보 유출 사고 관련 보안체계 점검·고도화 제안*: v4.1 at 09:25 to `privacy@sogang.ac.kr`; v4.4 at 10:25 (privacy) and 10:42 (`webadmin`); v4.5 at 13:09 to both; and the archived **v4.6 FINAL** at 14:05 to both, as `Sogang_Security_Upgrade_Proposal_v4.6_FINAL.pdf` (1,053,575 bytes). |

## The situation

On 14 August 2026 the university disclosed a breach of integrated-login account data affecting roughly 180,000 records — student or staff number, name, ID, affiliation, email address, mobile number and an encrypted integrated password — with the intrusion dated to 11 August. The university blocked the attacking IP, posted notification and an apology, opened a leaked-data lookup service, reported to the regulator and commissioned an external review.

What public material cannot establish is exactly what an outside reader most wants to know: whether the attack was brute force or credential stuffing, whether the "encrypted password" was reversible encryption or a one-way hash, what happened between occurrence and detection, whether privileged accounts are separated, and whether bulk export could be traced at all. The document is written around that gap rather than across it.

## Stance

The proposal opens by thanking the staff who responded in the first hours, and states plainly that it does not evaluate the university's response — an outside observer cannot see internal logs or system configuration, and should not pretend to. It is not a forensic report, not a legal opinion, and not a proposal for any product, vendor or service, and it has no commercial purpose. Its claim is only that the items the university is already reviewing can be organised so that each control carries an owner, evidence, a metric and a test.

## What the document does

1. **Separates public fact from inference.** A timeline of public disclosures and a fact/inference table, including the precise distinction between brute force and credential stuffing — the two imply different defence priorities.
2. **Lists seven things only the institution can confirm** — access-log retention against the published policy, the attack type, whether the password was reversibly encrypted, the nature of the occurrence-to-detection gap, privileged-account separation, traceability of bulk personal-data retrieval and export, and the retention basis for graduated or withdrawn accounts.
3. **Sets the legal and regulatory baseline:** Personal Information Protection Act enforcement decree §39 (leak notification) and §40 (leak reporting), the security-measures standard §8 on access-log retention and inspection, comparable regulatory decisions (Jeonbuk National University, Ewha Womans University), and the amended law taking effect 11 September 2026 — with an explicit note on what requires legal advice.
4. **Designs the target architecture:** IAM and identity, phishing-resistant and risk-based multi-factor authentication, automated credential-attack defence, privileged access management for administrators, DBAs and contractors, DB audit, SIEM detection use cases, vulnerability management, and security engineering — with a traceability table from threat to test, a control catalogue, and detection use cases.
5. **Governs AI-assisted security operations:** an A0–A5 autonomy ladder from read-only summarisation to prohibited autonomous action, with human-on-the-loop and human-in-the-loop gates, execution-environment-first design, and pre-deployment verification — so that automation cannot quietly acquire authority.
6. **Maps to NIST CSF 2.0** by function and supplies a **100-day roadmap in seven gates** — from evidence preservation and containment (Day 0–3) through baseline, immediate hardening, Current/Target Profile, first deployment of high-risk controls, expansion with attack simulation and recovery testing, to independent verification, residual-risk acceptance and handover (Day 91–100) — plus a Day-100 scorecard and the 6–12 month continuation.
7. **Closes with subject notification guidance**, the items that cannot be confirmed from outside together with the conditions that would confirm them, a glossary and 30+ public references.

## Structure

| Section | Page |
|---|---|
| 1 제안에 앞서 | 2 |
| 2 문서 요약 (다루는 것 · 먼저 확인해 보시기를 제안드리는 7가지 · 제안 요지) | 3 |
| 3 문서의 성격과 한계 | 4 |
| 4 확인된 사실과 확인 불가 사항 (공개 사실 타임라인, 사실·추정 분리표, 공격 유형 용어 구분) | 4 |
| 5 사고 구조 분석 (구조·시간·관점·검증방향) | 6 |
| 6 법·규제 기준선과 즉시 점검 항목 | 8 |
| 7 목표 보안 아키텍처 (설계 원칙, 구성도, 신원·인증, 자동화 공격 방어, 특권 접근 관리, DB 감사, SIEM) | 11 |
| 8 추적표: 위협에서 시험까지 | 19 |
| 9 통제 카탈로그 | 20 |
| 10 탐지 유스케이스 | 21 |
| 11 인공지능 보조 운영의 통제 (A0–A5, 실행 환경 우선 설계, 운영 투입 전 검증, 사람의 역할) | 22 |
| 12 NIST CSF 2.0 기능별 매핑 | 25 |
| 13 100일 실행 로드맵 (7개 Gate, 성과 판정 Scorecard, 6–12개월) | 26 |
| 14 정보주체 통지·안내 권고 | 31 |
| 15 확인 불가 항목과 확정 조건 | 31 |
| 16 용어 정의 | 32 |
| 17 참고문헌 | 33 |

## 요약 (KO)

2026년 8월 14일 공지된 통합 로그인 계정정보 유출 사고를 출발점으로, 재발 방지와 감사 대응을 함께 만족시키는 보안체계를 설계·구현·검증하는 방법을 정리했습니다. 특정 제품이나 업체를 전제하지 않았고, 모든 통제 항목에 담당·증거·지표·시험 방법을 붙여 필요하면 그대로 실행계획으로 옮길 수 있게 구성했습니다. 먼저 공개 자료로 확인되는 사실과 확인할 수 없는 사항을 분리하고, 기관만 확인할 수 있는 7가지(접속기록 보관기간과 공개 방침의 정합성, 무작위 대입인지 자격증명 스터핑인지, "암호화된 비밀번호"의 성질, 발생과 탐지 사이 구간의 성격, 특권계정 인증 분리, 대량 조회·반출 추적 가능성, 졸업·자퇴자 계정 보유 근거)를 제시했습니다. 이어 법·규제 기준선(개인정보보호법 시행령 제39·40조, 안전성확보조치기준 제8조, 유사 사례 제재, 2026년 9월 11일 시행 개정법)과 목표 아키텍처(IAM·피싱 저항 다중인증·PAM·DB 감사·SIEM), 위협→시험 추적표, 통제 카탈로그, 탐지 유스케이스, AI 보조 운영의 A0–A5 자율성 단계, NIST CSF 2.0 매핑, 7개 Gate의 100일 로드맵과 Day-100 Scorecard를 담았습니다. 학교의 대응을 평가하려는 문서가 아니라, 이미 검토하고 계실 사항을 근거·담당·증거·지표·시험의 형태로 정리해 실행으로 옮길 수 있게 하려는 참고자료입니다.

## Privacy note

Contains the author's name (최한길 / Hankil Choi) and degree status (서강대학교 가상융합전문대학원 석사과정·2026년 8월 졸업 예정). No phone number, email address, home address, resident registration number, date of birth, student number, account number, or device identifier. The four embedded images are diagrams (authentication priority, traceability chain, AI autonomy ladder, 100-day roadmap), not screenshots of any system or of personal data. The incident is described only at the level the university's own notice and press coverage made public; no staff member, student or third party is named, and no leaked record appears in the document.
