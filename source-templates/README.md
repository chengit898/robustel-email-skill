# Source Zoho Exports

This folder is reserved for untouched Zoho Campaign HTML exports used as visual and structural references.

The first version of this skill was built from two supplied exports:

1. **Robustel News | August 2026: Introducing E2C Trinity**
   - Role: newsletter / multi-section campaign reference
   - Original export size: about 128 KB
   - Working normalized template: `../templates/newsletter.html`

2. **Robustel Webinar Recording & Resources: LoRaWAN Gateway Portfolio**
   - Role: webinar follow-up / thank-you reference
   - Original export size: about 75 KB
   - Working normalized template: `../templates/webinar-followup.html`

## Why the working templates are normalized
Raw Zoho exports contain large amounts of editor-specific markup, campaign IDs, hosted asset URLs, tracking attributes, and compliance tokens. The files in `templates/` intentionally preserve the useful email structure while replacing campaign-specific content with clear placeholders.

If exact raw snapshots are versioned later, keep them in this folder unchanged and do not use them as the main files for new campaigns.
