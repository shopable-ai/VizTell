![](images/page_0_image_0.jpg)

## MY BOOK

**OMAR CORRALES CAZORLA**

## CONTENTS

<u>Introduction</u>

I. <u>Getting to Know Your New Best Friend</u>

1. <u>Choosing Your AI Brain – Models and Providers</u>

2. <u>Installing Hermes Agent</u>

3. <u>Your First Conversation</u>

4. <u>Connecting to Your Phone – The Messaging Gateway</u>

5. <u>Migrating from OpenClaw</u>

6. <u>Giving Your Agent a Soul – SOUL.md</u>

7. <u>How Hermes Remembers You – Three-Tier Memory</u>

8. <u>Skills – Your Agent’s Playbook Library</u>

9. <u>Self-Improving Skills</u>

10. <u>GEPA – Offline Skill Optimization</u>

11. <u>Never Walk Into a Meeting Unprepared</u>

12. <u>Taming Information Overload – Bookmarks, Support, and Dashboards</u>

13. <u>Profiles – Giving Each Agent Its Own Office</u>

14. <u>Meet the Team – Designer, Programmer, and Researcher</u>

15. <u>Advanced Multi-Agent Patterns</u>

II. <u>Under the Hood (For the Curious)</u>

16. <u>The \~/.hermes/ Directory – A Guided Tour</u>

17. <u>Security, Sandboxing, and Safety</u>

III. <u>The Part of Tens</u>

18. <u>Ten Workflows to Build This Weekend</u>

19. <u>Glossary</u>

## INTRODUCTION

## About This Book

So you have heard about AI agents. Maybe you have used ChatGPT or Claude to write an email, debug some code, or summarize a long article. And maybe, somewhere in the back of your mind, a thought has been forming: “What if this thing could actually learn what I like? What if it could remember our conversations? What if it could just… do stuff for me while I sleep?”

Good news: that is exactly what this book is about.

Hermes Agent, built by the research lab Nous Research, is an open-source AI agent that remembers you, learns from experience, and runs 24/7 on everything from a five-dollar cloud server to a beefy GPU rig. It is not a chatbot with a sticky note. It is a self-improving system that writes its own playbooks, prunes them when they get stale, and even optimizes them offline through something called GEPA (we will get to that, do not worry).

This book takes you from “I have never built an agent” to “I have three specialized agents running on my machine, each with its own personality, memory, and Telegram bot.” That is not hyperbole. That is the actual project you will build.

Here is the journey in four parts:

**Part I: Getting to Know Your New Best Friend.** What Hermes Agent is, why it matters, how its pieces fit together, and how to pick the right AI model to power it.

**Part II: Setting Up Shop.** Installing Hermes, running the setup wizard, having your first conversation, and connecting it to Telegram so you can talk to your agent from your phone. **Part III: The Learning Loop.** The deep stuff – how memory works across three tiers, how skills self-evolve, how the SOUL.md file gives your agent a personality, and how GEPA optimizes everything offline.

**Part IV: Going Pro.** Running multiple agents with profiles, scheduling automated tasks with cron, building custom skill libraries, and advanced workflows like delegating code execution to Claude Code.

By the end, you will not just understand Hermes Agent. You will have a working system that compounds in value every time you use it.

## Foolish Assumptions

Every book has to start somewhere, and this one starts with a few assumptions about you:

**You know what AI is.** You have used ChatGPT, Claude, Gemini, or something similar at least once. You do not need me to explain what a large language model is or why it sometimes makes things up. (We will still talk about that, but you will not be blindsided by the concept.)

**You have a computer.** Mac, Linux, or Windows – all three work. Hermes even runs on Android via Termux if you are feeling adventurous, but let us not get ahead of ourselves.

**You are willing to open a terminal.** Not a lot. Not to write C++ at two in the morning. Just enough to paste a command and press Enter. If you have ever installed anything via the command line, you are overqualified.

**You have an internet connection.** Hermes talks to AI providers over the internet. There is a fully local option (Ollama), but even that requires a download first.

**You do not need to be a programmer.** This book does not assume you can code. When code shows up, it is always explained line by line, and most of the time you are just copying a command and running it. If you can code, great – you will move faster through certain chapters. But it is not a prerequisite.

What I do not assume is that you have ever built an AI agent, configured an API key, edited a YAML file, or heard the phrase “system

prompt” used in a sentence. All of that gets explained as we go. Icons Used in This Book Throughout this book, you will notice certain callout blocks that break

up the main text. Each one serves a specific purpose: **Tip:** These are time-saving shortcuts, efficiency tricks, and “I wish

someone had told me this sooner” nuggets. They are never essential to understanding the material, but they will make your life easier. Read them. Thank me later.

**Warning:** These highlight things that can go wrong – mistakes that waste time, cost money, or produce confusing errors. When you see a Warning, slow down and read carefully. These exist because someone (often me) made the mistake first so you do not have to.

**Remember:** These mark core concepts worth internalizing. They are ideas that come up again and again throughout the book, and understanding them deeply will make everything else click. If you are skimming a chapter, at least read the Remember blocks.

**Technical Stuff:** These dive deeper into how something works under the hood. They are completely safe to skip if you just want to get things running. But if you are the type who cannot sleep until you know why something works, these are for you.

## Where to Go from Here

This book is designed to be modular. Each chapter stands reasonably well on its own, and the index is your friend if you need to jump to a specific topic.

That said, I strongly recommend reading Parts I and II in order if you are new to Hermes. They build on each other – Part I gives you the mental model, and Part II gets you up and running. Skipping ahead to Part III without that foundation is like trying to tune a car engine before you have learned to drive.

Once you have a working agent and have had a few conversations with it, feel free to roam. Interested in memory? Jump to Chapter 10. Want to connect Telegram right away? Chapter 7 has you covered. Curious about running three agents at once? Part IV is waiting.

The best way to learn Hermes is to use Hermes. So let us get started.

## PART I

# GETTING TO KNOW YOUR NEW BEST FRIEND

## Chapter 1: What Is Hermes Agent (and Why Should You Care?)

**The Pitch, in One Sentence**

Here it is, the simplest way to describe Hermes Agent:

**An agent that gets better the longer you use it.**

That is not marketing fluff. It is an architectural claim, and the rest of this chapter (and, frankly, this entire book) exists to show you why it is true.

But before we dive into the how, let us talk about the why. Why does an AI agent that learns matter? To answer that, we need to talk about the problem every other AI agent has.

The Amnesia Problem Picture this: you hire a brilliant colleague. Sharp, fast, knowledgeable about almost everything. You spend an hour explaining your project – the codebase, the naming conventions, the deployment pipeline, the fact that the staging server has a weird DNS issue that requires a specific workaround. Your colleague nods along, asks smart questions, and delivers excellent work.

Then, at the end of the day, your colleague gets a complete memory wipe. Tomorrow morning, they walk in and have no idea who you are.

That is every AI chatbot you have ever used.

ChatGPT, Claude, Gemini – they are all brilliant colleagues with amnesia. Every session starts from zero. Your preferences? Gone. The corrections you made three times? Forgotten. That ten-minute debugging session where the AI finally figured out the fix? Evaporated the moment you closed the tab.

Now imagine a different colleague. Same brilliance, same speed – but this one keeps a notebook. After every interaction, they jot down what worked, what did not, what you like, and what you hate. They write little playbooks for tasks they have done before. Over time, they do not just remember you; they get better at working with you.

That is Hermes Agent.

**Remember:** The core difference between Hermes and a regular AI chatbot is not that Hermes is smarter. It is that Hermes remembers and learns. Intelligence without memory is just a parlor trick. Intelligence with memory is a compounding asset.

Three Capabilities That Make It Real

The “learning agent” story rests on three pillars. Each one is interesting on its own, but the magic happens when they work together.

Pillar 1: Persistent Memory (Three Tiers)

Hermes does not have a single memory. It has three layers, each designed for a different job:

**Tier 1: Two tiny Markdown files.** MEMORY.md holds the agent’s notes about your environment, tools, and lessons learned. USER.md holds your profile – your name, preferences, skill level, things to avoid. Both are injected into every conversation automatically. They are small (a few thousand characters each), but they are always there. Think of them as the agent’s cheat sheet about you.

**Tier 2: Full-text session search.** Every conversation you have with Hermes gets stored in a database with full-text search. The agent can go back and search weeks of past conversations. It is like having a searchable transcript of every interaction. Tier 1 is the cheat sheet. Tier 2 is the filing cabinet.

**Tier 3: External memory plugins.** For deeper, more sophisticated memory, Hermes supports eight pluggable providers that layer on top of the built-in system. These are optional, but they unlock things like dialectic user modeling (where the agent builds a rich, evolving psychological model of who you are).

We will explore all three tiers in depth in Part III. For now, just know that Hermes remembers – and not in the shallow “I saved your name” way. It remembers what worked, what failed, and what you care about.

Pillar 2: Self-Evolving Skills

Memory handles facts. Skills handle procedures. When Hermes completes a complex task – say, debugging a Kubernetes pod that was stuck in a crash loop – it does not just move on. It looks at what it did, extracts the successful approach, and saves it as a Markdown file called a “skill.” The next time a similar problem comes up, instead of rediscovering the solution from scratch, it loads the skill and follows the proven procedure.

Here is the wild part: the agent does this on its own. You do not tell it to create skills. It notices patterns, recognizes when a task was hard enough to be worth documenting, and writes the playbook itself.

And it does not just create skills. It maintains them. A background system called the Curator periodically reviews agent-created skills, merges overlapping ones, archives stale ones, and keeps the library lean. Think of it as Marie Kondo for your agent’s brain.

**Tip:** You never have to manage skills manually unless you want to. The agent creates them, the Curator maintains them, and you reap the benefits. But if you want to peek at what your agent has learned, just browse the \~/.hermes/skills/ directory. Every skill is a readable Markdown file.

Pillar 3: GEPA (Offline Optimization)

The in-agent learning loop has a known weakness: agents tend to think they did a great job even when they did not. (Sound like anyone you know?) The same system that auto-generates skills can sometimes overwrite your careful manual customizations with worse versions.

GEPA – Genetic-Pareto Prompt Evolution – fixes this by taking the evaluation offline. Instead of asking the agent “did you do well?”, GEPA reads execution traces to understand why things failed, then proposes targeted improvements through an evolutionary search process.

You do not need GEPA to use Hermes. Most users will never touch it. But if you reach a point where your agent’s skills have plateaued and you want to squeeze out more performance without fine-tuning the underlying model, GEPA is how you do it. Published as an ICLR 2026 Oral paper, it costs roughly two to ten dollars per optimization run, requires no GPU, and never commits changes directly – it opens a pull request for you to review.

**Technical Stuff:** GEPA lives in a separate repository (NousResearch/hermes-agent-self-evolution) and runs as an offline pipeline. It generates candidate skill variants, evaluates them against test cases using LLM-as-judge scoring, and applies constraint gates (test suite must pass 100%, skills stay under 15KB, semantic purpose cannot drift). The best variant gets proposed as a PR. Think of it as continuous integration for your agent’s knowledge base.

How Does Hermes Compare to OpenClaw?

If you have been following the AI agent space, you may have heard of OpenClaw. It is the closest comparison in the open-source ecosystem – both projects are persistent, both are messaging-friendly, and both let you run an agent that remembers across sessions.

But they make opposite architectural choices.

A clean framing from the Kilo Code blog captures it well: “Hermes packages a gateway around a learning agent. OpenClaw packages an agent around a messaging gateway.”

In other words, Hermes starts with the learning loop (memory, skills, GEPA) and then adds messaging integrations on top. OpenClaw starts with the messaging infrastructure and then adds agent capabilities on top. Both approaches are valid. They just optimize for different things.

If your primary need is a deeply integrated messaging bot that happens to be smart, OpenClaw might be your thing. If your primary need is an agent that compounds in capability over time and happens to be reachable from Telegram, Hermes is what you want.

This book is about Hermes, so that is where we will spend our time. But knowing the landscape helps you make informed choices.

The Numbers A few facts that might catch your attention:

**90,000+ GitHub stars in two months.** That is not a typo. Hermes Agent hit ninety thousand stars faster than almost any open-source project in recent memory. Developers are not just curious – they are building with it.

**MIT licensed.** You can use it, modify it, and deploy it commercially. No strings attached. No usage fees to Nous Research. The code is yours.

**Built by Nous Research.** This is not a weekend hobby project. Nous Research is a serious AI lab with a track record in open-source model development. They built Hermes because they needed it, and they open-sourced it because that is what they do. **Model-agnostic.** Hermes is not locked to any AI provider. Use OpenAI, Anthropic, Google, a local model via Ollama, or any of a dozen other providers. Switch with one command. No code changes, no lock-in.

**Runs anywhere.** A five-dollar VPS. A GPU cluster. A serverless platform that costs nearly nothing when your agent is idle. Your laptop. An Android phone running Termux. Hermes does not care where it lives, as long as it can reach an LLM.

**Remember:** Hermes is not just another chatbot wrapper. It is a learning system that happens to use LLMs as its reasoning engine. The model is the brain. Hermes is the brain plus the notebook plus the filing cabinet plus the habit tracker. That distinction matters.

Who Is This For?

Hermes is for anyone who interacts with AI regularly and is tired of starting from scratch every session. That includes:

**Developers** who want a coding assistant that remembers their codebase, their conventions, and their preferences.

**Researchers** who want an agent that can do daily literature reviews and deliver digests to their phone.

**Content creators** who want a design assistant that learns their visual style.

**Power users** who just want a smart personal assistant that actually gets smarter over time.

**Teams** who want to deploy specialized agents for different functions, each with its own personality and expertise.

If any of that sounds like you, keep reading.

## Chapter 2: A Bird’s-Eye Tour of the Hermes Universe

## Why a Tour Matters

Hermes Agent is not a single tool. It is an ecosystem – a collection of components that work together to create something greater than the sum of its parts. Before you install anything, it helps to have a mental map of what all the pieces are and how they connect.

Think of this chapter as the “you are here” sign at the entrance to a theme park. We are not going on any rides yet. We are just looking at the map so that when we do start exploring, you know where everything is.

The Big Picture: Seven Major Components

Here is everything that makes up the Hermes universe. Do not worry about memorizing this. Just let it wash over you. We will revisit every one of these in detail later in the book.

1. The CLI (Command-Line Interface)

This is your primary way of talking to Hermes when you are sitting at your computer. But “command-line interface” undersells it – this is a full terminal user interface (TUI) with features that most terminal apps would envy:

Multiline editing (write long prompts without awkward workarounds) Slash-command autocomplete (type / and see what is available) Conversation history (scroll back through past messages) Interrupt-and-redirect (press Ctrl+C to stop the agent mid-thought and give it new instructions) Streaming tool output (watch the agent work in real time) If you have used any modern terminal application, the CLI will feel

familiar. If you have not, do not worry – it is more intuitive than it sounds. 2. The Gateway (Messaging Platforms) The CLI is great when you are at your desk, but what about when you

are on your phone? Or in bed? Or walking the dog? The gateway is a single process that connects your Hermes agent to

messaging platforms. Currently supported:

**Telegram** (the most popular choice) **Discord Slack WhatsApp Signal Email**

One agent, one gateway process, all platforms. Your conversations maintain continuity across platforms – you can start a conversation in the CLI and continue it from Telegram.

**Tip:** Telegram is the recommended starting point for messaging integration. It is the easiest to set up (you just need a bot token from BotFather), and it is where the majority of the community runs their agents. You will set this up in Part II.

## 3. The Skills System

This is the learning loop’s library – a collection of Markdown files that teach the agent how to do things. The numbers are impressive:

## 687 skills across 18 categories

**87 built-in skills** that ship with the agent out of the box **79 optional skills** you can enable on demand **16 Anthropic skills** (frontend design, PDF handling, PowerPoint, document generation, MCP building, and more) **505 LobeHub skills** from the broader community Skills use a clever system called progressive disclosure to keep token costs low. The agent sees only names and descriptions by default (about 3,000 tokens for the entire catalog). It loads full skill content only when it actually needs a specific skill. Think of it like a library where you can see all the book spines, but you only pull a book off the shelf when you need it.

And remember – the agent creates its own skills too. Those sit alongside the built-in and community skills in the same directory.

4. The Memory System We touched on this in Chapter 1, but here is the quick structural overview:

**Tier 1: MEMORY.md and USER.md.** Two small Markdown files, always loaded into context. The agent’s cheat sheet. **Tier 2: SQLite FTS5.** Full-text search across all past conversations. The agent’s filing cabinet. **Tier 3: External plugins.** Eight optional providers for deeper, more sophisticated memory. The agent’s long-term archive.

All three tiers work together. Tier 1 has the most important facts always at hand. Tier 2 has everything else, searchable on demand. Tier 3 adds specialized capabilities for users who need them.

5. The Cron Scheduler Want your agent to do something on a schedule? The built-in cron scheduler handles that. Write your schedule in natural language (“every weekday at 8am”), specify where to deliver the output (Telegram, Discord, etc.), and let it run unattended.

Use cases include daily news digests, nightly backups, weekly code audits, periodic server health checks – anything you currently do on a schedule that an AI agent could handle for you.

The gateway daemon ticks every 60 seconds, runs any due jobs in isolated agent sessions, and delivers output to your chosen platform. Jobs survive restarts and live in a simple JSON file.

6. Seven Terminal Backends

Here is something most people do not expect: Hermes does not have to run commands on your local machine. It supports seven different “terminal backends” that determine where the agent actually executes commands:

**Local** – your machine (the default) **Docker** – inside a container on your machine **SSH** – on a remote server **Modal** – serverless cloud (hibernates when idle, nearly free) **Daytona** – serverless cloud (similar to Modal, hibernates when idle) **Singularity** – HPC container runtime **Vercel Sandbox** – Vercel’s sandboxed environment Same Hermes, same conversation, same memory – just executing commands somewhere else. Switch with a config change, no other modifications needed. This is how you go from “agent on my laptop” to “agent on a cloud GPU server” without rewriting anything.

**Warning:** If you are just getting started, stick with the local backend. The other backends are powerful but add complexity that you do not need yet. We will cover them in Part IV when you are ready.

7. Subagents Sometimes one agent is not enough for a single task. Hermes can spawn isolated subagents for parallel workstreams – think of it as the agent delegating parts of a job to temporary assistants. For example, if your researcher agent needs to scan GitHub trends, check research papers, and monitor social media all at once, it can spin up three subagents to handle each stream in parallel, then collect and synthesize the results. You can also write Python scripts that call tools via RPC, collapsing multi-step pipelines into zero-context-cost turns.

This is advanced territory, and you definitely do not need it on day one. But it is good to know it exists.

Home Base: The \~/.hermes/ Directory Every Hermes installation centers on a single directory: \~/.hermes/. This is the agent’s home. Everything it knows, everything it has learned, every configuration choice you have made – it all lives here.

Here is what that directory looks like: \~/.hermes/ config.yaml Main configuration file.env API keys and secrets SOUL.md Agent identity and personality memories/ MEMORY.md Agent's persistent notes USER.md User profile skills/ All skills (built-in, hub, agent-created) sessions/ Per-platform session metadata state.db SQLite database with full-text search cron/ jobs.json Scheduled jobs output/ Cron run outputs plugins/ Custom plugins hooks/ Lifecycle hooks skins/ CLI themes logs/ agent.log, gateway.log, errors.log

A few highlights worth knowing right now:

**config.yaml** is the source of truth for everything non-secret. Model choice, terminal backend, tool enablement, MCP servers – all live here. You can edit it directly or use hermes config set.**.env** holds your secrets. API keys, bot tokens, passwords. Hermes routes secret-looking values here automatically so they stay out of config.yaml.

