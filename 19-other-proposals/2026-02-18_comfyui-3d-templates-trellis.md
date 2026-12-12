# Feature request for ComfyUI 3D Templates (Trellis), Cloud API execution, reusable template modules, and texture-stable 3D workflows

| | |
|---|---|
| **Submitted** | 2026-02-18 11:03 KST (18 February 2026) |
| **Recipient** | ComfyUI / Comfy Org (support@comfy.org, hello@comfy.org) |
| **Channel** | Gmail — Gmail message `19c6e7d0fcb5323f` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello ComfyUI team,

I’m an active ComfyUI user working with 3D AI assets in real production pipelines (Blender / Unity / Unreal). ComfyUI is already one of the best modular workflow systems available, but there are a few targeted improvements that would significantly increase real-world adoption for 3D workflows. I’m submitting the following feature requests because they remove major blockers that currently prevent most users from using 3D AI results in a practical, repeatable way.

1. Add a “Trellis 3D” template under Template → 3D

A first-party Trellis 3D template would provide a validated starting point for users and make community sharing more reproducible. Templates reduce onboarding friction and help standardize “known-good” workflows, which is especially important for 3D where setup complexity is higher.

2. Support running Trellis 3D via Cloud (online) API, not only locally

Trellis-class 3D workflows typically require extremely high VRAM to run locally. As a result, most users cannot execute them reliably on standard PCs—even if a template exists. If the same workflow can run through a cloud API option, Trellis becomes usable for the majority of the community.

Suggested implementation options:

- Provide an official node (or official method) that accepts an API endpoint/key and returns results into the graph

- Allow a simple toggle in the template between Local execution (for high-end users) and Cloud API execution (for most users)

This would immediately expand the effective user base for 3D templates from “only high-VRAM machines” to “most users.”

3. Improve UX so nodes (or node groups) inside templates can be copied and pasted into other templates/workflows

Templates are extremely valuable, but productivity drops sharply if users cannot reuse parts of a template as modules. If templates can behave like reusable building blocks, adoption and workflow iteration speed will increase significantly.

Requested UX improvements:

- Copy nodes (or node groups) from a template and paste them into another workflow

- Preserve dependencies and connections when copying

- Optionally provide “Copy Module” / “Export as Snippet” for template subgraphs

4. Optional but high-impact: provide a “Texture stabilization / 2D-to-3D texture application” template for 3D AI outputs

In practice, the biggest bottleneck is often not generating the 3D mesh, but getting stable, usable textures. Many 3D AI outputs produce a mesh but unstable or inconsistent textures (UV issues, style drift, broken maps), which blocks real deployment in game engines.

A first-party template aimed at:

- Starting from an existing 3D model

- Generating/refining 2D texture maps (albedo/base color, normal, roughness, metallic, etc.)

- Applying them back to the 3D model in a stable, repeatable way

…would move 3D AI from “demo-level outputs” to “production-ready assets” far more often.

These requests are not just convenience features. Together, they directly address the current gap between “3D AI generation” and “usable assets in real pipelines.” If needed, I can also provide a concrete proposed template structure (node layout, inputs/outputs, example workflows) to help implementation.

Thank you for your work on ComfyUI, and I appreciate your consideration.

Best regards,

Hank Choi
