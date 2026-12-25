---
title: "Microsoft Freehand: a coding agent with one tool"
date: 2026-12-05 09:00:00 -0800
categories: ["tech"]
tags: ["AI coding agents", "Freehand", "microsoft", "agent harness", "context engineering", "open source", "CLI", "developer tools"]
description: "Freehand gives a frontier model a shell and about 200 words of instructions, then gets out of the way. How it works, and when not to use it."
render_with_liquid: false
---
Most coding agents come with a long rulebook. They tell the model how to plan, give it dozens of tools, and decide when it should forget things. Freehand, a new open-source project from Microsoft Research, takes nearly all of that away. The model gets a short description of its environment and one tool, a bash shell. Microsoft's own tests suggest that top models do better this way.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## What is it?

[Freehand](https://github.com/microsoft/FreeHand) is an agent harness: the software around a model that lets it read files, run commands and keep track of its work. Claude Code and Codex are harnesses too.

The idea comes from Rich Sutton's essay [The Bitter Lesson](http://www.incompleteideas.net/IncIdeas/BitterLesson.html), which says that hand-built knowledge helps AI systems at first and is eventually beaten by more general methods. Freehand applies that to agents. Rules that prop up a weaker model may hold back a stronger one.

## How it's different

| Decision | Typical harness | Freehand |
|---|---|---|
| How to approach a task | Long prompt with rules and workflows | About 200 words, with no rules |
| Which tools to use | Many built-in tools | One `bash` tool |
| How long a command can run | Fixed limits | The model decides |
| What to remember | Automatic summary at a set point | The model trims its own history |

After each turn, the model also sees a meter with its context size, token use, cost and elapsed time, so it can tell when it's being wasteful.

## Does it work?

According to the [project's results](https://github.com/microsoft/FreeHand#results), across five benchmarks Freehand scored 5.1 points higher than the model makers' own harnesses, at 45% lower cost. Two examples from Terminal-Bench 4:

| Model | Freehand | Vendor's harness |
|---|---|---|
| Claude Opus 5.5 | 61.9%, $3.38 per task | Claude Code: 54.9%, $4.91 |
| Claude Sonnet 5.5 | 34.9% | Claude Code: **41.6%** |

With smaller models like Sonnet the result flips, and the vendor's harness wins. The team says Freehand is for frontier models.

These are the authors' own numbers, published with [their paper](https://arxiv.org/abs/2612.02442). Wait for independent tests before treating them as settled.

## Try it safely

**Freehand has no sandbox and never asks for approval.** Commands run as you, with your files, your network access and your credentials. The project is also still in alpha. Use a container or virtual machine, at least to begin with. The repo has [a container guide](https://github.com/microsoft/FreeHand/blob/main/docs/container.md), and I covered the options in [Stop Running AI Agents Naked](/stop-running-ai-agents-naked-a-developers-guide-to-sandboxing/).

Inside that container, you need Python 3.10 or later:

```bash
pip install freehand-ai
freehand login anthropic     # or: freehand login openai
cd your/project
freehand --provider anthropic
```

To run a single task without the interactive screen:

```bash
freehand --provider anthropic -p "fix the failing test"
```

You can sign in with a ChatGPT Plus or Pro plan. Claude subscriptions don't work here, so Claude models need an API key.

## Who is it for?

It suits you if you use a top-tier model, already work in containers, and want to see how much of your current setup is needed. Look elsewhere if you rely on approval prompts, use smaller models to save money, or need something stable for a team.

If the minimal approach appeals but you want more say in it, look at [Pi](/pi-the-coding-agent-built-around-what-it-wont-do/), which also starts small and lets you add what you need.

## The bottom line

You can borrow the idea without switching tools. If you've built up a long instructions file full of rules for older models, try removing half of it and running the same tasks again. Keep only the rules whose absence you notice.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“Simplicity is prerequisite for reliability.” -Edsger W. Dijkstra</div>
