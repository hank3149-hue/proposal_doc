# Request to Clearly Guarantee and Lock In a “No-Sharing by Default” Rule for ChatGPT Data in the ChatGPT for Kakao Integration | ChatGPT for Kakao 연동 시 “기존 ChatGPT 데이터 비공유(Non-Disclosure)” 원칙의 명확화 및 장기 고정 요청

| | |
|---|---|
| **Submitted** | 2026-02-05 16:31 KST (05 February 2026) |
| **Recipient** | OpenAI (support@openai.com, privacy@openai.com, dsar@openai.com) |
| **Channel** | Gmail — Gmail message `19c2cb629ceefde8` |
| **Language** | English + Korean |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |
| **Note** | Sent to OpenAI support, privacy and DSAR addresses because the subject is the data boundary of the ChatGPT-for-Kakao integration. |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello OpenAI team,

As “ChatGPT for Kakao” expands, it has clearly improved convenience for users in KakaoTalk. However, many users are increasingly concerned about a critical issue: whether linking the same OpenAI account could lead to any sharing or synchronization of sensitive data from the original ChatGPT (app/web) into KakaoTalk or the Kakao ChatGPT environment.

This concern is amplified in Korea, where KakaoTalk has recently been at the center of ongoing public discussions about security and privacy risks. In this environment, users are not only asking “Is it shared today?”—they are far more concerned about “Could the scope expand in the future due to product or policy changes?”

For users who handle high-risk information—research data, corporate confidential materials, personal identity details—this single uncertainty can become a deal-breaker.

Based on that, I strongly request OpenAI to explicitly guarantee and permanently protect the following principles in product design and policy:

1. Explicitly guarantee that original ChatGPT data is NOT synced into Kakao by default Even if the same OpenAI account is linked to ChatGPT for Kakao, please clearly state that the following data from the original ChatGPT (app/web) is not shared or synchronized into KakaoTalk or Kakao ChatGPT by default:

- Chat history and stored conversations
- Uploaded files and attachments
- Memory and personalization data
- Account settings and preferences
- Tokens/session-related information or any other sensitive account signals

Users need more than “it doesn’t appear in the UI.” They need a clear guarantee that it is not designed to be shared by default.

2. If any sharing is ever needed, enforce strict minimization + explicit opt-in only If there are any edge cases where data access is technically required, it must follow strict rules:

- Default must be blocked (opt-in, not opt-out)
- Granular controls by data type (history / files / memory / settings / tool connections, etc.)
- Clear consent with easy withdrawal at any time
- Immediate effect when revoked

3. Users need a durable promise that remains true in the future Even if sharing is restricted today, the biggest fear is future expansion under new partnership terms, monetization strategies, or product redesign.
   Please lock in a long-term commitment that original ChatGPT data will not be shared with external partners (including Kakao) by default.
   If changes ever become unavoidable, users must receive:

- Clear advance notice (e.g., 30+ days)
- Meaningful choice (not forced consent)

4. Provide a transparent, user-verifiable data flow explanation Users should not have to guess.
   Please provide a single, clear reference page that explains:

- What data flows where when ChatGPT for Kakao is used
- Whether original ChatGPT history/data can be accessed or synced (and under what conditions)
- What is immediately blocked when account linkage is removed

The core issue here is trust. For users dealing with research, work confidentiality, and sensitive personal data, any ambiguity around cross-platform data access can instantly destroy adoption. Strong, explicit boundaries—both technical and policy-level—will protect users and strengthen long-term trust in OpenAI’s ecosystem as partnerships expand.

Thank you for your consideration.

---[KOR ver]---

안녕하세요, OpenAI 팀께.

최근 카카오톡 내에서 ChatGPT를 이용할 수 있는 연동(“ChatGPT for Kakao”)이 확대되면서, 사용자 입장에서는 편의성이 크게 향상되었습니다. 다만 동시에, 계정 연동 구조상 “기존 ChatGPT(앱/웹)에서의 대화 히스토리·토큰·계정 식별 정보 등 민감 데이터가 카카오톡 또는 카카오톡 GPT로 공유·동기화될 가능성”에 대한 우려가 커지고 있습니다.

