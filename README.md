# Robustel Email Generator

A reusable AI-assisted workflow for producing Robustel newsletters and webinar emails based on approved Zoho Campaign templates.

## Goal
Make recurring email production faster without losing the simple, human, B2B style of existing Robustel campaigns.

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

## Templates
- `templates/webinar-followup.html` — based on the approved webinar follow-up campaign.
- `templates/newsletter.html` — based on the approved Robustel newsletter.

## Recommended workflow
1. Give the topic and campaign type.
2. Supply links, dates, images, or required talking points.
3. Generate copy first.
4. Generate HTML using the matching approved template.
5. Review links, dates, tracking, legal footer, and image hosting before sending through Zoho Campaigns.

## Maintenance
When a campaign works particularly well, add it to `references/good-examples.md` and note why it worked. Update the templates only when a new layout is intentionally approved.
