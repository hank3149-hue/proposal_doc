# Feature Request: Non-Destructive Remesh / Topology Optimization for Textured and Rigged Meshes

| | |
|---|---|
| **Submitted** | 2026-04-06 19:45 KST (06 April 2026) |
| **Recipient** | Meshy AI (support@meshy.ai) |
| **Channel** | Gmail — Gmail message `19d626579d87ab34` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello Meshy team,

I’m using Meshy in a production-focused 3D workflow, and I’d like to request a non-destructive remesh / topology optimization mode for uploaded meshes.

Right now, one of the biggest remaining workflow gaps in AI 3D production is this: when a mesh already has usable UVs, textures, materials, or rigging, topology optimization can become destructive and force creators back into manual repair work.

I would strongly like to request a preservation-oriented mode that can:

- preserve existing UV layouts whenever possible
- preserve material assignments and PBR texture slots
- automatically reproject or rebake textures after topology changes
- preserve skeleton hierarchy, bind pose, skin weights, and vertex groups for already-rigged assets
- provide selectable modes such as:
  Preserve UVs
  Preserve Materials/Textures Preserve Rig/Skin Weights Geometry Only
- output a short report explaining what was preserved and what changed

Why this matters:

- it reduces destructive round-trips to Blender, Maya, Unity, and Unreal
- it saves substantial cleanup time
- it makes Meshy much stronger as an end-to-end production tool
- it directly improves production adoption for game, XR, animation, and API-based asset pipelines

Repro path: Upload textured + rigged mesh → run remesh / topology optimization → export → import into Blender / Unity / Unreal → observe UV loss, broken texture assignment, and damaged rig/skin data.

If helpful, I’d be glad to share sample assets and before/after cases.

Best regards, Hank Choi