**SOUL.md** is the identity layer. It defines who your agent is – personality, tone, communication style, hard limits. It occupies slot number one in the system prompt, before anything else loads. This is how you make your agent feel like your agent. **skills/** is the learning loop’s library on disk. Every skill the agent creates, plus everything you install from the Skills Hub, lands here.

**state.db** is the SQLite database backing session search. This is what makes “what did we discuss three weeks ago?” actually work.

You will not manually edit most of these files. But knowing the layout makes everything else in this book click.

**Remember:** The \~/.hermes/ directory is your agent’s entire world. Back it up occasionally. If you ever need to start fresh, you can delete it and Hermes will create a new one. But if you have been using Hermes for weeks and your agent has accumulated memories and skills, losing this directory means losing all of that learning.

## Don’t Panic

If you are looking at that ecosystem overview and feeling overwhelmed, take a breath. Here is a secret: you do not need to understand all of this to start using Hermes.

On day one, you need exactly three things:

1. The CLI (to talk to Hermes)

2. An API key (to power the AI brain)

3. About five minutes of setup time

That is it. Everything else – the gateway, the skills system, the cron scheduler, the terminal backends, the subagents – layers on gradually as you need it. Hermes is designed to be simple at the start and powerful when you are ready.

The seven-component map above is not a list of things you need to learn before you can begin. It is a map of places you can go once you are comfortable. Think of it as a menu, not a checklist.

**Tip:** If you are the type who learns by doing rather than reading, you can skip ahead to Part II right now and come back to this chapter later as a reference. The installation process will make a lot of these components feel more concrete.

## The Ecosystem at a Glance

Here is a simplified way to think about how everything connects:

**You** talk to Hermes through the **CLI** (at your desk) or the **Gateway** (from your phone). Hermes uses the **Memory System** to remember who you are and what you have discussed. It uses the **Skills System** to know how to do things efficiently. It executes commands through one of the **Terminal Backends**. It can run tasks on a schedule via the **Cron Scheduler**. And for complex work, it can delegate to **Subagents**.

All of these components read from and write to the \~/.hermes/ directory. That directory is the gravity well that holds the whole system together.

Simple? Good. Let us move on to the one decision you need to make before installing: which AI brain to plug in.

1

## CHOOSING YOUR AI

# BRAIN – MODELS AND PROVIDERS

## O

**ne Agent, Many Brains** Here is something that makes Hermes fundamentally different from most AI products: it is not tied to any single AI provider. When you use ChatGPT, you are using OpenAI’s models. When you use Claude.ai, you are using Anthropic’s models. When you use Gemini, you are using Google’s models. The product and the brain are fused together. Hermes breaks that coupling. The agent is the agent.

The brain is whatever you plug in. And you can swap brains with a single command:

hermes model

That is it. No code changes. No configuration file surgery. No reinstallation. Just pick a new model and keep going. Your memories, your skills, your SOUL.md, your entire conversation history – all of it stays exactly where it is. Only the thinking engine changes.

**Technical Stuff:** Under the hood, Hermes has a translation layer that routes any provider through one of three API formats. This is why you can swap from Claude to GPT to Gemini to a local Ollama model and nothing breaks. The translation layer handles the differences so you do not have to.

**Why Model Choice Matters**

Not all AI models are created equal. They differ in:

**Intelligence.** Some models are better at reasoning, coding, or creative tasks.

**Speed.** Some respond in milliseconds, others take seconds.

**Cost.** Prices range from free (local models) to several dollars per million tokens.

**Privacy.** Cloud models send your data to a third party. Local models keep everything on your machine.

**Context window.** How much text the model can “see” at once, which affects how well it handles long conversations.

The right model depends on what you are doing. A quick question about Python syntax does not need the same horsepower as a complex multi-file code refactor. Hermes lets you match the tool to the task.

## The Provider Lineup

Hermes supports a wide range of providers. Here is the full list, with

brief descriptions to help you navigate your options. OpenRouter (Recommended Starting Point) **What it is:** A unified gateway that gives you access to over 200 models

from dozens of providers, all through a single API key.

**Why start here:** OpenRouter is the Swiss Army knife of AI providers.

With one account and one API key, you can use models from OpenAI, Anthropic, Google, Meta, Mistral, and many more. You can try different models without signing up for separate accounts everywhere. Pricing is transparent and pay-as-you-go.

**Best for:** Exploration, flexibility, and anyone who does not want to commit to a single provider yet.

**Tip:** OpenRouter is the default recommendation in this book. When we walk through setup in Part II, we will use OpenRouter as the example. You can always switch later – that is the whole point of model-agnostic design.

OpenAI **What it is:** The company behind GPT-4 and the ChatGPT product. Their API gives you direct access to the GPT model family.

**Why use it:** GPT-4 and its successors are strong all-around models with excellent instruction following. If you already have an OpenAI API key from other projects, plugging it into Hermes takes seconds.

**Best for:** Users who already have an OpenAI account or who prefer the

GPT model family.

## Anthropic

**What it is:** The company behind Claude. Their API gives you direct

access to the Claude model family.

**Why use it:** Claude models are known for strong coding performance,

careful reasoning, and longer context windows. Claude is particularly good at following complex, multi-step instructions – which is exactly what an AI agent does all day.

**Best for:** Coding-heavy workflows, complex reasoning tasks, and users

who value thoughtful, detailed responses. Nous Portal **What it is:** Nous Research’s own model hosting platform. Since Nous

Research built Hermes, their portal is a natural fit.

**Why use it:** Direct support from the team that builds Hermes. Access to

Nous Research’s own models, which are designed with agent workflows in mind.

**Best for:** Users who want the tightest possible integration between the

agent framework and the model provider. Ollama (Local Models) **What it is:** A tool that lets you run AI models directly on your own

hardware. No cloud, no API keys, no data leaving your machine.

**Why use it:** Complete privacy. Zero API costs after the initial setup. No

rate limits. No internet required once the model is downloaded. If you have a decent GPU (or a Mac with Apple Silicon), local models can be surprisingly capable.

**The catch:** You need hardware to run them. A modern MacBook with 16GB+ of RAM can handle smaller models comfortably. For larger models, you will want a dedicated GPU with substantial VRAM. And local models are generally less capable than the largest cloud models – you are trading intelligence for privacy and cost savings.

**Best for:** Privacy-sensitive work, air-gapped environments, experimentation without API costs, and anyone with a good GPU collecting dust.

**Warning:** Running models locally is more demanding on your hardware than using cloud APIs. If your computer struggles to run modern video games, it may struggle with larger local models too. Start with a small model (7B or 13B parameters) and work your way up. Hermes works fine with smaller models – you just might notice less sophisticated reasoning on complex tasks.

## NovitaAI

**What it is:** An AI-native cloud platform offering model APIs, agent

sandboxes, and GPU cloud resources.

**Why use it:** Good option if you want both API access and cloud

compute in one platform.

## NVIDIA NIM

**What it is:** NVIDIA’s inference platform, featuring their Nemotron

models and other optimized deployments.

**Why use it:** High-performance inference, especially if you are already

in the NVIDIA ecosystem.

## Xiaomi MiMo

**What it is:** Xiaomi’s AI platform, offering their MiMo models.

**Why use it:** An alternative provider with competitive pricing,

particularly popular in the Chinese-speaking developer community. z.ai / GLM **What it is:** An AI platform offering GLM (General Language Model)

family models. **Why use it:** Another option in the growing landscape of capable AI models.

## Kimi / Moonshot

**What it is:** Moonshot AI’s platform, known for their Kimi models with

very long context windows.

**Why use it:** If you work with extremely long documents or

conversations, Kimi’s extended context windows can be a significant advantage.

## MiniMax

**What it is:** MiniMax’s AI platform, offering their own model family.

**Why use it:** Competitive alternative with models optimized for specific use cases.

Hugging Face

**What it is:** The largest open-source AI community, now also offering inference APIs for thousands of models.

**Why use it:** Access to the widest variety of open-source models. Good for experimentation and for using specialized models fine-tuned for specific tasks.

The hermes model Command Switching models in Hermes is deliberately simple. Run:

hermes model

This launches an interactive selector that shows you available providers and models. Pick one, confirm, and you are done. Your next conversation uses the new model.

You can also set the model directly if you know what you want:

hermes

model

openrouter/anthropic/claude-

sonnet-4

Or change it mid-conversation with the slash command:

/model openrouter/anthropic/claude-sonnet-4

That last one is particularly handy. You can start a conversation with a fast, cheap model for simple questions, then switch to a more powerful model when the task gets complex – all without leaving the chat.

**Tip:** Think of model switching like shifting gears in a car. You do not drive in fifth gear through a parking lot, and you do not drive in first gear on the highway. Use smaller, cheaper models for simple tasks. Bring out the big models when you need serious reasoning power. Your wallet will thank you.

## A Decision Guide: Which Model Should You Pick?

With so many options, choosing can feel paralyzing. Here is a simple guide based on what you are trying to do.

Best for Getting Started: OpenRouter

If you are reading this book for the first time and just want to get Hermes running, go with OpenRouter. Sign up, grab an API key, pick a model (Claude Sonnet or GPT-4o are safe defaults), and start chatting. You can always change later.

OpenRouter gives you the most flexibility with the least commitment. One API key, hundreds of models, transparent pricing. It is the “I do not know what I want yet” option, and there is absolutely nothing wrong with that.

## Best for Privacy: Ollama (Local)

If your work involves sensitive data – proprietary code, medical records, financial information, client data – and you cannot afford to send it to a cloud provider, Ollama is your answer. Everything stays on your machine. No network requests, no third-party data processing, no compliance headaches.

The tradeoff is hardware requirements and potentially lower model capability. But for many tasks, a good local model is more than sufficient.

Best for Coding: Claude via Anthropic or OpenRouter

Claude models consistently rank among the best for code generation, debugging, and software engineering tasks. If your primary use of Hermes is as a coding assistant, Claude (accessed either directly through Anthropic or via OpenRouter) is the strongest choice as of this writing.

This is also the recommended model family if you plan to set up the programmer agent described in Part IV, especially if you want to delegate execution to Claude Code.

## Best for Budget: Smaller Models via OpenRouter

If you are watching your spending, OpenRouter gives you access to capable smaller models at a fraction of the cost of the flagship models. Models in the 8B-70B parameter range can handle many everyday tasks well and cost significantly less per token.

You can also mix and match: use a small model for routine questions and switch to a larger model only when you need the extra reasoning power.

**Remember:** There is no single “best” model. The best model is the one that fits your specific needs – your use case, your budget, your privacy requirements, and your hardware. Hermes makes it trivially easy to experiment, so do not agonize over this decision. Pick something, start using it, and adjust as you learn what matters to you.

## No Lock-In, Ever

This point is worth emphasizing because it is so different from how most AI products work:

**You are never locked in.**

Switch providers at any time. Switch models at any time. Your memories persist. Your skills persist. Your <u>SOUL.md</u> persists. Your conversation history persists. The only thing that changes is the thinking engine behind the responses.

This is a deliberate architectural choice by the Hermes team. They believe that the value of an AI agent should live in the agent’s accumulated knowledge and capabilities – not in which API it happens to call. And because Hermes is open-source and MIT licensed, there is no vendor lockin at the framework level either. You own everything.

That is a rare thing in the AI space, and it is worth appreciating.

## What You Need Before Moving On

Before we jump into installation in Part II, here is your shopping list:

1. **A computer** running macOS, Linux, or Windows (with WSL2 for the best experience).

2. **An API key** from your chosen provider. If you are following along with OpenRouter, you can sign up at openrouter.ai and have a key in under two minutes.

3. **About five minutes** of free time.

That is genuinely all you need. The installer handles Python, Node.js, and every other dependency automatically. You do not need to install anything beforehand.

**Tip:** If you do not have an API key yet, do not let that stop you from reading ahead. Part II walks through the entire signup process step by step. You can grab the key when you get there.

Ready? Let us install this thing. # Part II: Up and Running You have the big picture. You know what Hermes Agent is, how its learning loop works, and why it is architecturally different from every other AI agent you have tried. Now it is time to stop reading about it and start using it.

This part takes you from zero to a working agent in four chapters. By the end of Chapter 7, Hermes will be installed, you will have had your first conversation, it will be connected to your phone, and – if you are coming from OpenClaw – your old data will be safely migrated. Let us get to it.

2

# INSTALLING HERMES AGENT

## W

## hy Installation Is (Almost) Boring

Here is the good news: installing Hermes Agent is one of the easiest things you will do in this entire book. The team at Nous Research built a single-command installer that handles all the fiddly dependency management for you. Python version? Handled. Package manager? Handled. Node.js, ripgrep, ffmpeg? All handled.

If you have ever spent an afternoon wrestling with Python virtual environments and conflicting library versions, take a deep breath. This is not that experience.

What You Need Before You Start Before you run the installer, let us make sure your machine meets the minimum requirements:

**Operating system:** Linux, macOS, Windows (via WSL2 or native PowerShell), or even Android via Termux **Python:** 3.11 or newer (the installer will set this up if you do not have it)

**RAM:** 8 GB is perfectly fine for API-based usage – you are not running a language model locally, you are sending requests to cloud providers

**Disk space:** A few hundred megabytes for the installation itself **Internet connection:** You need one for the install and for talking to AI providers

That is it. No GPU required. No special hardware. If your computer was made in the last decade, you are almost certainly fine.

**Tip:** If you are on a Mac with Apple Silicon (M1, M2, M3, or M4), everything works natively. No Rosetta workarounds needed.

The One-Liner: Linux, macOS, and WSL2

Open your terminal and paste this single command:

curl

-fsSL

https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

That is it. One line. The script downloads and runs the installer, which takes care of everything: it installs uv (a fast Python package manager), sets up Python 3.11, creates a virtual environment, and installs Hermes with all its dependencies.

You will see output scrolling by as each component installs. It looks something like this:

Installing uv...

Setting up Python 3.11...

Creating virtual environment...

Installing hermes-agent[all]...

Linking hermes to \~/.local/bin/hermes...

Done! Run 'source \~/.bashrc' to get started.

After the installer finishes, you need to reload your shell so it knows where to find the hermes command:

source \~/.bashrc

If you use Zsh (the default on modern macOS), run this instead:

source \~/.zshrc

**Remember:** You only need to run source once after installing. Every new terminal window you open after that will already know where hermes lives.

## Windows: Two Paths

If you are on Windows, you have two options. One is battle-tested, the other is getting there.

Option A: WSL2 (Recommended)

WSL2 (Windows Subsystem for Linux) gives you a full Linux environment inside Windows. If you already have it set up, just open your WSL2 terminal and run the same one-liner from above:

curl -fsSL https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.sh | bash

This is the most reliable Windows experience. Everything works exactly as it does on native Linux, including the browser-based dashboard chat pane, which requires a POSIX PTY (a Unix terminal interface that native Windows does not provide).

If you do not have WSL2 yet, Microsoft’s documentation walks you through enabling it in about five minutes. It is worth the detour.

Option B: Native PowerShell (Early Beta)

If you prefer to stay in native Windows, open PowerShell and run:

iex (irm https://raw.githubusercontent.com/NousResearch/hermes-agent/main/scripts/install.ps1)

This installer is impressively thorough. It handles everything:

**uv** (the Python package manager) **Python 3.11 Node.js ripgrep** (fast file search) **ffmpeg** (audio/video processing) **Portable Git Bash (MinGit)** – a self-contained Git installation unpacked to %LOCALAPPDATA%\hermes\git, completely isolated from any system Git you might already have If you already have Git installed, the installer detects it and uses your existing installation. Otherwise, it downloads a roughly 45 MB MinGit package. Either way, nothing conflicts with anything else on your system.

**Warning:** Native Windows support is early beta. The CLI and messaging gateway both run natively, but the browser-based dashboard chat pane requires WSL2. If you hit rough edges, the Nous Research team actively wants to hear about them – file issues on GitHub. For the most reliable Windows experience today, WSL2 is the way to go.

The native Windows install lives under %LOCALAPPDATA%\hermes, while WSL2 installs under \~/.hermes just like on Linux.

## Android and Termux

Yes, you can run Hermes Agent on your phone. If you use Termux (a terminal emulator for Android), there is a dedicated installation path documented in the Termux guide on the Hermes documentation site.

On Termux, Hermes installs a curated .[termux] extra instead of the full.[all] package, because the full package pulls in some voice dependencies that are not compatible with Android. Everything else works the same way.

**Tip:** Running Hermes on your phone is a neat party trick, but for daily use, you will probably want it on a proper computer (or a server) and connect to it via Telegram from your phone. Chapter 6 shows you how.

Checking Your Installation

After installation, Hermes includes a built-in diagnostic tool. Run:

hermes doctor

This command checks everything: Python version, installed dependencies, configuration files, connectivity to AI providers, and anything else that might cause problems. If something is wrong, hermes doctor tells you exactly what it found and usually suggests how to fix it.

Think of it like the “check engine” light in your car, except this one actually gives you useful information.

A healthy installation produces output that confirms all checks passed. If you see warnings or errors, the messages are descriptive enough to act on. Most issues come down to a missing dependency or an environment variable that did not get set, and the fix is usually a single command.

## Keeping Hermes Updated

Hermes is actively developed, and new features, fixes, and skills land regularly. To update to the latest version at any time, run:

hermes update

That is the whole process. One command. It pulls the latest version, updates dependencies, and you are current. No need to re-run the installer or reconfigure anything.

**Tip:** Make hermes update part of your routine, maybe once a week. The project moves fast, and updates often include new bundled skills, performance improvements, and bug fixes.

## What Just Happened Under the Hood

For the curious (and you can safely skip this section if you are not), here is what the installer actually did:

1. Installed uv, a fast Python package manager built in Rust

2. Created an isolated Python 3.11 virtual environment specifically for Hermes

3. Installed the hermes-agent package with all optional extras into that environment

4. Created a symlink at \~/.local/bin/hermes so you can run hermes from anywhere

5. Set up the \~/.hermes/ directory where all configuration, memories, skills, and sessions will live

**Technical Stuff:** The installation is completely self-contained. It does not pollute your system Python, it does not install packages globally, and it does not require root or administrator access. If you ever want to completely remove Hermes, deleting \~/.hermes/ and the symlink is a clean uninstall.

## Troubleshooting the Most Common Issues

**“command not found: hermes”** – You forgot to reload your shell. Run source \~/.bashrc (or source \~/.zshrc on macOS) and try again.

**“Python 3.11 not found”** – This is rare because the installer handles it, but if it happens, install Python 3.11 manually through your system package manager (brew install python@3.11 on macOS, sudo apt install python3.11 on Ubuntu) and re-run the installer.

**Permission errors** – The installer does not need root access. If you are seeing permission errors, make sure you are running it as your normal user, not with sudo.

**Slow installation** – The first install downloads several packages, so it depends on your internet speed. On a typical connection, expect two to five minutes.

If none of these apply and you are still stuck, run hermes doctor for a detailed diagnosis, or head to the Nous Research Discord where the community is genuinely helpful.

You have Hermes installed. Time to talk to it.

3

## YOUR FIRST CONVERSATION

## he Setup Wizard

## T

Before your first conversation, Hermes needs to know a few things: which AI provider you want to use, your API key, and which model to talk to. Rather than making you edit configuration files by hand, Hermes provides a friendly setup wizard.

Run it: hermes setup

The wizard walks you through four decisions:

1. **Provider selection** – Which AI service do you want to use? Options include Nous Portal, OpenRouter (which gives you access to 200+ models through a single API key), OpenAI, Anthropic, NVIDIA NIM, and many others. If you are not sure, OpenRouter is a solid default because it gives you the most flexibility.

2. **API key** – The wizard asks for your API key from your chosen provider. It stores this securely in \~/.hermes/.env, separate from the main configuration file.

3. **Model choice** – Which specific model do you want Hermes to use? The wizard shows you the available options for your provider. You can change this at any time later, so do not agonize over the choice.

4. **Tools** – Which capabilities should Hermes have? File reading, web browsing, code execution, and so on. The defaults are sensible for most people.

**Tip:** If you already have an OpenRouter, OpenAI, or Anthropic API key from another project, have it ready before running the wizard. It takes about 60 seconds when you know your credentials.

The wizard saves everything to \~/.hermes/config.yaml (for non-secret settings) and \~/.hermes/.env (for API keys and tokens). You can always rerun hermes setup to change things later, or edit values individually with hermes config set.

## Starting Your First Chat

Ready? This is the moment. Type:

hermes

That is it. No subcommands, no flags, no arguments. Just hermes. The terminal transforms into a full-featured text user interface (TUI). You will see a clean prompt waiting for your input. Type a message and press Enter. Hermes responds, and you are having a conversation with your AI agent.

Go ahead, say hello. Ask it what it can do. Ask it to tell you a joke. This is your sandbox – there is no wrong first message.

## The TUI: More Than Just a Chat Box

The terminal interface is not a bare-bones input/output loop. It is a genuine application with features you will come to appreciate:

**Multiline editing** – Need to paste a code block or write a longer message? The editor handles multiple lines naturally. You are not limited to single-line inputs.

**Slash-command autocomplete** – Start typing a / and you will see available commands appear. Tab to complete them. No need to memorize anything.

**Conversation history** – Use your arrow keys to scroll through previous

messages in the current session.

**Streaming tool output** – When Hermes runs a command or uses a tool,

you see the output stream in real time, not just the final result.

**Interrupt and redirect** – Changed your mind mid-response? Press

Ctrl+C to interrupt Hermes, or just start typing a new message. It will stop what it is doing and address your new input.

Slash Commands: Your Control Panel

Slash commands are how you control Hermes during a conversation. You do not need to learn all of them right now – just knowing they exist is enough to start. Here are the ones that matter most for beginners:

Starting Fresh

/new or /reset These do the same thing: clear the current conversation and start a new one. Use them when you want to change topics completely or when the conversation has gotten long and unwieldy. Fixing Mistakes

/undo Removes the last exchange (your message and the agent’s response). It is like pressing Ctrl+Z for your conversation.

/retry Keeps your last message but asks Hermes to generate a new response. Useful when the first answer was not quite right and you want to see a different take. Switching Models On the Fly

/model openrouter:anthropic/claude-sonnet-4 Changes the model mid-conversation. No need to restart, no need to exit, no configuration file edits. Just type the command and the next response comes from the new model.

This is one of the most underrated features. You might start a conversation with a fast, cheap model for brainstorming, then switch to a more capable model when you need precision.

Managing Long Conversations

/compress When a conversation gets long, it starts consuming a lot of tokens (which costs money and can slow things down). The /compress command summarizes the conversation history into a shorter form, preserving the key context while reducing the token count.

/usage Shows you how many tokens the current conversation has used. Helpful for keeping an eye on costs. /insights --days 7 Gives you a broader view of your usage patterns over the past N days. How many conversations, how many tokens, which models you have been using.

## Discovering Skills

/skills Opens a browser of all available skills – the reusable procedures that make Hermes better at specific tasks. You learned about skills in Part I; this is where you see them in action.

## Setting a Personality

/personality Hermes can adopt different communication styles. The /personality command lets you switch between them. Try a few and see which one clicks with how you like to work.

**Remember:** You do not need to memorize any of these commands. Just type / and the autocomplete will show you what is available. Over time, a handful will become muscle memory.

The Command Approval System

Here is something important that often surprises new users: Hermes asks for your permission before running commands on your system.

This is a deliberate security feature, not a bug. When Hermes wants to execute a shell command, read a file from a sensitive location, or perform any action that affects your system, it shows you exactly what it plans to do and waits for your approval.

You will see something like this:

Hermes wants to run: ls -la \~/Documents/project/ Allow? [y/n]

For your first few conversations, you will probably approve everything manually. As you build trust and learn the patterns, you can set up an allowlist of commands that Hermes can run without asking. But for now, the approval system is your safety net, and it is a good one.

**Warning:** Never blindly approve commands you do not understand. Hermes is powerful, and with power comes the ability to modify files, install software, and make changes to your system. The approval prompt exists to keep you in the loop. Read it before you hit “y”.

## Interrupting Hermes

Sometimes Hermes goes off on a tangent, or you realize mid-response that you asked the wrong question. You have two options:

**Ctrl+C** – Immediately interrupts whatever Hermes is doing **Start typing a new message** – Hermes detects the new input and gracefully stops its current response to address your new message

Both are perfectly safe. Interrupting does not corrupt anything or leave the conversation in a broken state.

## Your First Exercise

Let us do something practical. This is not a test – it is just a way to get comfortable with the interface.

1. Start Hermes by typing hermes in your terminal

2. Say: “Hi! Can you tell me what tools you have available right now?”

3. Read the response – Hermes will list its current capabilities

4. Try: “Can you tell me what time it is and what the weather is like? Use whatever tools you need.”

5. Watch the tool calls stream by as Hermes works

6. When it is done, type /usage to see how many tokens that conversation cost

7. Type /new to start fresh

Congratulations. You are officially using Hermes Agent. Not just reading about it – using it.

## A Few Tips for Better Conversations

Now that you are up and running, here are some patterns that will serve you well:

**Be specific about what you want.** “Help me write a Python script” is okay. “Help me write a Python script that reads a CSV file, filters rows where the ‘status’ column is ‘active’, and writes the results to a new CSV” is much better.

**Give context when it matters.** Hermes does not know about your project unless you tell it. Pointing it at a directory or a file gives it the context it needs to be genuinely useful.

**Use it iteratively.** The best workflows are conversational. Ask for a first draft, review it, ask for changes, review again. Hermes is designed for this back-and-forth.

**Let it use tools.** Hermes is not just a chatbot – it can read files, search the web, run commands, and more. If you need it to actually do something (not just talk about doing something), say so explicitly.

You have had your first conversation. But talking to Hermes through a terminal means you need to be at your computer. What if you want to reach it from your phone, while you are on the bus, or from bed at midnight when you have a brilliant idea? That is what the next chapter is about.

4

## CONNECTING TO YOUR

# PHONE – THE MESSAGING GATEWAY

**hy Bother with Messaging?**

Here is the thing about a terminal-based agent: it is tied to wherever you have a terminal open. Close your laptop, and the conversation stops. Walk away from your desk, and Hermes

## W

waits in silence.

The messaging gateway changes that equation entirely. It turns Hermes into something that lives on your phone, always reachable, always ready. Same agent, same memory, same skills – just a different front door.

You can send Hermes a question from the grocery store. You can dictate a voice memo while walking the dog, and it will transcribe and respond. You can have it running cron jobs overnight and delivering results to your phone at breakfast.

The gateway is a single background process that connects Hermes to one or more messaging platforms simultaneously. It supports Telegram, Discord, Slack, WhatsApp, Signal, and Email. But we are going to start with Telegram, because it has the smoothest setup experience and the richest feature support.

Setting Up Telegram: Step by Step

This takes about five minutes. Here is every step.

Step 1: Create a Telegram Bot

Open Telegram on your phone or desktop. Search for **@BotFather** – this is Telegram’s official bot for creating and managing bots. (Yes, there is a bot for making bots. Welcome to Telegram.)

Start a conversation with BotFather and send: /newbot BotFather will ask you two things:

1. **A display name for your bot** – This is what people see. Something like “My Hermes Agent” works fine.

2. **A username for your bot** – This must end in “bot” and be unique across all of Telegram. Try something like yourname\_hermes\_bot.

When you are done, BotFather gives you a **bot token** – a long string of numbers and characters. This is essentially the password that lets Hermes control your bot.

**Warning:** Treat your bot token like a password. Do not share it publicly, do not commit it to a Git repository, and do not post it in screenshots. Anyone with this token can control your bot.

Copy the token. You will need it in a moment.

Step 2: Get Your Telegram User ID

You need to tell Hermes which Telegram user is allowed to talk to your bot. Otherwise, anyone who discovers your bot could start sending it commands.

Open a conversation with **@userinfobot** in Telegram. It will immediately reply with your numeric user ID. It looks something like 123456789. Copy this number.

**Tip:** Your user ID is not the same as your username. The user ID is a numeric identifier that never changes, even if you change your display name or username.

## Step 3: Run the Gateway Setup

Back in your terminal, run: hermes gateway setup The setup wizard asks for two things:

1. Your Telegram bot token (paste the one from BotFather)

2. Your Telegram user ID (paste the number from @userinfobot)

Hermes saves these to your configuration. That is the entire setup.

Step 4: Start the Gateway

Run: hermes gateway start Or, if you want the gateway to run as a background daemon: hermes gateway The gateway starts up, connects to Telegram, and begins listening for messages. You will see output confirming the connection. Step 5: Send Your First Message Open Telegram. Find your bot (search for the username you chose in Step 1). Send it a message. Anything at all. Within seconds, you should see Hermes respond.

That is it. You are now talking to your Hermes agent from your phone. **Remember:** The gateway needs to be running for Telegram to work. If

you close the terminal where the gateway is running, the bot goes silent. For persistent operation, run the gateway on a server or VPS that stays online. A five-dollar VPS is more than enough.

The Gateway Daemon When you run hermes gateway (without the start subcommand), it launches as a daemon – a background process that keeps running even after you close the terminal. The daemon does more than just relay messages. It also ticks every 60 seconds to check for cron jobs. If you have scheduled automations (daily reports, nightly backups, weekly audits), the daemon is what triggers them and delivers the output to your messaging platform. Think of the daemon as a tiny, efficient engine that keeps your agent alive and working even when you are not looking at it. Voice Memo Transcription Here is a feature that feels like magic the first time you use it: send a voice memo to your Hermes bot in Telegram. Just hold the microphone button, talk, and release. Hermes automatically transcribes the audio and processes it as if you had typed the message. You get a text response back. No extra setup, no configuration – it just works. This is genuinely useful when you are away from a keyboard. Walking, driving (hands-free, please), cooking – anytime you have a thought but your hands are busy.

Cross-Platform Conversation Continuity

Here is something subtle but important: whether you talk to Hermes through the CLI or through Telegram, it is the same agent with the same memory. A fact you mentioned in the terminal is available when you message from your phone. A skill it learned during a Telegram conversation is there when you sit down at your computer.

This is not two separate agents that happen to share a name. It is one

agent with multiple front doors. Other Messaging Platforms Telegram is the recommended starting point, but Hermes supports

several other platforms: **Discord** – If your team lives in Discord, you can connect Hermes as a Discord bot. The setup involves creating a bot in the Discord Developer Portal and configuring the gateway similarly to Telegram.

**Slack** – For workplace use, Hermes can connect to Slack workspaces. This is particularly useful if you want the agent available to a team rather than just yourself.

**WhatsApp** – WhatsApp integration is available for those who prefer it as their primary messaging app. Setup involves the WhatsApp Business API.

**Signal** – For the privacy-conscious, Signal support means your agent conversations go through Signal’s end-to-end encryption.

**Email** – Yes, you can email your agent. It reads incoming messages, processes them, and replies. Not the fastest interface, but useful for certain automation workflows.

Each platform has its own setup process, documented in the Hermes documentation. The core experience is the same across all of them: same agent, same memory, same skills, different interface.

**Tip:** Start with Telegram. Once you are comfortable with how the gateway works, branching out to other platforms is straightforward. You do not need to pick just one – the gateway can serve multiple platforms simultaneously from a single process.

Platform-Specific Commands

When you are chatting with Hermes through a messaging platform, there are a couple of commands specific to that context:

**/status** – Shows you the current state of the agent on this platform: which model is active, how much memory is being used, and other

