---
name: offer-scoring
description: Score and rank job offers against the candidate's real background (fact bank) - quick triage from snippets, deep check with evidence levels, knockout and red-flag checks, shortlist card template. Use whenever the user asks whether an offer fits, which offers to apply to, to compare offers, or to judge a role as strong, stretch or not worth applying, and inside /seek-offers.
---

# offer-scoring

Truth rules from `general-rules.md` section 2 apply. An offer requirement is a target, never evidence. A requirement counts as covered only if `profile/_fact-bank.md` or an answer in this conversation supports it.

## Quick triage (snippet level, cheap)
Sort each item into Keep / Maybe / Drop using only title, company, location, snippet:
1. Deal-breaker hit (location, contract type, language, salary below floor, seniority far off) -> Drop.
2. Title and domain match a search identity from the brief -> Keep. Adjacent identity -> Maybe.
3. Obvious stack mismatch (the core tool of the role is something the candidate has no DIRECT or ADJACENT evidence for) -> Drop, or Maybe with the reason.

Output one line per Drop. Keep 8-10 for the deep check.

## Deep check
1. **Requirements**: split into must-have / nice-to-have / implicit signals. Mark knockouts separately (work authorization, location, years, degree, language, certificates).
2. **Evidence level** per must-have: DIRECT / ADJACENT / EXPOSURE / GAP (definitions in the rules). For ADJACENT, name the tool actually used and verify the similarity is technically true.
3. **Seniority check**: compare the offer's scope (ownership, team lead, architecture, years) with the real record. Years of experience are counted from dates in the fact bank only.
4. **Work model and money**: location, remote policy, contract type, salary range if stated, benefits. If no range is given, say so. Salary data from other sources is an estimate and the source is named.
5. **Red flags**: vague scope, an unrealistic stack (one person expected to cover data engineering, BI, DevOps and ML), "rockstar/ninja" wording, no salary and no team description, a repost many weeks old, a seniority and pay mismatch, a hidden on-site requirement.

## Verdict
- **Strong**: all must-haves DIRECT, or at most one ADJACENT with a clean bridge sentence; no knockout risk.
- **Moderate**: one or two must-haves ADJACENT/EXPOSURE, a credible bridge, no knockout risk.
- **Stretch**: a core must-have is GAP, or seniority is off by one level. Apply only with a clear reason and a cover-letter plan.
- **Skip**: a knockout fails, core must-haves are GAP, or serious red flags.

Always give a recommendation (apply / consider / skip) and the main reason. No numeric "ATS score". Rank by verdict, then by how closely the core stack matches, then by money and work-model fit. Say which criterion decided close calls.

## Shortlist card template
```
### <rank>. <Company> - <Role>  [Strong | Moderate | Stretch]  -> Apply / Consider / Skip
- Source: <url> | posted <date> | <provider> | <full text | snippet only>
- Location / model / contract: ...
- Salary: <range or "not stated">
- Must-haves: <term> DIRECT; <term> ADJACENT (used X, similar because ...); <term> GAP
- Knockout risks: ...
- Red flags: ...
- Honest bridge (for CV/cover letter): ...
- Next step: ...
```

## Cross-offer signal
After scoring the set, list GAPs that recur in 3 or more offers and recommend the one learning item with the best payoff. This is advice to the candidate. It never goes on the CV until it is real and confirmed (EXPOSURE rules).
