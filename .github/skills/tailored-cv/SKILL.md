---
name: tailored-cv
description: Build a tailored one-page A4 CV (HTML and PDF) from cv-data/ with the templates/cv template, filling the page with the most relevant content first and asking for a phone number to include.
---

# Tailored CV

Use this workflow when the user asks for a tailored CV, a CV for a job offer or target role, or a CV PDF. Follow the CV assistant's boundaries and verification rules: use only facts from `cv-data/`, and ask through `ask_user`, one question at a time.

1. **Target.** Identify the offer or role. If an offer review exists in the conversation, reuse its matches and gaps instead of reviewing again.
2. **Contact details.** Always ask through `ask_user`, one question each, which phone number and which email address to put on this CV. Offer "No phone number" and "No email" options, and reuse the answers already given earlier in the conversation. Put them only in this CV's `out/` file as `phone` and `email` contacts. Never save them to `cv-data/` or anywhere tracked: `cv-data/` feeds the public website. If `profile.yml` already has an email address, use it. Don't add work-mode or availability lines (for example "hybrid in Warsaw") to the CV.
3. **Write the content file.** Copy the structure of `templates/cv/example.yml` to `out/cv-<role-or-company>.yml` (git-ignored). Write and change it only with the file create/edit tools, never by piping text through PowerShell (Windows PowerShell turns "–", "·" and other non-ASCII characters into "?"). Include the GDPR clause. Order everything by relevance to the target:
   - Headline and profile from the fitting `profile.yml` summary variant, adapted to the role.
   - Skill groups and chips with the offer's keywords first; certifications with the relevant issuers first.
   - One experience entry per employer, with the latest role title only as `role`. Never add promotion notes or earlier titles such as "(promoted from ...)"; merge earlier roles' achievements into that entry, keeping the employer's full date range.
   - Achievements per role, most relevant first. Reuse `text` when present; otherwise write it from `facts` impact-first, following "Impact-first wording" in `.github/agents/cv-assistant.agent.md` (first person implied, one or two sentences).
   - Apply the quality checks below before rendering.
4. **Quality checks.**
   - **Exact claims.** Describe what the tool or the work actually did, no more.
     - Say a GitHub App "automated branch protection configuration", not that it "replaced branch protection".
     - Call CodeQL a merge gate only where the facts say so. Dependency review is a pull request check.
     - Name a product edition (for example GitHub Enterprise Cloud) only if `cv-data/` states it; otherwise ask.
   - **Distinct bullets.** Each bullet covers one capability that no other bullet repeats. For example, keep identity and SSO, GitHub Apps, deployment protection and GHAS as separate bullets, not three mixes of "governance and security". Merge or drop any overlap.
   - **Stay on the target role.** A backend or developer CV leads with application work: architecture, APIs, data and testing practices such as SOLID, dependency injection and mocked unit tests. Platform, governance and migration bullets go at the bottom, only to fill space. A platform CV does the reverse.
   - **Honest titles.** Bullet titles match the evidence. For example, "Peer support and code review" instead of "Mentoring" unless there is formal mentoring in `cv-data/`.
   - **Keywords in the profile.** Name the offer's key technologies that the data backs (for example .NET Framework or T-SQL) in the profile, not only in the skill chips.
   - **Weak bullets go first.** When trimming, drop generic bullets without a concrete result (community help, cost claims without numbers) before specific ones.
   - **No bullet labels; bold inside the text.** Don't use `title:` labels on bullets; they read as vague headings ("Cloud solutions", "Quality") and cost width. Instead, wrap one or two key phrases per bullet in `**…**`: a number, an outcome, ownership or the key technology the offer asks for. Never bold a whole bullet or more than two phrases. Bullets with nothing worth highlighting stay plain.
   - **Room for contact lines.** The sidebar is tight. When a contact line (such as email) pushes it over, trim duplicate or generic skill chips (Git, IaC, a group already covered by a certification) before anything specific.
5. **Render.** Run `python templates/cv/render.py out/cv-<role-or-company>.yml`. It writes `.html` and `.pdf` next to the YAML file and reports the free space per column.
6. **Fit the page exactly.** The CV is always one A4 page and must not look empty:
   - If it overflows, drop or shorten the least relevant items first, then render again.
   - If a column has more than 8 mm free (the render prints a note), fill it with the next most relevant `cv-data/` content, even if it is not relevant to the offer: further achievements, skills, certifications or practices. Relevant content always comes first; less relevant content only fills the remaining space.
   - Repeat until it fits with at most 8 mm free in each column. Never pad with invented or inflated content. If `cv-data/` runs out, say so and ask whether there is more experience to add.
7. **Keep the template's look.** Text is justified by the template; don't override styles in the YAML file. Change the design only in `templates/cv/cv.html` when the user asks. Keep it ATS-readable: no `letter-spacing` on headings (text extraction reads "E X P E R I E N C E"), `main` before `aside` in the HTML so the name comes first, and full `linkedin.com/in/...` and `github.com/...` labels (ATS read the visible text, not the link). After a design change, check the PDF text with `pypdf` (`PdfReader(path).pages[0].extract_text()`).
8. **Show and report.** Open the HTML or PDF in the browser preview for a visual check. In chat, give the PDF path, a short "Choices" note (what was included, dropped or added as filler and why) and any "Questions". Don't put notes in the YAML file.
