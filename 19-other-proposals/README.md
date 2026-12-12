# 19 · Other platforms — text proposals (2023-09 → 2026-05)

Twenty-one text proposals to thirteen other platforms, none of which had an attachment. They are the proposals that do not belong to a single-product folder: each says one thing to one team, from a two-paragraph request to a multi-part specification.

The table is in the order they were sent.

| # | Submitted (KST) | Recipient | Proposal | Language |
|---|---|---|---|---|
| 01 | 2023-09-01 13:46 | BlockChat — `contact@block-chat.net` | [Google sign-in, a PC client, original-file exchange](./2023-09-01_blockchat-feature-suggestions.md) | Korean |
| 02 | 2024-10-29 08:57 | VLLO / Vimosoft — `cs@vimosoft.com` | [Four features VLLO needs against CapCut](./2024-10-29_vllo-four-feature-suggestions.md) | Korean + English |
| 03 | 2025-01-10 20:26 | Genspark / MainFunc — `press@mainfunc.ai` | [A four-engine mixture of agents and other fixes](./2025-01-10_genspark-ai-suggestions.md) | Korean |
| 04 | 2025-02-09 14:39 | Perplexity — `support@perplexity.ai` | [Pro parity between web and mobile](./2025-02-09_perplexity-pro-parity.md) | Korean + English |
| 05 | 2025-06-05 14:52 | Signal — `support@signal.org` | [Multi-profile support](./2025-06-05_signal-multi-profile.md) | English + Korean |
| 06 | 2025-06-05 16:29 | Signal — `support@signal.org` | [Unlimited profile backgrounds and photos](./2025-06-05_signal-profile-backgrounds.md) | English + Korean |
| 07 | 2025-06-05 19:35 | Signal — `support@signal.org` | [The same, extended (v2)](./2025-06-05_signal-profile-backgrounds-v2.md) | English + Korean |
| 08 | 2025-06-15 14:07 | Parsec — `support@parsec.app` | [An ultra-light “ParsecBook”](./2025-06-15_parsecbook-ultralight-laptop.md) | English |
| 09 | 2025-07-01 16:39 | Parsec — `support@parsec.app` | [Korean/English key switching in remote sessions](./2025-07-01_parsec-korean-english-key-switch.md) | English |
| 10 | 2025-08-22 09:12 | SPSoft Mobile — `sputnik@spsoftmobile.com` | [Smart App Protector unlock methods](./2025-08-22_smart-app-protector-unlock.md) | Korean |
| 11 | 2025-09-08 01:09 | Meshy AI — `team@meshy.ai` | [AI texturing with automatic UV unwrap](./2025-09-08_meshy-ai-texturing-auto-uv.md) | Korean + English |
| 12 | 2026-01-22 14:04 | Toss — `support@toss.im` | [Global service continuity](./2026-01-22_toss-global-service-continuity.md) | Korean |
| 13 | 2026-01-23 15:31 | PromptBase — `hello@promptbase.com` | [Clipboard image paste](./2026-01-23_promptbase-clipboard-image-paste.md) | English |
| 14 | 2026-01-28 17:15 | PromptBase — `hello@promptbase.com` | [An image + text-to-image prompt category](./2026-01-28_promptbase-image-text-category.md) | English |
| 15 | 2026-02-18 11:03 | ComfyUI / Comfy Org — `support@comfy.org`, `hello@comfy.org` | [3D templates, cloud API, reusable modules](./2026-02-18_comfyui-3d-templates-trellis.md) | English |
| 16 | 2026-02-18 12:11 | ComfyUI / Comfy Org — same | [One-click image-to-3D benchmark and export template](./2026-02-18_comfyui-image-to-3d-benchmark-template.md) | English + Korean |
| 17 | 2026-04-06 19:45 | Meshy AI — `support@meshy.ai` | [Preservation-friendly remeshing](./2026-04-06_meshy-preservation-friendly-remesh.md) | English |
| 18 | 2026-04-29 13:45 | Blender Foundation — `foundation@blender.org` | [A built-in version update manager](./2026-04-29_blender-version-update-manager.md) | English |
| 19 | 2026-05-20 14:11 | Lovable — `support@lovable.dev` | [Reconnecting a project after a GitHub owner rename](./2026-05-20_lovable-github-rename-reconnect.md) | English |
| 20 | 2026-05-28 11:51 | Parsec — `support@parsec.app` | [Recovering a host after a Windows Update reboot](./2026-05-28_parsec-windows-update-reboot-recovery.md) | English |
| 21 | 2026-05-28 17:44 | Blender Foundation — `foundation@blender.org` | [A native apparel design workspace](./2026-05-28_blender-apparel-design-workspace.md) | English |

