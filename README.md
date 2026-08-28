# Robustel Email Generator

A reusable AI-assisted workflow for producing concise Robustel email copy, complete Zoho Campaign emails, and HTML modules that fit an existing newsletter.

## Goal

Make recurring email production faster without losing the simple, human B2B style of approved Robustel campaigns.

The priority is **consistency, clarity, and low AI-feel**. Existing newsletter structure and visual rhythm take precedence over redesigning a campaign from scratch.

## Output modes

### Partial HTML module

This is the default when the newsletter framework already exists. Supply the surrounding HTML, a screenshot, or the closest reference section when available.

```text
Add a compact E2C resources section to my existing newsletter.
Use the attached section as the visual reference.
Include these three links.
Output only the copy and insert-ready HTML module.
```

The result excludes document wrappers, global header, preheader, footer, and unrelated content.

### Complete email

Use this when a standalone campaign is needed.

```text
Create a complete Robustel webinar follow-up.
Topic: E2C Trinity
Include:
- recording and presentation
- E2C Trinity / Factory / Field resources
- RGPS Guangzhou
Output: subject, preheader, copy, and Zoho-ready HTML.
```

## Project structure

```text
robustel-email-skill/
├── README.md
├── SKILL.md
├── references/
│   ├── brand-guidelines.md
│   ├── good-examples.md
│   ├── partial-html.md
│   ├── template-notes.md
│   └── writing-style.md
├── scripts/
│   └── validate_email.py
├── source-templates/
│   └── README.md
└── templates/
    ├── newsletter.html
    └── webinar-followup.html
```

## Templates

- `templates/webinar-followup.html` — complete thank-you, replay, resources, Q&A, and compact post-webinar campaigns.
- `templates/newsletter.html` — complete monthly newsletters, product updates, events, and multi-section campaigns.

For partial HTML, use the closest template as a visual reference without copying its full document wrapper. Width, padding, CTA treatment, and spacing should inherit from the surrounding newsletter.

Both full templates use placeholders such as `{{HEADLINE}}`, `{{PRIMARY_CTA_URL}}`, and `{{EVENT_BODY}}`. Remove unused optional modules instead of leaving blank sections.

## Source references

The initial version was built from two supplied Zoho exports:

- *Robustel News | August 2026: Introducing E2C Trinity*
- *Robustel Webinar Recording & Resources: LoRaWAN Gateway Portfolio*

See `source-templates/README.md` for how raw Zoho exports should be handled.

## Recommended workflow

1. State whether the output is a partial module or complete email.
2. Supply the topic, links, dates, images, and required talking points.
3. For a partial module, provide the surrounding HTML or closest visual reference when possible.
4. Draft concise copy in the Robustel writing style.
5. Inherit the current campaign's width, spacing, CTA, and section treatment.
6. Generate insert-ready or complete Zoho-compatible HTML.
7. Review dates, claims, links, tracking, image hosting, and compliance footer.
8. Run the validator on saved output.

```bash
python scripts/validate_email.py output.html --mode fragment
python scripts/validate_email.py output.html --mode full
```

Use `--allow-placeholders` only when checking reusable template files.

## Maintenance

When a campaign works particularly well, add it to `references/good-examples.md` and note why it worked. Update reusable templates only when a new layout is intentionally approved.
