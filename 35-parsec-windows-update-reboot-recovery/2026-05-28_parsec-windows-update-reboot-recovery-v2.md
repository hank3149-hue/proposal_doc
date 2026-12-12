# Feature Request: Secure pre-login remote access after a Windows Update reboot, including per-user installations (v2)

| | |
|---|---|
| **Submitted** | 2026-05-28 17:04 KST (28 May 2026) |
| **Recipient** | Parsec (support@parsec.app) |
| **Channel** | Gmail — Gmail message `19e6d9d2107edd49` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |
| **Note** | Expanded version of the 11:51 mail, sent the same day at 17:04; it adds the case of a per-user Parsec installation and supersedes the earlier text. Both are kept because the two mails differ in scope, not only in wording. |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello Parsec Support Team,

I would like to submit a feature request regarding Parsec on Windows.

I use Parsec to remotely access my Windows PC. The issue occurs when Windows automatically updates and restarts the computer. After the restart, Windows boots only to the lock screen or login screen because the Windows account is password-protected. At that point, Parsec remote access may no longer be available. As a result, I have to physically go to the host computer, unlock Windows manually, and reopen or verify Parsec before I can remotely access the machine again.

This is a major inconvenience for users who rely on Parsec for remote work, creative production, 3D/graphics workstations, development PCs, home workstations, or gaming PCs. A normal Windows automatic update should not completely break remote access until the user physically visits the host machine.

I understand that Parsec currently distinguishes between Per User and Per Computer installations. I also understand that Per Computer installation is currently the recommended path for access at the Windows login screen. However, I would like to request an improvement so that even users who installed Parsec as Per User can enable a secure pre-login recovery option after Windows Update restarts the machine.

To be clear, I am not asking Parsec to bypass Windows security, remove the Windows password, or automatically unlock the user account. The Windows account should remain locked and protected. What I am requesting is a secure mechanism that allows the Parsec host to remain reachable after a Windows Update reboot, even when Windows is still at the lock screen or login screen.

The ideal behavior would be:

1.

Windows performs an automatic update and restarts. 2.

The host PC returns to the Windows lock screen or login screen. 3.

Parsec automatically starts its required background service or secure pre-login helper. 4.

The host remains visible and reachable from the user’s trusted Parsec account. 5.

The user can remotely connect and then manually enter the Windows password through the remote session. 6.

Windows security is preserved because Parsec does not automatically unlock the account.

My feature request is specifically this:

Please consider adding a secure optional setting for Per User installations, such as:

“Enable secure remote recovery after Windows reboot or update”

or

“Allow this user’s Parsec account to reconnect at the Windows lock screen after reboot”

This could be implemented with strong safeguards, for example:

1.

Require explicit user consent during setup. 2.

Require administrator approval once when enabling the option. 3.

Use a system-level background service only for pre-login availability, while still preserving the user’s Per User account identity. 4.

Restrict access only to the authenticated Parsec account that originally enabled the feature. 5.

Require two-factor authentication or trusted device confirmation before enabling the feature. 6.

Provide clear warnings that the machine may be reachable before Windows login, although the Windows password is still required. 7.

Provide a diagnostic screen showing whether reboot recovery is correctly configured. 8.

Provide a fallback notification when the host is offline after Windows Update, explaining whether the cause is Windows login state, Parsec service configuration, network availability, authentication, firewall, or display/GPU initialization.

This would significantly improve trust in Parsec as a reliable remote access solution. For remote users, the problem is not simply that the computer restarted. The real problem is that a routine Windows Update can make the machine unreachable until someone physically visits the PC. That defeats the core purpose of remote desktop access.

I believe this improvement would be valuable not only for individual users, but also for creative professionals, 3D artists, developers, students, researchers, and small teams who need dependable access to remote Windows machines.

If the current official recommendation is to use Per Computer installation for login-screen access, I understand that. However, I believe many users choose Per User installation because it feels more personal, safer, and easier to understand. Therefore, adding a secure reboot-recovery option for Per User installations, or at least a clearer guided upgrade path from Per User to a secure pre-login-capable setup, would greatly improve the product experience.

Please consider this as a product improvement request:

Reliable Windows Update reboot recovery and secure pre-login host availability, including support or guided configuration for Per User installations.

Thank you for your time and for building Parsec.
