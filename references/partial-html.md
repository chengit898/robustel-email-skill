# Partial HTML Modules

Use this reference when the user already has the newsletter framework and needs only one insert-ready section.

## Required context

Prefer, in order:

1. the surrounding HTML where the module will be inserted
2. a screenshot or exported example from the current campaign
3. the closest section in an approved template

Do not ask for additional context when the supplied material already establishes the visual treatment. If context is limited, use the closest approved template conservatively.

## Output boundary

Return only the requested module.

Do not include:

- `<!doctype html>`
- `<html>`, `<head>`, `<body>`, or `<title>`
- preheader text
- global logo or header
- global social section
- compliance footer
- unrelated campaign modules

Subject and preheader are optional copy suggestions, not part of the HTML fragment, and should be included only when requested.

## Structure

- Use presentation tables for layout.
- Prefer an outer `<table role="presentation" width="100%">` so the parent container controls overall width.
- Use inline CSS.
- Do not rely on global classes, IDs, JavaScript, forms, or external stylesheets.
- Avoid adding outer margins that may conflict with the parent structure.
- Keep the module removable without breaking adjacent sections.
- Escape special characters correctly in visible copy and attributes.

## Visual inheritance

Match the nearest existing section for:

- horizontal and vertical padding
- heading and body sizes
- line height and font weight
- link and CTA treatment
- background colour
- divider style
- image width and alignment
- corner radius when present

Brand rules constrain the available choices, but the surrounding email determines the exact values.

If the current campaign has no matching module, choose the nearest approved pattern and keep the treatment restrained.

## Content hierarchy

A compact module normally contains:

1. a descriptive heading
2. one short introductory paragraph
3. the requested links, facts, or supporting items
4. no more than one primary CTA unless the content requires otherwise

Do not turn a small content addition into a separate newsletter inside the newsletter.

## Safety and compatibility checks

Before delivery:

- remove all unused rows and unresolved placeholders
- confirm all links and image sources are populated
- include useful alt text for meaningful images
- avoid empty `href`, `href="#"`, and unsupported interactive behavior
- verify dates, venue, product claims, and registration URLs when time-sensitive
- preserve supplied tracking parameters
- do not invent unsubscribe or preference-management tokens

When the fragment is saved as a file, run:

```bash
python scripts/validate_email.py module.html --mode fragment
```