특히 한국에서는 최근 카카오톡의 보안/개인정보 이슈가 지속적으로 사회적 논의 대상이 되고 있습니다. 이런 상황에서 사용자는 “실제로 지금 공유가 되느냐”뿐 아니라, “향후 정책·기술 변화로 공유 범위가 넓어질 수 있느냐”를 가장 민감하게 봅니다. 연구자료, 업무기밀, 개인 신상 등 고위험 데이터를 다루는 이용자에게는 이 문제가 사용 여부를 결정하는 핵심 기준이 됩니다.

따라서 아래 사항을 OpenAI 정책과 제품 설계에서 명확히 고정해 주시길 건의드립니다.

1. 기존 ChatGPT 데이터의 ‘비연동’ 원칙을 명시적으로 보장해 주세요

- 카카오톡 GPT에 같은 OpenAI 계정이 연결되더라도,
- 기존 ChatGPT(앱/웹)에서 생성된 대화 히스토리, 저장된 기록, 파일 업로드 내역, 메모리, 설정, 토큰/세션 관련 정보 등은 카카오톡 또는 카카오톡 GPT로 “기본값 기준” 공유·동기화되지 않는다는 원칙을 명확한 문구로 공개해 주셨으면 합니다.
  사용자에게는 “안 보인다”가 아니라 “원칙적으로 설계상 불가”라는 보장이 필요합니다.

2. 공유가 필요한 경우에도 ‘최소화’와 ‘명시적 선택’만 허용해 주세요 만약 기능상 일부 데이터 접근이 필요한 설계가 있다면,

- 기본값은 항상 차단(Opt-out이 아니라 Opt-in)
- 공유 항목을 세부 단위로 분리(예: 히스토리/파일/설정/메모리/연결 서비스 기록 등)
- 사용자에게 항목별로 동의·철회가 가능
- 언제든 즉시 철회 가능
  이 원칙이 반드시 지켜져야 합니다.

3. “미래에도 유지되는 고정된 약속”이 필요합니다 현재 공유가 제한되어 있더라도, 이용자가 불안해하는 지점은 “미래”입니다.
   정책/제휴/수익 모델 변화로 인해 공유 범위가 확대될 가능성을 원천적으로 차단하는 방향으로,

- 기존 ChatGPT 데이터의 외부 파트너(카카오 포함) 비공유 원칙을 장기적으로 고정
- 변경이 불가피한 경우 최소 30일 이상 사전 고지 + 기존 사용자에게 선택권 제공 이런 수준의 강한 가드레일이 있어야 합니다.

4. 사용자가 즉시 확인할 수 있는 ‘데이터 흐름 투명성’이 필요합니다 사용자는 추측이 아니라 확인 가능한 증거가 필요합니다.

- 카카오톡 GPT 연동 시 어떤 데이터가 어디로 이동하는지
- 기존 ChatGPT 데이터가 연동되는지/안 되는지
- 계정 연결을 끊으면 무엇이 즉시 차단되는지
  이 내용을 한 페이지에서 체크리스트 형태로 명확히 안내해 주셨으면 합니다.

이 요청의 핵심은 “편의성보다 신뢰”입니다. 특히 연구·업무·민감 개인정보를 다루는 사용자에게는, 외부 메신저 플랫폼과의 연동이 ‘단 하나의 불명확성’만 있어도 사용을 중단할 이유가 됩니다. OpenAI가 사용자 신뢰를 최우선으로 한다면, 제휴 연동의 데이터 경계를 기술적·정책적으로 더 단단하게 못 박아주시는 것이 장기적으로 제품 확장에도 도움이 될 것입니다.

검토 부탁드립니다. 감사합니다.
