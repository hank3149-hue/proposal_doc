# 제안서 아카이브 — 최한길

**플랫폼과 기관에 직접 제출한 독립 기술·정책·제품 제안 전부.** 2019년 6월부터 2026년 12월까지 **55건** — PDF 제안서 13개 프로젝트(문서 17종, 386쪽)와 첨부 없는 텍스트 건의 42건. 한국어·영어.

[English version →](README.md)

---

## 제안자

**최한길 (Hankil Choi), M.S.**
서강대학교 가상융합전문대학원 석사 — 생성형 AI 3D 캐릭터 에셋·파이프라인 (석사논문 / KCI)

AI 시스템 독립 연구자·개발자. 3D 콘텐츠 제작·출판·플랫폼 운영을 거쳤고, Passionz(2016~2026)를 운영했으며 사례뉴스·브랜드뉴스 필진 기자이자 AI 관련 저서를 여러 권 쓴 저자입니다. 문의: hank3149@gmail.com · GitHub [@hank3149-hue](https://github.com/hank3149-hue)

수록된 제안은 모두 제가 필요를 판단해 먼저 작성·제출한 것이며, 수신 기관의 의뢰나 승인을 받은 문서가 아닙니다. PDF 제안서는 각 문서 첫 장에 그 사실을 명시했습니다.

---

## 번호와 표 읽는 법

- **번호는 오래된 것부터 매깁니다.** `01` = 2019-06-10 카카오브런치, `55` = 2026-12-15 Parsec. 새 건의서는 `56`, `57`로 이어지며 표 맨 위에 한 줄씩 추가됩니다.
- **폴더 이름의 번호가 표의 번호와 같습니다.** `54-meta-instagram-threads/`, `53-openai-plus-thinking/`처럼 표의 `#`와 폴더 번호가 일치합니다.
- **표는 최신순으로 표시합니다.** 맨 위가 가장 최근 건의(`55`, 2026-12-15)이고, 아래로 내려갈수록 오래된 순서이며 맨 아래가 첫 건의(`01`, 2019-06-10)입니다.
- **`제출일`**은 실제 발송한 날짜(YYYY-MM-DD, 한국 시간)입니다. 시각까지 확인되는 건은 각 폴더 README와 원문 파일 상단에 적었습니다.
- **`2026-12-12*`** 표시는 문서 완성일이며, 플랫폼 채널 제출 상태는 해당 폴더의 제출 기록을 참조하십시오.
- **호환용 사본:** `02-meta-instagram-threads/`는 이미 외부에 제출된 링크를 살리기 위해 남긴 사본입니다. 정식 폴더는 `54-meta-instagram-threads/`입니다.

## 전체 타임라인 — 55건 (최신순)

| # | 제출일 | 수신처·대상 | 건의 내용 | 형식 | 문서 |
|---|---|---|---|---|---|
| 55 | 2026-12-15* | Parsec — Product·Engineering·Security·Trust | **Android 스마트폰 호스트(유인 세션)** — 사용자가 등록한 폰이 데스크톱 목록에 나타나고, 폰 소유자가 생체인증으로 켠 호스트 스위치와 운영체제 캡처 대화상자를 거쳐야만 이어지며, 입력은 앱 단위로 로컬 강제·범위를 벗어나면 차단, 로컬 정지와 설계 전에 못 박은 중단 조건 5개 | PDF 49 p · EN | [PDF](55-parsec-mobile-host/Parsec_Mobile_Host_Proposal_v1.0.pdf) |
| 54 | 2026-12-12* | Meta — Instagram / Threads | **공개 계정의 관계·좋아요 목록 3단계 제어** — 계정 공개 설정과 독립된 두 개의 가시성 제어(팔로워 목록·좋아요 목록) — Everyone·Followers only·Only me | PDF 15+17 p · EN/KO | [PDF](54-meta-instagram-threads/Meta_Public_Account_Privacy_Control_Proposal_EN.pdf) |
| 53 | 2026-12-09 | OpenAI — ChatGPT | **Advanced Chat 구독 정책** — 사람 속도 추론을 잔량 밖의 공개 사용률 상한으로 관리하고, Work·Codex·프리미엄 모델·크레딧은 예산으로 유지 | PDF 21 p · EN | [PDF](53-openai-plus-thinking/Protected_Advanced_Chat_Policy_Proposal.pdf) |
| 52 | 2026-12-03 | Lulu Press | **계정 보안·출간 경험 개선** — 기존 Keycloak realm 안에 TOTP·패스키·복구코드·세션 모듈을 NIST·OWASP 기준으로 추가, 출간 흐름은 상태 중심으로 | PDF 27 p · EN | [PDF](52-lulu-account-security/Lulu_2FA_and_Creator_UX_Proposal_EN.pdf) |
| 51 | 2026-12-01 | Pickle | **피클 차세대 에이전트 아키텍처** — 개인 격리 스킬·크로스 디바이스 핸드오버·MCP 1급 지원·제로 리크 불변식 — 네 축과 중단 조건 | PDF 37 p · KO | [PDF](51-pickle-agent-architecture/Pickle_Architecture_Upgrade_Proposal_KO.pdf) |
| 50 | 2026-12-01 | Pickle | **피클 모바일 앱 연동·조회** — 웹 페이지가 없는 모바일 앱 전용 서비스(쏘카 핸들러·앱테크·배달·금융)를 사용자가 허용한 범위에서 조회·보조하는 기능 | Text · KO | [텍스트](50-pickle-mobile-app-integration/2026-12-01_pickle-mobile-app-integration.md) |
| 49 | 2026-12-01 | NC AI | **VARCO 3D 실무 파이프라인 제안** — 2.5분 기본 경로 위에 opt-in 프로덕션 모드와 0.1초 클라이언트 규격 검증 — 공개 웹 UI 30분 파일럿 | PDF 15 p · KO | [PDF](49-ncai-varco-3d/VARCO_3D_Proposal_v3.0_KO.pdf) |
| 48 | 2026-10-26 | 서강대학교 | **외국인 난민전형·프란치스코 장학제도** — 접수 전 입장문·사실확인서, 서류평가 최저선 원칙, 입학 전 신원 비공개 — 지원자에게 불리한 사후 변경 없이 | PDF 20+1 p · KO | [PDF](48-sogang-scholarship-policy/Sogang_Refugee_Admission_Policy_Proposal_KO.pdf) |
| 47 | 2026-10-26 | 쏘카 | **핸들러 운영·현장 비용 개선** — 주차비 선지출·현장 예외·표시 운전시간·증빙 분쟁을 하나의 운영 흐름으로 정리(같은 날 별건 경로 오케스트레이션 25쪽 포함) | PDF 16+25 p · KO | [PDF](47-socar-handler-operations/SOCAR_Handler_Operations_Improvement_KO.pdf) |
| 46 | 2026-10-25 | Lovable | **런타임 취약점 보증** — 취약점이 빌드·백엔드·커넥터·배포 앱 중 어디에 있는지 몇 시간 안에 판정하고 조치 도달을 입증하는 절차 | PDF 18 p · EN | [PDF](46-lovable-runtime-assurance/Lovable_Runtime_Vulnerability_Assurance_Proposal_EN.pdf) |
| 45 | 2026-09-27 | Upwork | **Connects 유료 지원 구조 개혁** — 비현금 참여 경로·위험 기반 가격·채용 없음 환급·성과 연동 과금·고객 측 대칭 통제 | PDF 23 p · EN | [PDF](45-upwork-connects/Upwork_Connects_Reform_Proposal_v3.0_EN.pdf) |
| 44 | 2026-09-13 | 로얄앤컴퍼니 | **DeepCore 초저비산 소변기** — 깊은 포집·접선 유도·반발 억제·오프셋 배수로 비산을 설계하고 FMEA·3단계 검증·12개월 로드맵 제시 | PDF 28 p · KO | [PDF](44-royalbath-deepcore/DeepCore_Urinal_Design_Proposal_KO.pdf) |
| 43 | 2026-09-10 | VLLO / 비모소프트 | **VLLO 고정밀 AI 자동자막 엔진** — VAD·언어 감지·기능 단위 ASR 라우팅·독립 타임코드·불확실성 게이트로 단계형 자막 엔진 설계 | PDF 19+20 p · EN/KO | [PDF](43-vllo-ai-subtitles/VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf) |
| 42 | 2026-08-16 | 서강대학교 | **통합 로그인 유출 사고 보안 고도화** — 18만 건 유출 공지 이후 IAM·피싱 저항 MFA·PAM·DB 감사·SIEM을 위협→시험 추적표와 100일 로드맵으로 | PDF 35 p · KO | [PDF](42-sogang-security-upgrade/Sogang_Security_Upgrade_Proposal_v4.6_KO.pdf) |
| 41 | 2026-08-15 | OpenAI — ChatGPT Work | **ChatGPT Work 전략 제안(약 5만 자)** — AI 영상 리더십 회복, 전문 문서 제작에서의 우위, 지속 가능한 출처(provenance) 정책 — 세 축으로 ChatGPT Work를 ‘AI 제작 운영체제’로 | Text · EN | [텍스트](41-chatgpt-work-strategic-proposal/2026-08-15_chatgpt-work-strategic-proposal.md) |
| 40 | 2026-08-15 | OpenAI — ChatGPT Work | **참조 이미지→편집 가능한 레이어 PSD** — 참조 이미지를 레이어가 살아 있는 PSD·AI·PDF 디자인 소스로 변환하는 출력 형식 제안 | Text · EN | [텍스트](40-chatgpt-work-layered-psd-export/2026-08-15_chatgpt-work-layered-psd-export.md) |
| 39 | 2026-08-15 | OpenAI — ChatGPT Work | **Teach-by-Demonstration 워크플로** — 한 번 시범을 보이면 그 절차를 반복 가능한 작업으로 학습하는 ChatGPT Work 기능 제안 | Text · EN | [텍스트](39-chatgpt-work-teach-by-demonstration/2026-08-15_chatgpt-work-teach-by-demonstration.md) |
| 38 | 2026-08-15 | xAI — Grok | **Grok 파일 처리·문서·코드 편집 강화** — GLB·FBX 3D 자산 검사, 학술 문서 생성, 직접 코드 편집 등 실제 사용에서 확인한 결손 영역의 업그레이드 요청 | Text · EN | [텍스트](38-grok-file-handling-code-editing/2026-08-15_grok-file-handling-code-editing.md) |
| 37 | 2026-08-15 | xAI — Grok Bot | **SuperGrok Lite로 Grok Bot 확대** — Heavy·Ultra 전용인 Grok Bot을 Lite에 제한판(1봇·제한 컴퓨터 시간)으로 열어 학습 속도와 전환을 함께 얻는 제안 | Text · EN | [텍스트](37-supergrok-lite-expansion/2026-08-15_supergrok-lite-expansion.md) |
| 36 | 2026-05-28 | Blender | **Blender 의류 설계 워크스페이스** — 패턴 기반 의류 설계·재봉·착장 분석·원단 물성 시뮬레이션을 Blender 안의 하나의 작업 공간으로 | Text · EN | [텍스트](36-blender-apparel-design-workspace/2026-05-28_blender-apparel-design-workspace.md) |
| 35 | 2026-05-28 | Parsec | **윈도우 업데이트 재부팅 후 원격 복구** — 자동 업데이트 재부팅으로 잠금화면에 멈추면 원격 접속이 끊기는 문제 — 사전 로그인 호스트 가용성 요청 | Text · EN | [텍스트](35-parsec-windows-update-reboot-recovery/2026-05-28_parsec-windows-update-reboot-recovery.md) |
| 34 | 2026-05-20 | Lovable | **GitHub 이름 변경 후 저장소 재연결** — 저장소 소유자 이름이 바뀐 뒤 저장된 경로를 새로 고치고, 중복 저장소를 만들지 않고 재연결하는 5가지 요청 | Text · EN | [텍스트](34-lovable-github-rename-reconnect/2026-05-20_lovable-github-rename-reconnect.md) |
| 33 | 2026-05-03 | Daiso USA | **같은 상품의 미국판 요청** — 다이소 USA 온라인몰과 CA·NJ 매장용으로 같은 샤워호스를 영어로 요청 | Text · EN | [텍스트](33-daiso-pvc-shower-hose-en-us/2026-05-03_daiso-pvc-shower-hose-en-us.md) |
| 32 | 2026-05-03 | 다이소몰 | **PVC 샤워호스 상품 출시** — 쿠팡 판매 신호를 근거로 자체 기획형 ‘오염 관리가 쉬운 PVC 샤워호스’를 3,000~5,000원대로 제안 | Text · KO | [텍스트](32-daiso-pvc-shower-hose-ko/2026-05-03_daiso-pvc-shower-hose-ko.md) |
| 31 | 2026-05-01 | OpenAI — Codex | **Codex 세션 기기 간 연속성** — 같은 계정인데 다른 기기에서 이전 Codex 세션이 보이지 않고 딥링크가 로딩에 멈추는 문제 | Text · EN | [텍스트](31-codex-session-continuity/2026-05-01_codex-session-continuity.md) |
| 30 | 2026-04-29 | Blender | **Blender 내장 업데이트 관리자** — 버전별 설정·애드온·프로젝트 호환을 관리하는 내장 버전 업데이트 관리자 제안 | Text · EN | [텍스트](30-blender-version-update-manager/2026-04-29_blender-version-update-manager.md) |
| 29 | 2026-04-06 | Meshy AI | **보존형 리메시·토폴로지 최적화** — UV·재질·리깅을 보존하면서 토폴로지를 줄이는 비파괴 모드 요청 — 텍스처 재투영·리베이크 포함 | Text · EN | [텍스트](29-meshy-preservation-friendly-remesh/2026-04-06_meshy-preservation-friendly-remesh.md) |
| 28 | 2026-02-18 | ComfyUI | **Image→3D 비교·검증 원클릭 템플릿** — 여러 모델의 Image→3D 결과를 한 번에 비교·검증하고 프로덕션 반입용으로 내보내는 템플릿 | Text · EN/KO | [텍스트](28-comfyui-image-to-3d-benchmark-template/2026-02-18_comfyui-image-to-3d-benchmark-template.md) |
| 27 | 2026-02-18 | ComfyUI | **ComfyUI 3D 템플릿(Trellis)·클라우드 API** — Trellis 기반 3D 템플릿, 클라우드 API 실행, 재사용 모듈, 텍스처 안정성 워크플로 요청 | Text · EN | [텍스트](27-comfyui-3d-templates-trellis/2026-02-18_comfyui-3d-templates-trellis.md) |
| 26 | 2026-02-05 | OpenAI | **ChatGPT for Kakao 데이터 비공유 고정** — 카카오 연동 시 기존 ChatGPT 대화·데이터가 공유되지 않는다는 원칙의 명문화와 장기 고정 요청 | Text · EN/KO | [텍스트](26-chatgpt-for-kakao-no-sharing-default/2026-02-05_chatgpt-for-kakao-no-sharing-default.md) |
| 25 | 2026-02-05 | 다이소몰 | **Google 로그인 + 카카오 계정 연동** — Google 로그인 도입과 기존 카카오 계정의 멀티로그인 연동 — 계정 분리 없이 식별자 매핑 | Text · KO/EN | [텍스트](25-daisomall-google-signin-account-linking/2026-02-05_daisomall-google-signin-account-linking.md) |
| 24 | 2026-02-05 | 다이소몰 | **다이소몰 미국 직구·현지배송** — 크로스보더 직배송과 미국 거점 배송 두 안, 베스트셀러 SKU로 시작하는 단계별 로드맵 | Text · KO/EN | [텍스트](24-daisomall-us-international-shipping/2026-02-05_daisomall-us-international-shipping.md) |
| 23 | 2026-01-30 | OpenAI — Prism | **Prism 기기 간 동기화** — 문서는 기기를 넘어가는데 AI 채팅 세션은 남지 않는 문제 — 연구 연속성 관점의 동기화 요청 | Text · EN | [텍스트](23-prism-cross-device-sync/2026-01-30_prism-cross-device-sync.md) |
| 22 | 2026-01-28 | PromptBase | **이미지+텍스트 프롬프트 카테고리** — Text-to-Image만 있는 이미지 카테고리에 인페인팅·편집·스타일 전이 프롬프트를 파는 새 카테고리 | Text · EN | [텍스트](22-promptbase-image-text-category/2026-01-28_promptbase-image-text-category.md) |
| 21 | 2026-01-28 | Kakao — 카카오스케줄 | **카카오스케줄↔구글캘린더 양방향 동기화** — 양방향 일정 동기화와 알림 통합 옵션 — 카카오톡을 일정 허브로 만드는 락인 논리 | Text · KO | [텍스트](21-kakaoschedule-google-calendar-sync/2026-01-28_kakaoschedule-google-calendar-sync.md) |
| 20 | 2026-01-23 | PromptBase | **프롬프트 이미지 붙여넣기** — 이미지 프롬프트 작성 시 클립보드 이미지를 바로 붙여넣을 수 있게 해 달라는 요청 | Text · EN | [텍스트](20-promptbase-clipboard-image-paste/2026-01-23_promptbase-clipboard-image-paste.md) |
| 19 | 2026-01-22 | Toss | **글로벌 서비스 연속성** — 해외 이주 시 토스 경험을 끊고 현지 플랫폼으로 옮겨야 하는 구조 — 계정·자산 연속성 설계 제안 | Text · KO | [텍스트](19-toss-global-service-continuity/2026-01-22_toss-global-service-continuity.md) |
| 18 | 2025-10-29 | Brave — Leo AI | **Leo AI 브라우저 에이전트화** — Atlas·Comet 수준의 페이지 안내·폼 오류 감지·버튼 탐색을 Leo에 붙여 프라이버시 강점을 AI 브라우저 리더십으로 | Text · EN | [텍스트](18-brave-leo-ai-browser-upgrade/2025-10-29_brave-leo-ai-browser-upgrade.md) |
| 17 | 2025-09-08 | Meshy AI | **AI 텍스처링·자동 UV** — FBX와 참조 이미지를 함께 올리면 AI가 텍스처를 입히고 Auto UV까지 수행하는 통합 기능 | Text · KO/EN | [텍스트](17-meshy-ai-texturing-auto-uv/2025-09-08_meshy-ai-texturing-auto-uv.md) |
| 16 | 2025-08-24 | xAI — Grok | **Grok 맞춤형 지침** — ChatGPT의 Custom Instructions에 해당하는 답변 톤·언어·관심사 사전 설정 기능 | Text · KO | [텍스트](16-grok-custom-instructions/2025-08-24_grok-custom-instructions.md) |
| 15 | 2025-08-22 | SPSoft | **Smart App Protector 잠금 해제** — 지문 아니면 얼굴 중 하나만 고르는 방식을 OS 잠금화면처럼 얼굴+지문+번호 보조 조합으로 | Text · KO | [텍스트](15-smart-app-protector-unlock/2025-08-22_smart-app-protector-unlock.md) |
| 14 | 2025-08-10 | xAI — Grok | **Grok 앱 통합 제안** — GPT Agents처럼 Grok에 외부 앱 통합을 — Google·Notion·GitHub에 카카오메일·카카오스케줄·카카오T·네이버지도까지, 남용 방지책 포함 | Text · EN | [텍스트](14-grok-app-integration/2025-08-10_grok-app-integration.md) |
| 13 | 2025-07-01 | Parsec | **원격 연결 한/영 전환** — 원격 세션에서 한/영 전환 키가 간헐적으로 먹지 않아 화상 키보드를 열어야 하는 문제 개선 | Text · EN | [텍스트](13-parsec-korean-english-key-switch/2025-07-01_parsec-korean-english-key-switch.md) |
| 12 | 2025-06-15 | Parsec | **초경량 ‘ParsecBook’ 제안** — 원격 접속 전제의 초경량·저가 노트북 제품군을 Parsec이 직접 정의하자는 제품 제안 | Text · EN | [텍스트](12-parsecbook-ultralight-laptop/2025-06-15_parsecbook-ultralight-laptop.md) |
| 11 | 2025-06-05 | Signal | **위 제안의 확장판(v2)** — 동적 표시 주기와 세밀한 프라이버시 설정을 더한 2차본 — 같은 날 16:29 본을 대체 | Text · EN/KO | [텍스트](11-signal-profile-backgrounds-v2/2025-06-05_signal-profile-backgrounds-v2.md) |
| 10 | 2025-06-05 | Signal | **시그널 프로필 배경 무제한** — 개수 제한 없는 프로필 배경·사진과 순서 조정, 고품질 업로드 | Text · EN/KO | [텍스트](10-signal-profile-backgrounds/2025-06-05_signal-profile-backgrounds.md) |
| 09 | 2025-06-05 | Signal | **시그널 멀티프로필** — 하나의 기기·번호에서 역할별 프로필을 나눠 쓰는 기능 — 연락처별 노출 제어 포함 | Text · EN/KO | [텍스트](09-signal-multi-profile/2025-06-05_signal-multi-profile.md) |
| 08 | 2025-05-28 | Kakao — 카카오톡 | **프로필 배경 순서 복구·편집** — 배경 사진 재등록 시 목록 최상단으로 이동하던 동작의 복구와, 드래그·편집 메뉴로 순서를 직접 관리하는 기능 | Text · KO | [텍스트](08-kakaotalk-profile-background-order/2025-05-28_kakaotalk-profile-background-order.md) |
| 07 | 2025-05-19 | xAI — Grok | **Grok 기능 확장 3제안** — Grok Scheduler(예약 작업), 자율 코딩(Devin류), 논문 작성·연구 지원 세 가지를 각각 설계와 함께 제안 | Text · EN | [텍스트](07-grok-three-capability-proposals/2025-05-19_grok-three-capability-proposals.md) |
| 06 | 2025-05-18 | xAI — Grok | **Grok 음성 대화 한국어 지원** — 영어 음성 대화는 완성도가 높은데 한국어는 미지원·인식률 저하 — 발음 인식과 대화 흐름 개선 요청 | Text · KO/EN | [텍스트](06-grok-korean-voice-conversation/2025-05-18_grok-korean-voice-conversation.md) |
| 05 | 2025-02-09 | Perplexity | **모바일 Pro 기능 동등성** — PC 웹에서는 되는 Pro 토글·o3 혼합 검색이 모바일 앱에서 동작하지 않는 문제 | Text · KO/EN | [텍스트](05-perplexity-pro-parity/2025-02-09_perplexity-pro-parity.md) |
| 04 | 2025-01-10 | Genspark | **Genspark AI 건의** — Perplexity 엔진을 더한 4엔진 Mixture-of-Agents, 다크 모드 표 가독성 등 | Text · KO | [텍스트](04-genspark-ai-suggestions/2025-01-10_genspark-ai-suggestions.md) |
| 03 | 2024-10-29 | VLLO | **VLLO 4가지 기능 건의** — AI 자동자막, 저화질 업스케일, 렌더링 광학 흐름, PC·웹 협업 — CapCut 대비 격차를 네 기능으로 정리 | Text · KO/EN | [텍스트](03-vllo-four-feature-suggestions/2024-10-29_vllo-four-feature-suggestions.md) |
| 02 | 2023-09-01 | BlockChat | **블록챗 기능 3종** — Google 로그인 연동(데이터는 기기, 로그인은 계정), PC 버전, 압축이 아닌 원본 파일 교류 | Text · KO | [텍스트](02-blockchat-feature-suggestions/2023-09-01_blockchat-feature-suggestions.md) |
| 01 | 2019-06-10 | Kakao Brunch | **브런치 글의 국가별 자동 번역** — 작가가 글을 발행하면 해외 독자가 국가 버튼으로 자기 언어로 읽게 해 달라는 요청. 카카오톡 블로그의 글로벌 확장 논리로 제안 | Text · KO | [텍스트](01-kakao-brunch-national-translation/2019-06-10_kakao-brunch-national-translation.md) |

---

## PDF 제안서 13종 — 상세

위 타임라인과 같이 최신순으로 표시하며, `#`는 위 표의 번호와 같습니다.

| # | 제출일 | 대상 | 다룬 핵심 문제 | 제안 구조·개입 | 분량·언어 | 문서 |
|---|--------|------|----------------|----------------|-----------|------|
| 55 | 2026-12-15* | **Parsec** — 원격 접속, 호스트 방향 | Parsec의 Android 앱은 문서상 클라이언트 전용이므로 컴퓨터에서 휴대폰으로는 갈 수 없고, 그 반대 방향은 학습해 둔 무료 경쟁 도구가 대신합니다 — 무료 플랜이 지켜야 할 자리 | 좁은 방향 전환 하나를 동의 우선으로 설계: 등록된 폰을 기존 데스크톱 목록에 올리고, 캡처는 운영체제의 세션별 대화상자로만, 호스트 스위치는 기본 꺼짐·생체인증 또는 기기 자격증명으로만 켜짐(R15/R16), 입력은 캡처와 분리된 그랜트로 로컬 강제·범위 이탈 시 차단, 조종자 배너와 로컬 정지. 근거를 `[verified]`/`[derived]`/`[proposed target]`/`[assumed]`/`[not run]`로 등급화하고, 중단 조건 5개를 G0–G4 게이트에 연결하며, 무료 개인 플랜 배치를 Parsec 약관과 단위경제(활성 사용자당 월 약 0.14달러, 손익분기 전환 1.7%)로 논증 | 49쪽 · EN | [PDF](55-parsec-mobile-host/Parsec_Mobile_Host_Proposal_v1.0.pdf) |
| 54 | 2026-12-12* | **Meta** — Instagram / Threads | 공개 계정이 게시물과 사회적 그래프를 하나의 스위치로 공개하기 때문에, 게시물은 공개하되 관계는 지키고 싶은 크리에이터가 비공개로 돌아가 유통을 포기하거나 게시할 때마다 공개·비공개를 오가야 함. 좋아요 수 숨기기는 도입되었지만 좋아요를 누른 계정 목록은 그대로 노출됨 | 계정 공개 설정과 독립된 3단계 가시성 제어 두 개 — 팔로워·팔로잉 목록, 게시물 좋아요 목록 — 를 제안. 각 *Everyone · Followers only · Only me*, 기본값은 현행과 동일. 렌더링 게이트 1개·저장 필드 2개·설정 화면 1개로 구현하며 데이터 모델 변경 없음. 다섯 내부 반론에 각각 논리 반박·완화 설계·반증 실험을 붙이고, 사전 등록된 2 × 2 요인 설계와 5단계 Go/No-Go 게이트로 채택 판단 | 15쪽 + 17쪽 · EN/KO | [PDF](54-meta-instagram-threads/Meta_Public_Account_Privacy_Control_Proposal_EN.pdf) · [PDF](54-meta-instagram-threads/Meta_Public_Account_Privacy_Control_Proposal_KO.pdf) |
| 53 | 2026-12-09 | **OpenAI** — ChatGPT 구독 정책 | Plus 구독자가 하나의 공유 토큰 잔량을 모든 기능에 쓰기 때문에, 사람 속도로 쓰는 Medium·High 추론만으로도 잔량이 줄어 계획을 세울 수 없음 | *자격*과 *예산*을 분리: Advanced Chat은 잔량 밖에서 공개된 사용률 기반 fair-use 상한으로 관리하고, Work·Codex·프리미엄 모델·크레딧은 명시적 예산을 유지. 서비스 계약, 엔지니어링 아키텍처, 경제성, 시나리오 분석, 로드맵, 수용 기준 포함 | 21쪽 · EN | [PDF](53-openai-plus-thinking/Protected_Advanced_Chat_Policy_Proposal.pdf) |
| 52 | 2026-12-03 | **Lulu Press, Inc.** — 계정 보안·창작자 경험 (Support Ticket 964666) | Lulu는 MFA 권고 문서를 공개했지만 실제 로그인은 이메일과 비밀번호 하나이며, 출간 흐름은 책의 현재 상태를 알려주지 않는 6단계 마법사 | 이미 운영 중인 Keycloak realm 안에 네 개 모듈(TOTP, WebAuthn·패스키, 복구 코드, 세션 관리)을 NIST SP 800-63B·OWASP ASVS 기준으로 추가하고, 상태를 먼저 보여주는 출간 인터페이스로 교체. 위협 모델, 비용·효과, 리스크 표, 설정 스케치 포함 | 27쪽 · EN | [PDF](52-lulu-account-security/Lulu_2FA_and_Creator_UX_Proposal_EN.pdf) |
| 51 | 2026-12-01 | **Pickle(피클)** — 개인 AI 에이전트 아키텍처 | 실행을 기기 안으로 옮기면 비밀번호를 넘기지 않아도 되지만 그것만으로는 개인 비서가 되지 않음. 모두가 같은 비서를 받고, 폰과 PC가 서로 다른 세상에 살며, 도구를 붙이려면 회사가 만든 목록 안에 머물러야 하고, 개인정보를 맡길 근거는 "믿어 달라"는 말뿐임 | 하나의 실행 계층 위에 네 축: 사용자별 `.skill`·플러그인·지침 패키지를 그 계정·기기 안에서만 동작하게 하고(마켓 자동 공유·공용 학습 배제), 종단간 암호화 기기 메시와 작업 단위 단일 작성자 임차로 크로스 디바이스 핸드오버를 하며, MCP를 로컬·원격·레거시 전송까지 1급으로 지원하되 도구 주석을 권한 단계로 매핑하고, 제로 리크를 네 가지 불변식으로 정의해 하드웨어 키스토어·E2EE·아웃바운드 DLP·샌드박스·해시체인 감사로 집행한 뒤 레드팀으로 확인. 축마다 보장하지 못하는 것과 기능 중단 조건을 명시 | 37쪽 · KO | [PDF](51-pickle-agent-architecture/Pickle_Architecture_Upgrade_Proposal_KO.pdf) |
| 49 | 2026-12-01 | **NC AI** — VARCO 3D 제작 파이프라인 | 아레나 순위와 단일 렌더 SSIM/LPIPS 점수는 생성된 에셋이 실제로 어디서 실패하는지 — 생성·후처리·엔진 내보내기 중 어디인지 — 알려주지 않아, 제작 현장에서 보이는 병목을 어떤 투자로 없앨지 판단할 수 없음 | 빠른 2.5분 경로를 기본값으로 두고, 엔진 반입용 결과를 선택한 사용자에게만 Export Contract를 적용하는 Opt-in 프로덕션 모드를 추가. 클라우드 재시도 크레딧을 쓰기 전에 클라이언트(로컬 NPU·WebGPU·CPU)에서 0.1초 안에 규격·노멀·ORM 패킹을 결정론적으로 검증하고, 내부 코드·NDA 없이 공개 웹 UI 12종 비교 30분 파일럿으로 시작. 2026년 석사논문 측정값(SSIM 0.818 대 0.801, LPIPS 0.094 대 0.136)과 아레나 신호를 미검증 원인과 분리하고, 열 가지 자기 반증 심사로 마무리 | 15쪽 · KO | [PDF](49-ncai-varco-3d/VARCO_3D_Proposal_v3.0_KO.pdf) |
| 48 | 2026-10-26 | **서강대학교** — 외국인 난민전형·프란치스코 장학제도 | 원서접수 직전 "서류 100%", "인원 제한 없음", "8학기 전액 장학"이 선발 경로·기준 설명 없이 유통되었고, 대학 명의의 공개 설명이 충분히 축적되지 않음 | 지원자에게 불리한 사후 변경 없이(공고된 요건 유지) 설명·원칙·보호를 보완: 접수 전 대학 명의 입장문과 1쪽 사실확인서, 서류종합평가 최저선 원칙과 기존 장학을 줄이지 않는 재원 원칙, 입학 전 신원 비공개·전담 창구·조기 학업지원, 2028학년도 모집요강에서 요건 명문화. 예상 질문·대응 시나리오 비교·우선순위표·해외 사례 포함 | 20쪽 + 1쪽 · KO | [PDF](48-sogang-scholarship-policy/Sogang_Refugee_Admission_Policy_Proposal_KO.pdf) · [PDF](48-sogang-scholarship-policy/Sogang_Refugee_Admission_Summary_1p_KO.pdf) |
| 47 | 2026-10-26 | **쏘카(SOCAR)** — 핸들러 운영 | 핸들러가 업무상 주차비를 개인 자금으로 먼저 부담하고, 만차·출입불가·위치불일치 같은 현장 예외가 긴 상담 경로를 거치며, 표시된 운전 시간과 실제 투입 시간이 다르고, 앱·사진 전송 오류가 정산·책임 분쟁으로 번짐 | 비용·예외·미션 정보·증빙을 하나의 운영 흐름으로 정리: 새 카드보다 기존 주유카드의 업무 범위 확장을 먼저 확인, 반복 예외를 원인별로 구조화, 타이머 대신 미션 상태로 진행 확인, 촬영 여부가 아니라 서버 수신 여부 확인, 환급 진행 상태 노출. 내부 데이터 기준선을 전제로 한 90일 제한 파일럿 | 16쪽 + 25쪽 · KO | [PDF](47-socar-handler-operations/SOCAR_Handler_Operations_Improvement_KO.pdf) · [PDF](47-socar-handler-operations/SOCAR_Handler_Day_Route_Orchestration_KO.pdf) |
| 46 | 2026-10-25 | **Lovable** — 런타임 취약점 보증 | 새로 공개된 런타임·의존성 취약점이 빌드 시스템, 관리형 백엔드, 커넥터 계층, 배포된 애플리케이션 중 어디에 존재하는지 몇 시간 안에 판정하고, 조치가 실제 구동 워크로드에 도달했음을 입증하는 절차가 없음 | 도구를 더하지 않고 기존 스캐너와 연동: 배포 모드를 보안 상태의 일부로 만들고, 롤백을 자동으로 안전하다고 보지 않으며, SBOM·커넥터 공급망 보증과 런타임 증명 파이프라인, 회귀가 영구화되는 탐지·대응 루프를 설계. 2026년 10월 PHP 치명 RCE 공개를 스트레스 테스트로만 사용(대상이 PHP를 쓴다는 주장 아님) | 18쪽 · EN | [PDF](46-lovable-runtime-assurance/Lovable_Runtime_Vulnerability_Assurance_Proposal_EN.pdf) |
| 45 | 2026-09-27 | **Upwork** — Connects 유료 지원 구조 | 매출이 없는 검증된 프리랜서가 벌기 전에 실패에 비용을 내야 하고, 고객이 거절하거나 다른 사람을 채용하거나 공고가 채용 없이 만료되거나 지원자가 철회하면 Connects는 돌아오지 않음. 제안 생성이 싸질수록 현금 장벽은 스팸 방지로도 약해지고 접근 장벽으로도 더 역진적이 됨 | 가격 불만이 아니라 메커니즘 설계 개혁: 최소 참여를 위한 비현금 경로, 위험 기반 가격, 채용 없음 환급, 성과 연동 과금, 고객 측 진지성 대칭 통제를 '고객 관심'이라는 실제 제약 안에서 설계. 경제 사례 9종, 4D 교차검증 시나리오 네트워크, 반론 6종 답변, 사전 등록 실험과 가드레일, 손익분기, 정책 스택, 리스크 등록부, 반증 조건 목록 | 23쪽 · EN | [PDF](45-upwork-connects/Upwork_Connects_Reform_Proposal_v3.0_EN.pdf) |
| 44 | 2026-09-13 | **로얄앤컴퍼니(Royal & Company)** — 위생도기 | 소변기 비산이 제품 형상이 아니라 사용자의 조준과 청소로 관리되어 왔고, 낮은 입사각이 비산을 억제한다는 2025년 *PNAS Nexus* 결과는 "더 깊게"라는 오독을 부르는데, 깊이만 늘리면 낙하 속도가 커져 최하부에서 2차 비산이 생김 | DeepCore: 깊은 포집 + 접선 유도 + 반발 억제 포켓 + 비가시 오프셋 배수를 다섯 서브시스템으로 구성. 모든 치수를 성능 주장이 아닌 검증 목표로 명시하고, 최적화보다 FMEA를 먼저 두며, 선행 특허(US7992231B2, US10612226B2)를 인정하고 FTO 검토를 전제. CFD/VOF → 투명 시제품·고속 촬영 → 정량 비산 질량·방울 분포 시험의 3단계 검증과 12개월 로드맵·의사결정 게이트 | 28쪽 · KO | [PDF](44-royalbath-deepcore/DeepCore_Urinal_Design_Proposal_KO.pdf) |
| 43 | 2026-09-10 | **VLLO(비모소프트)** — AI 자동자막 엔진 | 자동자막이 단일 음성인식 기능에 머물러 있어 정확도, 문맥 교정, 직접 번역, 타임코드 정렬, 불확실성 검증, 외부 AI 처리 투명성이 하나의 프로덕션 시스템으로 설계되지 않음 | 단계형 엔진 — 오디오·VAD → 언어 감지·code-switching → 기능 단위 ASR 라우팅 → 독립적 timestamp·diarization → confidence/disagreement gate — 을 제안하고, 자유 재작성 대신 제약된 LLM 교정, 영어·일본어→한국어 직접 번역, glossary·사용자 교정 메모리, 분절·타임라인 최적화, 현행 대비 상대 기준의 출시 게이트를 함께 설계 | 19쪽 + 20쪽 · EN/KO | [PDF](43-vllo-ai-subtitles/VLLO_AI_Subtitle_Proposal_EN_v1.1.pdf) · [PDF](43-vllo-ai-subtitles/VLLO_AI_Subtitle_Proposal_KO_v1.1.pdf) |
| 42 | 2026-08-16 | **서강대학교** — 통합 로그인 유출 사고 | 2026년 8월 14일 약 18만 건의 로그인 정보 유출 공지 이후, 공개 자료로는 공격 유형, 저장 비밀번호의 성질, 발생과 탐지 사이 사흘의 성격, 특권계정 분리, 대량 반출 추적 가능성을 확정할 수 없었고, 이 항목들이 어떤 통제를 먼저 둘지 결정함 | 공개 사실과 추론을 분리하고 기관만 확인할 수 있는 7가지를 제시. 개인정보보호법·안전성확보조치기준 기준선 위에서 IAM·피싱 저항 다중인증·PAM·DB 감사·SIEM을 위협→시험 추적표와 함께 설계. AI 보조 운영은 A0–A5 자율 단계로 통제하고 NIST CSF 2.0에 매핑하며, 7개 Gate의 100일 로드맵과 Day-100 Scorecard로 마무리 | 35쪽 · KO | [PDF](42-sogang-security-upgrade/Sogang_Security_Upgrade_Proposal_v4.6_KO.pdf) |

## 텍스트 건의 42건 — 각각 독립 폴더

첨부 없이 메일 본문만으로 보낸 42건은 각각 독립된 번호 폴더를 가집니다(예: `32-daiso-pvc-shower-hose-ko/`). 폴더 안에는 영·한 요약과 정제된 원문, 제출 일시·수신처·메시지 ID가 들어 있습니다. 같은 플랫폼에 보낸 다른 건의는 각 폴더 하단의 'Elsewhere in this archive'에서 이어집니다.

제외 기준: 같은 플랫폼에 보낸 메일이라도 버그 신고·민원·계정/정산 요청·지원 문의는 넣지 않았습니다. 기준은 "제품·정책·상품에 대한 변경을 제안했는가"입니다.


---

## 모든 건의를 관통하는 것

도메인은 구독 경제, 사회적 그래프 프라이버시, 인증, 런타임 보안, 현장 운영, 음성 파이프라인, 입학 정책, 생성형 3D 제작 품질, 마켓플레이스 메커니즘 설계, 산업 제품 설계, 사고 이후의 보안, 개인 에이전트 아키텍처, 그리고 메신저·캘린더·커머스·3D 도구의 기능 하나하나로 서로 무관하지만, 다섯 가지 태도는 같습니다.

**1. 설득보다 근거의 규율.**
모든 문서가 공식적으로 확인되는 사실, 그 사실에서 도출한 추론, 수신 기관만 확인할 수 있는 사항을 구분합니다. 부록 수준의 출처 로그, "이 제안서가 주장하지 않는 것" 목록, 근거 기준일 명시. 공개 자료로 판정할 수 없는 것은 조용히 추정하지 않고 판정 불가라고 씁니다.

**2. 제약 우선 설계 — 있는 것을 확장한다.**
Lulu 제안은 플랫폼이 이미 운영하는 realm 안에 모듈을 더하고, 쏘카 제안은 차량에 이미 비치된 주유카드로 업무상 주차비를 처리할 수 있는지부터 묻고, Lovable 제안은 별도 프로그램이 아니라 기존 스캐너에 붙습니다. 새 지출은 지금 사람이 손으로 처리하는 일과 견주어 정당화되어야 합니다.

**3. 반증 가능한 가치 가설과 그것을 깨는 값싼 방법.**
개발 전 과거 데이터 오프라인 시뮬레이션, 단계별 중단 조건과 롤백 경로, 화면 사용량이 아닌 대조군 대비 순증, 임의의 절대 점수가 아닌 측정된 기준선 대비 개선으로 정의한 출시 기준. 모든 제안서가 자기 주장을 반증할 조건을 스스로 답니다.

**4. 보안·개인정보를 준수 부록이 아닌 설계 입력으로.**
데이터 최소화, 가명화·격자화 집계, 단일 어댑터에만 접근 가능한 봉투 암호화 토큰 저장, 이메일 대신 Google ID 토큰 `sub`을 식별자로 사용, 계정 자동 병합 금지, 입학생 신원 비공개, 자막 파이프라인의 외부 AI 처리 고지. 이 아카이브 자체도 같은 기준을 적용해, 공개본에서 전화번호·기기정보·계정 식별자를 제거했습니다.

**5. 결정은 사람이 한다.**
핸들러가 미션을 직접 수락하고, 시스템은 기존 일정을 지키는 범위에서 동선만 제안합니다. 불확실한 자막 구간은 조용히 고쳐 쓰지 않고 검토 대상으로 드러냅니다. 저자는 진행 애니메이션이 아니라 책의 실제 상태를 통보받습니다. 지원자에게 불리해지는 중도 요건 변경은 명시적으로 거부합니다.

---

## 읽는 순서

- **방법론을 가장 빨리 보려면:** 46 (Lovable PDF) — 근거 규율이 가장 압축된 문서.
- **시스템 설계의 깊이:** 53 (OpenAI) — 계약, 아키텍처, 경제성, 반론과 답변.
- **보안 아키텍처:** 52 (Lulu) — 설정 수준까지 내려간 가장 구체적인 제안.
- **운영·현장:** 47 (쏘카) — 비용·예외·증빙을 하나의 흐름으로.
- **제품·ML 파이프라인:** 43 (VLLO) — 기능 분해와 수용 게이트.
- **공공 정책·기관 커뮤니케이션:** 48 (서강대 난민전형) — 평판 문제를 절차로 바꾸는 문서.
- **기술 분쟁에서의 근거 규율:** 49 (NC AI) — 무엇을 제안하기 전에 자기 전제부터 공격하는 문서.
- **플랫폼 경제·메커니즘 설계:** 45 (Upwork) — 플랫폼 자신의 제약 안에서 수수료 개혁을 논증.
- **제품·산업 디자인:** 44 (로얄앤컴퍼니) — 물리학 결과를 검증 가능한 제품 개념으로 바꾸는 문서.
- **사고 이후의 보안:** 42 (서강대 보안) — 외부인이 무엇을 확정할 수 있고 없는지, 무엇을 먼저 할지.
- **개인 에이전트 아키텍처:** 51 (피클) — "제로 리크"와 개인화를 주장이 아니라 불변식과 중단 조건으로 바꾸는 문서.
- **한 문단의 건의가 어떻게 쓰이는지:** 01 (브런치), 18 (Brave Leo) — 첨부 없는 텍스트 건의의 원형.

---

## 상태

문서는 제출 시점 그대로 보관하며, 계속 갱신되는 명세서로 유지하지 않습니다. 정정, 질문, 원본(LaTeX) 요청은 hank3149@gmail.com으로 주시면 됩니다.

© 최한길. 열람과 인용을 위한 공개이며, 전재·장문 인용 전에는 문의해 주세요.

<!-- MAINTAINER_GUIDE: Before adding or updating proposals in this repository, read .github/REPO_GUIDE.md and append a row to .github/CHANGELOG.md. -->
