# Feature Request: “One-Click Image-to-3D Benchmark & Production-Ready Export” Template (Multi-Model Comparison Pipeline)  |  “One-Click 최신 Image→3D AI 비교·검증 파이프라인” 3D 템플릿(노드팩) 공식 제공 요청

| | |
|---|---|
| **Submitted** | 2026-02-18 12:11 KST (18 February 2026) |
| **Recipient** | ComfyUI / Comfy Org (support@comfy.org, hello@comfy.org) |
| **Channel** | Gmail — Gmail message `19c6ebae79bd1a25` |
| **Language** | English + Korean |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Feature Request: “One-Click Image-to-3D Benchmark & Production-Ready Export” Template (Multi-Model Comparison Pipeline)  |  “One-Click 최신 Image→3D AI 비교·검증 파이프라인” 3D 템플릿(노드팩) 공식 제공 요청

Hello ComfyUI team,

I’m a ComfyUI user who actively deploys 3D AI outputs into real production pipelines (Blender / Unity / Unreal). ComfyUI already delivers near industry-standard productivity for 2D workflows, but in 3D there’s still a painful “last 10%” gap—even when nodes exist, turning outputs into engine-ready assets remains difficult and error-prone.

As the number of modern Image→3D models grows quickly, users are forced to run each model separately, manually compare results, convert formats, fix broken textures, and then test in Blender/Unity. This costs a huge amount of time and introduces constant mistakes.

That’s why I’d like to request an official “One-Click 3D AI template” (Template → 3D) or an official nodepack that provides a standardized multi-model comparison and export pipeline.

1.

One-sentence goal Insert one input image, run multiple state-of-the-art Image→3D models in parallel under consistent conditions, automatically post-process and export results, and make them immediately testable in Blender/Unity. 2.

Requested template flow (high-level design)

A. Input stage

-

Single image input + minimal shared parameters (optionally shared seed/guidance/common settings)

B. Parallel branches: state-of-the-art Image→3D models (side-by-side benchmarking) Run these as parallel branches so a single image generates multiple outputs at once:

-

Hunyuan3D -

Meshy (latest workflow, often referred to as “Meshy6”) -

Rodin Gen2 -

Tripo AI -

Trellis 2

Ideally, the template would manage per-model requirements consistently (API keys/auth, quality options, output formats, etc.).

C. Model-specific post-processing nodes (auto-arranged per model)

-

Automatically attach the appropriate cleanup/normalization nodes per model output (scale/axis normalization, mesh cleanup, UV/material consistency, etc.) so results are comparable under a consistent standard.

D. Optional (nice-to-have): Blender handoff → automatic Decimate If feasible (optional, not required):

-

Send to Blender and apply Decimate automatically (roughly 0.1–0.5 range) -

Why: In real engine workflows, polygon count becomes an immediate bottleneck. “Generate → instantly optimize → test” massively increases practical usability.

E. Stable Projectorz stage → texture stabilization / error correction At the final stage:

-

Use Stable Projectorz to refine and stabilize textures -

Automatically correct common issues (broken/misaligned/warped textures) -

Output should be robust enough to import into Blender/Unity without falling apart.

F. Output targets

-

Produce multiple results (e.g., 5–6 outputs depending on included models) from the same input image -

Batch export (glb/fbx/obj) + clean folder structure per model + logs/parameters saved for reproducibility -

User experience: export → import into Blender/Unity → quick “works or fails” validation

3.

Why this template matters (core argument)

-

Eliminates massive comparison overhead: Today, benchmarking multiple 3D AI models requires separate UIs, repeated conversions, manual fixes, and constant retesting. -

Improves reproducibility and standardization: A unified pipeline makes results comparable and repeatable—critical for research, development, and production. -

The real bottleneck is not mesh generation: Texture stability, optimization, and engine-readiness are what block real usage. Automating this moves 3D AI from “demo outputs” to “production-ready assets.” -

Users struggle to build a stable pipeline alone: I personally tried building these graphs, but connections break, per-model requirements differ, and the workflow behaves inconsistently. An official stable template would solve this for many users.

4.

Additional request: Could this be provided privately (non-public) to me first for testing? This request is also driven by an immediate testing need on my side. If possible, I would greatly appreciate receiving this template/nodepack privately (not publicly released yet) so I can validate it in my environment right away.

If you prefer to keep development internal, I’m happy to act as a test user: I can quickly report real-world issues and failure patterns before any broader release. That might help you de-risk the public template rollout.

5.

I can help if needed If useful, I can provide practical details based on real usage:

-

Common failure patterns per model (UV/texture issues, import errors) -

Blender/Unity validation checklist -

Proposed UI/folder structure and parameter logging for reproducibility

I believe an official “one-click multi-model benchmark & export” template would be key infrastructure for ComfyUI to become the standard workflow layer for 3D, not just 2D. Thank you for considering this request, and I’d also appreciate your consideration of private access for my testing.

Best regards, Hank Choi

---

안녕하세요, ComfyUI 개발자/유지보수팀 여러분.

저는 3D AI 결과물을 Blender/Unity/Unreal 파이프라인에서 실제로 쓰기 위해 ComfyUI를 사용하고 있는 사용자입니다. 2D 워크플로우는 ComfyUI가 사실상 표준급 생산성을 제공하지만, 3D 영역에서는 “노드가 존재해도 실사용 파이프라인으로 연결되는 마지막 10%”가 아직 어렵다고 느끼고 있습니다. 특히 최신 Image→3D 모델들이 빠르게 늘어나면서, 사용자들이 매번 각 서비스/모델을 따로 돌려보고 결과를 비교·검증해야 하는 비용이 너무 큽니다.

