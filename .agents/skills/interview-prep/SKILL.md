---
name: interview-prep
description: Prepare the candidate for a specific interview - technical question banks, behavioral STAR stories built only from real experience, bridge answers for adjacent skills, gap drills, questions to ask, mock interview mode, and post-interview retrospectives. Use whenever the user mentions an interview, a recruiter call, a technical round, a take-home, preparing questions, practicing answers, or wants to debrief after a stage.
---

# interview-prep

## Inputs (read first)
`offers/<MM.YYYY>/<company>.txt`, the matching `output/<...>/` folder (`cv.md`, `02-alignment-matrix.md`, `truth-audit.md`, `report.md`, earlier `04-interview-retrospective.md`), `profile/_fact-bank.md`, and any info pack the user dropped in a stage folder. Ask which stage is next (recruiter screen, technical, system design / case, take-home, hiring manager, final) and the date. Prepare for that stage, not for all of them.

## Workspace
`preps/<YYYYMM><company>/`. Existing files are extended, never silently overwritten. Files:
- `technical_questions.md` - questions grouped by topic, ordered by likelihood for THIS offer
- `behavioral_stories.md` - STAR stories
- `bridge_answers.md` - one answer per ADJACENT or EXPOSURE claim on the CV
- `gap_drills.md` - the GAP items the interviewer may probe, with a short honest answer and a 1-week learning plan
- `questions_to_ask.md` - 6-8 questions for the interviewers (use `company-research` findings)
- `mock_<stage>.md` - transcript and feedback of a mock round

## Rules (truth first)
1. **Every example comes from the fact bank or from an answer given in this conversation.** STAR stories use only real situations. Where a detail is missing (numbers, the exact tool, the result), write `[NEEDS YOUR INPUT: ...]` and ask. Never invent metrics or outcomes to make a story stronger.
2. **Interview-safe test** (rules 2.5): for each CV line, prepare the three follow-up questions an interviewer would ask. If the candidate could not answer them without bluffing, say so and recommend softening the line.
3. **Bridge answers**: structure = what I actually used -> why it is comparable (technically verified) -> what is different -> how I would close the difference. Never claim the target tool as own experience.
4. **Gap answers**: acknowledge directly, show the nearest real experience, show a concrete plan. No filler.

## Question banks
Technical: derive topics from the offer's must-haves and from the alignment matrix. For each question give: the question, what a strong answer must contain, a short model answer in the candidate's real-tool terms, a likely follow-up. Mark depth (basic / mid / senior) to match the target seniority.
Behavioral: map 5-6 stories to common themes (conflict, failure, ownership, ambiguity, stakeholder communication, mentoring, prioritization). One story may serve two themes.
Language: prepare in the language the interview will run in. For a PL/EN switch, give the key technical terms in both.

## Mock interview mode
When asked, play the interviewer: one question at a time, wait for the answer, then give brief feedback (content, structure, honesty, concision), then follow up. After 8-10 questions, summarize the top 3 weaknesses and the top 3 strengths. No flattery.

## After each stage (retrospective)
Append to `output/<...>/04-interview-retrospective.md`: questions asked, what went well, what was weak, new facts learned about the company and role, and next-step timing. Propose adding newly confirmed facts to `profile/_fact-bank.md` and write them only with the user's OK. Update the status in `searches/_ledger.md`.

## Style
Practical and direct. Short model answers (60-120 seconds when spoken). State clearly where the candidate is weak and what to do about it in the time left.
