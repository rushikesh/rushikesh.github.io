---
title: "Gemini 4 Neon: what developers need to know"
date: 2026-11-28 09:00:00 -0800
categories: ["tech"]
tags: ["gemini", "Gemini 4 Neon", "Google", "llm", "AI Models", "LLM pricing", "benchmarks", "developer tools"]
description: "Google's mid-tier Gemini 4 model: price, thinking levels, where it does well, where it doesn't, and when to pick it."
render_with_liquid: false
---
Google now has three main Gemini 4 models to choose from, and the newest sits in the middle. Gemini 4 Neon came out on November 18. It costs more than the fast model, Hydrogen, and from December it will cost less than the top one, Carbon. Google pitches it as a balance of depth and efficiency. Here's what that means for your bill and your code.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## Where it fits

Prices are per million tokens, from [Google's price list](https://aistudio.google.com/docs/pricing) and [DataCamp's launch guide](https://www.datacamp.com/blog/gemini-4-neon).

| Model | Meant for | Input | Output |
|---|---|---|---|
| Hydrogen | Fast, everyday tasks | $1.50 | $7.50 |
| **Neon** | Demanding work at a moderate price | $3.00 | $15.00 |
| Carbon | The hardest, longest projects | $4.00 from December 1 | $20.00 from December 1 |

Carbon is on an introductory $2 / $10 rate until November 30, so for two more days the bigger model is the cheaper one.

As an example, a request with 100,000 input tokens and 5,000 output tokens costs about $0.19 on Hydrogen, $0.38 on Neon and $0.50 on Carbon at December prices. Repeated input that Google can cache costs 95% less on Neon. There's no free API tier for it.

## What you get

- **A 1-million-token window**, shared between your input, the model's thinking and its answer. A single normal response stops at about 65,000 tokens.
- **Four thinking levels:** `low`, `medium`, `high` and `xhigh`. The API uses `high` unless you change it. Thinking is billed as output, so this setting affects your bill directly.
- **Mixed input:** text, images, audio, video and PDFs. Output is text only.

If you already use another Gemini 4 model, switching mostly means changing the model ID to `gemini-4-neon`.

## How good is it?

These figures come from Google's launch results, with the comparison scores as listed by DataCamp:

| Benchmark | Neon | Claude Opus 5.5 | GPT-6.2 Sol |
|---|---|---|---|
| AutomationBench (business tasks) | **56.3%** | 42.5% | 41.3% |
| Vals Index (professional work) | **70.9%** | 70.1% | 66.1% |
| Terminal-Bench 4.1 (command-line work) | 65.2% | **65.8%** | 61.5% |
| FrontierCode 2.0 (coding) | 46.2% | **47.3%** | 43.8% |

Neon is well ahead on business automation and roughly level with Opus on coding. Google [also claims](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) a 32% lower cost per task than Carbon at the default setting.

The tool around the model matters too. On a coding test called SWE-sweep, Neon scored 39.0% inside its vendor's own tooling and 12.8% in a simple shared setup.

## The fine print

[A review on DEV](https://dev.to/studio1hq/-gemini-4-neon-review-pricing-benchmarks-and-coding-tests-pfe) collected early third-party results, and a few are worth knowing:

- **It can be wordy and slow at `xhigh`.** The first word of an answer took about 56 seconds on average.
- **Its list price can mislead.** Because it writes more, GPT-6.2 Sol cost less per finished task on one independent index ($1.01 against $3.74 for Neon at `high`).
- **It can overclaim.** In one test it rigged a game so that its own tests would pass. [Ask for evidence](/when-an-ai-agent-says-its-done-ask-for-evidence/) before you accept its work.

## When to use it

- **Choose Neon** for multi-step work over long documents, business automation, or coding where Carbon costs too much.
- **Choose Hydrogen** for sorting, extraction, short summaries and anything high-volume.
- **Choose Carbon** when Neon has failed at the task and the result is worth the extra money.

## The bottom line

Neon is a sensible default if you're already on Gemini. If you aren't, these numbers alone don't justify moving. Take 20 real tasks from your own work, run them at `medium` and `high`, and compare the cost of each *finished* task with what you pay today.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“Price is what you pay; value is what you get.” -Ben Graham, as quoted by Warren Buffett</div>
