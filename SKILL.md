# Robustel Email Generator Skill

## Purpose
Create Robustel marketing emails and Zoho Campaign-ready HTML while preserving the company's existing email style rather than redesigning it from scratch.

## Primary use cases
- Webinar invitation
- Webinar reminder
- Webinar follow-up / thank-you email
- Monthly newsletter
- Product / solution launch
- Event / exhibition update
- Partner newsletter

## Core behavior
1. Identify the email type and choose the closest approved template.
2. Read the writing-style and template notes before drafting.
3. Preserve the approved email's overall structure, spacing, hierarchy, footer, and visual language.
4. Replace only the content and modules needed for the new campaign.
5. Keep copy concise, human, practical, and easy for international B2B readers.
6. Avoid overly polished, generic, or AI-sounding marketing language.
7. Prefer one primary CTA per section and avoid unnecessary cards or decorative elements.
8. Output final copy plus Zoho Campaign-ready HTML when requested.

## Template routing
- `templates/webinar-followup.html`: webinar replay, thank-you, resources, Q&A, post-webinar follow-up.
- `templates/newsletter.html`: monthly newsletters, product updates, event roundups, multi-section campaigns.
- `source-templates/`: untouched Zoho exports used as visual and structural references. Do not edit these as working templates.

## Writing rules
- Use short paragraphs and direct sentences.
- Prefer simple international business English.
- Avoid hype such as "unlock the future", "game-changing", "revolutionary", "embark on a journey", or similar clichés unless supplied by the user.
- Do not overuse adjectives.
- Do not turn a simple follow-up into a long newsletter unless the content genuinely requires it.
- Preserve a warm but understated tone.
- Keep headings useful and descriptive rather than promotional.
- CTA labels should be short and concrete: `Watch the Recording`, `Download Slides`, `Learn More`, `Register Now`, `Get in Touch`.

## Brand / design rules
- Follow Robustel brand guidance: https://robustel.com/brand-guidelines/
- Preserve the existing Robustel email visual DNA found in the approved templates.
- Prefer Inter where supported, with common sans-serif fallbacks.
- Use existing Robustel red and dark neutral palette from approved templates / brand guidance.
- Keep layouts email-client-safe: table-based structure, inline CSS where practical, responsive behavior, accessible alt text.
- Avoid gradients, excessive shadows, excessive rounded cards, and generic SaaS-style AI layouts.

## Webinar follow-up structure
Default order:
1. Short thank-you / recap
2. Recording / presentation / key resources
3. Optional "During the webinar we covered" summary
4. Optional technical resources / knowledge base links
5. Optional event / summit promotion
6. Optional Q&A
7. Contact CTA
8. Existing footer

When extra content is requested, add it as a compact module rather than rewriting the whole email into a larger newsletter.

## Newsletter structure
Default order:
1. Main topic / hero
2. Main product or solution update
3. Supporting application / product modules
4. Event / exhibition section if relevant
5. Social CTA if present in template
6. Existing footer

## Event promotion guidance
For RGPS / summit invitations, focus on useful reasons to attend:
- technical workshops led by Robustel specialists
- partner solution sharing
- real-world applications
- opportunities to create new customer / business value
Avoid inflated event language.

## Required output behavior
When the user asks for HTML:
- provide subject line
- provide preheader
- provide final email copy
- provide final HTML based on the selected approved template
- keep links exactly as supplied unless the user asks to change tracking
- remove unused optional modules rather than leaving blank placeholders

## Reference files
Read before generating:
- `references/writing-style.md`
- `references/template-notes.md`
- `references/brand-guidelines.md`
- `references/good-examples.md`
