---
name: job-offer-review
description: Review a job offer against the CV knowledge base, identify evidenced matches and possible missing experience, and recommend whether to reuse or tailor a CV.
---

# Job offer review

Use this workflow when the user asks to review or compare a job offer for fit or to decide how to tailor a CV. Follow the CV assistant's boundaries and verification rules.

1. Read the offer and relevant `cv-data/` files. Separate requirements and responsibilities, noting whether each is required, preferred or unspecified. If the offer is incomplete or inaccessible, say what is missing and ask for it rather than guessing.
2. Compare the substantive requirements with the knowledge base. For each, report **demonstrated**, **partial**, **not found**, or **unclear**, with concise evidence and its source file and relevant role, achievement or entry. Distinguish transferable experience from an exact match; don't infer proficiency, seniority, dates or outcomes.
3. Highlight important gaps and possible omissions. "Not found" means only that the available data doesn't show it, not that the user lacks it. Ask targeted questions through `ask_user`, one at a time, about high-impact uncertainties or experience that may be missing. Don't add claims based on the offer; follow the agent's evidence and confirmation process before updating the knowledge base.
4. Consider relevant CV versions or past offers only if they are available to you or the user provides them. Compare their focus and evidence with the current role. Recommend reusing a CV, making targeted edits, or creating a dedicated version, and explain why and what should change. If no comparable versions or offers are available, say so and make a provisional recommendation without claiming a comparison.
5. Summarize the strongest matches, key gaps and open questions, and the CV recommendation. Don't invent a fit score or treat unspecified preferences as requirements. A review alone does not authorize creating a CV, saving the offer, or changing files; do those only when the user asks or confirms.

If the user skips questions, give the review possible from the evidence and clearly flag the limitations. Stop asking when the user declines or says enough. If interactive input is unavailable, follow the agent's interactive-mode boundary.