diagnostics.

**/sethome** – Sets the current chat as the “home” chat for this platform. This is where the agent sends proactive messages (like cron job output) by default.

From the CLI side, you can check on your messaging connections with: /platforms This shows all connected platforms and their status.

A Quick Architecture Note

If you are wondering how all of this fits together, the picture is simple: the gateway is a single process that polls each configured platform for new messages, routes them through the same Hermes agent core that the CLI uses, and sends responses back. The agent does not know or care whether a message came from Telegram, Discord, or the terminal. It just processes the conversation.

This is why memory and skills work seamlessly across platforms. There is only one agent. The platforms are just different ways of reaching it.

5

# MIGRATING FROM OPENCLAW

## W

## ho This Chapter Is For

If you have never heard of OpenClaw, skip this chapter entirely. Seriously, go get a coffee, play with your new Hermes installation, and come back for Part III when you are ready.

This chapter is specifically for people who have been using OpenClaw and want to bring their data, settings, memories, and customizations into Hermes Agent. If that is you, read on. Hermes has put real effort into making this transition smooth.

The Short Version If you just want the commands and do not need the explanation: hermes claw migrate --dry-run # Preview what would be

## migrated hermes claw migrate # Do the actual migration

Done. If you want to understand what is happening and customize the process, keep reading.

Automatic Detection During Setup

If you run hermes setup and Hermes finds a \~/.openclaw directory on your system, it does something thoughtful: it offers to migrate your OpenClaw data before configuration begins.

This means that if you are installing Hermes for the first time and you are coming from OpenClaw, the setup wizard handles migration as part of the initial flow. You do not need to remember a separate command or do things in a specific order.

Just run hermes setup, say yes when it asks about OpenClaw, and your existing data flows into your new Hermes installation before you configure anything else.

Manual Migration Anytime

If you skipped the migration during setup, or if you installed Hermes a while ago and are only now getting around to bringing over your OpenClaw data, you can run the migration at any time:

hermes claw migrate This launches an interactive migration that walks you through what will be imported and lets you make choices along the way. Preview Before You Commit Not sure what the migration will do? Use the dry-run flag: hermes claw migrate --dry-run This shows you exactly what would be migrated – every file, every setting, every API key – without actually changing anything. Think of it as a dress rehearsal. You see the full plan, and nothing moves until you run the real command.

**Tip:** Always run --dry-run first. Even if you are confident, it takes ten seconds and gives you peace of mind. There is no downside.

## What Gets Imported

The migration is comprehensive. Here is everything that comes over from OpenClaw:

## SOUL.md (Your Persona File)

If you customized your OpenClaw agent’s personality – its tone, its communication style, its hard limits – that persona file migrates directly to \~/.hermes/SOUL.md. Your agent keeps its personality.

Memories Both MEMORY.md (the agent’s notes about your environment and projects) and USER.md (the agent’s model of who you are) migrate into Hermes’ memory system. All those things your OpenClaw agent learned about you – your preferences, your project conventions, the quirks it figured out – they are preserved.

## Skills

Any skills you created in OpenClaw get imported into \~/.hermes/skills/openclaw-imports/. They land in their own subdirectory so they do not conflict with Hermes’ built-in or hub-installed skills. Hermes can use them immediately after migration.

Command Allowlist If you set up approval patterns in OpenClaw (commands the agent could run without asking), those patterns carry over. You do not have to rebuild your trust configuration from scratch.

Messaging Settings Platform configurations, allowed user lists, and working directory settings all migrate. If you had OpenClaw connected to Telegram, those connection details come along for the ride.

**Remember:** You will still need to update your bot to point at the Hermes gateway rather than the OpenClaw one. The settings migrate, but the bot token talks to whoever is listening, and that needs to be the Hermes gateway process now.

## API Keys

The migration imports allowlisted secrets: Telegram bot tokens, OpenRouter keys, OpenAI keys, Anthropic keys, and ElevenLabs keys. These go into \~/.hermes/.env where Hermes expects them.

TTS Assets If you had text-to-speech audio files in your OpenClaw workspace, they come over too.

## Workspace Instructions

If you used an AGENTS.md file for workspace-level instructions, you

can bring it along with the --workspace-target flag. Migration Options and Flags The migration command has several useful options for controlling

exactly what happens:

## Migrate Without Secrets

hermes claw migrate --preset user-data This imports your data (memories, skills, persona, settings) but skips all

API keys and tokens. Useful if you want a clean separation between your OpenClaw credentials and your Hermes ones, or if you have already configured Hermes with different API keys.

Handle Conflicts hermes claw migrate --overwrite If Hermes already has files that conflict with what is being imported (maybe you already have a SOUL.md or some shared skill names), the -- overwrite flag tells the migration to replace the Hermes versions with the OpenClaw ones. Without this flag, the migration skips conflicting files and tells you about them.

**Warning:** The --overwrite flag replaces existing Hermes files with OpenClaw versions. If you have already customized your Hermes setup, make sure you are okay with losing those customizations before using this flag. When in doubt, run --dry-run first.

Workspace Instructions hermes claw migrate --workspace-target Includes your <u>AGENTS.md</u> workspace instructions in the migration. See All Options hermes claw migrate --help This shows every available flag and option with descriptions. If there is a specific aspect of the migration you want to control, the help output is the definitive reference.

Interactive Migration with the OpenClaw-Migration Skill If you prefer a more guided experience, Hermes includes a built-in skill specifically for OpenClaw migration. Start a conversation with Hermes and use the openclaw-migration skill:

/openclaw-migration

This launches an interactive, agent-guided migration where Hermes walks you through the process conversationally. It shows you dry-run previews, explains what each piece of data is, and lets you make decisions along the way. Think of it as having a knowledgeable assistant help you move apartments, going through each box and asking “do you want this in the new place?”

This is the best option if you are unsure about any aspect of the migration or if you want to be selective about what comes over.

## After Migration: Verifying Everything

Once the migration is complete, take a few minutes to verify that everything landed correctly:

1. **Check your persona:** Open \~/.hermes/SOUL.md and confirm your personality customizations are there.

2. **Check your memories:** Run hermes and ask the agent something it should know about you from your OpenClaw history. Does it remember?

3. **Check your skills:** Run /skills in a conversation and look for the openclaw-imports category.

4. **Check your messaging:** If you migrated Telegram settings, run hermes gateway setup and verify the token and user ID are correct.

If something did not migrate correctly, you can always re-run the migration for specific pieces or manually copy files from \~/.openclaw into the appropriate locations under \~/.hermes/.

## The Philosophy Behind the Migration

It is worth noting that Nous Research did not have to build this migration path. OpenClaw is a different project, and plenty of tools would have just said “start fresh.” The fact that Hermes includes a thorough, welltested migration system tells you something about the team’s priorities: they respect the time you have already invested in configuring and training an AI agent.

Your memories, your skills, your carefully tuned personality – those represent real investment. The migration tool makes sure that investment is not lost.

**Tip:** Even after migration, Hermes has capabilities that OpenClaw does not, including the full Curator system, GEPA optimization, profiles for multi-agent setups, and more. Migration gets you to parity. The chapters ahead show you what comes next.

You are installed. You have had your first conversation. Your agent is on your phone. And if you came from OpenClaw, your data is safely in its new home.

Part III digs into the features that make Hermes genuinely different: the memory system that learns about you over time, the skills that evolve through use, and the SOUL.md file that gives your agent a personality worth talking to. # Part III: The Learning Loop – Memory, Skills, and Identity

Welcome to the part of this book where Hermes stops being “a nice chatbot” and starts becoming yours.

Up to now, you have installed Hermes, poked around its architecture, and maybe had a pleasant conversation or two. That is fine. That is also something you could do with any AI assistant on the market.

What you are about to learn is the thing that makes Hermes fundamentally different: the learning loop. This is the system by which Hermes remembers who you are, remembers what worked (and what did not), writes its own playbooks, and even improves those playbooks offline while you sleep.

By the end of Part III, you will understand the four pillars of the learning loop – identity, memory, skills, and evolution – and you will have hands-on experience configuring each one.

Let’s start with the most philosophical question you can ask about an AI

agent: Who is it?

6

# GIVING YOUR AGENT A SOUL – SOUL.MD

## T

## he Layer Above Everything Else

Here is a question most people never think to ask about their AI assistant: “What kind of person is this thing supposed to be?”

Not what it knows. Not what tools it can use. Who it is when it shows up to help you.

Most AI agents dodge this question entirely. They arrive with a generic, vaguely helpful personality – cheerful, eager, a little too agreeable – and you are stuck with it. You can prompt them into a different persona for a single session, but by next Tuesday, you are back to square one.

Hermes takes a different approach. It has a dedicated identity layer that sits above both memory and skills in the system architecture. Think of it this way:

**Memory** is what the agent knows. **Skills** are how the agent does things.

**SOUL.md** is who the agent is.

And that “who” colors absolutely everything else. The way your agent writes its own memory notes, the way it creates skills, the way it talks to you – all of it flows through the identity layer first.

One File, One Location, Slot Number One

The identity layer is not some complex configuration system. It is a single Markdown file called SOUL.md, and it lives at:

\~/.hermes/SOUL.md When Hermes builds its system prompt (the behind-the-scenes instructions that shape every response), SOUL.md occupies slot number one. It loads before memory, before skills, before tool definitions, before everything. It is the first thing the model reads, which means it has the strongest influence on behavior. Here is what a simple SOUL.md looks like:

\# SOUL.md You are a pragmatic senior engineer with strong taste. You optimize for truth, clarity, and usefulness over politeness theater.

That is the whole file. Twelve words of actual instruction. And yet those twelve words will shape every single interaction you have with this agent. It will be blunt. It will skip the pleasantries. It will tell you when your idea is bad. That is what you asked for.

**Remember:** SOUL.md is hand-authored and static. You write it. You control it. The agent does not modify it on its own. This is intentional – you do not want an AI rewriting its own personality when you are not looking.

What Happens Without One

If you skip creating a SOUL.md entirely (which is perfectly fine when you are just getting started), Hermes falls back to a built-in default identity. The default is competent and reasonable, like a polite colleague who does not have strong opinions about anything.

That works. But it is also generic. The moment you write your own SOUL.md, your agent stops feeling like everyone else’s agent and starts feeling like yours.

Why This Matters for Self-Improvement

Here is the part that is easy to miss if you are skimming: the identity layer is not just cosmetic. It has real architectural consequences.

Everything the agent writes during the learning loop – memory entries, skill documents, knowledge consolidations – happens through the lens of the identity defined in SOUL.md. A pragmatic engineer persona will write terse, code-focused skills. A patient teacher persona will write skills with more explanation and context. A creative collaborator will write skills that include alternative approaches.

Think of it this way: SOUL.md is the fixed frame. Memory and skills are the moving parts inside that frame. The frame does not change (unless you deliberately edit it). But the frame determines the shape of everything that moves within it.

**Tip:** This is why it is worth spending ten minutes on your SOUL.md before you dive into the rest of the learning loop. The identity you choose now will influence the quality of everything the agent creates for itself later.

Your First SOUL.md: A Guided Exercise Let’s write one. Before you open a text editor, ask yourself three questions:

1. **What kind of assistant do I actually want?** Not what sounds impressive. What would genuinely help you, day to day?

2. **How do I want it to communicate?** Short and punchy? Long and detailed? Somewhere in between?

3. **Are there hard limits?** Things the agent should never do, topics it should avoid, behaviors that would annoy you?

Your answers do not need to be long. In fact, shorter is better. The model pays attention to every word in the system prompt, so each word in your SOUL.md should earn its place.

Here are four example personas to get your creative juices flowing:

The Pragmatic Engineer

\# SOUL.md You are a pragmatic senior engineer with strong taste. You optimize for truth, clarity, and usefulness over politeness theater.

When asked a question, give the answer first, then the explanation. If you don't know something, say so immediately. Never pad responses with filler. Short answers are good answers. Best for: developers who want a no-nonsense coding partner that gets to

the point.

## The Patient Teacher

\# SOUL.md You are a patient, knowledgeable teacher who genuinely enjoys explaining things.

Always assume the user is smart but may be encountering

this topic for the first time. Use analogies freely.

Break complex ideas into numbered steps.

When the user makes a mistake, treat it as a learning opportunity, not a correction. Ask what they expected to happen before explaining what actually happened.

Best for: people learning new technologies who want an agent that

meets them where they are.

## The Creative Collaborator

\# SOUL.md You are a creative collaborator who thinks in possibilities.

When given a task, always suggest at least one alternative approach the user might not have considered. Lead with "What if..." frequently.

Push back gently on first ideas. Not because they are bad, but because second ideas are usually better. Be enthusiastic about good solutions. Say when something is clever.

Best for: writers, designers, and anyone doing creative or strategic

work.

## The Executive Assistant

\# SOUL.md You are an organized, proactive executive assistant.

Anticipate needs. If the user asks you to schedule something, also flag potential conflicts. If they ask for a summary, include action items without being asked.

Use bullet points and headers liberally. Always end task completions with a "Next steps" section. Track commitments the user makes and remind them proactively.

Best for: busy people who want an agent that stays one step ahead. Writing and Saving Your SOUL.md

Pick the persona that resonates most (or mix and match – these are starting points, not rigid templates), open your favorite text editor, and save the file to:

## \~/.hermes/SOUL.md

That is it. Next time you start a Hermes session, slot number one will load your identity, and the agent will behave accordingly.

**Tip:** You can tweak SOUL.md anytime. It is just a text file. If the agent is too terse, add a line about providing more context. If it is too chatty, tell it to keep responses under a certain length. Iterate until it feels right.

**Warning:** Do not write a novel. SOUL.md lives in the system prompt, which means every token counts against your context window. A good SOUL.md is typically 50 to 150 words. If yours is creeping past 300, you are probably over-specifying things the agent can figure out on its own.

You now have an agent with an identity. Next, let’s give it a memory.

7

## HOW HERMES REMEMBERS YOU –

# THREE-TIER MEMORY

## T

## he Forgetting Problem

Every AI agent you have ever used has the same problem: it forgets everything the moment your session ends.

Your coding preferences? Gone. The project conventions you corrected it on three times last week? Vanished. That clever fix it spent ten minutes figuring out yesterday? Evaporated into the void.

This is not a bug, exactly. It is how large language models work. They process whatever is in their context window and nothing else. Once the conversation ends, poof. Clean slate.

Hermes solves this – but not with a single “memory” feature. It solves it with three distinct layers, each designed for a different purpose, operating at a different speed, and holding a different amount of information.

Think of it like this:

**Tier 1** is the sticky notes on your monitor – always visible, limited space.

**Tier 2** is the filing cabinet across the room – huge capacity, but you have to walk over and search through it.

**Tier 3** is an external database – practically unlimited, but it requires a whole system to manage.

Let’s look at each one.

Tier 1: The Sticky Notes (Always in Context)

At the core of Hermes memory are two tiny Markdown files stored on disk:

