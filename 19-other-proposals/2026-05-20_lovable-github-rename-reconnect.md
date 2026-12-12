# Lovable: reconnect an existing project after a GitHub owner rename (support thread “i need help!”)

| | |
|---|---|
| **Submitted** | 2026-05-20 14:11 KST (20 May 2026) |
| **Recipient** | Lovable (support@lovable.dev) |
| **Channel** | Gmail — Gmail message `19e43cc0ce24388d` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |
| **Note** | Sent inside the Lovable support thread “i need help!” (agent: Sam). It answers the diagnosis of the GitHub-owner redirect and turns it into a five-point feature request. |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hi Sam,

Thank you for the clear explanation. I understand that the current green “Connected” status means the project is working through GitHub’s redirect from the stored path to the restored username.

I will avoid pressing Disconnect.

However, I would like to request an improvement or manual support option for future cases:

When a GitHub username or organization name changes, it would be very helpful if Lovable could refresh the displayed repository owner/path or re-link the existing Lovable project to the same existing GitHub repository without creating a duplicate repository.

Current issue:
- Original connected GitHub owner: hank3149-hue
- Temporarily renamed owner: hank3149-official
- Restored owner: hank3149-hue
- Lovable now shows green Connected, but the Git settings UI still displays the stored/redirected path:
  hank3149-official/threedenginetest

Feature request:
1. Allow users to refresh the stored repository path after a GitHub username or organization rename.
2. Allow Lovable Support to manually update the displayed repository owner/path when the underlying GitHub repository is the same repository.
3. Allow reconnecting to the same existing repository instead of always creating a new repository.
4. Show a warning before Disconnect explaining that reconnecting may create a duplicate repository and may not link back to the existing repo.
5. Provide a safe migration path for users who may need to change their GitHub username or organization name in the future.

For my current project, could you also confirm whether your team can manually refresh the displayed path from:

hank3149-official/threedenginetest

to:

hank3149-hue/threedenginetest

without disconnecting or creating a new repository?

This would reduce confusion and help prevent accidental duplicate repositories, especially for projects with active production code and thesis deadlines.

Best, Hank
