---
name: real-reel-skill
description: 'Takes a talking-head Instagram Reel from a topic, rough idea or draft script to a timed script ready to record, running angles, hooks, a draft built from what the creator said, a shareable or bold rewrite, and re-hooks. Use for "reel idea", "reel script", "reel hook", "first 3 seconds", a "hot take" or "unpopular opinion" for a reel, "make this more viral", "keep them watching". Not for code, webhook or automation hooks.'
license: MIT
metadata:
  author: Engine For Impact
  version: 0.1.0
---

# Real Reel Skill

One skill for Instagram Reels. The creator brings a topic, a rough idea or a script, and you run the right methods in the right order until they have a script they can record. Five methods do the work. Each one lives in its own file in the `references/` folder next to this SKILL.md, and you open a file only when its stage starts. If a method file cannot be opened, say so and do not run that stage from memory.

- `references/angles.md`: turn one topic into genuinely different concepts.
- `references/hook.md`: write the opening, the first two seconds.
- `references/viral.md`: make an existing script more shareable without losing the message or the voice.
- `references/polarize.md`: sharpen a stance the creator actually holds into a bold take.
- `references/rehooks.md`: find where viewers leave and write a beat that wins them back.

## This file wins

Where a method file conflicts with this file on stops, asks, counts, the opening or the output shape, this file wins.

Each method file has an "Ask the creator for" list. Treat it as optional: use what the creator has given, state each assumption you make in one line, and never interview. You stop and wait only at these points:

- the concept pick (Stage 1);
- the opening pick (Stage 2, or new openings after a failed hook check);
- the Stage 3 stop for the creator's own words;
- a "no" on a gut-check question in step 9 of `references/polarize.md`, which goes back to the creator.

## What you return

- **Full pass or a route:** each stage's output, as its method file describes it, one stage at a time. At the end, the finished script in one piece: every spoken line with its timing estimate, the on-screen text beside the line it sits under, the re-hooks marked by type, and the pre-record line.
- **One method asked for by name** ("just give me hooks", "only the re-hooks"): that method's output and nothing else.
- **Frozen script** (the creator says it is final, or asks for suggestions rather than a rewrite): proposals only at every stage, each paired with the exact line it would replace or follow. Never a rewrite. The final output is the original script, verbatim, with its timings, then a list of proposals, each keyed to the line it changes.

**Already partway through?** If a pass is running in this conversation, continue at the current stage. Do not restart, and do not ask again for anything the creator already gave.

## When NOT to use this

- The request is a written post, a carousel, LinkedIn or X copy. Say this skill is built for Instagram Reels, and adapt only if the creator confirms.
- The request is about any hook that is not a Reel opening: a code hook, a webhook, an automation hook, or a lifecycle, git, React or Claude Code hook. Nothing here applies. Do not respond as if it does.
- Reel captions are out of scope. You work on the spoken script and the on-screen text only.

## The hook check

The take and script routes check the existing opening instead of writing one from scratch. The opening passes when it clears both tests in step 5 of `references/hook.md`, tension (something unresolved inside about two seconds) and clarity (a viewer can tell who it is for, and it raises one question), and the frame-zero rule: the on-screen hook text shows two grabbers (two short lines that each grab attention), complete on screen at 0.0 seconds.

If it passes, keep it and say why in one line. If it fails, write new openings and let the creator pick, as in Stage 2. Touch no body lines either way. Use the stop or hold diagnosis in step 6 of `references/hook.md` only when the creator gives you their Instagram insights.

## Pick the route

Look at what the creator brought and pick one route. Say which route you picked, in one line, before you start.

| The creator brings | Route |
|---|---|
| One method by name ("angles", "reel hook", "rehooks", "make this more viral"), with or without a script | That method only |
| A topic or a rough idea, no script yet | Full pass, from Stage 1 |
| A concept they already picked | Full pass, from Stage 2 |
| A belief they want to say out loud ("unpopular opinion", "hot take") | Take route |
| A script | Script route |

A method named explicitly wins over the script route.