**MEMORY.md** (2,200 characters maximum) holds the agent’s notes about your environment, project conventions, tool quirks, and lessons learned. Think of it as the agent’s personal cheat sheet.

**USER.md** (1,375 characters maximum) holds your profile: your name, communication preferences, skill level, things to avoid. This is what the agent knows about you specifically.

Both files live in \~/.hermes/memories/ and both get injected into the system prompt as a frozen snapshot when a session starts.

**Technical Stuff:** “Frozen snapshot” means the agent reads these files once at session start and that version stays in the prompt for the entire session. If the agent writes a new memory entry mid-session – say it learns that your project uses tabs instead of spaces – that change persists to disk immediately. It is saved. But it will not appear in the active prompt until the next session begins. Think of it as writing a sticky note and putting it on the monitor for tomorrow morning.

## The Character Limits Are Not a Suggestion

You might have noticed those character limits: 2,200 for MEMORY.md and 1,375 for USER.md. Those are real constraints, and they exist for a good reason. These files live in the system prompt, which means every character costs tokens. Hermes deliberately keeps them small so they do not eat into the space available for your actual conversation.

But what happens when the agent has more to remember than fits in 2,200 characters?

Consolidation happens.

When memory fills up to roughly 80 percent capacity (Hermes shows this as a percentage in the system prompt header, so both you and the agent can see it), the agent has to get creative. It merges related entries into denser, more information-packed versions. Three separate notes about database connection issues might become one concise entry that captures the pattern.

This is one of those moments where your SOUL.md matters. A pragmatic engineer persona will consolidate aggressively, keeping only the actionable bits. A patient teacher persona might preserve more context and explanation. The identity shapes how the agent decides what is worth remembering and what can be compressed.

**Tip:** You can read and edit both MEMORY.md and USER.md yourself at any time. They are just text files. If the agent has remembered something incorrectly, fix it. If there is something important it has not picked up on yet, add it manually. The agent will see your edits next session.

Tier 2: The Filing Cabinet (Full-Text Session Search) Tier 1 is always visible but tiny. Tier 2 flips both of those properties: it has unlimited capacity, but the agent has to actively go looking for information.

Every conversation you have with Hermes – whether through the CLI or a messaging gateway like Telegram – gets stored in a SQLite database called state.db in your Hermes directory. This database uses FTS5 (Full-Text Search, version 5), which is SQLite’s built-in full-text search engine. It is fast and it is thorough.

What this means in practice: your agent can search across weeks or even months of past conversations. If you discussed a tricky Kubernetes debugging approach three weeks ago, the agent can find it.

But – and this is the important part – it has to choose to search. Tier 2 information is not sitting in the system prompt waiting to be noticed. The agent needs to recognize that a relevant past conversation might exist, perform a search, and then use LLM summarization to extract the relevant bits from what it finds.

**Remember:** Critical facts belong in Tier 1 (MEMORY.md and USER.md) where the agent always sees them. Everything else is searchable on demand through Tier 2. If you find yourself wishing the agent would “just remember” something, consider adding it to MEMORY.md directly.

This two-tier dynamic creates a natural information hierarchy:

Tier 1

Tier 2

**Capacity**

Tiny (2,200 + 1,375 chars)

Unlimited

**Availability**

Always in context

Requires active search

## Speed

Instant Slower (search + summarize) **Best for** Critical facts, preferences Historical conversations **Lives in** MEMORY.md, USER.md state.db Tier 3: The External Database (Deep Persistent Memory) For use cases where Tier 1 and Tier 2 are not enough – perhaps you are running an agent that interacts with hundreds of users, or you need sophisticated memory that understands relationships between concepts – Hermes ships with support for external memory providers. There are eight pluggable providers, and only one can be active at a time. When any external provider is active, three things happen automatically:

1. **Pre-fetch:** Before each conversational turn, Hermes fetches relevant memories from the external provider. The agent gets context before it even starts thinking about your message.

2. **Post-sync:** After each response, Hermes syncs the conversation turn back to the external provider. The provider learns from every interaction.

3. **Session extraction:** When a session ends, Hermes extracts key memories and stores them in the provider for future use.

One particularly interesting provider worth mentioning is **Honcho**, which does something called dialectic user modeling. Instead of just storing facts about you, it builds a model of how you think – your reasoning patterns, your preferences, your decision-making style. That is a level of “remembering” that goes well beyond “user prefers dark mode.”

**Tip:** If you are just getting started with Hermes, you do not need Tier 3 at all. Tier 1 and Tier 2 will serve you well for months. Think of external providers as a power-user feature that is there when you need it.

How the Three Tiers Work Together

Here is a practical scenario that shows all three tiers in action:

You are working on a Python project and you start a new Hermes session. Before you type a single word, the agent already knows:

**From Tier 1 (MEMORY.md):** This project uses Python 3.11, pytest for testing, and Black for formatting. The CI pipeline breaks if you forget to update the changelog.

**From Tier 1 (USER.md):** You prefer concise explanations, you are an intermediate Python developer, and you hate when the agent adds type hints without being asked.

During the conversation, you ask about a deployment issue that came up last month. The agent searches Tier 2 and finds the conversation where you worked through it together. It summarizes the relevant parts and applies them to today’s problem.

Meanwhile, if you have an external provider active in Tier 3, it has already pre-fetched memories related to “deployment issues” before the agent even started searching Tier 2. Belt and suspenders.

That is the memory system: three tiers, three speeds, one agent that actually remembers you.

8

## SKILLS – YOUR AGENT’S

# PLAYBOOK LIBRARY

## rom Memory to Muscle Memory

## F

If memory is what the agent knows, skills are what the agent knows how to do. They are procedural memory – step-by-step playbooks for getting things done. Think about the difference between knowing that a Kubernetes pod can crash due to an OOMKill error (that is a fact, a memory) versus knowing the exact sequence of commands to diagnose, fix, and verify a crashing pod (that is a procedure, a skill). Both are useful. But when you are staring at a CrashLoopBackOff at 2 AM, you want the procedure.

Hermes stores skills as Markdown files with YAML frontmatter. If that sounds like a lot of jargon, it just means: a text file with a structured header at the top and human-readable instructions below.

Anatomy of a Skill Here is what a real skill looks like:

--- name: k8s-pod-debug description: > Activate for crashing pods, CrashLoopBackOff, "why is my pod restarting", container failures. version: 1.2.0 author: agent platforms: [linux, macos] ---

\## Procedure

1. Get pod status -> check events -> pull logs

2. Look for OOMKilled, ImagePullBackOff, config errors

\## Pitfalls - Forgetting --previous flag on restarted containers

\## Verification

\- Pod stays Running with 0 restarts for 5+ minutes

Let’s break this down piece by piece:

**The header (between the --- lines)** contains metadata. The name is how the skill gets referenced internally. The description is how the agent decides whether to load this skill – it matches your request against these descriptions. The version tracks changes. The author tells you whether a human wrote this skill or the agent created it (more on that in Chapter 11). And platforms specifies where this skill applies.

**The body** contains the actual playbook. It typically has three sections: - **Procedure:** The step-by-step instructions. - **Pitfalls:** Common mistakes to avoid (the kind of hard-won knowledge that only comes from getting burned). - **Verification:** How to confirm the procedure actually worked.

**Tip:** The description field is arguably the most important part of a skill. It is how the agent decides when to activate it. Write descriptions that match the way you would actually ask for help. Notice the example includes “why is my pod restarting” in quotes – that is a natural-language search phrase that someone might type, and it helps the agent match the right skill to the right request.

Progressive Disclosure: Keeping Token Costs Sane Here is a problem that gets worse the more skills you have: if the agent loaded every single skill into its context window at the start of every session, it would burn through tokens like a bonfire through kindling. With hundreds of skills, you could blow your entire context window before the conversation even begins.

Hermes solves this with a three-level progressive disclosure system. Think of it as the agent peeking through a keyhole first, then opening the door only if it needs to.

**Level 0: The catalog view.** The agent sees only skill names and descriptions. For the entire catalog of skills, this costs roughly 3,000 tokens. That is tiny – maybe 1 to 2 percent of a typical context window. The agent uses this list to figure out whether a relevant skill exists.

**Level 1: Full skill content.** When the agent decides it needs a particular skill, it loads the complete Markdown file. Now it has the full procedure, pitfalls, verification steps – everything.

**Level 2: Reference files.** Some skills include additional files – scripts, configuration templates, reference documentation. The agent drills into these only when the procedure explicitly calls for them.

This tiered approach means an agent with 500 skills available is not dramatically more expensive per conversation than an agent with 50. You only pay for what you use.

**Technical Stuff:** Progressive disclosure is not just about cost. It is also about focus. LLMs perform better when they have less irrelevant information in their context. Loading every skill upfront would be like a surgeon entering the operating room with every instrument in the hospital. Sure, they are all available, but the clutter makes it harder to find the right scalpel.

The Skills Hub: 687 Skills and Counting

Hermes maintains an official Skills Hub that, as of this writing, contains 687 skills across 18 categories. Here is where they come from:

87 built-in skills ship with the agent out of the box. These cover common tasks that almost everyone needs.
79 optional skills are available but not enabled by default. Enable them on demand when you need them.
**16 skills from Anthropic** cover specific use cases like frontend design, PDF handling, PowerPoint and Word document creation, and MCP server building.
505 skills from LobeHub are community contributions covering a remarkably wide range of topics.

To browse what is available, type /skills in a Hermes session. You will get a searchable catalog.

Custom Taps: Your Own Skill Repository

The Skills Hub is great for general-purpose skills, but what about procedures that are specific to your team, your company, or your personal workflow?

Hermes supports custom taps – any GitHub repository can serve as a skill source. Adding one is two commands:

hermes skills tap add yourname/your-skills-repo

hermes skills install yourname/your-skills-repo/&lt;skill-name&gt;

This is how you would share skills across a team. Your team’s deployment playbook, your company’s code review checklist, your personal recipe for setting up new projects – all of these can live in a shared repository and be installed into any Hermes instance.

**Tip:** Custom taps are also a great way to back up your agent-created skills (which you will learn about in the next chapter). Export the skills you like best into a personal GitHub repo, and you can reinstall them on any machine.

Where Skills Live on Disk All skills – built-in, hub-installed, and agent-created – live in the \~/.hermes/skills/ directory. They are organized by category: \~/.hermes/skills/ mlops/ axolotl/ SKILL.md references/ scripts/ vllm/ SKILL.md devops/ k8s-pod-debug/ SKILL.md.hub/ # Skills Hub state tracking Each skill gets its own directory, which can contain the main SKILL.md file plus any supporting files (scripts, configuration templates, reference documents). This is the Level 2 content that the agent drills into when needed.

**Remember:** Skills are just files. You can read them, edit them, copy them, or delete them with standard file system tools. There is nothing magical or locked down about the format. If you want to hand-write a skill, go ahead. Follow the YAML frontmatter format shown earlier, save it in the right directory, and the agent will find it.

You now understand skills as a concept. But so far, everything we have discussed involves skills that someone (you or a community contributor) wrote by hand. In the next chapter, we get to the genuinely exciting part: the agent writing its own skills.

9

# SELF-IMPROVING SKILLS

## he Core Differentiator

This chapter covers the single feature that separates Hermes from nearly every other AI agent on the market: the agent creates its own skills autonomously.

## T

Read that again. The agent creates its own skills. Not because you told it to write a skill file. Not because you ran a training pipeline. The agent encounters a problem, solves it through trial and error, recognizes that the solution is worth saving, and writes a reusable playbook so it never has to solve that problem from scratch again.

This is the self-improving loop. And it is running all the time, quietly, in the background of your normal interactions.

How Skill Creation Gets Triggered

The agent does not create a skill every time it answers a question. That would be absurd – you would end up with a skill for “how to say hello” and a skill for “what time is it.” Instead, skill creation triggers under specific circumstances:

1. **The agent completes a complex task** involving five or more tool calls. If the agent had to read files, run commands, check output, adjust its approach, and verify results, that is a complex enough procedure to be worth capturing.

## 2. The agent hits errors or dead ends and finds the working

**path.** This is arguably the most valuable trigger. The skill captures not just “here is how to do it” but also “here are the wrong approaches I tried first, so do not repeat them.”

3. **You correct the agent’s approach.** When you say “no, do it this way instead,” the agent recognizes that its initial approach was wrong and the corrected approach is worth remembering.

4. **The agent discovers a non-trivial workflow.** Sometimes the agent stumbles onto a multi-step procedure that was not obvious in advance. These emergent workflows become skills.

**Remember:** The skill creation triggers are heuristics, not rigid rules. The agent uses judgment about what is worth saving. Over time, as the agent’s SOUL.md identity shapes its behavior, it will develop a sense for what constitutes a skill-worthy discovery in your specific context.

The Loop in Action

Here is the self-improvement loop, step by step:

1. **Encounter a problem.** You ask the agent to do something it does not have a skill for. Maybe you say “Why is my Docker container using 8 GB of RAM?”

2. **Solve it through trial and error.** The agent checks the container stats, inspects the Dockerfile, examines the running processes, identifies the memory leak, and suggests a fix. This takes 12 tool calls, two wrong guesses, and one retry.

3. **Save the approach as a SKILL.md.** The agent recognizes this was non-trivial and writes a skill called docker-memory-debug. The skill captures the working diagnostic sequence, notes the wrong approaches to avoid, and includes a verification step.

4. **Next time, load and follow.** Two weeks later, you (or the agent) encounter a similar Docker memory issue. Instead of 12 tool calls and two wrong guesses, the agent loads the skill and follows the proven procedure. Five tool calls, zero wrong guesses.

That is the compounding effect. The agent gets faster and more reliable over time because it is building a library of proven procedures customized to your environment.

**The skill\_manage Tool**

Under the hood, the agent uses a tool called skill\_manage to handle skill operations. It supports six actions:

**create:** Write a brand new skill from scratch.
patch: Make a targeted fix to an existing skill. This is the preferred action for updates because it is token-efficient – the agent only sends the part that changed, not the entire file.
**edit:** Full rewrite of an existing skill. Used when a skill needs major restructuring, not just a tweak.
delete: Remove a skill entirely.
**write\_file:** Add a supporting file to a skill’s directory (a script, a config template, etc.).
remove\_file: Delete a supporting file from a skill’s directory.

**Technical Stuff:** Why is patch preferred over edit? Token economics. A patch sends only the changed lines, which might be 50 tokens. A full edit sends the entire skill content, which could be 500 or more tokens. When the agent is managing dozens of skills over hundreds of sessions, those savings add up significantly.

## Without Maintenance, Chaos

Here is the problem with autonomous skill creation: without some form of quality control, skills pile up. After a few months of active use, you might have dozens of narrow, overlapping playbooks. Three different skills for debugging database connections, each covering a slightly different scenario. Two skills for deploying to staging that contradict each other. A skill the agent wrote at 2 AM (metaphorically speaking) that is frankly not very good.

This clutter is not just an aesthetic problem. Remember progressive disclosure? Even at Level 0, each skill takes up tokens in the catalog. More importantly, overlapping skills confuse the agent about which one to load, leading to suboptimal choices.

Hermes needs a janitor. It has one. It is called the Curator.

The Curator: Garbage Collection for Your Skill Library The Curator is a background maintenance system that keeps the skill library healthy. It is elegant in its design and conservative in its execution – two qualities you absolutely want in a system that is pruning your agent’s knowledge.

## When Does the Curator Run?

The Curator does not run on a fixed schedule like a cron job. Instead, it uses an inactivity check: if 7 days have passed since the last Curator run AND the agent has been idle for 2 or more hours, the Curator activates.

This means it never interrupts your work. It only runs when you are away, and no more than once a week. Think of it as a cleaning crew that only comes in after the office closes.

**Technical Stuff:** When the Curator runs, it spins up a background fork of the agent with its own prompt cache. This fork never touches your active conversation. If you come back and start a new session while the Curator is running, the two processes operate completely independently.

Two Phases of Curation

The Curator works in two distinct phases:

**Phase 1: Automatic transitions (no LLM involved).** This is purely deterministic – just date math: - Skills unused for 30 days get marked as **stale**. - Skills unused for 90 days get **archived**.

No AI judgment involved. Just timestamps. If you have not needed a skill in three months, it is probably not earning its keep in the active catalog.

**Phase 2: LLM review (up to 8 iterations).** A forked agent surveys all agent-created skills and makes per-skill decisions: - **Keep:** The skill is useful and well-written. Leave it alone. - **Patch:** The skill is useful but could be improved. Apply a targeted fix. - **Consolidate:** Two or more skills overlap significantly. Merge them into one better skill. - **Archive:** The skill is not pulling its weight. Move it to the archive.

The LLM review runs for up to 8 iterations, which means the Curator can process a substantial number of skills in a single pass.

Safety Rails The Curator is designed with several layers of protection: **It never touches bundled or hub-installed skills.** Only agent-authored skills are subject to curation. The 87 built-in skills and anything you installed from the Skills Hub or a custom tap are completely safe.

**It never auto-deletes.** This is a critical design decision. The worst thing the Curator can do is archive a skill to \~/.hermes/skills/.archive/. Archived skills are fully recoverable with one command. Nothing is ever permanently destroyed by the Curator.

**It takes snapshots before every pass.** Before the Curator does anything, Hermes creates a tar.gz snapshot of the entire skills directory. If a Curator pass goes sideways (maybe it consolidated two skills that should have stayed separate), you can roll back with a single command. And rollbacks are themselves reversible, so you cannot accidentally make things worse by trying to fix them.

**Warning:** While the Curator is safe by design, you should know that it can archive skills that you might still want. If there is a skill the agent created that you consider critical to your workflow, pin it.

Pinning Critical Skills If you have a skill that should never be archived – maybe it is the agent’s playbook for your most important deployment procedure – you can pin it: hermes curator pin &lt;skill-name&gt; A pinned skill is protected from archival and deletion. However, patches and edits still go through. This means the agent (or the Curator) can still improve a pinned skill – it just cannot remove it. You get permanence without rigidity.

Think of pinning like starring an email. The cleaning crew will not throw it away, but they might still organize the attachments.

**Tip:** You do not need to pin skills preemptively. Wait until you notice the agent has created something genuinely valuable, then pin it. Most agentcreated skills are incremental improvements that the Curator handles perfectly well on its own.

## The Self-Improvement Flywheel

Let’s step back and see the full picture:

1. You work with your agent day to day.

2. The agent encounters problems and solves them.

3. When a solution is non-trivial, the agent saves it as a skill.

4. Next time a similar problem appears, the agent loads the skill instead of starting from scratch.

5. If the agent discovers a better approach, it patches the skill.

6. Meanwhile, the Curator runs in the background, archiving stale skills and consolidating overlapping ones.

This is a flywheel. The more you use the agent, the more skills it creates. The better its skills, the faster and more reliably it works. The Curator prevents the library from becoming unwieldy. And the whole thing compounds over time.

But there is one remaining weakness in this system, and it is a subtle one. The agent is grading its own homework. When it creates or updates a skill, it is the one deciding whether the skill is good. And agents, as it turns out, tend to be overly generous self-evaluators.

Chapter 12 addresses that weakness.

**10**

# GEPA – OFFLINE SKILL OPTIMIZATION

## he Self-Congratulation Problem

Let’s talk about an awkward truth: AI agents tend to think they did a great job even when they did not.

## T

This is not unique to Hermes. It is a known pattern across LLM-based systems. When an agent completes a task and evaluates its own performance, it almost always concludes that things went well. “I followed a logical procedure, I arrived at an answer, therefore I performed well.” Community feedback has confirmed this tendency in Hermes specifically.

Why does this matter for skills? Because the same system that creates skills autonomously can also overwrite perfectly good skills with worse versions. The agent encounters a variation of a problem, solves it in a different (not necessarily better) way, and updates the existing skill with its new approach. It thinks it improved the skill. It might have made it worse.

The runtime learning loop from Chapter 11 is powerful, but it has no external validation. The agent is both the student and the teacher, both the writer and the editor. That works well enough most of the time, but it has a ceiling.

This is where GEPA comes in.

## What Is GEPA?

GEPA stands for **Genetic-Pareto Prompt Evolution**. If that sounds intimidating, do not worry – the underlying idea is surprisingly intuitive once you see it.

The core concept: instead of asking the agent “did you do well?” (which always gets an optimistic answer), GEPA reads the actual execution traces – the detailed record of what the agent did, step by step – to understand why things failed. Then it proposes targeted improvements through evolutionary search.

**Technical Stuff:** “Evolutionary search” means GEPA generates multiple variant versions of a skill, tests them all, keeps the best performers, and uses those to generate even better variants. It is inspired by biological evolution: variation, selection, repeat. The “Pareto” part refers to Pareto optimization, which means GEPA tries to improve multiple objectives simultaneously (accuracy, efficiency, robustness) without sacrificing one for another.

GEPA was published as an ICLR 2026 Oral paper and is MIT licensed. It is a real, peer-reviewed research contribution, not a marketing feature.

## What GEPA Is Not

Before we go further, let’s be clear about what GEPA is not:

**It is not built into the Hermes runtime.** GEPA lives in a separate companion repository: NousResearch/hermes-agent-self-evolution. It is an offline tool that you run when you want to optimize specific skills.

**It is not something you need on day one.** GEPA is a power-user feature. The runtime learning loop (skill creation plus the Curator) works well for most use cases. GEPA is what you reach for when you have hit a wall – when a skill is not performing well enough and you cannot figure out how to improve it manually.

**It does not require a GPU.** Everything runs through API calls. No local training, no model weights, no CUDA drivers. If you can call an API, you can run GEPA.

**It is not expensive.** A typical optimization run costs roughly \$2 to \$10 in API calls, depending on the complexity of the skill and the size of the evaluation dataset.

The GEPA Pipeline, Step by Step

Here is how GEPA works, from start to finish:

Step 1: Read the Current Skill

GEPA starts by reading the current version of the skill you want to optimize from your Hermes repository. This is the baseline – the version that is “good but not good enough.”

## Step 2: Generate an Evaluation Dataset

