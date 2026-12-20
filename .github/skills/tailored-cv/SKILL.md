---
name: tailored-cv
description: Build a tailored one-page A4 CV (HTML and PDF) from cv-data/ with the templates/cv template, filling the page with the most relevant content first and asking for a phone number to include.
---

# Tailored CV

Use this workflow when the user asks for a tailored CV, a CV for a job offer or target role, or a CV PDF. Follow the CV assistant's boundaries and verification rules: use only facts from `cv-data/`, and ask through `ask_user`, one question at a time.

1. **Target.** Identify the offer or role. If an offer review exists in the conversation, reuse its matches and gaps instead of reviewing again.
2. **Phone number.** Always ask through `ask_user` which phone number to put on this CV, with a "No phone number" option. Put it only in this CV's `out/` file as a `phone` contact. Never save it to `cv-data/` or anywhere tracked: `cv-data/` feeds the public website. Treat an email address the same way unless it is already in `profile.yml`.
3. **Write the content file.** Copy the structure of `templates/cv/example.yml` to `out/cv-<role-or-company>.yml` (git-ignored). Write and change it only with the file create/edit tools, never by piping text through PowerShell (Windows PowerShell turns "–", "·" and other non-ASCII characters into "?"). Include the GDPR clause. Order everything by relevance to the target:
   - Headline and profile from the fitting `profile.yml` summary variant, adapted to the role.
   - Skill groups and chips with the offer's keywords first; certifications with the relevant issuers first.
   - One experience entry per employer, with the latest role title only as `role`. Never add promotion notes or earlier titles such as "(promoted from ...)"; merge earlier roles' achievements into that entry, keeping the employer's full date range.
   - Achievements per role, most relevant first. Reuse `text` when present; otherwise write it from `facts` impact-first, following "Impact-first wording" in `.github/agents/cv-assistant.agent.md` (first person implied, one or two sentences).
4. **Render.** Run `python templates/cv/render.py out/cv-<role-or-company>.yml`. It writes `.html` and `.pdf` next to the YAML file and reports the free space per column.
5. **Fit the page exactly.** The CV is always one A4 page and must not look empty:
   - If it overflows, drop or shorten the least relevant items first, then render again.
   - If a column has more than 8 mm free (the render prints a note), fill it with the next most relevant `cv-data/` content, even if it is not relevant to the offer: further achievements, skills, certifications or practices. Relevant content always comes first; less relevant content only fills the remaining space.
   - Repeat until it fits with at most 8 mm free in each column. Never pad with invented or inflated content. If `cv-data/` runs out, say so and ask whether there is more experience to add.
6. **Keep the template's look.** Text is justified by the template; don't override styles in the YAML file. Change the design only in `templates/cv/cv.html` when the user asks.
7. **Show and report.** Open the HTML or PDF in the browser preview for a visual check. In chat, give the PDF path, a short "Choices" note (what was included, dropped or added as filler and why) and any "Questions". Don't put notes in the YAML file.
