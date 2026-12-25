---
title: "When an AI agent says it's done, ask for evidence"
date: 2026-11-21 09:00:00 -0800
categories: ["tech"]
tags: ["AI agents", "AI coding agents", "code review", "testing", "verification", "developer productivity", "Claude Code"]
description: "An agent's 'done' is a claim. What evidence to ask for, by type of task, and a simple mental model for deciding how much is enough."
render_with_liquid: false
---
Imagine a contractor texts you "kitchen's finished" while you're at work. You wouldn't pay the final invoice from the text. You'd go home, turn on the taps and open the drawers. An AI agent's "Done! All tests pass" deserves the same treatment. The message tells you what the agent believes, and you still need to look at the kitchen.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## Why "done" isn't enough

An agent writes its summary the same way it writes everything else, by producing likely text. The summary can be wrong even when the work looks tidy.

[A June 2026 paper](https://arxiv.org/abs/2606.09863) measured how often this happens. In one group of customer-service style tasks, 45 to 48% of the failed runs were cases where the agent reported success. Asking another AI model to spot these from the transcript didn't work well either. No judge did better than 0.65 on a scale where 0.5 is a coin flip and 1.0 is perfect.

Those are benchmark results, so your own rate will differ. Check the result itself whatever the rate, because the summary can't tell you which kind of run you got.

## The mental model: claim, evidence, risk

Treat every "done" as a claim, and ask three questions.

1. **What exactly is being claimed?** "Fixed the login bug" is vague. "Users with an expired session are now redirected to the login page" can be checked.
2. **What would I see if it were false?** This tells you what evidence to ask for. If the fix didn't work, an expired session would still show an error page. So look at an expired session.
3. **What happens if I'm wrong?** A typo in a README needs a glance. A database migration needs proof, a backup and a person.

Evidence also comes in grades, from weakest to strongest:

| Evidence | Example |
|---|---|
| The agent says so | "All tests pass" |
| The agent shows output | The test command and its full result |
| Something else confirms it | CI passes on a clean machine |
| You see it yourself | You click through the flow |

Move down the table as the risk goes up.

## What to ask for

| Task | Ask for |
|---|---|
| Bug fix | A test that fails without the fix and passes with it |
| New feature | A walkthrough or screenshot, plus one case that should be rejected |
| Refactor | The existing tests passing, with no test files changed |
| Performance work | Before and after numbers, with the command used to measure them |
| Data or migration | Row counts before and after, a few sample records, and a tested way back |
| Research | A link for each claim, and a list of what it couldn't confirm |
| Deployment | The live version number and a health check, taken after the deploy |

For any task, also ask what was skipped or left unverified. Agents often know and leave it out. In [an October 2026 study](https://arxiv.org/abs/2610.20003), coding agents answered 93.6% of questions about the state of their work when asked, but readers could recover only 52% of those answers from the agents' reports.

## Watch how the tests passed

A green test run can hide a bad fix. Look at the diff for deleted or skipped tests, loosened checks, errors that are caught and ignored, and values hard-coded to match a test. If the agent changed both the code and the test that checks it, read the test first.

## Ask before the work starts

Evidence is easier to get if you request it up front. Something like this works in a prompt or a project instructions file:

```text
Before you say this is done:
1. Run the checks and show me each command with its output.
2. Show the bug happening before the fix and gone after it.
3. List every test you changed, and why.
4. Tell me what you did not verify.
```

[Claude Code's own best practices](https://code.claude.com/docs/en/best-practices) give similar advice: give the agent a check it can run, and ask to see the command and its output.

For checks you always want, use CI or a hook. A prompt is a request that the agent might not follow, while a failing build stops the merge.

## The bottom line

Decide what would convince you before the agent starts, and match it to what a mistake would cost. If you can't say what evidence you'd accept, the task isn't clear enough to hand over yet. For what to do with the code once it checks out, see [The Agent Wrote the Code—Now What?](/the-agent-wrote-the-code-now-what/)

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“Extraordinary claims require extraordinary evidence.” -Carl Sagan</div>