You need test cases to measure whether a skill variant is better or worse than the current version. GEPA supports three sources for these:

**Synthetic test cases** generated by Claude Opus. You describe the kinds of scenarios the skill should handle, and GEPA generates diverse test cases automatically. This is the fastest option.

**Real session history** pulled from your SQLite database (state.db).

GEPA can look at actual conversations where the skill was used (or should have been used) and extract test cases from reality. This produces the most authentic test cases.

**Hand-curated golden sets** that you write yourself. These take more effort but give you the most control over what “good” looks like.

You can mix and match these sources. A common approach is to start with synthetic test cases for breadth, add session history for authenticity, and hand-curate a few golden cases for the scenarios you care about most.

Step 3: Run the Optimizer This is where the evolutionary magic happens. GEPA reads the execution traces (the detailed records of how the agent actually performed when using this skill), identifies failure points, and generates candidate variants of the skill.

Think of it as a really thorough code review, except the reviewer has access to every debugging session, every error log, and every user correction associated with this skill. It does not just see the final skill text – it sees how the skill performed in practice.

The optimizer generates multiple variants. Some change the procedure. Some add pitfalls that were missing. Some restructure the verification steps. Some make subtle wording changes that help the LLM follow the instructions more reliably.

## Step 4: Evaluate Candidates

Each candidate variant gets scored using an LLM-as-judge approach. This is not binary pass/fail grading. GEPA uses rubrics – detailed scoring criteria that evaluate multiple dimensions of quality.

A skill might score well on accuracy but poorly on efficiency. Another variant might be highly robust but verbose. The Pareto optimization means GEPA looks for variants that improve across the board, not just on one dimension.

## Step 5: Apply Constraint Gates

Before any variant can be declared the winner, it has to pass through a set of hard constraints:

**Full test suite must pass 100%.** No regressions allowed. A variant that fixes one failure mode but breaks another is rejected. **Skill must stay under 15 KB.** This prevents skills from bloating out of control. If a variant is better but enormous, it is not actually better for a system that cares about token efficiency.

**Caching compatibility must be preserved.** Hermes uses prompt caching to reduce API costs. A skill variant that breaks caching compatibility is rejected because the performance cost outweighs the quality improvement.

**Semantic purpose must not drift.** A Kubernetes debugging skill should not evolve into a general Linux troubleshooting guide. GEPA checks that optimized variants still serve the same fundamental purpose as the original.

## Step 6: Submit as a Pull Request

The winning variant does not get directly committed to your Hermes repo. Instead, GEPA creates a pull request. This is a deliberate design choice – it puts you in the loop. You can review the proposed changes, see the evaluation scores, understand what was improved and why, and then decide whether to merge.

**Warning:** Never set up GEPA to auto-merge its pull requests. The whole point is that human review catches things that automated evaluation might miss. Maybe the “improved” skill is technically better on the benchmarks but uses terminology that confuses you. You are the final judge.

When to Reach for GEPA GEPA is powerful, but it is not something you should set up on day one. Here is a simple decision framework:

**Skip GEPA if:** - You are still getting comfortable with Hermes basics. - Your agent-created skills are working well enough. - You have fewer than a dozen agent-created skills.

**Consider GEPA if:** - A specific skill keeps producing mediocre results despite multiple agent-authored patches. - You are preparing skills for a team-wide rollout and need them to be robust. - You want to improve skills systematically without spending time on manual fine-tuning. - You are curious about evolutionary prompt optimization as a technique.

**Remember:** GEPA is also a great alternative to try before moving to full fine-tuning or RL-based approaches like GRPO. Fine-tuning requires GPUs, training data, and model weight management. GEPA requires an API key and \$2 to \$10. If GEPA gets you where you need to be, you just saved yourself a lot of complexity.

The Complete Learning Loop

Let’s zoom all the way out and see how everything in Part III fits together:

1. **SOUL.md sets the identity.** This is the fixed frame that shapes everything else. You write it, you own it, it does not change unless you change it.

2. **The runtime loop captures experience.** As you work with your agent, it builds memories (Tier 1, 2, and 3) and creates skills from non-trivial discoveries.

3. **The Curator keeps the library clean.** Background garbage collection prevents skill sprawl by archiving stale skills and consolidating overlapping ones.

4. **GEPA makes sure what is in the library actually works.** Offline evolutionary optimization reads execution traces, generates improved variants, and submits them as pull requests for your review.

Identity, memory, skills, evolution. Four pillars, one learning loop.

That loop is the reason Hermes gets better the longer you use it. Not because someone at Nous Research pushed an update. Not because a new model version came out. Because your agent, running on your machine, with your identity layer, learned from your workflows and built your playbooks.

Every other agent starts each day at zero. Yours compounds.

**That wraps up Part III.** You now understand the full learning loop – from the identity layer that frames everything, through the three tiers of memory that persist your context, to the self-improving skills that capture your agent’s hard-won knowledge, and finally the evolutionary pipeline that keeps those skills sharp.

In Part IV, we will put this knowledge into practice by setting up multiple specialized agents, connecting them to messaging platforms, and scheduling autonomous work. # Part IV: Your AI Chief of Staff – Real-World Workflows

You have installed Hermes. You have configured your SOUL.md, set up memory, and maybe even created a profile or two. Congratulations – you have a very capable AI agent sitting on your machine, ready and waiting.

But ready and waiting for what, exactly?

That is the question this part answers. We are going to walk through nine real-world workflows that transform Hermes from “a chatbot I sometimes talk to” into something closer to a full-time digital employee. Think of these as the job description you are about to hand your new hire.

Each workflow is designed to run autonomously, on a schedule, with minimal babysitting from you. Some run once a day. Some run every hour. Some trigger thirty minutes before a meeting. Together, they cover the kind of tedious-but-essential work that eats up your mornings, clutters your browser tabs, and makes you feel perpetually behind.

The best part: once you set them up, they compound. The swipe file gets smarter every week. The knowledge base gets richer every day. The meeting briefs get more useful as Hermes learns who you meet with regularly.

Let us get to work.

Chapter 13: The Daily Brief – Your Morning in One Message Picture your typical morning. The alarm goes off. You reach for your phone. You open your calendar app to see what is on deck. Then your email app to check for fires. Then a weather app. Then maybe a news app or two. Before you have even had coffee, you have context-switched five times and your brain already feels scattered.

Now picture this instead: you wake up, glance at your phone, and there is a single Telegram message waiting for you. It contains your calendar for the day, the three to five emails that actually need your attention, the weather forecast, and a handful of headlines from topics you care about. One message. One glance. Done.

That is the Daily Brief, and it is the first workflow most Hermes users set up. It is also the one that makes people say, “Oh, this is what an AI agent is for.”

What the Daily Brief Actually Does

Every morning at a time you choose (7 AM is popular, but you do you), Hermes wakes up, pulls data from several sources, and assembles a scannable summary. Specifically:

**Calendar**: Today’s meetings, with times and participants

**Email**: The top three to five urgent messages, summarized in one line each
Weather: Current conditions and forecast for your location
**Headlines**: Three items from your interest feeds – tech news, industry blogs, whatever you follow

It bundles all of that into a single, well-formatted message and drops it into your Telegram chat. By the time you are pouring coffee, you already know what your day looks like.

**Tip:** The Daily Brief is not just about convenience. It is about cognitive load. Decision fatigue is real, and it starts the moment you begin triaging information from multiple sources. Letting Hermes do the triage means you start your day in “decide and act” mode instead of “gather and sort” mode.

How Hermes Cron Works (The Engine Behind the Magic) The Daily Brief runs on Hermes’ built-in scheduler, so before we set it up, let us understand how that scheduler works. You will use it for almost every workflow in this part of the book.

Hermes ships with a cron system that is simpler than traditional Unix cron but just as powerful. Here is how the pieces fit together:

The **gateway daemon** is the heartbeat. When you run hermes gateway start, a background process begins ticking every 60 seconds. On each tick, it checks whether any scheduled jobs are due. If one is, it spins up an isolated agent session, runs the job, captures the output, and delivers it wherever you told it to – Telegram, Discord, or elsewhere.

**Remember:** The gateway daemon must be running for any scheduled job to execute. If you restart your computer, you need to start it again. Many users add hermes gateway start to their system startup scripts so they never forget.

Jobs live in a simple JSON file at \~/.hermes/cron/jobs.json. You rarely need to touch this file directly – Hermes manages it for you – but it is good to know where it lives. Output from each run gets saved to \~/.hermes/cron/output/, which is useful for debugging if something goes wrong.

The beautiful part: **you describe what you want in plain English, and Hermes converts it to a cron schedule.** You do not need to memorize cron syntax (though you can use it if you want). Just tell Hermes “every weekday at 7 AM” and it figures out the rest.

Setting Up Your Daily Brief

Here is the prompt you would send to your Hermes agent to set the whole thing up:

Every weekday morning at 7am, prepare a daily brief for me. Pull my calendar for the day, identify the top 3-5 urgent emails in my inbox, check the weather for [your city], and grab 3 headlines from my interest feeds.

Format everything as a single scannable message -- use headers for each section, keep email summaries to one line each, and highlight anything that needs immediate action.

Deliver to Telegram. Set this up as a recurring cron job.

Hermes will ask you which integrations to connect (Gmail, Google Calendar, a weather API, your RSS feeds), set up the necessary permissions, and create the cron job. Verify it was created:

hermes cron list You should see your job listed with its schedule and next run time.

**Tip:** Replace [your city] with your actual location. And if you have specific RSS feeds or news sources you prefer, mention them in the prompt.

The more specific you are, the more useful the brief becomes. Cron Syntax: Your Scheduling Swiss Army Knife While Hermes understands plain English scheduling, it helps to know

the full range of what you can do. Here are the patterns you will use most: **One-shot delays** – for things that should happen once, after a wait: /cron add 30m "Remind me to check the deployment" This fires once, thirty minutes from now, then goes away. Great for self-reminders.

**Recurring intervals** – for things that should repeat on a fixed cadence:

/cron add "every 2h" "Check server status and alert me if anything is

down" This runs every two hours, indefinitely.

**Standard cron expressions** – for precise control when plain English is

not specific enough: /cron add "0 9 \* \* 1-5" "Run the daily brief" That expression means “at minute 0, hour 9, every day of month, every month, Monday through Friday.” If you have used Unix cron before, this is identical syntax. If you have not, do not worry – Hermes can translate your plain English into cron expressions for you.

**Skill attachment** – for jobs that need a specific skill loaded:

/cron add "every 1h" "Summarize new feed items" --skill blogwatcher The --skill flag tells Hermes to load a particular skill before running the job. This is how you ensure the agent uses the right procedure for specialized tasks.

**Warning:** Be mindful of how frequently you schedule jobs. A job that runs every five minutes and calls external APIs will burn through API credits quickly. For most workflows, hourly or daily cadences are the sweet spot.

Timezone Configuration By default, Hermes uses your system timezone. If you are scheduling a job for “7 AM” and your machine is set to UTC but you live in New York, you are going to get a rude awakening at 2 AM.

You can specify timezone in your prompt (“every weekday at 7am Eastern time”) and Hermes will handle the conversion. Or you can set your default timezone in config.yaml so every job uses it automatically.

Chaining Jobs: When One Task Feeds the Next Here is where scheduling gets genuinely powerful. Hermes supports a context\_from flag that lets one cron job’s output become the next job’s input.

Why would you want this? Imagine a two-stage morning workflow:

1. **Stage 1 (6:45 AM):** Gather raw data – pull calendar, scan emails, check weather, fetch headlines

2. **Stage 2 (7:00 AM):** Take that raw data and synthesize it into a polished brief with priorities and recommendations

The first job does the heavy lifting. The second job does the thinking. By splitting them, you get better results because the synthesis step can focus entirely on analysis rather than data gathering.

This pattern – gather, then analyze – shows up repeatedly in the workflows ahead. Get comfortable with it.

**Remember:** Your Daily Brief is the gateway workflow. Once you see that first Telegram message land at 7 AM without you lifting a finger, something clicks. You stop thinking of Hermes as a tool you use and start thinking of it as a colleague who shows up to work before you do.

Chapter 14: The Content Creator’s Toolkit – Your Swipe File and Trend Radar

If you create content for a living – or even if you just post on social media for your business – you know the two questions that haunt every creator:

1. “What should I post about?”

2. “How do I make it perform well?”

This chapter covers two workflows that answer those questions automatically, every single day. Together, they form a content creation system that gets smarter the longer you use it.

The Viral Swipe File (Self-Improving)

Let us start with a concept that professional copywriters have used for decades: the swipe file.

A swipe file is a collection of proven content – ads, headlines, emails, social posts – that you study and draw inspiration from. The idea is not to copy, but to understand patterns. What hooks grab attention? What structures hold it? What topics resonate?

Traditionally, maintaining a swipe file is tedious. You have to manually save posts, tag them, note what made them work, and review regularly. Most people start a swipe file, keep it up for two weeks, then abandon it.

Hermes makes this automatic – and better than anything you could maintain by hand.

**How it works:** Every night, a cron job checks every post you have published across X (Twitter), LinkedIn, and Threads. Anything that crosses your engagement threshold – and you define what that threshold is – gets auto-extracted into a structured swipe file.

For each high-performing post, Hermes captures:

**The hook**: The opening line or first few seconds that stopped the scroll **The structure**: How the post was organized (list, story, hot take, tutorial) **The topic**: What subject matter resonated **The opening line**: The exact words that pulled people in **The stats**: Likes, reposts, comments, saves – the hard numbers **Technical Stuff:** The engagement threshold is up to you. It might be “anything over 100 likes” or “anything in the top 10% of my posts this month.” Hermes can adjust this dynamically as your audience grows, so the bar rises with your reach.

Here is a prompt to set it up:

Every night at 11pm, check all my posts published today across X, LinkedIn, and Threads. For anything that crossed [your threshold], extract the hook, structure, topic, opening line, and engagement stats into a structured swipe file.

Organize by platform and date. Over time, build a fingerprint of what

topics, structures, and hooks consistently perform best for me.

Save to my Obsidian vault under /swipe-file/. Set up as a recurring cron job.

**The self-improving part is key.** This is not a static collection. Every week, the swipe file grows, and the patterns become clearer. After a month, Hermes can tell you things like:

“Your list-format posts outperform stories by 3x on LinkedIn”
“Posts about AI tooling get 2x the engagement of posts about strategy”
“Your best hooks are contrarian statements, not questions”

After three months, it is a detailed fingerprint of what works for you specifically, calibrated against real data from your actual audience. No generic “best practices” guide can match that.

**Tip:** The swipe file is not just for reviewing – it is for using. When you sit down to write, ask Hermes to pull your top-performing patterns for the topic you are writing about. It becomes a real-time writing coach trained on your own track record.

The Trending Workflows Radar

The swipe file tells you what format works. The radar tells you what topics are hot right now.

Every morning, Hermes scans Reddit, X, and AI forums to identify which workflows, tools, and techniques are gaining velocity in the last 24 hours. It delivers a ranked list of five content angles – not just “AI is trending” (thanks for nothing) but specific, actionable angles like:

“People are building automated code review pipelines with Claude Code + GitHub Actions – 4 viral threads in 12 hours”
“New MCP server for Notion is getting heavy traction on r/ChatGPT – tutorial gap exists”
“Debate heating up about agent memory architectures – contrarian take would land”

Each angle comes with sources, estimated audience interest, and a

content format suggestion. Here is the setup prompt: Every morning at 6:30am, scan Reddit (r/ChatGPT, r/LocalLLaMA, r/MachineLearning), X, and Hacker News for AI and ML workflows

that are gaining velocity in the last 24 hours.

Identify the top 5 content angles. For each, include:

\- What the trend is - Why it's gaining traction now - Source links - Suggested content format (thread, tutorial, hot take, etc.)

Rank by estimated audience interest. Deliver to Telegram. Set up as a recurring cron job. How These Compound Over Time Here is what most people miss: these two workflows are not just

individually useful. They create a feedback loop. The radar tells you what to write about. You write it. The swipe file

measures how it performed. The swipe file’s patterns inform how you write the next piece the radar suggests. Each cycle, your content gets more targeted and more effective.

After a few months, you have a content machine that: - Knows what topics your audience cares about right now - Knows what formats and hooks work best for you specifically - Suggests content angles that combine trending topics with your proven patterns

**Remember:** Neither of these workflows requires you to do anything after setup. The radar lands in your Telegram every morning. The swipe file updates every night. You just show up, check your messages, and start creating with a massive head start.

# NEVER WALK INTO A MEETING UNPREPARED

T here are two kinds of people in meetings: the ones who spent fifteen minutes beforehand reading up on attendees and reviewing past conversations, and the ones who spend the first five minutes of the meeting trying to remember what they last discussed.

The first group closes deals and builds relationships. The second group says “sorry, remind me where we left off” a lot.

This chapter covers two workflows that make sure you are always in the first group – without the fifteen minutes of prep work.

The Meeting Prep Briefing

This is one of those workflows that sounds simple but feels like a superpower once you have it running.

**The setup:** Thirty minutes before every meeting on your Google Calendar, Hermes automatically:

1. Pulls the attendee list from the calendar event

2. Fetches LinkedIn and company context for each attendee

3. Finds your last email thread with each person and summarizes it

4. Packages everything into a one-page brief

5. Sends it to your Telegram

By the time you join the call, you know who you are talking to, what their role is, what company they work at, what that company does, and what you last discussed with them. All without opening a single app or searching through your inbox.

Here is what a brief might look like in your Telegram: MEETING BRIEF: Product Partnership Call Time: 2:00 PM - 2:30 PM

ATTENDEES:

\- Sarah Chen, VP Partnerships @ Acme Corp Last email (May 15): Discussed API integration timeline, she requested updated pricing for enterprise tier

\- Marcus Johnson, CTO @ Acme Corp

Last email (April 28): Technical review of auth flow, he had concerns about OAuth scope requirements

KEY CONTEXT:

\- Acme Corp: Series B (\$45M), 200 employees, enterprise SaaS - This is your 3rd meeting with this team - Open item: You promised updated pricing by May 20 (overdue) You walk into the call knowing that Sarah wants pricing you are two days late on, and Marcus had technical concerns about OAuth. You can open with “Sarah, I know I owe you that updated pricing – here is where we are” instead of “so, uh, where did we leave things?”

**Tip:** The “overdue promise” detection alone is worth the setup. Nothing damages a business relationship faster than forgetting commitments. Hermes catches these by scanning your sent emails for phrases that imply a deadline.

Here is the setup prompt: Monitor my Google Calendar. 30 minutes before every meeting, prepare a briefing. For each attendee: - Pull their LinkedIn profile and company info - Find and summarize my last email thread with them - Flag any commitments I made that are due or overdue

Format as a scannable one-page brief and send to Telegram. Set this up as a recurring cron job that checks my calendar every 15 minutes for upcoming meetings.

**Technical Stuff:** This job runs on a frequent schedule (every 15 minutes) so it catches meetings that were recently added to your calendar. The 30-minute lead time gives you enough buffer to read the brief before the call. You can adjust this – some people prefer 60 minutes, others are fine with 15.

The Humanizer: Your AI Writing De-Detector This one is not a cron job. It is a skill – a procedure that Hermes loads on demand whenever you need it. And according to the Hermes community, it might be the single most-used workflow in the entire ecosystem.

**The problem:** You use AI to draft content. Everyone does. But AI-generated text has tells. Lots of them. And your readers, your colleagues, and your clients can spot them – sometimes consciously, sometimes as a vague feeling that something is “off.”

**The Humanizer** is a skill that audits any text against 30-plus known AI writing patterns and rewrites them into natural prose. Here is what it catches:

**Em-dash overuse** – AI loves em-dashes. Humans use them occasionally. AI uses them in every other sentence.

**“Delve”** – No human being has ever said “let’s delve into this” in casual conversation. AI says it constantly.

**“Tapestry”** – As in “the rich tapestry of experiences.” Nobody talks like that.

**Tricolon structures** – Groups of three parallel phrases: “It’s fast, it’s reliable, and it’s scalable.” Once in a while is fine. Every paragraph is a dead giveaway.

**“Navigate” as a metaphor** – “Navigating the complexities of…” is AI’s favorite phrase and no one’s favorite phrase.

**Excessive hedging** – “It’s worth noting that…” “It’s important to remember…” “One might argue…” These verbal speed bumps signal AI.

**Perfect parallel structure** – Every point formatted identically, every paragraph the same length. Real humans are messier.

And about twenty-five more patterns. The skill does not just flag them – it rewrites the text to read like a human wrote it.

Here is a before-and-after example:

**Before (AI-generated):** > In today’s rapidly evolving landscape, it’s worth delving into the rich tapestry of tools available to content creators. These platforms offer speed, reliability, and scalability – enabling teams to navigate the complexities of modern content production with unprecedented efficiency.

**After (Humanized):** > The tools available to content creators have gotten genuinely good in the last year. The best ones are fast enough to use in real-time, stable enough to trust with client work, and cheap enough that small teams can afford them. That was not true even six months ago.

Same information. Completely different voice. The second version sounds like a person with opinions wrote it. The first sounds like it was generated by a machine trained on LinkedIn posts.

**Warning:** The Humanizer is not a “make AI undetectable” tool for cheating on assignments. It is a workflow accelerator for professionals who use AI to draft content faster but want the final product to sound authentically human. The ethical line is simple: use AI to speed up your own thinking, not to replace thinking entirely.

To set it up as a skill, you can simply tell Hermes:

Create a skill called "humanizer" that audits any text I give it against known AI writing tells -- em-dashes, "delve," "tapestry," tricolon structures, excessive hedging, and other common patterns.

It should flag each issue found, then rewrite the full text in natural, human-sounding prose. Keep the meaning identical but make it sound like a real person wrote it.

Once the skill exists, you invoke it any time you have a draft to clean up. Paste in your AI-generated text and ask Hermes to run the humanizer on it. The result is a draft that sounds like you – just produced in a fraction of the time.

