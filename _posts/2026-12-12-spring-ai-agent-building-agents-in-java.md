---
title: "Spring AI Agent: building AI agents in Java"
date: 2026-12-12 09:00:00 -0800
categories: ["java", "tech"]
tags: ["java", "spring", "Spring AI", "Spring AI Agent", "AI agents", "Kotlin", "A2A", "open source"]
description: "Spring's new experimental project brings typed agents, graphs and resumable runs to Java and Kotlin. What it does, with code."
render_with_liquid: false
---
Most agent frameworks are built for Python or TypeScript, which leaves Java teams either wiring up their own or running a second stack. The Spring team wants to change that. Spring AI Agent, announced on December 3, lets you build agents in Java or Kotlin with typed inputs and outputs, on top of the Spring AI library. It's experimental, but the design is worth a look.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## What is it?

[Spring AI Agent](https://spring.io/blog/2026/12/03/spring-ai-agent-announcement) is a set of modules built on Spring AI 2.1. The current version is 0.8.0. It lives in Spring's experimental GitHub organization while the team collects feedback, and the plan is to merge it into Spring AI 3.0 in May 2027. The design draws on Koog, the agent framework from JetBrains.

The central type is `Agent<I, O>`: something that takes an `I` and returns an `O`. Everything else is a way to build one, so agents can be combined freely and the compiler checks that they fit together.

## Three kinds of agent

| Type | Who decides the next step | Use it for |
|---|---|---|
| `ChatClientAgent` | The model | A simple assistant with tools |
| `ModelGraphAgent` | Your graph, with model calls in its steps | A process with checks or approvals |
| `GraphAgent` | Your graph, with no model of its own | Coordinating several agents |

Start with the first. If you've used Spring AI, you already have a `ChatClient`, and you only need to wrap it:

```java
Agent<String, String> agent = ChatClientAgent.of(ChatClient.create(chatModel));

String answer = agent.result("Summarize this ticket: ...").output();
```

To get a Java object back, pass its type:

```java
record Triage(String team, boolean urgent) {}

Agent<String, Triage> triage = ChatClientAgent.of(ChatClient.create(chatModel), Triage.class);
```

A graph makes the order of steps explicit. This small one uses plain Java functions and no model:

```java
Node<String, String> trim = AgentNodes.builder("trim")
    .inputType(String.class).outputType(String.class)
    .action(String::trim).build();

Node<String, Integer> length = AgentNodes.builder("length")
    .inputType(String.class).outputType(Integer.class)
    .action(String::length).build();

Graph<String, Integer> graph = Graph.sequence(trim).then(length).build();
Agent<String, Integer> agent = GraphAgent.builder(graph).build();

agent.result("  hello  ").output();   // 5
```

If `length` expected something other than a `String`, this wouldn't compile. In a real graph, some of the nodes would call a model or another agent.

## The parts you'd otherwise build yourself

- **Resuming after a crash.** `CheckpointFeature` saves progress after each step, so a failed run can pick up where it stopped.
- **Waiting for a person.** A graph can pause for approval and continue once someone answers.
- **Conversation memory.** `SessionFeature` keeps the history between runs.
- **Talking to other agents.** It supports A2A (Agent2Agent), an open protocol, so your agent can call agents written in other languages or be called by them.

## Get started

Pick the Spring AI Agent dependency on [start.spring.io](https://start.spring.io/), or add it to an existing Spring AI 2.1 project:

```xml
<dependency>
  <groupId>org.springframework.experimental.ai</groupId>
  <artifactId>spring-ai-agent</artifactId>
  <version>0.8.0</version>
</dependency>
```

Checkpoints, sessions and A2A are separate modules. The [integration tests](https://github.com/spring-projects-experimental/spring-ai-agent#integration-tests) are the best examples to copy from, and they run without an API key because the model is scripted.

## Before you commit to it

- **The API can change.** It's below version 1.0 and due to move into another project.
- **Checkpoints are basic so far.** You get in-memory and file storage. If you run several servers, you'll probably need to write your own.
- **Java 17 works, newer is better.** Streaming uses virtual threads where the Java version has them, and ordinary threads otherwise.

## The bottom line

If your systems already run on Spring, try this on an internal tool before you bring in a Python service just for agents. For production, plain Spring AI is the safer choice until version 3.0. A good first step is to wrap one `ChatClient` you already have and give it a typed result.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“Simple things should be simple, complex things should be possible.” -Alan Kay</div>
