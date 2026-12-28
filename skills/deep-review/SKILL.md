---
name: deep-review
description: Step back and review a whole product, codebase or plan against its real intent, then simplify it. Use for "deep review", "take ten steps back", "what are we missing". Not for reviewing one pull request.
---

# Deep review

Use this for a whole project that has grown by layers: "do a deep review", "take ten steps back", "how do we make this ten times better", "what are the blind spots". For one change use a code review. For one screen use a design critique.

You are looking for the few decisions that matter. Thinking matters more here than covering every heading below.

## 1. Recover the intent

Read what the owner actually asked for over time: their own messages, briefs and decisions, with the newest weighted most. Then look at what exists. Run it if it runs. Where a past instruction works against the intent, follow the intent and say so: "Your intent is X, so I did X instead of what you literally wrote."

## 2. Check, do not assume

Measure what you can: size, load time, test results, dead code, duplicated facts, steps in the main journey. Mark each claim **proven** (say how) or **guessed** (say how confident you are). Try the main journey as a real user on the device they use.

Before you change anything, list open branches, pull requests and other work in progress, and avoid the files they touch.

## 3. First reply

One message, plain English, numbered throughout:

1. The real intent, in a few sentences.
2. The five biggest things to question, ranked.
3. Gaps: missing, believed done but not, done badly, never discussed.
4. Five options for direction, from safe to bold, and your pick.
5. The simplification plan, with sizes before and after.
6. What you checked and what it showed.
7. Every question you have, in one batch, each with the answer you will assume.

End with one line: "Or should I just go ahead?" If they say yes, use your own answers to the questions.

## 4. Keep going

Carry on with work that does not depend on an answer. Prefer removing to editing, and editing to adding. Keep each fact in one place. Fix causes instead of adding another patch.

Ask first before anything that deletes data, reaches other people, costs money or goes live. A request for a draft pull request is not permission to merge it.

Set a stop rule before you polish, for example "two rounds, or no serious findings". Stop when you reach it and say what is left.

## 5. Hand over

What changed and the measured difference, what is proven and what still needs a real device or person, and the one next step. Leave one combined change to review instead of several that overlap.

## Done when

- The owner agrees that point 1 is their intent.
- The project is smaller or simpler, with numbers.
- Existing checks pass, and no test was weakened to get there.

## What has gone wrong before

- Several sessions edited the same files and the pull requests conflicted.
- Drafts were asked for and the work was merged.
- Polish rounds continued past the point where anyone could see the difference.