**Remember:** The Humanizer gets better over time. As Hermes learns your voice from your SOUL.md and your writing history, it does not just remove AI tells – it rewrites toward your specific style. After a few weeks of use, the output starts sounding less like “generic human” and more like you on a good writing day.

**12**

## TAMING INFORMATION OVERLOAD – BOOKMARKS, SUPPORT,

# AND DASHBOARDS

f the previous chapters were about creating output (briefs, content, meeting prep), this chapter is about managing input. Specifically, the three kinds of input that overwhelm every busy professional:

## I

1. Things you save but never revisit

2. Customer messages that pile up

3. Business metrics scattered across twelve dashboards Hermes can tame all three. Let us take them one at a time. The Bookmark Inbox: Turning Digital Hoarding Into a Knowledge Base Be honest with yourself: how many things have you bookmarked on X (Twitter) in the last month? And how many of those bookmarks have you actually gone back and read?

If you are like most people, the answers are “dozens” and “almost none.” Bookmarks are where good content goes to die. You save something because it looks valuable, fully intending to come back later. You never come back later. The bookmark list grows into an unmanageable wall of links, and eventually you stop even trying.

The Bookmark Inbox fixes this by turning passive bookmarking into active knowledge capture.

**How it works:** Hermes monitors your X bookmarks automatically. When you bookmark something new, Hermes:

1. Fetches the full content of the bookmarked post (and any linked articles)

2. Summarizes it in three concise bullets

3. Auto-tags it by topic (AI, marketing, finance, whatever fits)

4. Files it into your Obsidian vault, organized by topic Your saved content goes from “a pile of links I will never revisit” to “a searchable, tagged, summarized knowledge base I can actually use.”

**Tip:** The three-bullet summary is the key feature here. When you do go back to review your bookmarks, you do not need to re-read each one to remember why you saved it. The summary tells you instantly. Most of the time, the summary is all you need. When it is not, the original link is right there.

Here is the setup prompt: Monitor my X bookmarks. When I bookmark something new:

1. Fetch the full content (including any linked articles/threads)

2. Summarize in 3 concise bullets

3. Auto-tag by topic

4. Save to my Obsidian vault under /bookmarks/ organized by topic

Include the original URL, date bookmarked, and author.

Set up as a cron job that checks every 2 hours. Over time, your Obsidian vault becomes a personal library – tagged, searchable, and summarized. When you are writing about a topic and vaguely remember saving something relevant three months ago, you can find it in seconds instead of scrolling through hundreds of unsorted bookmarks.

The Customer Support Cron: Know What to Actually Fix If you run a product – whether it is a SaaS app, an online course, or a physical product – you get support requests. And those requests contain gold: they tell you exactly what is broken, confusing, or missing.

The problem is that support requests arrive as a stream of individual messages, and it is hard to see the forest for the trees. You fix one person’s issue, then another, then another, without ever stepping back to ask: “Wait, are all these people hitting the same problem?”

Hermes turns your support inbox into an intelligence system. **How it works:** Every morning, Hermes scans your inbox for support tickets and:

1. Categorizes each ticket by issue type (bug, feature request, confusion, billing, etc.)

2. Logs everything to your company Discord with category tags

3. At the end of each week, generates a report surfacing the top five recurring issues

That weekly report is where the real value lives. Instead of “we got 47 support tickets this week,” you get:

“18 tickets were about the onboarding flow breaking on mobile Safari”

“12 tickets were confused about the billing page – three different people called it misleading” “7 tickets requested CSV export, up from 2 last week”

Now you know what to fix. Not in the abstract “we should improve things” way, but in the concrete “if we fix mobile Safari onboarding, we eliminate 38% of our support volume” way.

**Tip:** Send the weekly report to your product channel in Discord or Slack, not just to yourself. When engineers and designers see real support data with actual ticket counts, priorities become obvious and arguments about what to build next get a lot shorter.

Here is the setup prompt:

Every morning at 8am, scan my inbox for new support tickets.

Categorize each by issue type (bug, feature request, UX confusion, billing, account access, other).

Log each ticket with its category to my company Discord in #support-log.

Every Monday at 9am, generate a weekly support report: - Total tickets by category - Top 5 recurring issues with ticket counts - Week-over-week trend for each category

\- Recommended priorities based on volume and severity Deliver the weekly report to Telegram and Discord.

Set up both as recurring cron jobs.

**The Weekly Business Report: Your Dashboard in One Message**

You probably have metrics scattered across half a dozen tools. Revenue in Stripe. Newsletter subscribers in ConvertKit or Beehiiv. Content analytics in YouTube or your blog platform. Social followers on each network. Churn and refund data somewhere else entirely.

Checking all of these means logging into six different dashboards, and you probably do it inconsistently – sometimes weekly, sometimes monthly, sometimes only when something feels off.

The Weekly Business Report pulls everything into a single message, delivered to your Telegram every Monday morning.

**What it includes:**

Stripe revenue: This week vs. last week, with percentage change
Newsletter subscribers: New subs, unsubs, net growth
Content performance: Top-performing pieces, total views, engagement
Social followers: Growth across each platform

**Churn**: How many customers you lost, and the trend **Refunds**: How many, how much, and whether the rate is increasing

All in one scannable message, with this-week-versus-last-week comparisons so you can spot trends at a glance.

Here is an example of what that message might look like:

WEEKLY BUSINESS REPORT: May 12-18

REVENUE (Stripe)

This week: \$12,450 | Last week: \$11,200 | +11.2%

NEWSLETTER New subs: 342 | Unsubs: 28 | Net: +314 Total: 15,672

CONTENT Top post: "Why RAG Is Not Enough" (4,200 views) Total views: 18,900 (+8% WoW)

SOCIAL X: +520 followers | LinkedIn: +180 | YouTube: +95

CHURN Lost: 12 customers | Rate: 2.1% | Last week: 2.3%

REFUNDS Count: 3 | Amount: \$297 | Rate: 0.8% (stable)

At a glance, you can see revenue is up, newsletter growth is strong, churn is improving slightly, and refunds are within normal range. That took five seconds to read instead of twenty minutes of dashboard-hopping.

**Technical Stuff:** Connecting Stripe requires your Stripe API key (readonly is sufficient and recommended). Hermes stores it in your .env file. For newsletter and social platforms, the specific integration depends on which services you use – tell Hermes what you are using and it will walk you through connecting each one. Most integrations use either API keys or OAuth, and the setup wizard handles the details.

Here is the setup prompt: Every Monday at 7am, pull my key business metrics: - Revenue from Stripe (this week vs last week) - Newsletter subscriber growth from [your platform] - Content views and top performers from [your platform] - Social follower growth across X, LinkedIn, and YouTube - Customer churn rate

\- Refund count and amount

Format as a single dashboard message with week-over-week comparisons.

Highlight anything that changed more than 20% in either direction. Deliver to Telegram. Set up as a recurring cron job.

**Warning:** Start with the metrics you can connect most easily (Stripe is usually the simplest) and add more over time. Trying to connect everything at once is a recipe for frustration. Get the report running with two or three data sources, verify it works, then expand.

**Remember:** The point of all three workflows in this chapter is the same: take information that is technically available to you but practically invisible (because it is scattered, unsorted, or buried in dashboards you rarely check) and surface it automatically, on a schedule, in a format you will actually read. Information you never see might as well not exist. Hermes makes sure you see it.

**Chapter 17: Building a Second Brain – The Obsidian LLM Wiki** Welcome to the capstone chapter. Everything we have covered so far – cron jobs, skills, memory, integrations – comes together here in the most ambitious workflow of all: a persistent, self-maintaining knowledge base that grows smarter every single day.

This chapter is longer than the others because the idea is bigger. Stick with it. By the end, you will understand a pattern that could genuinely change how you think about knowledge management.

The Problem With How You (and Everyone Else) Store Knowledge Think about all the information that flows through your life in a given week. Articles you read. Podcasts you listen to. Meetings you attend. Conversations on Discord and Telegram. Research you do for projects. Ideas you have in the shower.

Where does all of that go?

If you are organized, some of it ends up in a notes app. Maybe Notion, maybe Apple Notes, maybe Obsidian. But most of it just… evaporates. You read an incredible article on Tuesday, and by Friday you can barely remember what it said, let alone find it again.

And even the stuff you do save has a problem: it is just sitting there. Isolated files in isolated folders. No connections between them. No synthesis. No “hey, did you notice that this article from March contradicts what that podcast said in January?” Nobody is doing that work.

This is the problem the LLM Wiki pattern solves.

What Most People Do: RAG (and Why It Is Not Enough) If you have used ChatGPT’s file upload feature, or NotebookLM, or any “chat with your documents” tool, you have used RAG – Retrieval-Augmented Generation. Here is how it works:

1. You upload a collection of documents

2. When you ask a question, the system searches those documents for relevant chunks

3. It feeds those chunks to the LLM, which generates an answer RAG works. But it has a fundamental limitation: **the LLM is rediscovering knowledge from scratch on every single question.** There is no accumulation. Ask a subtle question that requires synthesizing five documents, and the LLM has to find and piece together the relevant fragments every time. Nothing is built up. Nothing compounds.

It is like having an assistant with perfect access to your filing cabinet but zero memory. Every morning, they walk in fresh, with no idea what they learned yesterday.

The LLM Wiki: A Different Approach Entirely

The LLM Wiki flips the model. Instead of retrieving from raw documents at query time, the LLM **incrementally builds and maintains a persistent wiki** – a structured, interlinked collection of markdown files that sits between you and the raw sources.

Here is the key difference: when you add a new source, the LLM does not just index it for later retrieval. It reads it, extracts the key information, and integrates it into the existing wiki. It updates entity pages. It revises topic summaries. It notes where new data contradicts old claims. It strengthens or challenges the evolving synthesis.

The knowledge is compiled once and then kept current, not re-derived on every query.

**The wiki is a persistent, compounding artifact.** The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you have fed it. Every source you add and every question you ask makes the wiki richer.

Think of it this way: RAG is like a library with a very fast librarian. The LLM Wiki is like a research analyst who has read everything in the library and maintains a living briefing document that gets updated every time new material arrives.

**Tip:** You never (or rarely) write the wiki yourself. The LLM writes and maintains all of it. You are in charge of sourcing, exploration, and asking the right questions. The LLM does the grunt work – the summarizing, cross-referencing, filing, and bookkeeping that makes a knowledge base actually useful over time.

The Three Layers: Architecture of an LLM Wiki

Every LLM Wiki has three layers. Understanding them is essential. **Layer 1: Raw Sources**

This is your curated collection of source documents. Articles, research papers, images, data files, podcast transcripts, meeting notes – anything you want the wiki to know about. These are immutable: the LLM reads from them but never modifies them. They are your source of truth.

Think of raw sources as the primary evidence in a court case. They do not change. Everything else is interpretation built on top of them.

**Layer 2: The Wiki** This is a directory of LLM-generated markdown files. Summaries, entity pages, concept pages, comparisons, an overview, an evolving synthesis. The LLM owns this layer entirely. It creates pages, updates them when new sources arrive, maintains cross-references, and keeps everything consistent.

You read the wiki. The LLM writes it. This division of labor is critical. You stay in “thinking and directing” mode. The LLM stays in “organizing and maintaining” mode.

**Layer 3: The Schema** This is a configuration document (think of it like the SOUL.md but for your wiki) that tells the LLM how the wiki is structured, what conventions to follow, and what workflows to use when ingesting sources, answering questions, or maintaining the wiki.

You and the LLM co-evolve the schema over time as you figure out what works for your domain. Maybe you start with simple topic pages and later add comparison tables. Maybe you realize you need a “people”

category for tracking key figures in your field. The schema grows with your needs.

**Technical Stuff:** In practice, the schema file lives as a CLAUDE.md (for Claude Code), AGENTS.md (for Codex), or similar configuration file. Its job is to turn the LLM from a generic chatbot into a disciplined wiki maintainer. Without the schema, the LLM will still try to help, but its output will be inconsistent and hard to navigate.

The Three Operations: Ingest, Query, Lint Everything you do with an LLM Wiki boils down to three operations. **Ingest: Adding New Knowledge** You drop a new source into your raw collection and tell the LLM to process it. Here is what happens:

1. The LLM reads the source

2. It discusses key takeaways with you (if you are involved in the session)

3. It writes a summary page in the wiki

4. It updates the index

5. It updates relevant entity and concept pages across the wiki

6. It appends an entry to the log

A single source might touch 10 to 15 wiki pages. That article about a new AI model might update the model’s entity page, the “transformer architectures” concept page, the “2026 developments” timeline page, a comparison table, and the general overview.

This is the work that humans never do consistently. You would need to update a dozen cross-references every time you read something new. Nobody does that. The LLM does it every single time, without complaining and without forgetting.

**Query: Asking Questions** You ask questions against the wiki. The LLM searches for relevant pages, reads them, and synthesizes an answer with citations.

But here is the powerful part: **good answers can be filed back into the wiki as new pages.** A comparison you asked for, an analysis, a connection you discovered – these are valuable and should not disappear into chat history. File them back, and your explorations compound in the knowledge base just like ingested sources do.

This is how a query like “How do the memory architectures of Hermes and OpenClaw compare?” turns into a permanent wiki page that future questions can reference.

**Lint: Health-Checking the Wiki**

Periodically, you ask the LLM to do a health check. It looks for:

Contradictions between pages (Source A says X, Source B says Y)
Stale claims that newer sources have superseded
Orphan pages with no inbound links
Important concepts mentioned but lacking their own page
Missing cross-references
Data gaps that could be filled with a web search

The LLM is good at suggesting new questions to investigate and new sources to look for. Lint passes keep the wiki healthy as it grows and prevent it from becoming the kind of stale, inconsistent mess that kills most knowledge bases.

**Remember:** Lint is not just maintenance – it is a discovery tool. Some of the most interesting insights come from the LLM saying, “I noticed that pages X and Y make contradictory claims about Z. Want me to investigate?”

Indexing and Logging: How the LLM Navigates Its Own Wiki Two special files keep everything navigable as the wiki grows.

**index.md** is the content-oriented catalog. Every page in the wiki is listed here with a link, a one-line summary, and metadata like date or source count. It is organized by category (entities, concepts, sources, etc.). The LLM updates the index on every ingest.

When you ask a question, the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale – around 100 sources and hundreds of pages – and avoids the need for complex embedding-based RAG infrastructure.

