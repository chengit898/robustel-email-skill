---
name: robustel-email-generator
description: Create concise Robustel marketing email copy, complete Zoho Campaign-ready emails, or self-contained HTML modules that fit an existing newsletter. Use for webinar, newsletter, product, event, and partner campaign requests; do not use for transactional email, inbox management, or sending messages.
metadata:
  short-description: Generate Robustel email copy and HTML modules
---

# Robustel Email Generator

## Purpose

Create Robustel marketing email content while preserving the company's approved visual language and concise international B2B writing style. Adapt to an existing newsletter instead of redesigning it.

## Primary use cases

- Webinar invitation, reminder, or follow-up
- Monthly or partner newsletter
- Product or solution launch
- Event or exhibition update
- A new HTML section inserted into an existing email

## Decide the output mode

### Partial HTML module — default for an existing newsletter

Use this mode when the user already has the main newsletter framework or asks to add, replace, or generate only one section.

- Output only the requested module.
- Do not include `doctype`, `html`, `head`, `body`, preheader, global header, global footer, or unrelated sections.
- Inherit width, spacing, CTA treatment, typography hierarchy, borders, and background treatment from the supplied email or closest approved template.
- Keep the outer module table at `width="100%"` unless the surrounding structure requires otherwise.
- Do not depend on global classes or external CSS; use email-safe tables and inline CSS.

Read `references/partial-html.md` for this mode.

### Complete email

Use this mode only when the user explicitly requests a complete campaign, full HTML document, or standalone email.

- Choose the closest approved template.
- Include subject, preheader, final copy, and complete HTML.
- Preserve the approved header, footer, compliance area, and overall hierarchy.
- Remove unused modules rather than leaving empty sections.

## Core workflow

1. Identify the campaign type and output mode.
2. Read `references/writing-style.md` and the relevant section of `references/template-notes.md`.
3. For a partial module, inspect the surrounding email or closest template and read `references/partial-html.md`.
4. Verify time-sensitive dates, event details, product claims, and destination links against supplied or official sources when accuracy matters.
5. Draft concise copy before applying HTML.
6. Preserve user-supplied links and tracking unless the user asks for changes.
7. Validate generated HTML with `scripts/validate_email.py` when a file is produced.

## Template routing

- `templates/webinar-followup.html`: complete webinar replay, thank-you, resources, Q&A, and post-webinar follow-up emails.
- `templates/newsletter.html`: complete monthly newsletters, product updates, event roundups, and multi-section campaigns.
- `source-templates/`: untouched Zoho exports used only as visual and structural references.

For a partial module, use the closest template as a style reference; do not copy its entire document wrapper.

## Writing rules

- Use short paragraphs and direct sentences.
- Prefer simple international business English.
- Keep the tone warm, useful, and understated.
- Use concrete benefits and next steps.
- Avoid generic AI marketing language and inflated openings.
- Avoid hype such as "unlock the future", "game-changing", "revolutionary", or "embark on a journey" unless supplied by the user.
- Do not repeat the same value proposition across sections.
- Prefer one primary CTA per section.
- Use short, concrete CTA labels such as `Watch the Recording`, `Download Slides`, `Learn More`, `Register Now`, or `Get in Touch`.

## Adaptive brand and design behavior

- Treat Robustel's official palette, logo rules, and typography as brand boundaries.
- Treat email width, padding, button colour, border treatment, and section spacing as contextual design decisions.
- Match the surrounding email's visual rhythm and approved template style.
- Use Inter where supported, with safe sans-serif fallbacks.
- Keep layouts table-based, responsive, and accessible.
- Avoid gradients, excessive shadows, excessive rounded cards, and generic SaaS-style layouts.
- Do not invent new logo treatments or a new visual system when the current email already establishes one.

Read `references/brand-guidelines.md` when selecting colours, logos, typography, imagery, or making a deliberate visual change.

## Webinar follow-up structure

For a complete email, the usual order is:

1. Short thank-you or recap
2. Recording, presentation, or key resources
3. Optional topic summary
4. Optional technical resources
5. Optional event or summit promotion
6. Optional Q&A
7. Contact CTA
8. Existing footer

Add extra content as compact modules rather than turning a follow-up into a long newsletter.

## Newsletter structure

For a complete email, the usual order is:

1. Main topic or hero
2. Main product or solution update
3. Supporting application or product modules
4. Event or exhibition section when relevant
5. Social CTA when present in the template
6. Existing footer

## Event promotion guidance

For RGPS or summit invitations, focus on useful reasons to attend:

- technical workshops led by Robustel specialists
- partner solution sharing
- real-world applications
- opportunities to create new customer or business value

Avoid inflated event language. Verify current dates, venue, agenda, and registration URL before finalising.

## Required output behavior

For partial HTML:

- provide the final copy and the requested HTML module
- do not add subject or preheader unless requested
- do not alter the global footer or compliance tokens
- do not include unrelated campaign sections

For complete HTML:

- provide subject line, preheader, final copy, and complete email HTML
- preserve or clearly mark the platform-specific compliance footer
- never invent unsubscribe or preference-management tokens

For all HTML:

- keep supplied links exactly as given unless link changes are authorised
- remove unused modules and unresolved placeholders
- include useful alt text for meaningful images
- avoid JavaScript and unsupported interactive behavior

## Reference routing

- Always read `references/writing-style.md`.
- Read the relevant mode in `references/template-notes.md`.
- Read `references/partial-html.md` only for module or snippet work.
- Read `references/brand-guidelines.md` when making visual or asset decisions.
- Read `references/good-examples.md` only when benchmarking or selecting between examples.