그래서 아래와 같은 “나만의 3D AI 템플릿(표준 비교 파이프라인)”을 공식 템플릿(Template → 3D) 혹은 공식 노드팩 형태로 제공해주실 수 있는지 건의드립니다.

1.

제가 요청드리는 템플릿의 목표 (한 문장) 이미지 1장을 넣으면, 최신 Image→3D AI 여러 개를 동일 조건으로 동시에 실행하고, 결과를 자동 정리·Export까지 해서 Blender/Unity 적용 테스트까지 바로 이어지게 만드는 “One-Click 비교·검증 파이프라인” 템플릿입니다. 2.

   템플릿 구성(원하는 플로우)
   A. 입력 구간

-

Image 입력(단일 이미지) + 기본 프롬프트/옵션(가능하면 공통 파라미터: seed, guidance 등)

B. 최신 Image→3D AI 분기(동시 비교 실행) 아래 최신 계열을 병렬로 배치해서 한 번에 결과를 뽑을 수 있으면 좋겠습니다.

-

Hunyuan3D -

Meshy (최신 버전/워크플로우: “Meshy6”라고 부르는 최신 플로우 포함) -

Rodin Gen2 -

Tripo AI -

Trellis 2

(각 모델별로 필요한 인증/API 입력, 해상도/품질 옵션, 출력 포맷 등을 템플릿에서 일관되게 관리할 수 있으면 최고입니다.)

C. 각 AI에 맞는 후처리 노드 자동 구성

-

모델별 출력 특성에 맞게 필요한 후처리(스케일/축 정리, 메시 정리, UV/머티리얼 정리 등) 노드를 “AI별로 맞춤 배치”하여 결과를 최대한 동일한 기준으로 비교 가능하게

D. (선택 사항) Blender 연동 → Decimate 자동 적용 가능하다면(필수가 아니라 선택 기능으로),

-

Blender로 넘겨서 Decimate를 약 0.1~0.5 범위의 옵션으로 자동 적용 -

이유: 실사용(게임엔진)에서 폴리 수가 바로 병목이 되기 때문에 “생성 → 즉시 최적화”가 한 번에 되면 테스트 효율이 폭발적으로 올라갑니다.

E. Stable Projectorz 연동 → 텍스처 정돈/오류 보정 마지막 단계에서

-

Stable Projectorz를 통해 텍스처를 정돈하고, 깨짐/오류/뒤틀림이 있는 텍스처를 “자동 보정”하여 -

최종적으로 Blender/Unity에 바로 넣어도 망가지지 않는 수준까지 자동화되면 정말 큰 가치가 있습니다.

F. 출력 목표

-

최종 결과물: 동일 입력 이미지 기준으로 각 Image→3D AI 결과가 “예: 5~6개(요청 모델 수에 따라)” 생성 -

자동 Export: glb/fbx/obj 등으로 일괄 Export + 폴더 구조 정리(모델별 결과/로그/파라미터 저장) -

사용자는 Export된 결과를 Blender/Unity로 가져가 “적용 테스트”만 하면 되는 상태

3.

왜 이 템플릿이 꼭 필요한가 (핵심 논리)

-

비교 비용 절감: 지금은 각 3D AI를 각각의 UI/툴에서 따로 돌리고, 포맷 변환하고, 텍스처 깨짐을 수동으로 고치며, 블렌더/유니티 테스트까지 가는 데 시간과 실수가 너무 많이 발생합니다. -

재현성/표준화: 동일 입력 이미지로 여러 모델을 “같은 기준”으로 비교하고, 결과를 재현 가능하게 기록하는 것이 연구/개발/제작 모두에서 매우 중요합니다. -

3D 실사용의 병목은 ‘메시 생성’이 아니라 ‘엔진 투입 가능성’: 실제로는 텍스처 안정화, 폴리 최적화, 포맷/축/스케일 정리 같은 후처리가 막혀서 결과물을 못 씁니다. 이 구간이 자동화되면 3D AI가 “데모”에서 “실사용”으로 넘어갑니다. -

사용자 혼자 안정화가 어렵습니다: 저 같은 사용자가 직접 노드를 구성하려고 해도 연결이 깨지거나 모델별 요구조건이 달라 “안정적으로 작동하는 표준 템플릿”을 만들기가 어렵습니다(저도 직접 구성해봤는데 안정적으로 잘 안 돌아갑니다…).

4.

(추가 요청) 전체 공개가 아니라 “저에게만” 비공개로 제공 가능한지 문의드립니다 이 건의는 “커뮤니티 전체 공개” 이전에, 제가 지금 당장 테스트해야 하는 작업이 있어서 드리는 요청이기도 합니다. 가능하다면 위 템플릿/노드팩을 “비공개(개인용) 형태”로 먼저 제공받아 제 환경에서 검증해보고 싶습니다. 공개 템플릿으로 배포하기 전, 제가 실사용 기반으로 문제점을 빠르게 피드백드릴 수 있어 개발팀에도 도움이 될 수 있다고 생각합니다. 5.

제가 드릴 수 있는 도움(가능하면) 원하시면 제가 실제 사용 기준으로

-

각 모델별 출력 포맷/문제 패턴(텍스처 깨짐 유형, UV 문제 등) -

Blender/Unity에서 자주 터지는 이슈 체크리스트 -

템플릿 UI/폴더 구조/파라미터 저장 방식 까지 “실사용 중심”으로 정리해서 제공드릴 수 있습니다.

ComfyUI가 3D 쪽에서도 “표준 제작 파이프라인”으로 자리 잡기 위해, 이런 ‘원클릭 비교·검증 템플릿’은 커뮤니티 전체 생산성을 크게 올릴 핵심 인프라라고 생각합니다. 그리고 가능하다면, 제 개인 테스트 목적의 비공개 제공도 함께 검토 부탁드립니다. 감사합니다.
