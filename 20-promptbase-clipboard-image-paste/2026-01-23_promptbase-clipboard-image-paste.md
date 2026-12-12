# Feature Request: Clipboard Image Paste Support for Example Images in Text-to-Image Prompts

| | |
|---|---|
| **Submitted** | 2026-01-23 15:31 KST (23 January 2026) |
| **Recipient** | PromptBase (hello@promptbase.com) |
| **Channel** | Gmail — Gmail message `19be98d088d96393` |
| **Language** | English |
| **Type** | Independent feature, policy or product proposal (text only, no attachment) |

> The text below is the body of the mail as sent. Personal and device details that the recipient’s own
> form or signature block contained are removed; nothing else is edited.

---

Hello PromptBase Team,

I hope this message finds you well. I am writing to suggest a feature improvement for the text-to-image prompt upload workflow on PromptBase.

Current Issue:

When sellers upload text-to-image prompts, we need to provide example images to showcase the prompt results. Currently, the only way to add example images is through the traditional file upload method:
1. Generate image using AI tool
2. Download/save the image to local storage
3. Navigate through file browser
4. Upload the file to PromptBase

This workflow requires multiple steps and creates unnecessary friction for sellers who are generating multiple images.

Proposed Feature:

Implement clipboard image paste support (Ctrl+V / Cmd+V) in the example image upload area. This would allow sellers to:
1. Generate image using AI tool
2. Copy image directly (Ctrl+C / Cmd+C)
3. Paste image directly into PromptBase (Ctrl+V / Cmd+V)

Benefits:

- Significantly faster workflow for sellers
- Reduced friction in the upload process
- No need for intermediate file storage
- More intuitive and modern user experience
- Encourages sellers to upload more example images

Technical Implementation Notes:

This feature can be implemented using the Clipboard API:
- Listen for 'paste' events on the image upload area
- Extract image data from clipboard using clipboard.read() or event.clipboardData
- Convert clipboard image to File/Blob object
- Process the image through your existing upload pipeline

Many modern web applications (Discord, Slack, GitHub, etc.) already support this functionality, and it has become an expected feature for image upload interfaces.

Use Case Example:

A seller generating multiple variations with Midjourney, DALL-E, or Stable Diffusion could quickly copy each result and paste it directly into PromptBase, without cluttering their Downloads folder with temporary files.

Thank you for considering this feature request. I believe it would significantly improve the seller experience and encourage more comprehensive example image uploads.

Best regards, Hank Choi