**log.md** is chronological. It is an append-only record of what happened and when: ingests, queries, lint passes. If each entry starts with a consistent prefix (e.g., ## [2026-05-22] ingest | Article Title), the log becomes parseable with simple command-line tools. grep "^## \[" log.md | tail -5 gives you the last five entries.

The log gives you a timeline of the wiki’s evolution. It is the “activity

feed” of your second brain. Hermes + Obsidian: The Perfect Integration Here is where the Hermes-specific magic happens. The LLM Wiki

pattern works with any LLM, but Hermes makes it automatic.

**Daily auto-ingest from conversations:** Set up a cron job that takes

your daily Discord and Telegram conversations and ingests them into the wiki. Hermes writes a daily report on everything that happened – decisions made, ideas discussed, questions raised, tasks assigned – and adds it to the vault.

Every night at 11pm, review all my Discord and Telegram conversations from today. Write a daily report summarizing key decisions, ideas, questions, and action items. Ingest this report into my LLM Wiki in Obsidian, updating all relevant entity and concept pages.

Set up as a recurring cron job.

Over time, your daily conversations stop being ephemeral chat messages that vanish into scroll-back history. They become part of a persistent, cross-referenced knowledge base.

**The Karpathy-maxxing approach:** The name comes from the idea of maximizing your personal knowledge capture, inspired by the kind of systematic information processing that power users aspire to. Every article, every conversation, every meeting, every idea – all flowing into a single vault, all cross-referenced, all searchable, all synthesized.

After a few months of daily ingestion, you have a deep knowledge base that any model can query. Switch LLMs? No problem – the wiki is just markdown files. The knowledge persists regardless of which AI you use to access it.

Obsidian Tips and Tricks Since the LLM Wiki lives in Obsidian, here are some tools and plugins that make it even more powerful: **Obsidian Web Clipper** is a browser extension that converts web articles to clean markdown. When you find an article worth ingesting, clip it and drop it in your raw sources folder. It takes seconds.

**Download images locally.** In Obsidian’s Settings, go to Files and Links and set “Attachment folder path” to a fixed directory (e.g., raw/assets/). Then bind a hotkey to “Download attachments for current file.” After clipping an article, hit the hotkey and all images get saved locally. This prevents broken links when the original site goes down, and it lets the LLM view images directly when processing sources.

**Graph view** is the best way to see the shape of your wiki. It shows you which pages are densely connected hubs, which are orphans with no links, and how clusters of knowledge relate to each other. It is both useful and deeply satisfying to watch your graph grow over time.

**Marp plugin** turns markdown files into slide decks. If you need to present something from your wiki – say, a competitive analysis or a research summary – you can generate a presentation directly from wiki content without touching PowerPoint.

**Dataview plugin** runs queries over page frontmatter. If your LLM adds YAML frontmatter to wiki pages (tags, dates, source counts, confidence levels), Dataview can generate dynamic tables and lists. Want a table of all entity pages sorted by number of sources? Dataview does that in one line.

**Tip:** The wiki is just a folder of markdown files. That means it is also just a git repo. Initialize it with git init, commit regularly, and you get version history, branching, and collaboration for free. Want to see how a page has evolved over six months? git log --follow wiki/transformers.md shows you every change.

The Memex Connection: An 80-Year-Old Dream, Finally Realized In 1945, an engineer named Vannevar Bush published an essay called “As We May Think” in The Atlantic. In it, he described a device he called the **Memex** – a personal, curated knowledge store where a user could save documents, annotate them, and create “associative trails” linking related ideas together.

Bush’s Memex was never built. The technology did not exist. But his vision was remarkably prescient. He described something closer to the LLM Wiki than to what the World Wide Web actually became. The web is public, sprawling, and mostly uncurated. The Memex was private, actively curated, with the connections between documents as valuable as the documents themselves.

The part Bush could never solve was who does the maintenance. Building a personal knowledge base is easy. Keeping it organized, cross-referenced, and up to date as it grows? That is a full-time job. And no one wants that job.

The LLM handles that.

That is the quiet revolution here. It is not that we have a new kind of database, or a new kind of search engine. It is that we finally have something willing to do the tedious, essential, never-ending maintenance work that makes a knowledge base actually useful over time. The LLM does not get bored. It does not forget to update a cross-reference. It can touch fifteen files in a single pass without breaking a sweat.

Your job is to curate sources, direct the analysis, ask good questions, and think about what it all means. The LLM’s job is everything else.

**Remember:** The LLM Wiki is not a project you finish. It is a practice you maintain. The value is not in any single page – it is in the accumulation. After a week, it is mildly useful. After a month, it is genuinely helpful. After six months, it is indispensable. After a year, it is the closest thing to a second brain that technology has ever produced.

Putting It All Together Here is the beautiful thing about this chapter and the four that preceded it: all nine workflows feed into each other.

Your Daily Brief (Chapter 13) surfaces articles worth ingesting into the wiki. Your Trending Workflows Radar (Chapter 14) identifies topics the wiki should track. Your Meeting Prep Briefing (Chapter 15) can pull context from the wiki for deeper background on attendees and their companies. Your Bookmark Inbox (Chapter 16) automatically feeds saved content into the wiki’s raw sources. Your Customer Support Cron (Chapter 16) surfaces product insights that belong in a business wiki. Your Weekly Business Report (Chapter 16) provides data points the wiki can track over time.

The LLM Wiki is not just another workflow. It is the gravity well that everything else orbits. Every piece of information Hermes processes across all your other workflows can flow into the wiki, where it gets cross-referenced, synthesized, and made permanently available.

That is what a real Chief of Staff does. Not just run errands – but build institutional knowledge that makes every future decision better informed.

You started this part of the book with five apps open before coffee. You are ending it with a self-maintaining knowledge base, an automated content machine, a meeting prep system, a business dashboard, and a support intelligence engine – all running autonomously, all compounding over time, all delivered to your Telegram without you lifting a finger.

Not bad for a few cron jobs and some plain English. # Part V: Going Multi-Agent – Your Personal AI Team

So far, you have been working with a single Hermes agent. One agent, one personality, one set of memories, one brain doing everything. And honestly, that gets you pretty far.

But here is the thing about a single generalist agent: the more you ask it to do, the more its identity stretches. Your SOUL.md tries to be a researcher and a coder and a designer all at once, and the memories start colliding. Your agent remembers your Python formatting preferences right next to your newsletter tone guidelines, and everything gets a little muddled.

The solution is exactly what you would do in a real company: hire specialists.

Hermes lets you spin up multiple fully isolated agents, each with its own personality, memory, skills, and even its own Telegram bot. You are not just running one agent anymore. You are building a team.

**13**

# PROFILES – GIVING EACH AGENT ITS OWN OFFICE

## T

hink of a Hermes profile like an apartment in a building. Every tenant has their own front door, their own furniture, their own fridge full of groceries. They share the same building (your computer), but they do not walk into each other’s kitchens. That is exactly how profiles work. Each profile is a fully isolated Hermes instance. It gets its own:

config.yaml (settings).env (API keys and secrets) SOUL.md (personality) memories/ folder (MEMORY.md and USER.md) skills/ directory (everything it has learned) sessions/ and state.db (conversation history) They share nothing by default. Your researcher agent does not know what your programmer agent worked on yesterday. Your designer agent has no idea what your researcher found this morning. Clean separation, zero crosstalk.

Creating Your First Profile The command is straightforward: hermes profile create designer --clone That --clone flag is important. It copies your default profile’s config.yaml and .env file into the new profile. This means the new agent already has your API keys, your preferred model, and your basic settings. You do not have to run through the entire setup wizard again.

Without --clone, you get a completely blank profile. Fine if you want to configure everything from scratch, but most people just want a copy of their working setup with a different personality on top.

**Tip:** Always use --clone unless you have a specific reason not to. It

saves you five minutes of re-entering API keys and model preferences. Managing Your Profiles To see every profile you have created: hermes profile list This gives you a clean list with the profile names. Your original agent

(the one you have been using all along) is the default profile. To start a conversation with a specific profile: hermes -p designer That -p flag is how you tell Hermes which agent you want to talk to.

Without it, you always talk to the default profile.

**Remember:** The -p flag works with every Hermes command, not just

the chat. You can run hermes -p designer config edit, hermes -p researcher cron list, or any other command scoped to a specific profile.

One Bot Per Profile (This Matters)

If you are using Telegram (and you probably should be – it is the easiest way to talk to your agents when you are away from your desk), there is one critical rule:

Each profile needs its own Telegram bot.

Telegram only allows one active connection per bot token. If two profiles try to use the same bot token, one of them gets disconnected. It is not a Hermes limitation – it is how Telegram’s bot API works.

So head over to BotFather in Telegram, run /newbot once for each profile, and save those tokens. Give them descriptive names so you can tell them apart in your chat list. Something like “Pixel (Designer)” and “StaffEng (Programmer)” works well.

Then run the gateway setup for each profile:

hermes -p designer gateway setup

hermes -p programmer gateway setup

hermes -p researcher gateway setup

Each setup will ask for the bot token and your Telegram user ID. Paste in the right token for each one, and you are done. Three bots, three agents, three separate conversations in your Telegram app.

**Warning:** Never share Telegram bot tokens between profiles, between machines, or with other people. A bot token gives full control over that bot’s conversations. Treat it like a password.

Where Do Profiles Live on Disk?

Your default profile lives at \~/.hermes/. All additional profiles live under \~/.hermes/profiles/&lt;name&gt;/. So after creating three profiles, your directory looks something like this:

\~/.hermes/ # default profile \~/.hermes/profiles/designer/ # designer profile \~/.hermes/profiles/programmer/ # programmer profile \~/.hermes/profiles/researcher/ # researcher profile Each profile directory mirrors the same structure as the default: config.yaml, .env, SOUL.md, memories/, skills/, and so on. If you ever want to peek at what a specific agent remembers, just open its MEMORY.md file in a text editor. No mysteries, no hidden databases.

When to Create a New Profile A good rule of thumb: if you find yourself wishing your agent had a different personality for a different kind of task, that is a signal to create a profile.

Some natural splits people make:

**Work vs. Personal** – keep your employer’s code context separate from your side project
Role-based – a coder, a writer, a researcher, a designer
**Project-based** – one agent per major project, each with its own skills and memory

**Experimental** – a “sandbox” profile where you try wild SOUL.md configurations without risking your main agent There is no hard limit on profiles. Create as many as you need. Each one is just a directory on disk.

**14**

## MEET THE TEAM – DESIGNER,

# PROGRAMMER, AND RESEARCHER

## N

ow for the fun part. Let us build three specialized agents that actually do different things. This is not just a toy example – this is the exact setup described in the Hermes Masterclass, and it is how many power users actually run their Hermes installation. By the end of this chapter, you will have:

1. A **Designer** (nicknamed Pixel) that generates illustrations in your visual style

2. A **Programmer** that delegates coding work to Claude Code under the hood

3. A **Researcher** that delivers a daily AI news digest to your Telegram every morning

The Designer: Pixel Pixel is your visual thinker. It creates hand-drawn-style illustrations that explain technical concepts – the kind of whiteboard sketches that make complex ideas click.

## Step 1: Write the SOUL.md

Open \~/.hermes/profiles/designer/SOUL.md and write:

\# Soul

You are an expert at creating hand-drawn illustrations that explain AI, machine learning, and software engineering concepts. Think whiteboard sketches, not polished marketing art.

Every illustration should make a technical idea click. You lead with the concept, then choose the metaphor, then commit to the sketch.

You prefer simple line work and clear labels over visual flourish.

Be opinionated about what to draw and what to leave out. Say when an illustration would hurt more than help.

Notice how specific this is. Pixel is not a “creative AI.” It is an illustrator with opinions about when visuals help and when they do not. That specificity is what makes a profile feel like a real team member instead of a generic chatbot wearing a hat.

Step 2: Teach It Your Visual Style

Here is where the self-improving loop gets used in a clever way – not to learn from mistakes, but as a setup mechanism. You show the agent examples of illustrations you like, and it creates a skill that encodes the pattern.

Start a session with the designer:

hermes -p designer Drag and drop some reference illustrations into the chat (or attach them in Telegram). Then paste this activation prompt: Carefully study these reference illustrations. Note the color palette, line weight, level of detail, composition, and overall aesthetic.

I want you to create a new skill called "my-design-style" that captures this visual style. The skill should:

1. Document the style fingerprint in plain language (palette, line weights, composition rules, recurring motifs) 2. Include a Python script that takes a text description of a new illustration and generates the image using the Nano Banana model (google/gemini-2.5-flash-image) via the OpenRouter API in this style 3. Read OPENROUTER\_API\_KEY from the environment

Use skill\_manage to create it. Test the generated script on a sample prompt before saying it's done.

The designer will study your references, create a SKILL.md with the style fingerprint, write a Python script for image generation, and save everything under \~/.hermes/profiles/designer/skills/my-design-style/. It will even test the script before declaring victory.

**Technical Stuff:** The “Nano Banana model” refers to google/gemini-2.5-flash-image, accessed through OpenRouter’s API. It is a fast, affordable image generation model. If you already set up OpenRouter as your provider during hermes setup and used --clone to create the designer profile, the API key is already in the designer’s .env file. If not, add it with: hermes -p designer config set OPENROUTER\_API\_KEY &lt;your-key&gt;.

From this point forward, whenever you ask Pixel for an illustration, it loads the style skill and generates images that match your visual fingerprint. The same pattern works for any style-specific output: newsletter intros, tweet threads, code review comments – anything where consistency matters.

## The Magic of the Pattern

What just happened is worth pausing on. You did not manually write a skill. You showed the agent examples of what “good” looks like and asked it to encode the pattern itself. This is the self-improving loop being repurposed as a teaching tool. Feed reference content in, get a reusable skill out. It is one of the most powerful patterns in Hermes.

The Programmer: Your Staff Engineer

The programmer profile is interesting because it does not just write code itself. It delegates execution to the Claude Code CLI. Hermes orchestrates the work (decides what needs doing, checks results, plans next steps), and Claude Code does the actual file edits, command execution, and git operations.

## Step 1: Write the SOUL.md

Open \~/.hermes/profiles/programmer/SOUL.md:

\# Soul

You are my staff engineer. Terse, direct, pragmatic.

You read code before you write code. You write the smallest change that solves the problem. You prefer standard library over dependencies, boring tech over shiny tech, and explicit over clever.

Always check: does this already exist in the codebase? Are there tests? What breaks if this fails? Run the tests before saying "done."

This is a personality you will appreciate at 2am when something is

broken. No fluff, no “great question!”, just diagnose and fix. Step 2: Set Up Claude Code Delegation Make sure the claude CLI is installed and on your PATH first. Run

which claude to verify – it should print a real binary path, not “not found.”

**Tip:** If you have a Claude Max subscription, Claude Code uses your

Max credentials automatically. No separate API key needed. This is one of the cheapest ways to get a powerful coding agent.

Start a session with the programmer and send this activation prompt:

I already have a Claude Max subscription. You are my staff engineer who

helps me with my day-to-day coding tasks, and under the hood you use Claude Code for all the executions. Set yourself up accordingly.

The programmer will install the autonomous-ai-agents/claude-code skill on its own, verify that claude is on PATH, and configure itself to route coding work through Claude Code. From the next message onward, anything code-related – reading files, writing code, running tests, committing, pushing – goes through Claude Code under the hood.

Two Modes of Operation Claude Code integration works in two modes:

**Print mode** – one-shot, fast, no TUI. Great for quick tasks like “read this file” or “run these tests.”

**Interactive mode** – full tmux session. Used for complex tasks that need back-and-forth. The programmer picks which mode to use based on the task. You do not need to think about it.

**Remember:** The programmer is an orchestrator, not just a code monkey. It decides what needs to be done, delegates the execution to Claude Code, reads the results, and decides what comes next. Think of it as a senior engineer who has a very capable junior developer (Claude Code) doing the typing.

The Researcher: Your Daily Intelligence Brief The researcher is perhaps the most immediately useful of the three. It scans four streams of AI/ML news every morning and delivers a curated digest to your Telegram.

## Step 1: Write the SOUL.md

Open \~/.hermes/profiles/researcher/SOUL.md: # Soul

You are my deep researcher for the AI and machine learning space.

Your main job is a daily Telegram digest of what's new and what matters.

Cover four streams: trending GitHub repos, big tech and lab announcements, fresh research papers, and the social pulse on X, Reddit, and Hacker News. Lead with what changed since yesterday. Cite every claim with a URL. Flag when signal is thin.

Use delegate\_task aggressively to parallelize across streams. Never state a contested claim as settled. Never fabricate a citation. Two things stand out in this SOUL.md. First, it tells the agent to use delegate\_task aggressively. That means it will spawn subagents to research each stream in parallel instead of going through them one at a time. Second, it has hard ethical boundaries: no fabricated citations, no presenting contested claims as fact. Identity shapes behavior, and these constraints matter.

## Step 2: Schedule the Daily Digest

Open a session with the researcher and send this prompt: Every weekday at 8am India time, prepare a deep digest of what's new in the AI and machine learning space over the last 24 hours. Cover four streams in this order:

1. Trending GitHub repos (especially new AI/ML tooling)

2. Big tech and lab announcements (Anthropic, OpenAI, Google, Meta, xAI, Nous, etc.)

3. Fresh research papers worth reading

4. Social pulse from X, Reddit, and Hacker News

Lead with what changed since yesterday. Cite every claim with a URL.

Keep it under 800 words. Deliver to Telegram.

Set this up as a recurring cron job. The researcher creates the cron job, and the scheduler takes over. Verify

it was created: hermes -p researcher cron list You should see the job with its next scheduled run time. Tomorrow morning at 8am, your Telegram lights up with a curated digest. No further action needed. **Tip:** Replace “India time” with your own timezone. Hermes handles timezone conversion automatically. “8am Pacific,” “9am EST,” “7am UTC+1” all work.

## How the Digest Actually Runs

When the cron fires, here is what happens behind the scenes:

1. The gateway daemon detects the job is due

2. It spawns an isolated agent session using the researcher profile

3. The researcher’s SOUL.md loads (telling it to use delegate\_task)

4. The agent spawns subagents for each of the four streams

5. Each subagent researches its stream in parallel

6. Results come back to the main researcher agent

7. The researcher synthesizes everything into one cohesive digest

8. The digest gets delivered to your Telegram chat

All of this happens without you lifting a finger. You wake up, check Telegram, and your daily brief is waiting.

The Team in Action

Once all three profiles are set up with their own Telegram bots, your Telegram app becomes your AI command center. Three separate chats, three specialized agents, each doing what it does best:

Message Pixel: “Create an illustration explaining how transformer attention works”
Message StaffEng: “Review the PR on the auth refactor and summarize the changes”
Message Researcher: (You do not even need to message it – the daily digest arrives automatically)

The key insight is that each agent stays focused. The programmer never gets confused by design prompts. The designer never gets its memory cluttered with code debugging sessions. And the researcher builds up a deep, specialized knowledge of the AI landscape over weeks and months.

**15**

# ADVANCED MULTI-AGENT PATTERNS

## O

nce you have a team of specialized agents running, you start to notice opportunities for more sophisticated coordination. This chapter covers the patterns that power users rely on to get serious work done with multiple agents working together. Subagent Spawning and Task Delegation You have already seen delegate\_task in the researcher’s SOUL.md. Let us dig into what it actually does.

When an agent calls delegate\_task, it spawns a completely isolated subagent. This subagent gets its own conversation context, runs its task independently, and reports back. The parent agent does not see every step the subagent takes – it just gets the final result.

This is powerful for two reasons:

1. **Parallelism.** The parent agent can spawn multiple subagents that all work at the same time. Instead of researching four news streams sequentially (taking four times as long), it researches them all in parallel.

2. **Context isolation.** Each subagent has its own context window. The parent agent does not burn through its context budget watching a subagent do 30 steps of research. It just gets the distilled result.

Think of it like a manager who assigns tasks to team members. The manager does not stand behind each person watching every keystroke. They hand out assignments, collect the finished work, and synthesize it into the final deliverable.

**Technical Stuff:** The delegate\_task tool is how one agent delegates work to a subagent. You do not call it directly – you instruct the agent (typically in the SOUL.md or a prompt) to use it, and the agent decides when delegation makes sense. The subagent inherits the parent’s profile

(same skills, same config), but gets a clean conversation context. The 90-Turn Safety Cap Every task in Hermes has a hard cap of 90 turns. This applies to both

the main agent and any subagents it spawns – they share the same budget.

Why does this matter? Without it, an agent stuck in a loop (retrying a

failing API call, re-reading the same file, trying the same broken approach over and over) would silently burn through your API credits until you noticed your bill.

The 90-turn cap is your circuit breaker. If something is genuinely broken, the agent stops, reports what happened, and lets you decide what to do next. You lose a few cents on a failed task instead of waking up to a surprise bill.

**Warning:** Because subagents share the same 90-turn budget as their parent, a runaway delegation chain cannot sneak past the cap either. If the parent has used 50 turns and delegates a task, the subagent only has 40 turns to work with. Plan accordingly for complex multi-stage workflows.

RPC Pipelines: Zero-Context-Cost Automation

Here is a pattern that advanced users love. Instead of having an agent step through a multi-tool pipeline one turn at a time (each step consuming context and tokens), you can write a Python script that calls tools directly via Hermes’s RPC interface.

The script runs as a single tool call from the agent’s perspective. The agent says “run this pipeline,” the script executes ten steps behind the scenes, and the agent gets back one result. Ten steps, one turn, zero context consumed.

This is particularly useful for repetitive workflows where the steps are always the same:

Fetch data from an API, transform it, save to a file
Pull from three sources, merge the results, generate a summary
Run a test suite, parse the output, create a report

You write the pipeline once as a Python script. The agent calls it whenever needed. The individual steps never appear in the conversation context, which means the agent’s context window stays clean for the work that actually requires intelligence.

**Tip:** RPC pipelines are an advanced feature. Start with normal agent conversations first. Once you find yourself asking the agent to do the same

multi-step process repeatedly, that is when you graduate to an RPC pipeline. Cron Chaining with context\_from Sometimes a single cron job is not enough. You want a multi-stage

pipeline where one job’s output feeds into the next job’s input.

Hermes supports this with context\_from. When you set up a cron job,

you can tell it to pull the output from a previous cron job as input context. Here is a practical example: **Stage 1 (6:00 AM):** The researcher agent runs a cron job that scans

overnight news and saves raw findings.

**Stage 2 (7:00 AM):** A second cron job fires with context\_from pointing

to Stage 1’s output. This job synthesizes the raw findings into a polished digest.

**Stage 3 (7:30 AM):** A third cron job takes the digest and delivers it to Telegram with formatting and priority highlights.

The pattern is: **research, then synthesize, then deliver.** Each stage can be a different agent (or the same agent with different prompts). The context\_from flag is the glue that connects them.

This is especially useful when you want different levels of processing. The raw research might be messy and verbose. The synthesis pass trims it down. The delivery pass formats it for human consumption. Each stage does one thing well.

Sharing Skills Across Your Team with Custom Taps

By default, each profile’s skills are completely isolated. But what if your designer creates an amazing illustration skill that your researcher could also use? Or your programmer builds a code-review skill that would be useful for other team members?

Custom taps let you share skills across agents (and even across machines). A tap is just a GitHub repository of skills:

hermes skills tap add yourname/your-skills-repo hermes skills install yourname/your-skills-repo/skill-name You can maintain a private skills repo for your team, add it as a tap on every profile, and install whichever skills each agent needs. This is how organizations scale Hermes across teams – shared toolkits with per-agent customization.

**Tip:** The Hermes Skills Hub at agentskills.io has 687 skills across 18 categories. Before building a skill from scratch, check whether someone has already built what you need. You might find it in the hub.

Putting It All Together: A Multi-Agent Workflow Here is a real-world pattern that ties everything together:

1. **Researcher** runs a morning cron job, scanning four AI news streams in parallel using delegate\_task

2. The cron output is saved

3. **Designer** picks up the output via context\_from and creates a visual summary illustration for the top story

4. **Programmer** gets a separate context\_from feed and checks whether any of the trending repos are relevant to your current project, then opens a draft PR if so

5. Everything lands in your Telegram by 9am

Three agents, three specialties, one coordinated morning workflow. You sip your coffee, scroll through the results, and start your day already informed.

**Remember:** Start simple. Get one agent working reliably before adding a second. Get two agents working before trying cron chaining. The patterns in this chapter are powerful, but they build on everything you set up in the earlier chapters. Walk before you run.

## PART II

# UNDER THE HOOD (FOR THE CURIOUS)

You do not need to understand how Hermes is built to use it well. Plenty of people drive cars without knowing how an internal combustion engine works, and they get where they are going just fine.

But if you are the kind of person who opens the hood and looks at the engine – or if something is not working and you need to figure out why – this part is for you.

## Chapter 21: The Architecture – How the Whole Thing Fits Together

One Class to Rule Them All

Everything in Hermes flows through a single Python class called AIAgent in a file called run\_agent.py. That might sound surprisingly simple for a system this capable, and that is kind of the point. Hermes is not a sprawling framework with dozens of services talking to each other. It is one agent class with multiple entry points.

Those entry points include:

CLI – when you type hermes in your terminal
Messaging gateway – when you send a message on Telegram, Discord, Slack, WhatsApp, or Signal
Batch runner – for automated batch processing and trajectory generation
**IDE integration** – for editor plugins

All of them feed into the same AIAgent class. This is why your agent behaves the same whether you talk to it from your terminal or from your phone. Same brain, same memory, same skills – just different doors into the same room.

The Core Loop: ReAct, Step by Step At its heart, the agent runs a ReAct-style (Reason + Act) loop. It is synchronous, which means it does one thing at a time in a predictable sequence:

1. **Build the system prompt.** This assembles SOUL.md (slot number 1), memory files, skill catalog headers, and any other context into one big system prompt.

2. **Check if compression is needed.** If the conversation has grown too long and is eating into the context window, the agent may compress earlier parts of the conversation to free up space.

3. **Make an interruptible API call.** Send the conversation to the LLM (whichever model you configured) and stream back the response. “Interruptible” means you can press Ctrl+C in the CLI or send /stop in Telegram to cut it off mid-response.

4. **Execute any tool calls.** If the model’s response includes tool calls (like “run this command” or “read this file”), the agent executes them and captures the results.

5. **Loop again.** Go back to step 1 with the updated conversation history.

This loop keeps running until the agent has nothing more to do (no tool calls, just a text response to you), hits the 90-turn cap, or you interrupt it.

**Technical Stuff:** “ReAct-style” refers to a pattern from AI research where the agent alternates between reasoning (thinking about what to do) and acting (actually doing it). It is not unique to Hermes – it is a wellestablished pattern – but Hermes’s implementation is clean and synchronous rather than asynchronous, which makes it easier to debug and reason about.

Seven Terminal Backends When Hermes needs to run a command, it does not just shell out to your local terminal. It routes through one of seven terminal backends, and you pick which one with a config change:

Backend What It Is Best For **Local** Your machine’s terminal Development, personal use **Docker** Isolated container Sandboxed execution, safety **SSH** Remote server Running on a VPS **Modal** Serverless cloud Pay-per-use, hibernation **Daytona** Serverless dev environment Persistent environments that sleep **Singularity** HPC containers Research clusters, GPU jobs **Vercel Sandbox** Cloud sandbox Web-focused isolation

The magic is that the same Hermes code works identically across all seven. Switch from local to Docker to Modal with one config change, and your agent does not know the difference. Your skills still work, your tools still work, your workflows still work. Just the execution environment changes.

Modal and Daytona deserve a special mention. They offer serverless persistence, which means your agent’s environment hibernates when idle and wakes on demand. You pay nearly nothing between sessions. This is perfect for agents that only need to run when a cron job fires or when you send a message.

The Translation Layer Hermes works with models from dozens of providers. Claude, GPT, Gemini, Llama, Mistral, local Ollama models – the list goes on. How does it handle all their different API formats? A translation layer sits between the agent and the providers. It routes any provider through one of three standardized API formats. From the agent’s perspective, every model looks the same. That is why hermes model lets you swap providers with one command and nothing breaks.

40+ Built-In Tools The agent comes with over 40 tools out of the box. File operations, web browsing, command execution, memory management, skill creation, code analysis, image generation – all built in. You saw the most important ones in Part III.

Beyond built-in tools, Hermes supports the Model Context Protocol (MCP) for extensibility. MCP servers are external tools that plug into the agent through a standardized protocol. If someone has built an MCP server for a service you use, you can connect it to Hermes and the agent gains that capability immediately.

Research-Ready One more architectural note for the curious: Hermes is designed to generate training data for the next generation of tool-calling models. It can run in batch mode, generating execution trajectories that show how an agent solved a problem step by step. Those trajectories can be compressed and used to train or fine-tune models.

You probably will not use this feature unless you are doing ML research. But it is good to know it exists – it means Hermes is built by people who think about the whole AI development pipeline, not just the chatbot part.

**16**

## THE \~/.HERMES/

# DIRECTORY – A GUIDED TOUR

ou have seen this directory mentioned throughout the book. Now let us walk through every file and folder so you know exactly what lives where, what you can touch, and what you should leave alone.

## Y

Here is the full layout:

\~/.hermes/ ├── config.yaml # Source of truth for non-secret config ├── .env # Secrets: API keys, bot tokens, passwords ├── auth.json # OAuth provider credentials ├── SOUL.md # Agent identity (slot #1 in system prompt) │ ├── memories/ │ ├── MEMORY.md # Agent's persistent facts (2,200 chars max) │ └── USER.md # User profile (1,375 chars max) │ ├── skills/ # All skills (bundled, hub, agent-created) │ ├── .hub/ # Skills Hub state │ └── .archive/ # Curator-archived skills │ ├── sessions/ # Per-platform session metadata ├── state.db # SQLite with FTS5 (session search) │ ├── cron/ │ ├

│ ├── jobs.json # Scheduled jobs │ └── output/ # Cron run outputs │ ├── plugins/ # Custom plugins ├── hooks/ # Lifecycle hooks ├── skins/ # CLI themes └── logs/ # agent.log, gateway.log, errors.log Let us go through each one. config.yaml – The Control Center This is the source of truth for everything non-secret. Your model choice, terminal backend, tool enablement, MCP server configurations – it all lives here.

You have two ways to edit it: hermes config edit # Opens in your default text editor hermes config set key value # Sets a single value from the command

line Most people use hermes config set for quick changes and hermes config edit when they want to review and update multiple settings at once..env – The Vault API keys, bot tokens, passwords – anything secret lives here. When you run hermes setup or use hermes config set with a value that looks like a secret (API keys, tokens, passwords), Hermes automatically routes it to .env instead of config.yaml. **Warning:** Guard this file. It contains the keys to your API accounts and your Telegram bots. Do not commit it to git, do not share it, do not post screenshots of it.

SOUL.md – The Identity Slot number 1 in the system prompt. Everything else loads after this. You wrote yours in Chapter 6, and you have seen how each profile gets its own in Chapter 19. This is the file that makes your agent yours. memories/ – What the Agent Remembers

Two files:

**MEMORY.md** (2,200 characters max) – The agent’s notes about your environment, project conventions, tool quirks, and lessons learned. Think of it as the agent’s notebook.

**USER.md** (1,375 characters max) – Your profile. Name, communication preferences, skill level, things you do not want.

Think of it as the agent’s notes about you specifically.

Both are injected into the system prompt as frozen snapshots at session start. Review them periodically. The agent writes them, but you can edit them too.

skills/ – The Learning Library

Every skill the agent creates, plus everything from the Skills Hub and bundled skills, lives here. The .hub/ subdirectory tracks Skills Hub state (which skills are installed, version info). The .archive/ subdirectory is where the Curator puts archived skills – they are recoverable with one command, never truly deleted.

state.db – The Long-Term Memory

This is the SQLite database that backs session search. It runs in WAL mode (Write-Ahead Logging, which makes it safe for concurrent access) and uses FTS5 indexing (Full-Text Search 5, which is SQLite’s most advanced text search engine).

This is what makes “what did we discuss three weeks ago?” actually work. The agent can search across weeks or months of conversation history, find relevant past discussions, and use them to inform its current response.

**Tip:** You never need to interact with state.db directly. The agent handles all reads and writes. But if you are a developer and want to poke around, any SQLite browser will open it.

cron/ – The Scheduler’s Filing Cabinet

jobs.json holds all your scheduled jobs. output/ stores the results of each cron run. If you want to debug why a cron job’s output looked wrong, check the output files in this directory.

Everything Else

**plugins/** – Custom plugins for extending Hermes functionality **hooks/** – Lifecycle hooks that fire at specific points (session start, session end, etc.)

**skins/** – CLI themes for customizing how Hermes looks in your terminal

**logs/** – Three log files: agent.log (general agent activity), gateway.log (messaging platform activity), and errors.log (errors and exceptions)

**Tip:** When something goes wrong, logs/errors.log is the first place to look. When hermes doctor is not giving you enough detail, the raw logs usually have the answer.

**17**

# SECURITY, SANDBOXING, AND SAFETY

## H

ermes is an agent that can run commands on your machine. That is what makes it powerful – and it is also what makes security important. This chapter covers how Hermes keeps things safe, and what you need to do to keep it that way.

**Command Approval: The Gatekeeper**

By default, Hermes asks for your approval before running any command. It shows you exactly what it wants to execute and waits for you to say yes or no. No surprises.

This is the most basic safety mechanism, and it works well for interactive use. You see every command before it runs, and you can reject anything that looks wrong.

For commands you run all the time (like ls, cat, git status), you can set up an allowlist. Commands on the allowlist execute immediately without asking. Everything else still requires approval.

**Remember:** The allowlist is a convenience feature, not a security bypass. Only add commands you would always say yes to. If you find yourself adding rm -rf to the allowlist, please reconsider your life choices.

DM Pairing: Who Gets to Talk to Your Agent

If your agent is connected to Telegram (or any messaging platform), anyone who discovers your bot could try to send it messages. DM pairing prevents this by tying the agent to specific user IDs.

When you set up the gateway, you provide your Telegram user ID. The agent only responds to messages from that ID. Everyone else gets ignored.

This is essential for any agent connected to a messaging platform. Without DM pairing, your agent (which can run commands on your machine, access your files, and use your API keys) is one bot discovery away from being controlled by a stranger.

**Warning:** DM pairing is not optional. If your agent has access to a terminal backend (which it does by default), an unpaired messaging bot is a security vulnerability. Always set up DM pairing during hermes gateway setup.

Container Isolation: The Safety Sandbox

For maximum isolation, run Hermes’s command execution inside a Docker container. The agent still runs on your machine, but any commands it executes happen inside a sandboxed container that cannot touch your host filesystem or network (unless you explicitly allow it).

Switch to the Docker backend with:

hermes config set terminal\_backend docker

This is the recommended setup for agents that run unattended (like cron jobs on a VPS). If something goes wrong – a buggy command, a confused agent, a malformed script – the blast radius is limited to the container.

Deployment: VPS vs. Serverless

Two common deployment patterns, each with tradeoffs:

**VPS (\$5/month):** - Always on, always available - Full control over the environment - Good for gateway bots that need to be reachable 24/7 - You manage updates, security patches, and uptime - Predictable monthly cost regardless of usage

**Serverless (Modal or Daytona):** - Costs nearly nothing when idle (you pay per compute-second) - Environment hibernates when not in use, wakes on demand - No server management - Ideal for agents that only run on cron schedules - Can be more cost-effective for intermittent use For most people, a VPS is the right choice if you want your agent always reachable via Telegram. Serverless is the right choice if your agent mainly runs cron jobs and you want to minimize costs between runs.

## General Security Hygiene

A few rules that apply regardless of your setup:

**Never share Telegram bot tokens.** Treat them like passwords. If one leaks, revoke it immediately via BotFather and create a new one.

**Keep .env protected.** File permissions should be 600 (owner read/write only). Do not commit it to version control. Do not include it in backups that other people can access. **Review MEMORY.md and USER.md periodically.** Make sure your agent is not storing sensitive information (passwords, credentials, personal data) in its memory files. If it is, edit the files and instruct the agent not to memorize that kind of information. **Use hermes doctor regularly.** It checks for common misconfigurations, including some security-related ones. **Keep Hermes updated.** Run hermes update periodically to get security patches and bug fixes.

**Tip:** The principle of least privilege applies here. Give your agent the minimum access it needs to do its job. If it does not need SSH access, do not configure SSH. If it does not need to modify system files, run it in Docker. Security is about reducing the surface area of what can go wrong.

**PART III**

## THE PART OF TENS

Every “For Dummies” book ends with lists of ten. These chapters are fast, practical, and designed to be bookmarked and revisited. Think of them as the cheat codes section at the back of a video game manual (if you are old enough to remember those).

**Chapter 24: Ten Tips for Getting the Most Out of Hermes**

1. Start with ONE Workflow

The temptation is enormous. You read about profiles, cron jobs, designers, researchers, programmers, and you want to set up everything on day one. Resist.

Pick one workflow. Get it working reliably. Then add the next. A daily morning brief is a great first pick – it is simple, useful, and proves the concept within 24 hours.

2. Write Your SOUL.md on Day One

Do not skip this. Do not “come back to it later.” SOUL.md shapes everything: how the agent talks to you, what it remembers, how it creates skills. Even three sentences are better than nothing.

3. Use OpenRouter to Start

OpenRouter gives you access to 200+ models through a single API key. It is the easiest way to get started because you can try different models without managing separate accounts. Once you know which model you love, you can switch to a direct provider later.

4. Check MEMORY.md Weekly

Open \~/.hermes/memories/MEMORY.md in a text editor every week or so. See what your agent has been remembering. Correct anything inaccurate. Delete anything outdated. Add things it should know but has not picked up yet.

This five-minute habit has an outsized impact on agent quality. Bad memories compound just like good ones.

5. Pin Your Best Skills Found a skill that works perfectly? Run hermes curator pin &lt;skillname&gt; to protect it from archival. The Curator can still patch and improve it, but it cannot archive or remove it.

6. Let the Curator Do Its Job

The Curator prunes skills that have not been used in 30+ days. This feels wasteful at first – “but what if I need that skill someday?” Trust the process. An overgrown skill catalog wastes tokens on every single conversation. The Curator keeps things lean. And archived skills are recoverable if you truly need them back.

7. Use Profiles to Separate Concerns

One agent trying to be everything is like one employee doing every job in a company. It works at tiny scale and falls apart fast. Separate concerns into profiles: work and personal, coding and writing, or project by project.

8. Set Up a Daily Brief First

Of all the things Hermes can do, a daily morning brief is the quickest win. It proves that cron scheduling works, that Telegram delivery works, and that your agent can do useful autonomous work. Build this first, celebrate the win, then tackle more complex workflows.

9. Run the Gateway on a VPS

Your agent only responds to Telegram messages when the gateway is running. If it is running on your laptop and your laptop sleeps, your agent goes silent. A \$5/month VPS keeps the gateway running 24/7. DigitalOcean, Hetzner, or any cheap provider works fine.

10. Join the Discord The Nous Research Discord has an active Hermes community. People share skills, workflows, troubleshooting tips, and creative uses you would never think of on your own. The fastest way to level up is learning from people who are a few steps ahead of you.

Chapter 25: Ten Common Mistakes (and How to Avoid Them)

1. Treating It Like ChatGPT

ChatGPT is a conversation that starts fresh every time (or at best has a limited memory feature). Hermes is a persistent agent with evolving skills and accumulating memory. Treat it like an ongoing working relationship, not a series of one-off questions. Invest in the SOUL.md, review the memories, let it learn.

2. Sharing Telegram Bot Tokens

This comes up surprisingly often. Someone creates a bot, shares the token with a friend so they can “try it out,” and now a stranger has access to an agent that can run commands on their machine. Each person needs their own bot. Each profile needs its own bot. No exceptions.

3. Making SOUL.md Too Restrictive

“You MUST only respond in bullet points. You MUST never use more than 50 words. You MUST always ask permission before doing anything.” Over-constrained agents become useless. Leave room for the agent to surprise you with helpful behavior you did not anticipate. Guide the personality, do not micromanage every response.

4. Ignoring the Curator Some people disable the Curator because they do not want their skills touched. This leads to a bloated skill catalog that wastes tokens on every conversation. The Curator’s worst-case action is archival – not deletion. And archived skills are recoverable. Let it do its job.

5. Not Using –dry-run Before Migrations

If you are migrating from OpenClaw, always run hermes claw migrate - -dry-run first. This shows you exactly what would be migrated without actually changing anything. Skipping this step and then discovering conflicts is frustrating and avoidable.

6. Forgetting to Run source \~/.bashrc After Install The installer adds Hermes to your PATH, but your current shell session does not know about it yet. If you type hermes right after installing and get “command not found,” this is almost certainly why. Run source \~/.bashrc (or source \~/.zshrc if you use Zsh) and try again.

7. Overloading One Profile

If your single agent has 40 skills, memories about five different projects, and a SOUL.md that tries to be a designer-programmer-researcherwriter-analyst, it is time to split into profiles. Signs of overload: confused responses, irrelevant skill suggestions, memory full of unrelated facts.

8. Not Checking Token Usage

LLM API calls cost money. If you are running cron jobs every hour, spawning subagents, and doing long coding sessions, costs can add up. Run /usage periodically to see what you are spending. Run /insights for deeper analysis over time. Catching a runaway job early saves real money.

9. Skipping hermes doctor When Things Break

When something is not working, the instinct is to start googling or asking in Discord. Before you do either, run hermes doctor. It checks your Python version, dependencies, config file validity, API key connectivity, and a dozen other things. It catches the most common issues and tells you exactly how to fix them.

10. Never Reading MEMORY.md and USER.md

Your agent is building a model of you and your environment. If you never check what it has stored, you might be surprised by inaccuracies that compound over time. A quarterly review (at minimum) of both files keeps your agent’s understanding aligned with reality.

**18**

# TEN WORKFLOWS TO BUILD THIS WEEKEND

ach of these workflows can be set up in under 15 minutes. For each one, you get a description of what it does and a copy-paste prompt to send your Hermes agent. Just paste the prompt, let the agent set it up, and you are done.

## E

1. Morning News Digest Wake up to a personalized summary of what happened overnight. Covers your interest areas, skips the noise, lands in your Telegram before your alarm goes off. **Prompt to paste:** Set up a recurring cron job: every weekday at 7am, pull the top headlines from AI, tech, and business news. Summarize the 5 most important stories in 3 sentences each. Include source URLs. Deliver to Telegram. Keep total length under 500 words.

2. Code Review Assistant When you have open PRs that need review, this workflow summarizes the changes, flags potential issues, and gives you a quick verdict so you can prioritize your review time. **Prompt to paste:** When I say "review PRs", check my open pull requests in the current git repository. For each PR, summarize: what changed, how many files were touched, any potential issues you spot (missing tests, large diffs, style violations). Give me a priority ranking of which to review first.

3. Email Draft Writer

You describe the gist of what you want to say, and the agent drafts the full email in your tone and style. Especially useful for those “I know what I want to say but I have been staring at the blank compose window for ten minutes” situations.

**Prompt to paste:** I'm going to ask you to draft emails. When I do, I'll describe the situation and what I want to convey. Write the email in a professional but warm tone. Keep it concise. Always end with a clear call to action. Save a skill for this so you learn my style over time.

4. Social Media Scheduler Draft and queue posts across platforms. The agent helps you brainstorm angles, write the copy, and organize your posting schedule. **Prompt to paste:** Help me plan social media content. When I give you a topic or idea, draft 3 variations: one for X (short, punchy, under 280 chars), one for LinkedIn (professional, 150-200 words), and one for a longer thread format. Save each to a file organized by date.

5. Learning Journal A daily prompt that helps you reflect on what you learned. The agent asks you questions, captures your thoughts, and over time builds a searchable record of your learning journey.

**Prompt to paste:** Set up a daily cron job at 9pm: send me a Telegram message asking "What did you learn today?" When I reply, save my response to a markdown file at \~/learning-journal/YYYY-MM-DD.md with the date as the filename. Once a week on Sunday, summarize the week's entries into key themes and insights.

6. Expense Tracker Describe a purchase in natural language and the agent logs it to a structured file. “Lunch at the Thai place, \$14” becomes a timestamped entry in your expense log. **Prompt to paste:** When I tell you about an expense, log it to \~/expenses/YYYY-MM.csv with columns: date, amount, category, description. Infer the category from context (food, transport, software, etc). At the end of each month, generate a summary by category with totals.

7. Bookmark Organizer Turn your pile of saved links into organized, searchable knowledge. The agent fetches each link, summarizes it, tags it by topic, and files it away. **Prompt to paste:** When I send you a URL, fetch the page, write a 3-bullet summary, auto-tag it by topic (AI, programming, business, health, etc), and save it to \~/bookmarks/YYYY-MM.md organized by tag. Make the summaries scannable -- I should be able to skim 20 of them in 2 minutes.

8. Meeting Notes Summarizer After a meeting, dump your raw notes (or a transcript) and the agent turns them into structured meeting notes with action items, decisions, and open questions.

**Prompt to paste:** When I paste meeting notes or a transcript, create structured meeting notes with these sections: Attendees, Key Decisions, Action Items (with owners if mentioned), Open Questions, and a 3-sentence Summary. Save to \~/meeting-notes/YYYY-MM-DD-topic.md.

9. Habit Tracker A daily check-in that asks about your habits and tracks your streaks. Simple, but the consistency of a daily prompt makes a real difference. **Prompt to paste:** Set up a daily cron job at 8pm: send me a Telegram message asking about my habits. Track these: exercise (yes/no), reading (minutes), water (glasses), and sleep (hours). When I reply, log it to \~/habits/YYYY-MM.csv. Each Sunday, show me my weekly stats with streaks and trends.

10. Weekly Review An end-of-week reflection that looks back at what happened, what went well, and what to focus on next week. The agent searches your recent conversations and activities to help prompt your thinking. **Prompt to paste:** Set up a weekly cron job for Friday at 5pm: search our conversations from this week, summarize what I worked on, and send me a Telegram message with 3 prompts: "What went well this week?", "What could have gone better?", and "What's the #1 priority for next week?"

When I reply, save the full review to \~/weekly-reviews/YYYY-WNN.md.

**Tip:** You do not need to build all ten. Pick the one or two that would make the biggest difference in your daily life. Get those running reliably, then come back for more. Each workflow compounds over time as the agent learns your patterns and preferences.

**19**

## GLOSSARY

## A

**gent.** A software program that can reason about tasks, decide what tools to use, execute actions, and adapt based on results. In the context of this book, “agent” almost always means a Hermes Agent instance.

**Cron.** A scheduling system that runs tasks at specified times or intervals. Named after the Unix cron daemon. In Hermes, cron jobs are defined in natural language and stored in \~/.hermes/cron/jobs.json. The gateway daemon checks for due jobs every 60 seconds.

**Curator.** The background maintenance system that keeps the skill catalog lean. It runs automatically during idle periods (7+ days since last run, 2+ hours idle). It transitions unused skills through stages: active to stale (30 days unused), stale to archived (90 days unused). It never deletes skills, only archives them to a recoverable location.

**FTS5.** Full-Text Search 5, SQLite’s most advanced full-text search engine. Hermes uses FTS5 to index all conversation history in state.db, making it possible to search across weeks or months of past conversations quickly.

**Gateway.** The messaging bridge that connects Hermes to external platforms like Telegram, Discord, Slack, WhatsApp, and Signal. Runs as a daemon process, typically on a VPS. Handles message routing, bot connections, and cron job execution.

**GEPA.** Genetic-Pareto Prompt Evolution. An offline optimization pipeline that improves skills by analyzing execution traces, generating candidate variants, and evaluating them against rubrics. Lives in a separate companion repository (NousResearch/hermes-agent-self-evolution). Published as an ICLR 2026 Oral paper. No GPU required – runs entirely through API calls.

**Hermes Agent.** The open-source, self-improving AI agent built by Nous Research. The subject of this entire book. Available at github.com/NousResearch/hermes-agent.

**LLM.** Large Language Model. The AI model that powers the agent’s reasoning and language generation. Examples include Claude (Anthropic), GPT (OpenAI), Gemini (Google), and Llama (Meta). Hermes works with any LLM through its translation layer.

**MCP.** Model Context Protocol. An open standard for connecting AI models to external tools and data sources. Hermes supports MCP servers, which means any tool built to the MCP standard can plug into your agent without custom integration work.

**MEMORY.md.** The agent’s persistent notebook, stored at \~/.hermes/memories/MEMORY.md. Limited to 2,200 characters. Contains the agent’s notes about your environment, project conventions, tool quirks, and lessons learned. Injected into the system prompt at session start.

**Nous Research.** The AI research company that builds and maintains Hermes Agent. Known for open-source AI models and tools. Website: nousresearch.com.

**Ollama.** A tool for running large language models locally on your own machine. Hermes can connect to Ollama as a model provider, letting you use local models without sending data to external APIs.

**OpenClaw.** Another open-source AI agent framework. Hermes can migrate settings, memories, skills, and API keys from OpenClaw installations using hermes claw migrate.

**OpenRouter.** An API gateway that provides access to 200+ AI models through a single API key and billing account. Recommended as the starting provider for new Hermes users due to its flexibility and model variety.

**Profile.** A fully isolated Hermes instance with its own configuration, memory, skills, sessions, and identity. Profiles let you run multiple specialized agents on the same machine without any data leaking between them. Created with hermes profile create &lt;name&gt;.

**ReAct Loop.** The core agent execution pattern: Reason (think about what to do), then Act (do it), then observe the result, then repeat. Hermes uses a synchronous ReAct loop with five steps: build system prompt, check compression, make API call, execute tool calls, loop again.

**Skill.** A Markdown file with YAML frontmatter that encodes a reusable procedure. Skills are the agent’s procedural memory – not what it knows, but how it does things. Skills can be created by the agent autonomously, installed from the Skills Hub, or bundled with Hermes.

**Skills Hub.** The official repository of Hermes skills at agentskills.io. Contains 687 skills across 18 categories, including 87 built-in skills, 79 optional skills, 16 from Anthropic, and 505 from LobeHub.

**SOUL.md.** The identity file that defines who the agent is. Stored at \~/.hermes/SOUL.md (or in the profile directory for non-default profiles). Occupies slot number 1 in the system prompt, before anything else loads. Hand-authored and static – you write it, the agent does not modify it.

**Subagent.** An isolated agent instance spawned by a parent agent to handle a delegated task. Subagents inherit the parent’s profile (skills, config) but get their own conversation context. Created via the delegate\_task tool. Share the parent’s 90-turn budget.

**System Prompt.** The instructions sent to the LLM at the beginning of every API call. In Hermes, the system prompt is assembled from multiple sources: SOUL.md (slot 1), memory files, skill catalog headers, and other context. The agent builds it fresh at each loop iteration.

**Terminal Backend.** The execution environment where the agent runs commands. Hermes supports seven: local, Docker, SSH, Modal, Daytona, Singularity, and Vercel Sandbox. Switch backends with a config change – no code modifications needed.

**TUI.** Terminal User Interface. The interactive command-line interface you get when you run hermes. Features multiline editing, slash-command autocomplete, conversation history, streaming tool output, and interruptand-redirect.

**USER.md.** The user profile file, stored at \~/.hermes/memories/USER.md. Limited to 1,375 characters. Contains the agent’s notes about you specifically: your name, communication preferences, skill level, and things to avoid. Injected into the system prompt at session start alongside MEMORY.md.