## What each one asked for

**Privacy-first messengers.** BlockChat (2023) asks for three things that decide whether a private messenger can replace e-mail for files: Google sign-in that keeps data on the device, a PC client, and exchange of original files rather than archives. Signal (2025-06) asks for multi-profile support — several role-scoped identities on one number and device, with per-contact exposure — and then, in two revisions the same day, for unlimited profile backgrounds and photos with ordering, quality, rotation and privacy controls; the 19:35 version supersedes the 16:29 one and is the one worth reading.

**Remote desktop.** Parsec gets three proposals from real use: a product idea (the *ParsecBook*, an ultra-light low-cost laptop whose premise is that the heavy machine stays at home), a reliability request (a Windows Update reboot leaves the host at the lock screen, so remote access dies until someone physically unlocks it — ask for pre-login host availability even for per-user installs), and a usability fix (the Korean/English switch key intermittently fails inside a remote session).

**Creative tools.** VLLO (2024) lists the four gaps against CapCut that keep a paying user on both apps — AI subtitles, upscaling, optical-flow rendering and a PC/web workspace with collaboration — and the 2026 VLLO proposal in [`06-vllo-ai-subtitles`](../06-vllo-ai-subtitles/) is the full engineering version of the first item. Meshy gets two requests: texturing an uploaded FBX with a reference image plus automatic UV unwrap (2025), and a non-destructive remesh that keeps UVs, materials, rig and skin weights and rebakes textures afterwards (2026). Blender gets a version update manager that can carry settings, add-ons and project compatibility across releases, and a native apparel workspace — pattern-based garment design, sewing, fit analysis and fabric-aware simulation in one place instead of an add-on chain.

**AI tooling.** Genspark (2025-01) asks for a fourth engine in its mixture (Perplexity, the lowest-hallucination engine it knew) and fixes for dark-mode table rendering. Perplexity (2025-02) reports that the Pro toggle and o3 mixed search work on the web but not in the mobile app. PromptBase gets two marketplace requests: paste an image from the clipboard when writing image prompts, and open a category for inpainting/editing/style-transfer prompts that the text-to-image-only listing excludes. ComfyUI gets a request for first-party 3D templates on Trellis with cloud API execution and reusable modules, and then a fuller design for a one-click image-to-3D benchmark that compares several models and exports production-ready output.

**Developer and account tooling.** Lovable (2026-05) turns a support diagnosis into five requests after a GitHub username rename: refresh the stored repository path, let support re-link, reconnect without creating a duplicate repository, warn before Disconnect, and provide a migration path. Toss (2026-01) argues that a user who moves to the United States has to leave Toss for a local broker, and proposes account and asset continuity as a product direction rather than a complaint.

**Mobile utility.** Smart App Protector (2025-08) should allow face + fingerprint + PIN together, the way phone lock screens already work, instead of forcing one method.

## What is not here

Mail to the same platforms that was a bug report, a complaint, an account or billing request, or a résumé was left out: the criterion is whether the message proposes a change to the product, its policy or its catalogue. A mail that only reports that something broke belongs in a support thread, not in a portfolio of proposals. Two cases sit on the line and are included because each contains a concrete design request on top of a defect: the Parsec key-switch mail and the Codex continuity mail, which is archived in [`16-openai-proposals`](../16-openai-proposals/) with the “Feature Request + Bug Report” subject it was sent under.

## Privacy

Two mails carried device information in the original: the Signal support footer (model, Android build, package signature) and the VLLO in-app form (device model, OS version, user-ID GUID). Both blocks are removed here; nothing else is edited. No phone number, address, identification number or third-party personal data appears in this folder.
