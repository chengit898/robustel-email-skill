# Robustel Email Generator

A reusable AI-assisted workflow for producing Robustel newsletters and webinar emails based on approved Zoho Campaign examples.

## Goal
Make recurring email production faster without losing the simple, human, B2B style of existing Robustel campaigns.

The priority is **consistency, clarity, and low AI-feel** — not redesigning every email from scratch.

## Typical prompt
```text
Create a Robustel webinar follow-up.
Topic: E2C Trinity
Include:
- recording and presentation
- E2C Trinity / Factory / Field resources
- RGPS Guangzhou in November 2026
Output: subject, preheader, copy, and Zoho-ready HTML
```

Short prompts are also fine once the context is clear:

```text
E2C webinar follow-up. Add RGPS Guangzhou and these three support links. Output Zoho HTML.
```

## Project structure
```text
robustel-email-skill/
├── README.md
├── SKILL.md
├── references/
│   ├── brand-guidelines.md
│   ├── good-examples.md
│   ├── template-notes.md
│   └── writing-style.md
├── source-templates/
│   └── README.md
└── templates/
    ├── newsletter.html
    └── webinar-followup.html
```

## Templates
- `templates/webinar-followup.html` — normalized from the approved webinar follow-up style. Use for thank-you, replay, resources, Q&A, and compact post-webinar promotion.
- `templates/newsletter.html` — normalized from the approved Robustel newsletter style. Use for monthly newsletters, product updates, events, and multi-section campaigns.

Both templates use clear placeholders such as `{{HEADLINE}}`, `{{PRIMARY_CTA_URL}}`, and `{{EVENT_BODY}}`. Remove unused optional modules instead of leaving blank sections.

## Source references
The initial version was built from two supplied Zoho exports:
- *Robustel News | August 2026: Introducing E2C Trinity*
- *Robustel Webinar Recording & Resources: LoRaWAN Gateway Portfolio*

See `source-templates/README.md` for how raw Zoho exports should be handled.

## Recommended workflow
1. Give the topic and campaign type.
2. Supply links, dates, images, or required talking points.
3. Draft concise copy in the Robustel writing style.
4. Select the closest template.
5. Add only the modules needed for the campaign.
6. Generate Zoho-ready HTML.
7. Review links, dates, tracking, image hosting, and compliance footer before sending.

## Maintenance
When a campaign works particularly well, add it to `references/good-examples.md` and note why it worked. Update the reusable templates only when a new layout is intentionally approved.
