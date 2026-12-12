# Feature Proposal: Built-in Version Update Manager for Blender

| | |
|---|---|
| **Submitted** | 2026-04-29 13:45 KST (29 April 2026) |
| **Recipient** | Blender Foundation (foundation@blender.org) |
| **Channel** | Gmail — Gmail message `19dd78eb47754632` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Dear Blender Foundation Team,

I hope this message finds you well.

First of all, I would like to express my deep respect for Blender and the Blender Foundation’s contribution to the global 3D community. Blender has become one of the most important creative tools for artists, educators, researchers, students, indie developers, and studios around the world.

I am writing to respectfully suggest a feature that I believe would significantly improve Blender’s user experience, especially for students, educators, new users, and production teams:

A built-in Blender Version Update Manager.

Current Problem

At the moment, when users want to upgrade Blender to a newer version, many of them still feel that they need to manually visit the website, download the installer or portable package, install the new version, manage old versions, check preferences, and confirm whether their add-ons and project files remain stable.

For experienced users, this may be manageable.

However, for many users, especially beginners, students, teachers, and artists who are not deeply technical, this creates unnecessary friction.

The issue is not simply the number of clicks. The deeper issue is that updating Blender currently feels like a separate technical task rather than a natural part of using the software.

Why This Matters

Blender is no longer only a tool for technically advanced open-source users. It is now a mainstream 3D creation platform used in education, game development, animation, visualization, research, and professional workflows.

As Blender continues to grow, version management becomes a critical part of the user experience.

A difficult update flow can create several problems:

1. Users may stay on outdated versions longer than necessary.

2. New users may hesitate to upgrade because they fear losing settings, add-ons, or compatibility.

3. Educational institutions may struggle to standardize versions across many computers.

4. Studio teams may need extra internal documentation just to manage version transitions.

5. Security, stability, and bug-fix updates may not reach users as quickly as they should.

6. The perceived professionalism of Blender may be affected when compared with modern creative applications that provide smoother update workflows.

Proposed Feature

I would like to propose a built-in menu such as:

Help → Version Update Manager

or

Edit → Preferences → Updates

Inside this feature, users could see available Blender versions and choose exactly which version they want to install.

For example:

- Current installed version: Blender 4.x
- Latest stable version
- Latest LTS version
- Previous stable versions
- Experimental / beta versions, only if the user enables them
- Release notes
- Compatibility warning
- Add-on compatibility check
- Option to keep the existing version
- Option to install the new version side by side
- Option to migrate preferences safely
- Option to roll back to the previous version if needed

The most important point is that this should not be forced auto-update.

Blender users often need version stability, especially in production. Therefore, the system should be user-controlled.

The ideal design would be:

“Check for available versions → Select desired version → Download inside Blender → Install safely → Preserve or migrate settings → Restart Blender.”

This would make updating Blender feel safe, transparent, and professional.

Recommended Design Principles

1. User-Controlled, Not Forced

Blender should not update automatically without consent. Users should remain in full control.

2. Version Choice

Users should be able to choose between stable, LTS, previous, and optional beta versions.

3. Side-by-Side Installation

Many Blender users need multiple versions for compatibility. The update manager should support side-by-side installation instead of simply replacing the current version.

4. Safe Preference Migration

The updater should clearly ask whether to copy preferences, startup files, keymaps, and add-on settings.

5. Add-on Compatibility Warning

Before updating, Blender could warn users that some add-ons may not be compatible with the selected version.

6. Release Notes Integration

Users should be able to read the main changes before updating.

7. Rollback Option

A rollback option would reduce fear and encourage more users to keep Blender up to date.

8. Platform-Aware Implementation

The feature may behave differently on Windows, macOS, and Linux, but the user-facing experience should remain simple.

Why This Would Be Valuable for Blender

This feature would not merely be a convenience feature. It would strengthen Blender’s long-term ecosystem.

It would help:

- beginners adopt Blender more confidently
- teachers manage classroom environments more easily
- students stay aligned with current tutorials and course materials
- studios reduce version-management overhead
- users apply bug-fix releases more reliably
- Blender feel more polished as a professional creative platform
- the community transition more smoothly between major versions

Blender’s greatest strength is its freedom and flexibility. A built-in Version Update Manager would preserve that freedom while removing unnecessary friction.

Suggested Minimal Version

Even a simple first version would be valuable:

- Notify the user when a new stable or LTS version is available
- Show release notes
- Open an in-app update panel
- Download the selected version
- Offer side-by-side installation
- Preserve existing preferences by default
- Never force updates

A more advanced version could later include add-on compatibility checks, rollback, beta channels, and institutional deployment options.

Closing

I believe this feature would be one of the most practical quality-of-life improvements Blender could introduce for the wider user base.

Blender is already an extraordinary creative tool. Making the update process smoother, safer, and more accessible would remove a major point of friction for millions of users and make Blender feel even more mature as a global standard 3D platform.

Thank you very much for your time and for everything you do for the Blender community.

Respectfully,

Hank Choi Graduate Student, 3D / 2D Graphic Designer Graduate School of Virtual Convergence Sogang University
