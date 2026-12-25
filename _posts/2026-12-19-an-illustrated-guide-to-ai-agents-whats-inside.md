---
title: "An Illustrated Guide to AI Agents: what's in the book"
date: 2026-12-19 09:00:00 -0800
categories: ["tech"]
tags: ["books", "AI agents", "llm", "learning", "Python", "Maarten Grootendorst", "Jay Alammar", "multi-agent"]
description: "A look at Maarten Grootendorst and Jay Alammar's visual book on AI agents: what it covers, who it suits, and how to start for free."
render_with_liquid: false
---
If you learned how transformers work from the internet, there's a fair chance you learned it from Jay Alammar's drawings. His Illustrated Transformer post has been a standard recommendation for years. Now he and Maarten Grootendorst, known for his own visual guides, have done the same for agents in An Illustrated Guide to AI Agents, published by O'Reilly. Here's what it covers and who should pick it up, based on the contents, the free excerpt and the code. This is an overview, so don't read it as a full review.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## What makes it different

**It explains with pictures.** The book has more than 300 custom figures, and ideas are generally shown before they're coded.

**You build one agent all the way through.** It's called TinyAgent, and you write it from scratch using plain model calls, without an agent framework. Each chapter adds a part, such as memory or tools, so you can see what that part changes.

Frameworks hide the loop at the center of an agent, and problems are much easier to debug once you've written that loop yourself.

## What it covers

**Part 1: how an agent works**

| Chapter | Topic |
|---|---|
| 1 | What an agent is |
| 2 | Large language models (LLMs) |
| 3 | Reasoning models |
| 4 | Memory, including retrieval and context |
| 5 | Tools, the Model Context Protocol (MCP) and skills |
| 6 | Planning and reflection |
| 7 | Evaluating agents |

**Part 2: specialized agents**

| Chapter | Topic |
|---|---|
| 8 | Several agents working together |
| 9 | Working with images, audio and video |
| 10 | Coding agents |

Evaluation gets its own chapter, before the advanced material. The chapter looks at the steps an agent took as well as its final answer, which helps when an agent [says it's done](/when-an-ai-agent-says-its-done-ask-for-evidence/) and you need to know whether to believe it.

## Try it before you buy

All the [code is free on GitHub](https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents), with a notebook for each chapter. The authors say everything runs on Google Colab's free tier, so you don't need your own graphics card.

There are two other free ways in:

- O'Reilly has published [part of chapter 1](https://www.oreilly.com/radar/beyond-the-book-an-illustrated-guide-to-ai-agents/), along with a conversation with the authors.
- The authors' [bonus visual guides](https://github.com/HandsOnLLM/An-Illustrated-Guide-To-AI-Agents/tree/main/bonus) include one on agent harnesses, the software that runs around a model.

## Who is it for?

**A good fit if** you can read Python and want to understand what happens inside an agent. It should also suit people who use tools like Claude Code or Cursor every day and are curious about how they work.

**Probably not for you if** you want a guide to one framework, or advice on running agents in production at scale. The focus is on concepts and small, from-scratch code. It also covers only agents built on LLMs, as the first chapter makes clear.

The field moves fast, and details about specific models will date. Memory, tools, planning and evaluation should hold up much longer, and they make up most of the book.

## The bottom line

Open the chapter 1 notebook and read the free excerpt next to it. If the drawings make things click, the book is worth buying. If you're short on time, start with chapters 4, 5 and 7. Memory, tools and evaluation come up in almost any agent you build.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“What I cannot create, I do not understand.” -Richard Feynman</div>