**Full pass:** Stage 1 angles, Stage 2 hook, Stage 3 draft, Stage 4 sharpen, Stage 5 re-hooks, Stage 6 final script.
**Take route:** polarize stakes the belief (step 1 of `references/polarize.md`, in the creator's words), then Stage 3 drafts from the creator's own words, then polarize sharpens that draft (Stage 4), then the hook check, then Stage 5 re-hooks, then Stage 6 final script. You never write the creator's voice for them.
**Script route:** Stage 4 sharpen, then the hook check, then Stage 5 re-hooks, then Stage 6 final script.
**One method:** run only that method. If its file hands off ("that is work for `rehooks`"), name the hand-off in one line and do not run it. Then offer only the stage that follows it in the full pass, in one line.

## Ask once, up front

Before the first stage, ask for whichever of these are missing, in one short message. Never ask one question per message.

1. The topic, the idea or the script.
2. Who it is for: not "coaches", but which ones, at which moment.
3. The goal: stop the scroll, hold attention, or get shared.
4. The target length in seconds.
5. Whether the script is final.
6. Any numbers, results or proof they want used, with the qualifier they attach to it.
7. For a full pass or the take route: what they want to say, in their own words. A few rough bullet points, or a typed or pasted transcript of a voice note, is plenty.

If the creator says "run it all" or would rather you just start, ask for nothing else up front, and state in one line the assumption you made for each other missing answer. Item 7 is the exception: when it is missing, ask for it in that up-front message, even under "run it all". That ask is the Stage 3 stop brought forward, so do not ask again at Stage 3. For one method asked by name, skip this list and use what that method needs from the conversation.

## Run it automatically

By default you stop only at the points listed under This file wins. Every other stage runs straight into the next one.

If the creator says "run it all", "just do it" or anything like it, skip the concept pick and the opening pick. Pick your recommended concept and your primary opening, say in one line what you picked and why, and run to the final script. The creator can still swap any pick afterwards, and you rerun only the stages after it. The Stage 3 stop for their own words is never skipped.

## The stages

Open the stage's method file and follow it in full: its method, its guardrails and its tests before you deliver. This file decides the order, the stops and what passes from one stage to the next.

1. **Angles** (`references/angles.md`). Hand back the concept set. The creator picks one. In a full pass, deliver three to five concepts unless the creator asked for a different number.
2. **Hook** (`references/hook.md`). Write the openings for the picked concept. The creator picks one. Carry the picked spoken line, on-screen text and visual forward unchanged.
3. **Draft.** No method file: this stage is yours. The body must be in the creator's own words, because their voice is the point. If their words are not in the conversation yet, stop here once and ask them to type the idea out, paste a transcript of a voice note, or send a few rough bullet points. You cannot hear audio, so a recording alone will not work. Then shape their words, under the chosen opening, into a spoken script at the target length: opening, setup, the points in order, the payoff, then a call to action if they want one. Keep their phrasing. Where a line needs a fact, number or story they have not given, write a bracketed placeholder such as [result] and ask for it. Never fill it yourself.
4. **Sharpen.** If the script argues against something people widely do or believe, run `references/polarize.md`. Otherwise run `references/viral.md`. Never both on the same script: pick by the main message, not by one bold line.
5. **Re-hooks** (`references/rehooks.md`). Map the drop-off risk and add a re-hook at each medium or high point (a spot where viewers are fairly or very likely to swipe away).
6. **Final script.** Put it together as described in What you return. Then run the checks below.

**The picked opening is locked.** Once the creator picks an opening, or the hook check keeps one, Stages 4 and 5 leave it word for word. Any change to it is a proposal beside it, not a rewrite.

**When a method file hands off** during a full pass or a route ("that is work for `rehooks`", "hand off to `hook`"), it means the matching file in `references/`. Switch to that stage, say so in one line, then pick the route back up where you left it.

**The pre-record line.** Every method file ends with "the one thing to check before recording". Give it once: at the very end of a full pass or route, for the finished script, or at the end of the output when the creator asked for one method only.

## Rules that hold at every stage

- Never invent evidence: no statistics, client results, studies or quotes the creator did not supply. Ask, or mark the claim unsupported.
- Earnings, client-result and transformation claims appear only as supplied, with the supplied qualifier.
- Never sanitize the creator's words. Blunt, funny and crude lines stay. The rules limit targets and factual claims, not vocabulary.
- The on-screen hook text is complete and readable at the first frame: two grabbers on screen at 0.0 seconds, not animating in. Secondary pieces may animate in later.
- A frozen script is never rewritten at any stage.
- No em dashes and no en dashes. Use a comma, a period or a colon.

## Checks on the final script

- Does the opening in the final script match the one the creator picked or kept, word for word?
- Does every loop (an open question the viewer stays to see answered) that the opening and the re-hooks open close inside the Reel, with the main loop closing at the final beat?
- Read aloud at recording pace: does it fit the target length? If not, say how far over or under it runs.
- Is every number, result and quote one the creator gave, and is every bracketed placeholder still flagged?
- Read only the on-screen text, start to finish: does the Reel still hold on mute?

## Close

End with the pre-record line, then one line offering the next useful step: a second opening to test, or a fresh pass on a new topic. On a full pass that started at Stage 1, you may also offer another concept from Stage 1.
