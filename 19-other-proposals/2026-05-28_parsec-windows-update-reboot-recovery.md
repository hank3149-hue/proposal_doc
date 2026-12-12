# Feature Request: Reliable Windows Update Reboot Recovery and Pre-Login Host Availability

| | |
|---|---|
| **Submitted** | 2026-05-28 11:51 KST (28 May 2026) |
| **Recipient** | Parsec (support@parsec.app) |
| **Channel** | Gmail — Gmail message `19e6c7e50a978605` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello Parsec Support Team,

I am writing to submit a feature request and usability improvement suggestion regarding Parsec on Windows hosts.

I frequently use Parsec to access my Windows computer remotely. The problem occurs when Windows performs an automatic update and the host PC restarts. After the restart, the computer boots only to the Windows lock screen because the Windows account is password-protected. In that state, Parsec often becomes unavailable or the remote session cannot be restored. As a result, I have to physically go to the host computer, unlock Windows manually, and restart or reopen Parsec before I can connect again.

This creates a serious reliability issue for users who depend on Parsec for remote work, remote creative production, gaming, development, or workstation access. The entire value of a remote desktop solution is that the user should not need physical access to the host machine after a routine Windows update or restart.

I am not asking Parsec to bypass Windows security or automatically unlock the user account. What I am requesting is a secure and reliable way for Parsec to remain reachable after Windows Update restarts the machine, even when the host is sitting at the Windows lock screen.

Suggested improvements:

1.

Ensure that the Parsec host service reliably starts before user login after Windows reboot. 2.

Provide a clear “Enable pre-login access after reboot” option in Parsec settings, with strong security warnings and user consent. 3.

Add a diagnostic checker that verifies whether the Parsec Service is installed, running as the correct system service, set to Automatic startup, and capable of supporting lock-screen/pre-login access. 4.

Provide a recovery notification in the client app when a host is unreachable after reboot, explaining whether the issue is caused by Windows login state, Parsec Service configuration, authentication, network state, or GPU/display initialization. 5.

Add official documentation specifically for “Windows Update reboot recovery” and “remote access after Windows lock screen.” 6.

If this behavior is already supported through Shared installation, system service settings, or Teams configuration, please make the setup path more visible and easier to validate inside the app.

This feature would be extremely valuable for users who operate remote workstations, creative production PCs, 3D/graphics machines, home servers, or gaming PCs from another location. Without this, a simple Windows automatic update can completely break remote access until the user physically visits the machine.

From a product perspective, this is not a minor convenience issue. It directly affects trust in Parsec as a dependable remote access solution. If users cannot reliably reconnect after an ordinary Windows reboot, they may need to keep a secondary remote access tool installed only as a backup, which weakens Parsec’s position as the primary remote desktop solution.

I would strongly appreciate it if the Parsec team could consider improving Windows reboot recovery and pre-login host availability, or provide a clearer official guide for achieving this securely.

Thank you.
