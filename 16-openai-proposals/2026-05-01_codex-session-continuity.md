# Feature Request + Bug Report: Codex conversation/session continuity across devices

| | |
|---|---|
| **Submitted** | 2026-05-01 22:14 KST (01 May 2026) |
| **Recipient** | OpenAI (support@openai.com) |
| **Channel** | Gmail — Gmail message `19de3ad89a7ac7d7` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello OpenAI Support Team,

I would like to submit a Codex product feedback request and a related usability issue.

I am using Codex for serious research software development work connected to GitHub repositories. My workflow involves switching between multiple computers, including a MacBook and a remote Windows workstation accessed through Parsec.

Current problem: When I open Codex on another computer with the same ChatGPT/OpenAI account, my previous Codex conversations or task sessions do not appear reliably in the sidebar. I tried using the “Copy deep link” option from an existing Codex session, but on the other computer the deep link often stays stuck on a loading screen for a long time and does not restore the previous working conversation.

This creates a major continuity problem.

Why this matters:
Codex is used for long-running development tasks, not just one-off questions. A typical Codex session may contain:
- repository context
- branch and PR history
- implementation decisions
- debugging steps
- test results
- handoff notes
- unresolved issues
- task-specific reasoning

If a user switches computers and cannot easily resume the same Codex task, they must manually copy Markdown history, paste long handoff prompts, re-explain repository context, and rebuild state. This is slow, error-prone, and discourages serious professional use.

Requested improvement: Please make Codex conversations/tasks sync across devices the same way ChatGPT conversations do.

Specifically, I would like Codex to support:

1. A persistent Codex conversation/task history visible across devices under the same OpenAI account and workspace.
2. Reliable deep links that open the exact previous Codex session on another device.
3. A “Resume this Codex task” button that restores:
   - repository
   - branch
   - PR link
   - working directory context
   - previous messages
   - task summary
   - changed files
   - tests run
   - unresolved issues
4. A built-in “handoff summary” generated automatically at the end of each Codex task.
5. Optional GitHub-backed task memory, so Codex can read repository AGENTS.md, CURRENT_STATUS.md, and task logs before continuing.
6. A sidebar filter showing Codex task history by repository.
7. A clear indication of whether a session is cloud-based, local, expired, archived, or still resumable.

Expected user experience: If I work on a Codex task on Computer A, then open Codex on Computer B using the same OpenAI account, I should be able to click the same Codex conversation/task and continue without manually copying Markdown or reconstructing context.

Current workaround: The current workaround is to use “Copy as Markdown” and paste it into a new Codex task along with GitHub PR links. This works, but it is not a good long-term workflow for professional developers or researchers.

Impact:
This improvement would make Codex much more practical for:
- multi-device developers
- remote workstation users
- research software projects
- long-running PR workflows
- professional teams
- users who rely on GitHub branches and PRs as their source of truth

Environment:
- Same OpenAI/ChatGPT account
- Codex with GitHub-connected repositories
- Repositories used:
  - frontend: hank3149-official/threedenginetest
  - backend: hank3149-official/hank-3d-metric-server
- Devices:
  - MacBook
  - Windows workstation accessed through Parsec
- Issue observed:
  - Codex deep link opens but remains stuck on a loading screen
  - Previous Codex conversations/tasks are not visible on the other computer

I believe Codex would become significantly more usable if task continuity worked across devices as reliably as normal ChatGPT conversation history.

Thank you.
