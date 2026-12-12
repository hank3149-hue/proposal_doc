# [건의] 다이소몰 ‘Google 로그인’ 도입 + 기존 카카오 계정의 구글 연동(멀티 로그인) 기능 추가 건의 / Proposal: Add “Sign in with Google” + Enable Account Linking for Existing Kakao Users (Multi-Login for One Account)

| | |
|---|---|
| **Submitted** | 2026-02-05 03:00 KST (05 February 2026) |
| **Recipient** | Daiso Mall / Asung Daiso (daisomall_help@daiso.co.kr, webmaster@daiso.co.kr) |
| **Channel** | Gmail — Gmail message `19c29d0504d199a6` |
| **Language** | Korean + English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

다이소몰/아성다이소 고객지원 및 서비스기획·개발 담당자님께

안녕하세요. 다이소몰 로그인 편의성과 계정 안전성, 그리고 해외 확장까지 고려한 기반 기능으로서 “Google 계정 로그인” 도입과 “기존 카카오 로그인 계정의 구글 연동(멀티 로그인)” 기능을 정식으로 건의드립니다.

1. 현재 불편(사용자 관점)과 리스크(서비스 관점)

1) 로그인 옵션이 카카오 중심이면, 카카오 사용이 어려운 환경(해외 거주/기업·학교 계정/보안 정책/기기 변경 등)에서 접근성이 떨어집니다.
2) 로그인 수단이 단일이면 계정 복구/접근 회복(계정 분실, 번호 변경, 카카오 앱 이슈 등) 시 고객센터 부담이 커지고, 사용자 이탈로 이어질 가능성이 높습니다.
3) 특히 해외 사용자(미국 등)는 Google 계정이 사실상 기본 로그인 수단인 경우가 많아, 결제 전환과 재방문(리텐션)에 직접적인 영향을 줍니다.

2. 제안 기능(핵심 요구사항)
   A. Google 로그인 신규 도입

- 로그인 화면에 “Google로 로그인” 추가
- 신규 회원은 Google로 바로 가입·로그인 가능

B. 기존 카카오 로그인 사용자에 대한 ‘계정 연동’ 기능 제공(멀티 로그인)

- 기존 카카오로 가입/로그인하던 사용자가 마이페이지(계정 설정)에서 “Google 계정 추가 연동”을 할 수 있도록 제공
- 연동 후에는 동일한 하나의 계정으로

  - 카카오 로그인으로도 로그인 가능
  - 구글 로그인으로도 로그인 가능
- 핵심은 “계정이 2개로 분리되지 않고 하나로 유지”되는 구조입니다.

3. 이 기능이 주는 효과(사업/운영 관점)

1) 회원가입·구매 전환율 상승

- 해외/비카카오 사용자에게 진입 장벽을 낮추고, 결제까지 이어질 확률이 올라갑니다.

2. 고객센터 비용 감소

- 로그인 장애/계정 복구 문의가 줄고, 운영 부담이 감소합니다.

3. 보안·리스크 관리 강화

- 사용자가 2개의 로그인 수단을 확보하면, 특정 플랫폼 장애나 계정 문제 발생 시 대체 경로가 생겨 계정 접근 안정성이 높아집니다.

4. 해외 확장 기반(필수 인프라)

- 다이소몰의 해외 구매/배송 확장을 고려한다면 Google 로그인은 사실상 기본 옵션에 가깝습니다.
- “해외 사용자의 기본 습관”을 서비스가 따라가야 전환율이 나옵니다.

4. 구현 시 현실적인 권장 방식(짧게)

- 계정의 고유 식별자(내부 user_id)를 중심으로

  - 카카오 OAuth 식별자
  - 구글 OAuth 식별자
    를 “하나의 계정에 매핑”하는 방식이 가장 안전합니다.
- 연동 과정에서 이메일이 동일하더라도 자동 병합은 위험할 수 있으므로,

  - 기존 로그인(카카오) 인증 후
  - 구글 로그인 추가 인증을 거쳐
  - 명시적 동의로 연동하는 흐름이 적절합니다.
- UI는 “계정 설정 > 연결된 계정(Connected accounts) > Google 연결/해제”로 제공하면 직관적입니다.

마무리 Google 로그인 도입과 기존 카카오 계정의 구글 연동(멀티 로그인)은 단순 편의 기능이 아니라, 전환율·리텐션·CS 비용·보안·해외 확장 기반을 동시에 개선하는 효과가 큽니다. 우선 로그인 단계에서부터 해외 사용자/비카카오 사용자 접근성을 넓혀 주실 것을 강력히 요청드립니다.

감사합니다.

---[EN ver]---

To the Daiso Mall / ASUNG DAISO Customer Support and Product/Engineering Team,

Hello. I’d like to formally propose adding “Sign in with Google” to Daiso Mall and enabling existing Kakao-login users to link a Google account—so one user account can be accessed via either Kakao or Google.

1. Current User Pain & Service Risk

1) If login options are Kakao-centric, accessibility drops in environments where Kakao is less convenient (overseas users, enterprise/school device policies, phone changes, app issues, etc.).
2) A single login method increases recovery friction. When users lose access (number changes, Kakao app issues, account problems), support workload increases and churn risk rises.
3) For overseas markets (especially the U.S.), Google accounts are often the default identity provider. This directly impacts conversion and retention.

2. Proposed Features (Core Requirements)
   A. Add Google Login

- Add “Continue with Google” on the login screen
- Allow new users to sign up and log in using Google

B. Enable Account Linking for Existing Kakao Users (Multi-Login)

- In account settings, allow users who originally signed up via Kakao to “Link Google account”
- After linking, the same single account can be accessed via:

  - Kakao login, and
  - Google login
- The key requirement: avoid creating two separate accounts; both providers should map to one internal user identity.

3. Business & Operational Impact

1) Higher sign-up and purchase conversion

- Lower friction for non-Kakao and overseas users, increasing the likelihood of checkout completion.

2. Reduced customer support costs

- Fewer login and account recovery tickets, lowering operational burden.

3. Stronger account resilience and security

- If one provider has issues, users still have a backup login route.

4. Foundation for international expansion

- If Daiso Mall expands cross-border purchasing/shipping, Google login is close to a baseline expectation in many markets.

4. Practical Implementation Recommendation (Brief)

- Use a stable internal user_id as the primary key, and map:

  - Kakao OAuth identifier, and
  - Google OAuth identifier to the same account.
- Avoid automatic merges even if emails match; a safer flow is:

  - authenticate via existing Kakao login
  - then authenticate via Google
  - explicitly confirm linking (user consent)
- UI suggestion: “Account Settings > Connected Accounts > Connect/Disconnect Google”

Closing Adding Google login and enabling linking for existing Kakao users is not just a convenience feature—it improves conversion, retention, support efficiency, account resilience, and international-readiness at the same time. I strongly encourage Daiso Mall to consider implementing this as a high-impact upgrade.

Thank you for your time and consideration.
