![](images/page_0_image_0.jpg)

# AI-Native Software Engineering

**Building with AI Agents and Spec-Driven Development**

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

**Alfonso Graziano**

![](images/page_1_image_4.jpg)

## AI-Native Software Engineering

by Alfonso Graziano Copyright © 2027 Alfonso Graziano. All rights reserved.

Published by O’Reilly Media, Inc., 141 Stony Circle, Suite 195, Santa Rosa, CA 95401.

O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles ([https://oreilly.com](https://oreilly.com/)). For more information, contact our corporate/institutional sales department: 800-998-9938 or

corporate@oreilly.com.

Acquisitions Editor: Louise Corrigan Development Editor: Sarah Grey Production Editor: Clare Laylock Interior Designer: David Futato Interior Illustrator: Kate Dullea February 2027: First Edition

## Revision History for the Early Release

2026-05-05: First Release

See [https://oreilly.com/catalog/errata.csp?isbn=9798341674738](https://oreilly.com/catalog/errata.csp?isbn=9798341674738) for release details.

The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. AI-Native Software Engineering, the cover image, and related trade dress are trademarks of O’Reilly Media, Inc.

The views expressed in this work are those of the author and do not represent the publisher’s views. While the publisher and the author have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the author disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights.

979-8-341-67469-1

[LSI]

## Brief Table of Contents (Not Yet Final)

## Preface (unavailable)

Chapter 1: The AI-Native Engineer (unavailable) Chapter 2: The AI Tool Landscape (unavailable)

### Chapter 3: Context Engineering

Chapter 4: Rules, Skills, and Custom Agents (unavailable) Chapter 5: Model Context Protocol (unavailable)

### Chapter 6: Spec-Driven Development

### Chapter 7: Spec-Driven Development Workflows (unavailable)

Chapter 8: Spec-Driven Development Frameworks (unavailable) Chapter 9: Agent Orchestration Patterns (unavailable) Chapter 10: The Software Development Lifecycle (unavailable)

## Chapter 1. Context Engineering Fundamentals

> Context engineering is the delicate art and science of filling the context window with just the right information for the next step.
>
> —Andrej Karpathy

### A NOTE FOR EARLY RELEASE READERS

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

This will be the 3rd chapter of the final book. Please note that the GitHub repo will be made active later on.

If you’d like to be actively involved in reviewing and commenting on this draft, please reach out to the editor at [sgrey@oreilly.com](mailto:sgrey@oreilly.com).

When you interact with an AI coding agent, everything the model knows about your task, your codebase, your coding standards, and your intentions must arrive in a single place: the context window. The model can’t browse your files on its own initiative, remember what you agreed on last Tuesday, or look up your team’s preferred testing library unless something in its environment delivers that information. It can only work with what it receives. And what it receives, you control.

That’s the insight behind context engineering: what matters most isn’t how clever your prompt is. It’s whether the model receives the right information to reason well. Your system prompt, your rules files, the code snippets you reference, the tool definitions the runtime injects, the conversation history that accumulates over the session: all of it lands in the context window and shapes what the agent does next.

Context engineering is the discipline of making that context work well. It means deciding what to include and what to leave out, structuring information so the model’s attention lands where it matters, and keeping the context accurate as sessions evolve and codebases change.

Consider a straightforward scenario: You ask your coding agent to add a new API endpoint to a Node.js service. The agent writes something that looks reasonable. Then you open the file and notice it uses Moment.js, which your team deprecated two years ago because of bundle size. It skipped the Zod validation your architecture requires for all inputs. The test it wrote is a unit test, but your CI pipeline gates on integration test coverage. Nothing the agent produced was wrong in the abstract–it was just

wrong for your system. The temptation is to respond by writing a more detailed prompt next time. But the real issue isn’t how you phrased the request. It’s that the agent had no context about Moment.js being banned, about Zod being required, or about your testing conventions. All three problems would disappear if the relevant information were reliably already in the context before the agent started reasoning. That’s context engineering.

Context engineering is different from tool selection and prompt crafting, though they overlap. Choosing whether to use Cursor or Copilot, or deciding whether to use Claude or GPT-x as the underlying model, are tool selection decisions. Figuring out how to phrase a request clearly and precisely is prompt crafting. Context engineering is the layer beneath both: it concerns the totality of what the model sees when it begins reasoning, regardless of which tool or model you’re using.

This idea has become more concrete as AI coding tools have moved beyond single-prompt interactions into multi-step agentic workflows. When an agent can execute dozens of tool calls across a long session–reading files, running tests, querying databases, and writing code over many turns–“write a better prompt” is no longer sufficient guidance. The whole state of the

model at each decision point matters. Context engineering is what you do to make that state consistently useful.

You can think of it as the infrastructure layer of working with AI. Rules files, skills, project orientation documents, and carefully scoped file references are the infrastructure you build once so that every future session benefits from it. The agent that works well in your codebase today isn’t a better model than the one that made mistakes last month. It’s the same model with better context.

This infrastructure focus is what makes context engineering compound over time in a way that prompt improvements don’t. A well-crafted prompt benefits only the session that uses it. A rules file committed to your repository benefits every engineer on the team, in every session, automatically. A skill written once for a recurring task type provides its benefits every time that task is performed. In 2025, the Anthropic engineering team [described](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) context engineering as “the natural progression of prompt engineering.” The primary question shifts from “how should I phrase this?” to “what configuration of context is most likely to generate the desired behavior?”

### From Prompt Engineering to Context Engineering

Prompt engineering remains a prerequisite for working well with AI. But the shift from single-prompt interactions to multi-step agentic sessions changes how you diagnose and fix problems.

If an agent is producing wrong output, the instinct of a prompt engineer is to rewrite the instruction: make it more specific, add a constraint, clarify the expected format. The instinct of a context engineer is to ask: Did the model have what it needed? Was the relevant file included? Was a conflicting rule loading? Was the context window already full of stale conversation history when the critical instruction arrived? Did the system prompt describe the

right role for this task? These are different diagnostic questions, and they lead to different solutions.

Prompt engineering is a local optimization: tuning one input for one interaction. Context engineering is a systems discipline: managing the full state the model sees across an entire session, and across all the sessions your team runs over the lifetime of a project. You’re not gaming the model or finding workarounds for its limitations. You’re giving the model what it needs to reason well.

#### PRACTICE

Take a recent AI coding interaction where the output disappointed you.

What was missing from its context? Was a relevant file absent? Was a constraint you consider obvious never actually stated? Did the session accumulate enough history that the original goal got buried? Write down one piece of context that, if it had been present, would likely have produced a better result. Try using it in a new conversation.

### The Core Problem: Right Context, Right Time, Limited Window

Context engineering exists because of a hard constraint: the context window is finite, and models don’t process all of it equally. Getting context right means working within this constraint thoughtfully.

Every LLM has a context window measured in tokens, roughly three to four characters each on average. Everything outside that window is invisible to the model. Modern frontier models support large windows, some exceeding one million tokens, but the size of the window doesn’t tell the whole story.

#### The Attention Problem

[The transformer architecture described in the pivotal 2017 paper “Attention Is All You Need” underlies virtually every modern language model. It](https://arxiv.org/abs/1706.03762) computes pairwise attention between tokens. Every token attends to every other token in the context, and the model learns which relationships matter. This is what allows an LLM to track a variable name defined at the top of a file and use it correctly 300 lines later, or follow a logical argument through multiple paragraphs without losing the thread.

But this mechanism scales as n² in the number of tokens. As context length grows, a model with n tokens in its context window must reason about n² pairwise relationships. At 100,000 tokens, that’s 10 billion relationships to track. The model’s attention capacity, its ability to weigh every piece of information appropriately, gets stretched thinner as the context grows longer.

[Position encoding interpolation](https://arxiv.org/pdf/2306.15595) and other techniques allow models to handle longer sequences, but the fundamental tension between context size and attention focus remains. Models develop their attention patterns from training data, where shorter, more focused sequences are more common than very long ones. This means models have less experience with contextwide dependencies, creating a performance gradient: they tend to be highly capable at shorter contexts, but measurably less reliable as context length grows.

#### The Lost-in-the-Middle Phenomenon

In a [2023 study](https://arxiv.org/abs/2307.03172), researchers asked models to retrieve relevant information from contexts of varying lengths, placing the target information at different positions within the window. The Models reliably attended to information near the beginning and end of the context window, while performance on information placed in the middle degraded significantly. In multidocument question-answering tasks, models consistently underperformed when the relevant document was positioned in the middle of a long context, even when the total context length was well within the model’s supported window. Adding more documents to the context made the models less

accurate, not better informed. The researchers dubbed this the “lost in the middle” phenomenon.

This matters for how you structure context. A security constraint buried on line 800 of a 1,200-line rules file gets less attention than the same constraint stated in the first ten lines. A critical file reference added in the middle of a long conversation history may receive less reliable attention than one added at the beginning of a fresh session. The position of information in the context window matters, not just its presence.

#### Context Rot

As agents work through multi-turn sessions, the context window fills from both ends. The static context established at the start (containing the system prompt, rules, and tool schemas) sits at the beginning. The conversation history and tool results accumulate as the session progresses. As the session grows longer, earlier content gets pushed toward the middle of the window– precisely where attention is weakest.

[Researchers](https://research.trychroma.com/context-rot) call this context rot: the model’s ability to accurately recall earlier information decreases as the number of tokens grows. The model isn’t doing anything wrong. It’s a consequence of the attention dynamics described above, applied to a session that has simply gone on long enough. This changes how you should think about capacity. A model with a 200,000-token context window doesn’t give you 200,000 tokens of reliable working space. Given the lost-in-the-middle effect and the way attention degrades as context grows, a safe effective context window is roughly 50% of the advertised limit. Researchers are actively developing techniques to improve this, including better position encodings, sparse attention mechanisms, and retrieval-augmented approaches that offload context to external memory. But for now, treating half the window as your reliable budget is a pragmatic rule of thumb that helps you plan sessions and decide when to reset.

Context rot can be hard to diagnose because the degradation is gradual. The agent doesn’t suddenly stop working. It starts making subtle mistakes: using a library it knew to avoid early in the session, forgetting a constraint that shaped earlier decisions, losing track of a goal established at the beginning. The output still looks plausible. It’s just increasingly wrong for your specific system, because the context that defined your specific system is now buried in the middle of a long conversation history.

#### The Human Working-Memory Parallel

Humans can reliably hold a limited number of items in working memory at [once: roughly four chunks of meaningful information, as Nelson Cowan’s research shows. Ask someone to hold ten unrelated facts in mind while](https://pmc.ncbi.nlm.nih.gov/articles/PMC2864034/) solving a complex problem, and performance degrades not because they are insufficiently capable but because the cognitive resource is limited.

#### PRACTICE

Try this yourself: memorize the following ten items while simultaneously calculating 47 times 23 in your head: “red bicycle, 9:45 AM, contractual obligation, the smell of rain, Portugal, 7.3 percent, a broken hinge, next Thursday, maple syrup, the word ‘ephemeral.”’

Once you have the arithmetic answer, try to recall all ten items. Most people find that several have quietly slipped away. The facts didn’t vanish because you are incapable. They vanished because working memory is a finite resource, and the arithmetic task competed for the same budget. This is exactly what happens inside a context window when you pack it with too much information alongside a complex reasoning task.

LLMs face the same kind of constraint. The attention budget available for any given piece of information decreases as the total volume of context grows. Like a person trying to juggle too many open considerations at once, an agent working in an overfull context window loses track of earlier information–not because it’s incapable, but because the resource is saturated.

This analogy points to the solution humans use: external memory. We write things down when they are too important to leave only in working memory. An agent working on a long-horizon task should do the same: persist critical information to files, rather than relying on it surviving intact through dozens of context turns. I’ll return to this in the section “Avoiding Context Rot.”

#### The Right-Time Problem

Even with infinite context windows and uniform attention, a second problem would remain: not all context is useful at all times. A constraint about database-migration procedures isn’t relevant when the agent is updating a CSS layout. Tool definitions for a web-scraping server are wasted tokens in a session about refactoring TypeScript types. A detailed skill description for adding API endpoints is noise when the task is writing documentation.

Context that is present but irrelevant occupies attention budget and competes for the model’s focus. The “right time” dimension of the problem matters as much as the “right content” dimension. Good context engineering means making sure information is available when a task requires it and absent when it doesn’t.

This is the motivation for on-demand context loading: keeping the baseline context lean and retrieving specialized information only at the moment a task actually requires it. A well-designed context system loads project-wide constraints automatically, but pulls in task-specific workflows only when the agent is performing that type of task.

#### The Two Failure Modes

The core problem has two failure modes, and they pull in opposite directions.

Too little context means the agent lacks information it needs. It fills the gaps from its training data, producing output that follows the most common patterns for the stack and the task type. That reasoning may be perfectly

fine in the abstract, yet completely wrong for your system. The Node.js endpoint scenario from the start of this chapter is a clear example: every mistake the agent made (the deprecated library, the missing validation, the wrong test type) traced back to information that was never in the context. These aren’t model failures. They’re context failures: the model was never given the information that would have led to the right decision. Too much context is the opposite failure, and it’s less obvious. A context window loaded with every file in the repository, every rule ever written, a long conversation history from hours of previous work, and extensive background documentation doesn’t produce better output. It produces worse output, more slowly, at a higher cost.

The “lost in the middle” research explains why: Models reliably attend to content at the beginning and end of the context window, but give too little weight to content in the middle. A critical constraint buried deep in a long rules file surrounded by lower-priority guidance receives less attention than the same constraint stated in the opening lines. More context doesn’t mean more attention to every piece of that context.

There’s also a simpler cost. Every token in the context window costs money and adds latency. A session that loads substantial irrelevant context on every interaction accumulates cost across hundreds of sessions. For teams running agents at scale across an entire engineering organization, the economics of context size matter.

Context engineering is the practice of navigating between these two failure modes: assembling enough context for the model to reason well, structured so attention lands where it should and updated to stay accurate as conditions change.

#### Mandatory and Optional Context Components

Here’s a useful simplification: the only piece of context that is strictly mandatory is the user’s query. Without a user message, there is nothing to respond to. Everything else is optional.

Optional doesn’t mean unimportant. A system prompt that establishes the agent’s role and behavioral constraints is optional in the strict sense, but you’d never skip it in practice. An agent without a system prompt has no stable identity, no understanding of the codebase it’s working in, and no constraints on what it can and can’t do. But calling it optional is the point: it reminds you that every component beyond the user’s request is a deliberate choice with a cost.

Every piece of context you add beyond the user’s request consumes tokens and competes for attention. It should earn its place by making the model’s output meaningfully better. A rules file that loads 2,000 tokens of project conventions on every session should be examined: are all 2,000 of those tokens relevant to the tasks the agent typically handles? A tool schema that describes an API the agent calls once a month occupies space in every session for the sake of rare use. Conversation history from five hours ago may contain decisions that still matter or may be purely noise from a completed subtask. The goal isn’t to minimize context for its own sake. You want enough context for the agent to reason accurately, and you want it to be signal, not noise. Components that earn their place improve the agent. Components that don’t dilute it.

A useful discipline is to evaluate each context component against two questions:

How often does this information actually influence the output in a positive direction?

#### What would break if this were absent for a session?

If the answer to the first question is “rarely” and the answer to the second is “nothing obvious,” the component belongs in on-demand loading rather than always-on context.

Treating every context component as something that earns its place, rather than something added by default and left there, is one of the most useful habits you can develop in this work.

#### A Taxonomy of Context Components

Agents built on modern LLMs can receive many different kinds of context. Understanding each component, what it is, what it costs, and what it contributes helps you compose them well. The following sections provide a conceptual map. Chapter 7 then shows you how to implement each component in real codebases and build them into a sustainable context system.

#### System Prompts

The system prompt is the base layer of the agent’s context. It sets the model’s identity, goals, behavioral constraints, tone, and output expectations. Think of it as the standing instruction set that shapes how the model interprets and responds to everything else it receives. A well-structured system prompt typically includes a role definition (who this agent is and what domain it operates in), a statement of goals (what it should try to accomplish), behavioral rules (what it must always do and what it must never do), and output format expectations (how it should structure responses and what level of detail is appropriate). In tools like Cursor, Copilot, and Claude Code, the system prompt is assembled automatically by the tool’s runtime, with your configuration files contributing key sections.

The system prompt is usually static: written once and loaded identically into every session. This makes it both the most reliable component and the one with the highest always-on cost. Every word in the system prompt occupies context in every interaction, whether relevant or not. Precision matters more than comprehensiveness here.

There’s research to back this up. In a [2024 paper](https://openreview.net/forum?id=R6q67CDBCH), Harada et al. quantified the relationship between rule count and compliance in what they call the “curse of instructions.” The probability of a model following all rules simultaneously is approximately p^N, where N is the number of independently verifiable instructions and p is the per-rule adherence rate.

With a realistic per-rule adherence of 95%, five rules yield 77% all-rules compliance. Ten rules drop to 60%. Twenty rules drop to 36%. In plain terms: every rule you add to a system prompt reduces the probability that all rules will be followed. A system prompt with ten focused constraints will outperform one with 30 that tries to anticipate every edge case. This means the rules in your system prompt should earn their places individually. Move procedural constraints (like parameter formatting and output structure) into tool descriptions, where the schema enforces them. Merge rules that protect the same invariant into a single statement. Delete rules already enforced by the tool framework or by separate rules files that load alongside the prompt.

When you do write rules, clarity of language matters as much as brevity. Vague instructions like “always make sure URLs are properly formatted” leave the model to interpret what “properly” means. I recommend the Easy Approach to Requirements Syntax (EARS) technique, which provides four unambiguous templates for different rule types:

#### Ubiquitous rule

#### The system shall [action]

#### Event-driven rules

#### When [trigger], the system shall [action]

#### State-driven rules

#### While [condition], the system shall [action]

Unwanted-behavior rules::imagesim If [situation], the system shall [response]

Rules written in EARS are testable and leave less room for the model to misinterpret intent. (Chapter 7 shows concrete examples of system prompts and rules files for real codebases.)

Anthropic’s engineering team puts it well: the right altitude for a system prompt is the Goldilocks zone between two failure modes. Hardcoding complex, brittle logic for every possible scenario creates fragility and forces constant maintenance. Providing vague, high-level guidance that falsely assumes shared context leaves the agent without enough signal to behave consistently. The goal is specific enough to guide behavior effectively, yet flexible enough to let the model exercise judgment for cases you didn’t anticipate.

![](images/page_17_image_1.jpg)

Figure 1-1. The system prompt spectrum. On the left extreme, over-specification: every edge case hardcoded, producing brittle rules that break with any change. On the right extreme, underspecification: vague guidance that assumes shared context the model doesn’t have. The effective zone sits in the middle, where rules are specific enough to guide behavior but flexible enough to let the model exercise judgment.

#### User Input and User-Provided Context

User input is the request that begins or advances the current task. It defines what the agent should focus on right now, sets the task boundary, and shapes which other context components matter. Without a user message, the agent has no goal to work toward.

User input can take many forms: a natural language question, a code change request, a specification to implement, a bug to diagnose, a refactoring to perform. In modern AI coding tools, user input also includes any files, symbols, or documentation you reference explicitly in your message, typically through an @ prefix. These references pull specific content from your codebase into the context at the moment you need it, without those files occupying space in every session.

This user-provided context is one of your most direct ways to shape agent behavior at task time. Rather than relying on the agent to explore and find the relevant files on its own, you hand it exactly the slice of the codebase it needs to understand the task. You give it the pattern to follow by referencing the existing handler that does something similar. You give it the constraint to respect by referencing the file that defines the interface it must stay compatible with.

When you find yourself repeatedly providing the same additional context for a recurring task type, that’s a signal: the recurring context belongs in a persistent component (a rule or a skill) rather than being re-explained in every user message.

#### Rules, Style Guides, and Constraints

Rules are persistent context: project conventions, coding standards, architectural decisions, security constraints, and behavioral guardrails that the agent should follow consistently across all tasks, without being reminded in every message. Each AI coding assistant implements rules in slightly different ways; refer to the documentation of your tool of choice for more information.

What makes rules different from other context components is that they are always on. They load automatically into every session regardless of the task. This makes them the right place for constraints you would want the agent to follow even when you aren’t thinking about them: never use string concatenation in SQL queries, always validate inputs with the team’s schema library, always run tests before declaring a task complete. Being always-on means rules have a cost. Short, focused rules that state one constraint per entry are more effective than comprehensive rules files that try to capture every conceivable convention. Including the reason behind each rule, not just the rule itself, helps the agent apply it correctly in edge cases it wasn’t written for. “Use date-fns instead of moment.js” is a rule. “Use date-fns instead of moment.js because Moment is deprecated and adds

70 KB to the bundle” is a rule the agent can apply even to situations you didn’t specifically anticipate.

Chapter 7 covers the full instruction hierarchy, from global personal preferences to project-level team conventions to file-specific task rules, with concrete examples for each level.

#### Skills

Many tasks have a recurring shape. You review pull requests using the same focus areas every time. You generate commit messages from diffs using the same format. You write test files following the same structure. [Skills](http://agentskills.io/) are the standard for capturing that recurring structure and injecting it into context at runtime. A skill is a Markdown file that describes how to perform a specific type of task following your team’s conventions. Where a rule states a constraint, a skill describes a workflow. “Always validate inputs with Zod” is a rule. “When adding a new API endpoint, follow these eight steps, including validation, error handling, repository pattern, integration test, and OpenAPI spec update” is a skill. Skills are the right container for the kind of step-by-step domain knowledge that a senior engineer carries about how to do recurring work correctly in a specific codebase.

Skills earn their place in the context engineering taxonomy because they solve the context cost problem cleanly. The skill’s content doesn’t load in every session by default. It loads exactly when it’s needed, and it brings a structured, consistent prompt rather than a hurriedly typed variation each time. Instead of retyping a structured code review request, you invoke /review-pr, the tool injects the full prompt, and the agent executes it. What makes skills interesting from a context engineering perspective is their loading model. A typical implementation uses progressive disclosure with three tiers. At session start, the agent builds a catalog of available skills and tells the model each skill’s name and description, costing roughly 50 to 100 tokens per skill. This catalog is always present. When a skill is activated, the agent loads the full instructions (the skill’s body, which can run to a few thousand tokens). Finally, additional resources referenced by the skill (scripts, reference docs, templates) are only loaded if and when the skill instructions tell the model to use them. The model sees all skill names and descriptions every session by default, but the full instruction blocks stay out of context until a skill is actually triggered.

A skill is a discoverable instruction bundle, but who triggers it and when varies by implementation. In practice, there are several common patterns:

#### Model-driven activation

**The agent sees the catalog of available skills and decides on its own when one is relevant. When it determines a match, it loads the skill’s full instructions via a file-read tool. The catalog entries cost tokens up front, but the bulk of the content, the actual instructions and resources, loads only when the model decides it’s needed.**

#### User-explicit activation

**The harness intercepts a slash command like /skill-name and injects that skill’s instructions into the next turn. The user decides when the skill is relevant, not the model. Cursor, Codex, Claude Code, and other tools follow this pattern.**

#### Disabled or hidden

A skill can opt out of model-driven activation entirely, so it never appears in the agent’s catalog and can only be **triggered by the user or the system.** This is useful for skills that are powerful but context-expensive and should only run when deliberately requested.

Some implementations add metadata to mark a skill as user-only, agentonly, or both. This distinction matters: a skill that generates database migrations might be safe for the model to invoke autonomously, while a skill that sends emails should require explicit user invocation.

Most AI coding tools now provide built-in ways to create skills. Claude Code, GitHub Copilot, and similar tools expose a dedicated skill for creating other skills, often invoked with something like /create-skill. The exact syntax varies across tools, but the workflow is consistent: describe what the skill should do, and the tool generates the Markdown file with the right structure and metadata. This lowers the barrier significantly, since you don’t need to learn the skill format from scratch.

Beyond creating your own, community-driven skill registries are emerging as a way to share and discover reusable skills across teams and projects. Platforms like [Skills.sh](http://skills.sh/) and [Tessl](https://tessl.io/) offer curated catalogs of skills for common workflows: code review, testing patterns, documentation generation, migration playbooks, and more. These registries let you bootstrap a project’s skill set quickly by pulling in well-tested skills rather than writing everything from scratch, then customizing them to fit your team’s specific conventions.

Multiple tool vendors also publish best practices for writing effective skills. [Anthropic’s skill authoring guide](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) is one example, covering structure, naming, trigger conditions, and common pitfalls. Checking the documentation for your tool of choice before writing your first skill will save you iteration time.

#### Tools

Tools define the actions an agent can take. When the runtime injects tool schemas into the context, the model learns what functions it can call, what parameters each function expects, and what each function returns. This is the mechanism that lets an agent read files, run terminal commands, query external services, search a codebase, or interact with any system the tool provides access to.

Tools are both a context component and a context retrieval mechanism. They consume tokens in the context window as schema definitions, and they let the agent pull in more context during execution. Good tool design keeps the schema descriptions clear and unambiguous, holds the footprint small, and makes sure tool outputs are concise enough not to flood the context with irrelevant data when they are called.

The number of tools available to an agent matters. A bloated tool set with many overlapping capabilities creates decision paralysis: if a human engineer can’t tell which tool to use in a given situation, an agent won’t do better. Providing only the tools a task actually requires, with clear descriptions of each, leads to more reliable agent behavior.

To make this concrete, consider what a typical AI coding agent needs. The tool set usually breaks down into a few categories: file operations (reading, writing, and editing files), codebase search (pattern matching by filename and content search by regex), shell execution (running commands in a terminal), web access (fetching URLs and searching the web), task management (tracking progress across multi-step work), and user interaction (asking clarifying questions). More advanced agents add tools for notebook editing, spawning sub-agents for parallel work, plan management, and integration with external services through protocol-based extensions. Each tool’s schema, its name, parameter types, and description occupy tokens in the context window. The more tools you expose, the higher the baseline cost before the agent has even started working. Chapter 8 covers the Model Context Protocol, the emerging standard for how agents discover and call tools across different systems, in depth.

#### Environment Context: Runtime and Metadata

Environment context covers the background facts the agent needs to orient itself: what operating system and runtime version are in use, what the project structure looks like, what dependencies are installed, what architectural patterns the team follows, and what areas of the codebase are sensitive or off-limits. This is the information a new engineer would receive during onboarding, translated into something an agent reads at the start of a session.

Environment context is typically delivered through a dedicated file (such as AGENTS.md) that the agent reads at the start of a session. It answers the

question the agent has before it can start any task: “where am I, and what is this system?” Without a clear answer to that question, the agent spends its first several turns exploring the codebase just to orient itself, consuming context budget before any actual work begins.

Environment context is static in the sense that it doesn’t change turn-by-turn, but it’s editable by the team and version-controlled alongside the codebase. When your stack changes, you update this file. When you add a new module with its own conventions, you add a section. The file is both a tool for the agent and useful documentation for humans onboarding to the project.

#### Conversation History and Memory Management

In a multi-turn session, the conversation history is everything that has happened so far: the messages, tool calls, and tool results accumulated since the session began. It provides continuity: the agent can refer back to earlier decisions, understand what has already been tried, and maintain coherence across a complex task that spans many turns.

The challenge is cost. Conversation history grows with every turn, consuming more of the context window as the session progresses. Eventually it fills the window, and the runtime must either truncate early messages or summarize them. Summaries are generated by the agent itself, which means important details can be lost without any explicit notification. The decisions you made in the first ten messages of a three-hour session may end up represented as a few lines of summary, with nuances that seemed minor at the time but turn out to matter later quietly dropped. This is what produces context rot, and it points to a key distinction in how agents handle memory: in-context memory versus externalized memory.

In-context memory is the conversation history itself. It requires no external system, gives the model full access to everything that happened in the session, and works well for tasks bound to a moderate number of steps. But it’s ephemeral. When the session ends, the memory vanishes. When the

window fills, the runtime compacts it, and details quietly disappear. You have no control over what gets kept and what gets summarized away. Externalized memory is information the agent persists outside the context window, typically to files. When an agent writes a PROGRESS.md summarizing what was decided and what comes next, or a TASKS.md tracking which steps are complete, it’s creating memory that survives session resets, is readable by humans, and can be re-injected into a new session cleanly. The file becomes the source of truth; the conversation history becomes disposable.

This is the same strategy humans use instinctively. You don’t rely on remembering every decision from a three-hour meeting. You take notes and refer to them later. An agent working on a long-horizon task should do the same: persist any critical decisions, discovered constraints, and the current status to files rather than relying on conversation history to carry them forward.

Chapter 3 covers the full spectrum of memory mechanisms in detail, including file-based persistence, retrieved memory through RAG, and agent-generated notes. From a context engineering perspective, the key insight is simpler: anything that must survive beyond the current session, or that must remain reliable as the context window fills, belongs in a file, not just in the conversation history. The section “Avoiding Context Rot” later in this chapter covers the practical strategies for making this work.

#### PRACTICE

Map out the context components that are active in a typical session with your AI coding tool. Which ones are always-on and which load on demand? Which ones do you control explicitly? Identify one component that is always present but rarely relevant, and one category of information that matters for your codebase but is never explicitly provided. This gap analysis will be the starting point for your first context improvement.

#### The Context Assembly Process

Before your first message reaches the model, the agent runtime has already done substantial work assembling the context the model will receive. Understanding this assembly process helps you design context that works reliably and diagnose context that doesn’t.

The assembly sequence typically follows a layered order. The system prompt arrives first, establishing the agent’s base identity and behavioral framework. Tool schemas are injected next, giving the model its map of available actions. Project-level rules and instructions then load in, providing the team conventions the agent will apply throughout the session. Environment context from configuration files is added. Then your message arrives.

As the session proceeds, the runtime appends context dynamically. Every tool call the agent makes returns a result, and that result enters the context window. Every file the agent readhow contexts adds its contents. Every test the agent runs adds the test output. The window fills gradually with dynamic content, while the static foundation established at the start remains in place.

Figure 1-2 shows how context builds across the lifecycle of a session.

![](images/page_25_image_5.jpg)

Figure 1-2. How context accumulates across a session. The static foundation is established before the first message; dynamic content (like tool calls, tool results, and follow-up messages) fills in as the session progresses.

This assembly sequence has a practical implication: the larger the static context established at the start, the less room remains for the dynamic content the agent generates during its work. A system prompt and rules set that together consume 5,000 tokens before a single message arrives leave 5,000 fewer tokens for the files the agent reads, the test output it receives, and the conversation that follows. This is why keeping the always-on context lean isn’t just an organizational preference; it’s a performance consideration that directly affects how much real work the agent can do in a single session.

Understanding assembly also helps you diagnose problems. When an agent consistently ignores a constraint, work through these diagnostic questions in order:

1. Was the constraint in the context at all? Check whether the rule, file, or instruction you expected the agent to follow was actually loaded into the session. It may live in a rules file that wasn’t included, or in a skill that was never activated.

2. Where did it appear in the context window? A constraint near the beginning (system prompt) or end (recent messages) of the context receives more reliable attention than one buried in the middle, surrounded by tool results and conversation history.

3. Did it arrive with enough prominence? A single line buried deep in a long rules file may technically be present but receive so little attention that it’s effectively invisible. Short, focused rules with clear language outperform dense lists.

4. Is it competing with a contradictory context? If another rule, a tool description, or an earlier conversation turn implies the opposite behavior, the model has to choose between conflicting signals. The more recent or more prominent signal usually wins.

5. Has the context rotted? In a long session, the constraint may have been prominent early on but has since been pushed into the compacted or summarized portion of the history, where details are quietly dropped.

#### Autonomous Context Discovery: How Agents Explore Before They Write

So far this chapter has focused on the context you deliberately provide: rules you write, files you reference, system prompts you configure. But modern AI coding tools have another lever: agents can discover context on their own, before writing a single line.

No matter how well you engineer your persistent context, the agent will sometimes encounter a task where the most relevant information isn’t in any rule file or preloaded document. It’s somewhere in the codebase, and the agent needs to go find it.

#### Code Indexing and Semantic Search

Most major AI coding tools maintain a semantic index of your codebase. When you ask Cursor a question, the tool is doing a similarity search against an embedding index of your code: it finds the files and symbols most relevant to your query and loads them into the context window automatically.

This works well in practice. The agent can surface a relevant utility function in a module you didn’t think to reference, find an existing test pattern that matches what you need, or locate the interface definition that the new code must implement. The discovery happens before the agent starts reasoning about your task, so it starts from a richer baseline than what you typed in your message alone.

Still, its limitations are worth knowing about. Semantic indexes are built from snapshots of the codebase at a point in time. Newly created files might not be indexed yet. The embedding similarity that determines what gets surfaced is good at finding semantically related code, but can miss things that are relevant for architectural reasons rather than textual similarity. A constraint encoded in a rarely touched configuration file may not score well against the embedding for “add a new endpoint.” And indexes can grow stale if the repository is large and indexing doesn’t keep up with commits.

The agent also has no way to know what it doesn’t know. It searches for what its query suggests is relevant and stops when it has enough context to proceed. It won’t find the constraint you forgot to mention if that constraint doesn’t show up in a similarity search against the task description.

#### CLI-based Exploration

Agents that can execute terminal commands have a second exploration path: they can use tools like grep, find, ls, and git log to navigate the codebase the way a developer would in a terminal session.

This is more targeted than semantic search. An agent that needs to understand how authentication is currently handled can run grep -r “verifyToken” src/ and immediately see every call site. An agent that needs to find where a database connection is initialized can run grep -r “new Pool” . and get a precise answer. An agent assessing what changed recently can run git log --oneline -20 and use the output to orient its investigation. CLI exploration tends to produce more precise results than embedding search for structural questions (where is this thing called, what files import this module, what has changed in the last week) but is slower and consumes more context budget. Every grep result and every ls output lands in the context window and stays there. An agent that spends ten tool calls on exploration before doing any work has used a meaningful fraction of its context budget on orientation.

#### Language Servers and Symbolic Code Understanding

Language servers give agents a third way to explore a codebase, one that goes beyond text search and embeddings. Instead of matching keywords or vector similarity, an agent can perform the same operations your editor already supports, like “go to definition” or “find references”. These aren’t ad-hoc searches. They’re powered by a separate process that parses your code into abstract syntax trees, builds symbol tables, and exposes them through the [Language Server Protocol](https://langserver.org/) (LSP), a standard JSON-RPC API for navigation, completion, and diagnostics.

Your IDE already delegates most language-aware features to these servers, which means they maintain an up-to-date, incremental model of your project’s structure as you type. For an autonomous agent, that’s a fundamentally different kind of context discovery. Rather than guessing relevance from embedding similarity or scraping grep output, the agent can ask targeted, symbolic questions: “Where is this function defined?” “What references this interface?” “What type errors exist in this file right now?” Because the server tracks the project incrementally, its answers reflect the current state of the working tree, including unsaved buffers, recent refactors, and cross-file relationships that would be hard to reconstruct from raw text alone. A “go to definition” request finds the canonical implementation even if the function name is common. A “find references” call returns call sites across modules without the agent inventing fragile grep patterns. Type-aware servers can surface diagnostics (type errors, unreachable code, missing imports) before the agent runs anything, letting it align its plan with how the compiler actually sees the program. In practice, this makes operations like safe refactors, large-scale renames, and protocol-driven changes more reliable than doing the same work against a pile of search results.

The trade-offs mirror the earlier tools but sit at a different level of abstraction. Language servers require setup per language and might not be available for every stack. Their answers are bounded by what static analysis can see: dynamic imports, code generation, and reflection can still confuse them. The APIs are also lower-level than “implement this feature.” An agent has to compose primitive LSP calls (hover, definition, references, documentSymbols) into its own exploration strategies and budget context carefully when turning rich server responses into working memory. But when they’re available, language servers offer something neither embeddings nor shell commands provide: a live, symbolic view of the program that closely matches how the editor and type checker already understand your code.

#### What Autonomous Discovery Does and Doesn’t Replace

Autonomous exploration is a real capability, and tools that support it produce better results on unfamiliar codebases or tasks with unclear scope. But it’s a mitigation for missing context, not a substitute for deliberate context engineering.

The agent explores what it thinks it needs based on the task description. If you ask it to “add a new payment handler,” it will look for payment-related code. It won’t automatically find the security constraint buried in your rules file that says all financial operations must go through a specific audit logger. It won’t know to check the migration checklist unless that checklist is in its context. It won’t realize that your team standardized on a specific error-handling pattern unless that pattern is represented somewhere it can find.

Think of autonomous exploration as a capable engineer who has been given access to a codebase they have never seen before. They can read files, search for things, and get oriented. But they still benefit enormously from an AGENTS.md file that says “start here,” from rules that tell them what the team considers nonnegotiable, and from explicit pointers to the patterns they should follow. Exploration fills gaps; deliberate context engineering prevents them.

The best outcomes come from combining both. You provide the ground rules and the task-specific pointers you know matter. The agent supplements that with its own exploration to fill in what you didn’t anticipate. Neither half replaces the other.

#### PRACTICE

Ask your coding agent to tackle a task without providing any file references or context beyond the request itself. Watch what it explores:

which files does it read first, what does it search for, what does it use to orient itself? Then run the same task again with two or three explicit file references and a brief task preamble. Compare the exploration phase in each session: how much context budget did autonomous exploration consume, and did it surface the right things? The comparison will show you exactly where your codebase’s explicit context coverage is strong and where the agent had to improvise.

### The Agent Runtime Pipeline: From Request to Action

As you learned in Chapter 3, when you give an agent a task, the model doesn’t just generate a response. It works through a structured loop: assembling context, reasoning about what it needs to know, calling tools to retrieve information and act on the world, observing the results, and updating its plan. In this chapter, the focus is narrower: I’ll look at what happens to the context at each stage and how that shapes what the agent can do.

#### Context Assembly, Planning, and Tool Execution

When a request arrives, the runtime assembles the full context the model will see, as described in the preceding section. The model’s first job is to reason about that context: understand the task, identify what information it already has, and identify what information it still needs to proceed. This planning phase is also a context discovery phase. The agent asks itself: “what do I already know from my context, and what do I still need to find?” The answer shapes its first tool calls. An agent asked to refactor an

authentication service will typically read the relevant files before writing anything, because the refactored code must fit an existing structure it doesn’t yet know. The plan drives the retrieval, and the retrieval shapes the next step of the plan.

Each tool call retrieves new context and adds it to the window. A file read brings the file’s contents in. A test run brings the output in. An external API call brings back structured data. The model’s picture of the task grows richer with each iteration, as does the size of the context window. This dynamic retrieval pattern matters. Rather than preloading everything the agent might possibly need (a strategy that quickly exhausts the context window on any real codebase), well-designed agents maintain lightweight references like file paths, query strings, and API identifiers, and retrieve the actual data just in time when a task requires it. Claude Code uses exactly this approach: it drops CLAUDE.md configuration files into context at the start, then navigates the rest of the codebase dynamically using tools like glob and grep, loading files only when the task requires them.

#### The Iterative Loop: Reason, Act, Observe, Adjust

Each tool call completes one iteration of the agent’s work loop: reason (what should I do next?), act (call the tool), observe (what did it return?), adjust (update the plan based on the new information). The context window holds the running record of this loop, including every action the agent has taken and every result it has received.

For context engineering, this loop has a straightforward implication: context cost compounds. An agent that makes ten tool calls in one session has accumulated ten tool results in its context window, on top of everything that was there at the start. Some of those results remain relevant for the rest of the session. Others are entirely superseded by later information. But all of them occupy space.

This is why tool design matters to context engineering. Tools that return large, verbose outputs for every call drain the context budget faster than necessary. Tools that return only the information needed for the next

reasoning step keep the context lean. The difference between a tool that returns an entire database schema and a tool that returns only the tables and columns relevant to the current query can determine whether a long agent session stays coherent throughout or degrades into context rot an hour in. Figure 1-3 shows the iterative loop from the context perspective.

![](images/page_33_image_1.jpg)

Figure 1-3. Each iteration of the agent loop adds tool results to the context window. The context grows with every action, and managing that growth is part of what context engineering addresses.

### The Golden Balance: Too Little Focus, Too Much Distraction

The two failure modes described earlier pull in opposite directions, and navigating between them is the central design tension in context engineering. The practical approach is progressive disclosure: start with a lean baseline, retrieve specific context on demand, and keep the always-on context focused on constraints that should never be forgotten. Always-on context should contain only what every session actually needs: core architectural constraints, security rules, team conventions that apply to all work. The system prompt should be clear and precise, not a comprehensive specification of every edge case. Rules should be short and specific, with one constraint per entry.

Context for specific tasks should arrive at the moment those tasks start. File references, task-specific instructions, and domain-specific knowledge belong in the session that needs them. The guiding question for any context component you are considering adding is: “will this make a concrete, measurable difference in the quality of the agent’s output for the tasks I actually run most often?” If the honest answer is “sometimes,” consider whether on-demand loading fits better than always-on.

Imagine showing a junior colleague everything you include in a typical session prompt before they start a task. Would they absorb all of it? Would some of it confuse them or distract from the main point? Context engineering is the discipline of giving the agent the right briefing before the work starts: focused, accurate, and free of noise.

#### PRACTICE

Run the same task twice: once with the minimal context you would normally provide, and once with everything you can think of that might be relevant: the relevant files, documentation, rules, and conversation history from previous related sessions. Compare the outputs. Which approach produced a more accurate result? Which required more editing? What does the comparison tell you about where your current context balance sits?

#### Avoiding Context Rot

Context rot is the single most common reason agents that start a session well begin producing unreliable output an hour later. The good news is that you can design around it. The strategies in this section help you anticipate context rot and manage it before it silently derails a complex task.

#### Session Management

The most direct response to context rot is the one your agent tool probably already suggests: start a new session when a task is complete. A fresh session begins with a clean, focused context containing only what the runtime loads automatically. There’s no accumulated noise from previous work, no old tool results taking up space, and no history that has migrated toward the inattentive middle of the window.

The harder question is when to start a fresh session mid-task. Long, complex tasks sometimes need to span multiple sessions, and a reset always comes with a continuity cost: the agent in the new session starts fresh and needs to be re-oriented.

A few signals that suggest it’s time to reset include:

The agent starts making mistakes it was handling correctly earlier, especially mistakes that relate to constraints established at the beginning.

Responses become less precise or start hedging about information the agent should be confident about.

The session has involved many tool calls and the context window is approaching its limit, meaning the system is about to start compacting or summarizing earlier content.

When you do reset, preserving continuity requires a handoff artifact: a brief summary of what was decided, what was done, and what comes next. Before closing a long session, ask the agent to write a PROGRESS.md file covering those three things. In the new session, the first message should be: “Read PROGRESS.md and continue from where we left off.” The critical decisions, constraints, and context survive the reset because they are persisted to a file, not left only in the conversation history. (Chapter 7 explores this handoff pattern in detail.)

Some tools handle long sessions by compacting the context automatically, summarizing early conversation turns once the window fills. This preserves continuity at the cost of precision. Summaries are generated by the model, which means they may lose nuances if their importance isn’t obvious. If your tool supports compaction, treat it as useful for straightforward tasks and monitor carefully for complex ones. Decisions made early in a session that will shape everything that follows should be written to a file, not left only in the conversation history.

#### Token Efficiency for Large Payloads

Some tasks require working with large payloads: a full database schema, a long log file, a JSON response from an external API, a configuration file with hundreds of entries. Pasting these wholesale into the context is a fast path to context exhaustion, and that exhaustion usually hits at the worst moment: right in the middle of a complex task.

A few techniques that help are:

#### Summarize before injecting

**If you need the agent to understand a large document, ask it to summarize the relevant parts first, then use that summary as context for the actual task. The summary carries the signal at a fraction of the token cost.**

#### Slice rather than dump

**When working with structured data, provide only the relevant slice. If the task involves a specific database table, provide that table’s schema rather than the full schema for every table. If the issue is in one module, reference that module rather than pointing to the entire src directory.**

#### Let tools retrieve rather than pre-load

**Rather than pasting a large file into the prompt, reference it by path and let the agent use a file-reading tool when it needs the content. This keeps the file out of the initial context and ensures it’s loaded only if and when the task actually requires it.**

#### Use structured, compact formats

**When you need to pass machine-readable data, prefer compact formats. Well-structured JSON with concise key names occupies less context than verbose XML with full attribute names and nested metadata. Logs trimmed to the relevant lines occupy less context than a full dump of everything the system produced.**

The principle is the same as the golden balance: every token should earn its place. Large payloads injected speculatively, on the assumption that the agent might need some part of them, are the most common way sessions run out of context before a complex task reaches completion.

#### PRACTICE

Find a task in your work that typically involves a large payload: a long log file, a full database schema, a large JSON API response. Run it twice: First, paste the full payload. Then run the same task using only the slice directly relevant to your question: the specific log lines around the error, the relevant tables and columns, the fields your task touches.

Compare which session stays coherent longer and which produces more accurate output with less editing.

### Summary

Context engineering is the discipline of managing what an AI agent knows at each step of its work. It’s the difference between agents that produce consistently good output and agents that require constant correction. The key insights from this chapter:

- **Context is everything the model receives, not just your prompt.** The system prompt, rules files, tool schemas, referenced files, conversation history, and tool results all shape what the agent does next. Managing this full picture is context engineering.

- **The context window is finite and models don’t process it uniformly.** Research consistently shows that models attend most reliably to content at the beginning and end of the context window. Information buried in the middle, and information that arrived many turns ago, receives less reliable attention. More context isn’t always better.

- **Context rot accumulates across long sessions.** As history and tool results pile up, earlier context gets pushed toward the part of the window where models are least reliable. Starting fresh sessions, writing handoff artifacts, and using compaction are the practical responses.

- **The only mandatory context component is the user’s query.** Every other component is optional and should earn its place by making the agent’s output concretely better.

- **Context engineering has two failure modes.** Too little context makes it hard for the agent to see the specific constraints and conventions of your system. Too much context distracts it with noise and degrades reasoning quality across the board.

The taxonomy of context components (system prompts, user input, rules, commands, skills, tools, environment context, and conversation history) gives you a vocabulary for analyzing what your agent currently receives and identifying what’s missing. In the next chapter, I’ll show you how to apply each component in a real codebase, build an instruction hierarchy, define skills and commands, manage sessions and handoffs, and keep the whole system accurate as the codebase evolves.

## Chapter 2. Spec-Driven Development

### A NOTE FOR EARLY RELEASE READERS

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

This will be the 6th chapter of the final book. Please note that the GitHub repo will be made active later on.

If you’d like to be actively involved in reviewing and commenting on this draft, please reach out to the editor at [sgrey@oreilly.com](mailto:sgrey@oreilly.com).

The next major section of this book is about Spec-Driven Development (SDD). We’ll start not with formats or templates, but with the question that makes everything else make sense: why does writing a specification matter at all when you have an agent that can just start coding?

The answer isn’t obvious until you’ve been burned. Most engineers experience it the same way: you describe what you want, the agent writes code, and the code looks plausible. Then you run it, or review it more carefully, and you realize it has solved a subtly different problem than the one you had in mind. You go back and forth, refining the prompt, asking for corrections, watching the diff grow. Eventually you get something workable, but it takes twice as long as it should, and you’re not entirely sure what the code is doing or why.

That experience has a structural explanation, and this chapter is about understanding it well enough that you stop repeating it. Here’s the other thing: you already know how to write specifications. You’ve been doing it for years. The shift is learning to do it deliberately as the first step in every significant AI-assisted task, not as an afterthought.

### The Root Problem: Why Do We Need SDD?

Imagine you receive a ticket on a Monday morning. The title reads: “Fix the login bug.” That’s it. No description, no steps to reproduce, no expected behavior, no affected user segment, no environment details. Just five words and a priority label.

If you’re a human developer, you know exactly what to do: you push back. You ask what bug, which login flow, what the user sees versus what they should see, whether there’s a reproduction case, whether it happens in all environments or just in production. You refuse to start coding until you have enough information to code toward something specific. You’ve learned the hard way that guessing is expensive.

Now imagine you hand that same ticket to an AI coding agent and ask it to fix the bug.

The agent doesn’t ask for clarification. It reads the words login bug, constructs a mental model of what a login bug typically looks like based on everything it’s seen in training, and starts generating a fix. The fix might address a token issue, a redirect loop, or a missing session expiration check–whichever pattern looks most like login bug in its training distribution. The code will be syntactically correct. It may even look reasonable. But it’s solving the problem the agent imagined, not the problem you have.

This is the core problem in AI-assisted engineering, and it doesn’t go away as models get smarter. The models are plenty capable, but the problem is epistemic: the agent doesn’t know what it doesn’t know about your context, and it won’t ask.

Ambiguity has always been expensive in software development. What changes with AI agents has to do with two properties that human developers don’t share. First, velocity: an agent produces wrong output far faster than a human does. A developer working from a vague ticket might write 50 lines of misaligned code before realizing something is off. An agent can produce 500 lines in the same time, all built on the same wrong assumption, all looking perfectly reasonable. Thus, the blast radius of ambiguity scales with the speed of the builder.

Second, silence: a human developer who doesn’t understand a requirement will usually stop and ask. That question reveals the gap before it finds its way into the code. Agents don’t do this by default. They resolve ambiguity internally, using statistical patterns from training data, and keep going: no friction, no pause, no “wait, what exactly do you mean by X?” You don’t notice the problem until you’re reviewing the output and wondering why it doesn’t match what you had in mind.

These two properties, speed without friction and confidence without understanding, are why specifications are more important in AI-assisted development, not less. The faster and more confidently your builder works, the more precisely you need to define the target.

#### Garbage In, Garbage Out: At Scale

You’ve probably heard “garbage in, garbage out” applied to data pipelines and ML training sets. It applies to LLM-driven code generation, too, but with a twist: the garbage coming out of the LLM looks clean. When a data pipeline ingests corrupted data, the output is usually obviously wrong: there are numbers that don’t add up, fields that are empty, results that fail validation. When an LLM generates code from a vague specification, however, the output looks like reasonable code. It compiles. It runs. It may even pass superficial testing. The problem is in the semantics, not the syntax: the code does something sensible, just not the thing you actually needed.

Research on AI-generated code corroborates this. Studies examining failure modes in LLM code generation consistently find that a large percentage of failures involve semantic misalignment with the specification: the code implements the wrong behavior, not broken behavior. [Song et al. (2023)](https://mapsworkshop.github.io/assets/LLM_Code_Error_Analysis_MAPS2023_camera-ready.pdf)

identified semantic errors (logical misunderstandings of the natural language input) as one of two predominant error categories across three LLMs, with “Garbage Code” and “Condition Error” as the most common types. [Chen et al. (2024)](https://arxiv.org/abs/2411.01414) further cataloged seven categories of non-syntactic mistakes arising from LLMs’ misunderstandings of coding question specifications.

This is the specific failure mode that specs prevent. If the agent has a clear, precise specification, it has a target to hit. If it only has a vague description, it invents the target.

The vibe coding trap is the antipattern of describing your goal loosely and accepting whatever comes out. For small, isolated tasks, it often works well enough. For anything with real complexity, existing dependencies, or external constraints, the probability of meaningful misalignment grows with every ambiguity you leave unresolved.

The tricky part is that the model’s confidence doesn’t scale with the quality of the input. An agent given a vague description produces code with the same apparent confidence as one given a detailed spec. There’s no “I’m not sure about this” signal in the output: just code, formatted cleanly, ready to copy. The model has silently resolved the ambiguity, often in the direction of the most common pattern in its training data, rather than the most appropriate pattern for your system.

#### The Compounding Problem

The root problem gets worse over time, not better. When an agent makes a wrong assumption early in a task (say, choosing to implement a feature as a synchronous operation when your system requires asynchronous processing), every subsequent decision builds on that foundation. By the time the agent has written 500 lines of code, the wrong assumption is buried inside a reasonable-looking implementation that doesn’t fit your architecture.

This is the compounding effect I discussed in [Link to Come] when examining the snowball: in long-running agentic tasks, small early errors amplify. The further you go without correcting a misalignment, the more expensive correcting it becomes. You don’t just need to fix the wrong code; you need to unwind the decisions that have accumulated on top of it. A spec stops that compounding at the source. The early decisions (the ones that all other decisions build on) are made by the human in the spec, not by the agent during implementation. The scope of autonomy the agent has is bounded: it can make implementation decisions, but it can’t make intent decisions. Those are already fixed in the spec before the agent begins.

#### The Human Parallel

The human parallel makes the stakes concrete.

A senior developer joining a team doesn’t just start writing code on day one. They read the existing codebase, ask about the architecture, understand the domain, and learn the team’s conventions and constraints. They bring significant expertise, but they apply it in the context of their specific situation, not in the context of a generic best practice they learned somewhere else.

AI agents have something like expertise, but they don’t have your context. They can write good code for problems they fully understand. The hard part is helping them fully understand yours.

The five-word ticket isn’t just unhelpful for an agent. It’s a symptom of a broader illness: building without shared clarity about what you’re building toward. This causes problems regardless of whether a human or an agent is doing the work. With an agent, the consequences arrive faster and on a larger scale, because the agent doesn’t slow down to ask questions; it just builds.

SDD is the practice of reaching that shared clarity before you do any building–not as a process formality, but because it’s the only reliable way to give the agent and yourself an unambiguous target.

Figure 2-1 illustrates this contrast between vague prompts and spec-driven input.

![](images/page_44_image_0.jpg)

Figure 2-1. Caption to come

#### You Already Write Specs

Here’s something that often surprises engineers when they first encounter SDD: you’ve been writing specifications for years. You just haven’t been calling them that.

Every Product Requirements Document (PRD) your team produces is a specification. It captures what needs to be built, who it’s for, what success looks like, and, often, what constraints apply. A well-written PRD is exactly the kind of structured, unambiguous artifact that an AI agent can use effectively: it describes the intent behind a feature in a way that guides implementation.

Architecture Decision Records (ADRs) are specifications too, specifically for technical decisions. An ADR explains what was decided, why, what alternatives were considered, and what the trade-offs were. This is precisely the kind of context that prevents an agent from “helpfully” replacing your carefully chosen trade-off with a different one it considers more standard. Request for Comment (RFCs) are another form of specification that’s particularly common in platform and infrastructure contexts. An RFC describes a proposed change in enough detail that other engineers can reason about it, critique it, and improve it before it’s implemented. Even user stories, when written well, are a form of specification: they articulate who needs something, what they need, and why, with acceptance criteria that make the success condition concrete and testable. All these documents exist for the same reason: ambiguity is expensive. The software industry learned this long before AI existed. Misunderstandings between teams, between product and engineering, and between what was agreed on and what was built are among the most costly problems in software development. PRDs and ADRs exist to prevent them. SDD doesn’t introduce a new practice. It takes a practice you already know–writing structured documents that capture intent, constraints, and success criteria–and makes it the starting point for AI-assisted implementation.

The key difference is the audience. PRDs are written for human teammates; SDD specs are written for both humans and agents. That changes some things: it requires greater precision, the format matters more, and the document needs to be structured in a way that an agent can parse unambiguously. But the underlying discipline–get clear on what you’re building before you start building it–is exactly the same.

If your team already writes good PRDs and ADRs, you’re closer to SDD than you think. The transition is more about formalization and habit than it is about learning something entirely new.

#### When These Documents Are Missing

Now consider what happens when specification documents don’t exist. Many teams find themselves in this situation when they start accelerating with AI.

If you’re working in a codebase with no ADRs, you have a system full of unexplained decisions. Why is this a message queue instead of an HTTP call? Why does this service own this data rather than that data? Why is the authentication split across two libraries instead of consolidated? The answers are usually reasonable, since thoughtful engineers made those decisions under real constraints, but the constraints aren’t visible in the code.

When you ask an agent to work in a codebase like this, it operates with the same incomplete picture. It reads the code, infers some of the reasoning, and makes implementation decisions based on what it can see. Sometimes that’s fine. Often, it’s a recipe for subtle breakage: the agent “helpfully” consolidates two authentication paths that were deliberately kept separate for compliance reasons, or introduces a synchronous call in a context that was asynchronous for performance reasons that aren’t obvious from the code. Code usually tells you the “what,” but lacks the “why”. This is also why starting SDD in an existing codebase is different from starting it in a greenfield project. When you begin writing specs for an existing system, one of the first things you discover is how much undocumented reasoning has accumulated. The specs you write become the records of that reasoning, rescued from the heads of whoever made those decisions and committed to a format that agents and future teammates can actually use. The value of that work extends well beyond any single AI-assisted task.

### The Case for Spec-Driven Development

The pragmatic argument for SDD is simple: agents produce better output when they have better input. But the benefits go beyond code quality. Two of the most valuable effects happen before the agent is even involved.

#### The Power of Learning by Writing a Spec

You’ve probably experienced this: you think you understand a problem, you sit down to write about it, and within two paragraphs you’ve discovered an assumption you hadn’t examined, a constraint you’d forgotten about, or a dependency you hadn’t considered. Explaining something forces you to understand it more deeply than you did before.

A popular technique for dealing with this is sometimes called “rubber ducking”: articulating the problem out loud (or in writing) to an external listener (even an inanimate one, like a rubber duck on your desk) often produces new insights. It works because explanation forces you to structure things you’d previously held loosely in your head.

Writing a spec leverages this effect deliberately. When you sit down to describe what you’re building (the goal, the constraints, the acceptance criteria, the non-goals, meaning things you’re explicitly choosing not to build), you’re forcing your own thinking into precision. You can’t write “the system should handle edge cases gracefully” in a spec, because that phrase is meaningless once you try to write acceptance criteria against it. You have to specify which edge cases, what graceful means, and the expected behavior for each. That forced precision routinely reveals things that would otherwise only surface during implementation or, worse, in production. It’s a discovery process, not a documentation exercise. For AI-native engineers, this matters in two ways. First, the spec you write teaches you about your own problem in ways that make you a better reviewer of the agent’s output. Second, every assumption you clarify in the spec is an assumption the agent can no longer get wrong. Writing a good spec doesn’t just help the agent; it makes you think more clearly about what you’re building.

There’s a professional skill dimension, too: engineers who regularly write specs get better at decomposing problems, spotting dependencies, and scoping work. These skills matter, regardless of whether AI is in the picture. The time it takes to write a spec isn’t time away from building. It’s time that compresses everything that follows: the implementation, the review, the corrections, the future extensions. Most engineers who adopt the habit report that they consistently complete tasks with a written spec faster endto-end than tasks without one, even accounting for the time spent writing. The clarity you gain in writing the spec is clarity you don’t have to recover through trial and error during implementation.

#### Uncovering Unclear Requirements with a Spec

A related but different point is that specs also surface unclear requirements. What seems clear in conversation is often ambiguous when written down.

The gap between “we agreed on this in the meeting” and “this is written down precisely enough to act on” is wider than most teams expect. Consider a common example: a team agrees to “add authentication to the admin panel.” In the meeting, everyone nods. The intent seems clear. But when you sit down to write the spec, the questions multiply:

Which authentication mechanism should this use? OAuth2, JSON Web Token (JWT), session-based, magic link?

If JWT, what’s the token expiration? Are refresh tokens required? What happens when a token expires mid-session? A silent redirect, an explicit error, or both, depending on context?

Where does the authentication UI live? A new page, a modal, an embedded form?

What happens to unauthenticated requests? A 401 redirect, a 403 response, or both?

If you’re adding auth to a system that previously had none, what happens to existing sessions?

Is there a “stay logged in” option? If so, how long does it keep you logged in?

None of these are exotic edge cases. They’re routine decisions that any implementation requires. Writing the spec forces you to answer them or to go back to the product manager and ask. That conversation costs minutes. Discovering the disagreement in code review costs hours. Discovering it in production costs a lot more.

With AI-assisted development, this matters even more. A human developer who hits an ambiguous requirement during implementation will usually stop and ask. An agent won’t: it makes a choice and keeps going. Every ambiguity you leave in becomes a decision the agent makes on its own. In a carefully written spec, the ambiguities have been resolved, the hard questions have been asked and answered, and the edge cases have been

named. For the agent, that’s the difference between complete instructions and partial ones.

Writing specs also reveals cross-functional dependencies that would otherwise only emerge mid-implementation. You can’t write a complete spec for adding OAuth2 authentication without running into questions that belong to Product (“what happens to existing accounts?”), Security (“what token lifetimes are acceptable under our compliance requirements?”), and Design (“what does the error state look like in the UI?”). Writing the spec forces you to recognize those dependencies and resolve them early, which, again, is much cheaper than discovering them after the code is written. This is why good teams often review specs collaboratively before implementation begins, just as they review designs and PRDs. A spec review has a different feel than a code review: you’re aligning on what will be built, not evaluating what has been built. That alignment is often the spec’s most valuable output, whether or not an AI agent ever touches the document.

#### The Economics of Writing Specs

The most common objection to writing specs is practical: “I don’t have time for this.” So let’s be precise about where the time actually goes. The cost of writing a spec is front-loaded and visible. When you sit down and write, you spend 20 minutes or 40 minutes or an hour producing a document before any implementation has started. That cost is real, and it feels like a delay.

The cost of not writing a spec is distributed and invisible. It shows up as:

An initial implementation that misses the mark and needs to be redone

A review cycle where you and the reviewer have to reconstruct what the code was supposed to do before you can evaluate whether it does it

A follow-up conversation with a product manager or designer to clarify something that should have been clear at the start A bug in production that traces back to an assumption nobody questioned

The extended “make it a bit better” loop that happens when you don’t have a clear definition of “done”

None of these feel like the cost of not writing a spec. They feel like the normal friction of software development.

To make it concrete: a spec that takes 20 minutes to write can easily prevent a correction cycle that takes 2 hours: the back-and-forth of realizing the agent built the wrong thing, diagnosing where it diverged, explaining the correction, reviewing the new output, and verifying that it’s finally right. That’s a 6x return on a single task, and the spec is still there for the next time someone touches that feature.

There’s also a leverage asymmetry here. A spec written today doesn’t just serve today’s implementation. It serves every future interaction with that code: the extension next month, the debugging session six months from now, the new engineer who needs to understand what something is supposed to do. You pay the cost once and then collect the benefit every time anyone touches that feature.

This doesn’t mean every task warrants writing a full spec. The right amount of investment scales with the stakes and complexity of the work. A fiveword task that’s genuinely trivial doesn’t need documentation. A feature that touches a public interface, has external dependencies, or will live in the codebase for years almost certainly pays back the investment in a spec many times over.

#### When SDD Is Not the Right Fit

Everything in this chapter rests on an assumption I should make explicit:

SDD works when you know what you want to build. The spec captures your intent, constraints, and acceptance criteria, all of which require that you’ve already decided what the goal is. But there’s a category of work where that assumption doesn’t hold.

Exploration tasks, spikes, and prototypes exist precisely because you don’t yet know what the right solution looks like. You’re investigating whether an approach is feasible, whether an API behaves the way its documentation claims, whether a library fits your performance requirements, or whether a design idea will hold up once you try to implement it. The goal isn’t a creating production artifact–it’s learning.

In these situations, writing a spec before you start can actually slow you down without adding value. You can’t write meaningful acceptance criteria for “figure out whether this works.” You can’t define constraints for a problem you don’t fully understand yet. Forcing SDD onto exploration work turns a lightweight learning exercise into a heavyweight process, and the spec you produce will be guesswork at best.

For spikes (short, time-boxed investigations to answer a specific technical question) and exploration, a well-crafted prompt or a Plan Mode conversation (discussed later in this chapter) is often the right tool. You describe what you’re investigating, let the agent help you explore options, and iterate quickly without the overhead of maintaining a formal document. A conversational mode that’s brittle for production work is perfectly suited for discovery work.

The key signal is simple: if you can’t write acceptance criteria, you’re still exploring. That’s fine. Exploration is a legitimate and necessary phase of engineering work, not a failure to adopt SDD.

What matters is what happens after the spike. Once you’ve explored enough to know what you want to build, that’s when SDD starts. The learnings from your spike become the raw material for a proper spec: the approach you validated becomes the plan, the constraints you discovered become explicit requirements, and the edge cases you hit become acceptance criteria. You can then build a production-ready implementation from that spec that’s grounded in real understanding rather than guesswork.

The workflow looks like this: explore, then specify, then build. The spike answers the question “what should we build and how?” The spec captures those answers precisely. The implementation follows from the spec. Each phase has a different tool and a different mode of working, and trying to collapse them into one is where teams get frustrated with SDD. This also means that a spike that never produces a spec is a spike that never shipped, and that’s okay. Not every exploration leads to a production feature. But when one does, the transition from “we learned something” to “we’re building something” is the moment to write the spec. Skipping that step and going straight from spike to production code is how teams end up running prototype-quality systems in production, with no record of what they were supposed to do or why.

### Specs as Durable Artifacts That Survive Tool Changes

AI tools move fast. The tools you’re using today (as I write this in spring 2026, perhaps Cursor, GitHub Copilot, Claude Code) will look different in six months. New tools will emerge, existing ones will change their behavior, and APIs will shift. If you’ve worked with AI coding tools for even a year, you’ve already seen this.

Code changes with the tools that generate it. As frameworks evolve, a function written by one model may need to be regenerated by another, refactored by a human, or replaced entirely. Code is perishable. It encodes implementation decisions–which have lifetimes.

Specs encode intent. Intent is durable.

A spec.md file in a Git repository is readable by any agent, tool, or engineer. It doesn’t depend on a particular model’s behavior, a specific tool’s prompting interface, or a framework that may have been deprecated. It’s plain text describing what something is supposed to do and why, which is useful regardless of how the implementation is eventually produced.

This matters in practice in several ways:

#### Tool migration

**When you switch from one AI coding tool to another, a specdriven codebase migrates cleanly. The new tool can read the same** spec.md **file that guided the original implementation and has the same understanding of intent as its predecessor.**

**Without specs, the new tool has only the code to work from, and code is a lossy representation of intent.**

#### Onboarding

When a new engineer (or a new agent session) joins a project, the codebase tells them what the system does. Specs tell them why: what constraints were in play, what alternatives were considered and rejected. That context is often what separates a contributor who moves confidently **from one who breaks things while trying to help.**

#### Evolution

**Features change. When you extend or modify a feature months after it was implemented, the spec tells you what the original design intended and, critically, what constraints apply to the change. It prevents the slow erosion of intent that happens when each incremental change is made by someone who only understands the immediately preceding state of the code.**

ADRs are a good example of this durability. An ADR written when your team chose, for example, PostgreSQL over MongoDB contains not just the decision but the reasoning, the alternatives you considered, and the constraints that drove the choice. Years later, when a new engineer or agent encounters the architecture, that ADR explains why things are the way they are. Without it, the reasoning is invisible and the decision looks arbitrary.

In AI-native engineering, specs are the memory of the system. Code tells you what was built. Specs tell you what was intended and why. Both are necessary, and the spec is the one most teams neglect.

#### Specs and Organizational Knowledge

In most engineering teams, a lot of knowledge lives in the heads of specific people. The engineer who designed the payment flow knows why it’s structured the way it is. The platform engineer who chose the current message queue topology knows what alternatives they rejected and why. When those engineers move teams, go on leave, or leave the company, that knowledge either walks out the door with them or survives only in informal channels like Slack threads, collective memory, or the occasional wellintentioned README.

AI agents don’t have access to informal channels. They read what’s in the repository. An agent working in a codebase that lacks documented decisions is an agent operating without the context that makes those decisions sensible. It will refactor things that shouldn’t be refactored, simplify things that were deliberately complex, and introduce patterns that conflict with constraints it doesn’t know about.

Specs, when consistently written and maintained, turn tacit knowledge into explicit knowledge. They create a record of reasoning that’s available to every agent and every engineer who ever touches the codebase, regardless of who was in the room when the decisions were made. That matters more as teams grow, as codebases age, and as AI plays a larger role in development.

#### SDD and Human-in-the-Loop

In [Link to Come], I examined failure modes that are specific to AI-assisted development: hallucination, confident wrongness, and the snowball effect that happens when an agent makes small wrong assumptions that compound over a long-running task. I established that human oversight isn’t optional:

it’s what keeps AI-generated output trustworthy enough to ship. SDD is one of the most practical ways to make that oversight work. A spec is a checkpoint. It’s a moment when a human has to stop, think carefully about what they want, write it down precisely, and review it before any implementation begins. By the time an agent starts writing code, both the human and the agent have agreed on what success looks like. If the agent produces something that doesn’t match the spec, the mismatch is immediately visible and precisely describable.

Without a spec, reviewing AI output requires fully reconstructing the agent’s intent from the code. That’s difficult and time-consuming. With a spec, review becomes verification: does this implementation satisfy these acceptance criteria? That’s a much more tractable question, and it’s one that can be partially automated.

The SDD workflow creates natural pause points for human review at each stage:

#### Spec review

**Before implementation begins, the human reviews and approves the spec. This is the highest-leverage checkpoint.**

**Catching a misunderstanding here costs minutes; catching it in code costs hours.**

#### Plan review

Once the agent has read the spec and produced an implementation plan, the human reviews the plan. Does the approach make sense? Does it respect the constraints? Are there edge cases the agent missed?

#### Implementation review

**After the agent writes code, the human verifies it against the spec’s acceptance criteria. Does the code actually do what the spec says it should?**

#### Iteration

**When something doesn’t match, the human updates the spec (if the spec was wrong) or the implementation (if the code was wrong). The spec remains the source of truth.**

This loop is what prevents the snowball effect from [Link to Come]. Because the spec defines the fundamental intent explicitly, the agent’s autonomy is limited to implementation details, which are smaller in scope and easier to correct.

There’s a subtler benefit, too: specs make it easier to know when to stop. Without a clear definition of “done,” it’s easy to get into an extended loop of “make it a bit better” with an agent. A spec’s acceptance criteria give you an unambiguous exit condition. When the criteria are satisfied, the task is done. This is especially important in long-running agentic tasks, where the human isn’t watching every step.

Finally, specs make human-in-the-loop (HITL) practical at scale. A team building dozens of features in parallel, many of them AI-assisted, can’t have a human review every line of code in real time. What it can do is have humans write and review the specs before implementation starts, and then verify the code against the acceptance criteria afterward. The spec is the lever that makes human oversight tractable, even when the volume of AI-generated output is high.

Figure 2-2 shows the full SDD loop, including its human checkpoints.

![](images/page_56_image_6.jpg)

Figure 2-2. Caption to come

#### Why Engineers Resist Writing Specs

If writing specs is so useful, why do most engineers avoid it? The resistance is real and has recognizable causes:

#### The blank-page problem

**Coding has a natural on-ramp: you open a file, you write a function signature, and the momentum builds. Writing a spec starts with a blank document and a question you don’t yet know how to answer. The entry cost feels higher. In practice, a spec template with a few standard headings eliminates most of the blank-page friction: you’re filling in sections, not inventing a structure from nothing. A minimal template might just be:**

\## Goal **(What does success look like?)**

\## Constraints (What must the implementation respect?)

\## Acceptance Criteria **(How will you verify it’s done?)**

\## Out of Scope **(What should the agent not touch?)**

**Most SDD frameworks (covered in [Link to Come]) solve this for you by providing well-tested templates as starting points, so you don’t need to design your own format from scratch.**

#### The “coding is faster” illusion

**It feels faster to start prompting than to write a document first. But, as covered in the economics section, the illusion breaks down over the full task. Slower to start means faster to finish.**

The cultural bias toward action

**In many engineering cultures, “moving fast” and “shipping” are the virtues, and anything that looks like process or documentation is suspect. This is a reasonable response to the specific failure mode of excessive process, where bureaucratic overhead adds delay without adding value. But this approach generalizes too broadly. The cure for bad process isn’t no process; it’s the right-sized process. A 15- minute spec is right-sized for most nontrivial features.**

#### The documentation hangover

Engineers who’ve lived through projects where documentation was mandated, totally unused, and perpetually out of date have a visceral reaction when they’re told to “write more documents.” SDD specs are different: they’re short, they’re used immediately (by the agent that reads them), and they go stale visibly (you notice fast when the code diverges). They’re closer to a working note than a **compliance document.**

#### The maintenance burden

**Even engineers who see the value will ask: “Who updates the spec when requirements change midsprint?” That’s a fair question. A spec that’s accurate on day one and stale by day ten is a liability. The short answer: a spec update belongs in the same pull request as the corresponding code change, and the cost is typically five to ten minutes. The longer answer, including how to detect drift and when to refactor versus append, is in [Link to Come].**

The reframe that tends to work best is this: a spec isn’t documentation you write after you understand something. It’s the thinking that you do to understand something. The output is a document; the value is the clarity you develop while producing it. Once that shift lands, the resistance usually softens, because engineers generally enjoy thinking clearly about hard problems. The spec is just a tool for doing that more deliberately.

### Plan Mode: The Bridge Between Vibe Coding and SDD

Most engineers who start working with AI coding tools naturally gravitate toward vibe coding: describing what you want conversationally, letting the agent write code, and iterating from the output. As you saw earlier, this works for small tasks but breaks down for anything complex. Full SDD sits at the other end: it’s a structured process where you write a specification document before any implementation begins, maintain it alongside the code, and use it as the source of truth for verification. It’s more reliable and more scalable, but requires a different discipline–one that takes some getting used to if you’ve been working conversationally. Between vibe coding and full SDD, there’s a practical middle ground that most engineers can adopt immediately, with minimal friction: planning

before executing. The concept is simple: Before you ask the agent to write any code, ask it to tell you what it plans to do. Describe the task, and instead of saying “do this,” say “describe how you would approach this.” Review the plan. Verify that the agent has understood the task correctly. Point out anything it missed or got wrong. Then, and only then, should you ask it to execute. This planning phase can be as lightweight as a conversation or as formal as a written document. The key is the separation: you’re asking the agent to reason and plan before it acts, rather than acting and reasoning simultaneously.

#### Plan Mode in Practice

Multiple tools implement this pattern explicitly as Plan Mode. When you enable it, prompting the agent doesn’t trigger any file edits. Instead, the agent describes its intended approach: which files it will modify, what changes it plans to make, and how it intends to structure the solution. You review the plan, ask follow-up questions or make corrections, and then switch to execution mode when you’re satisfied.

This is a small workflow change with outsized results. The most common source of wasted time in AI-assisted development isn’t bad code: it’s code that solves the wrong problem because it’s built on a misunderstanding of the task. Plan Mode surfaces that misunderstanding before any code is written. The cost of the correction is the time it take to update the prompt; without it, the cost would include reviewing the generated code, understanding what went wrong, and potentially starting over. Consider what a Plan Mode interaction might look like. You ask your tool: “Add pagination to the /api/orders endpoint. The frontend is already expecting a cursor-based pagination API.” The agent, in Plan Mode, responds with something like:

> I’ll add cursor-based pagination to the GET /api/orders endpoint. My plan:

1. Update src/routes/orders.ts to accept optional cursor and limit query parameters

2. Modify the database query in src/services/orderService.ts to use a WHERE clause on the cursor field rather than OFFSET

3. Update the response shape to include nextCursor and hasMore fields

4. Update the TypeScript types in src/types/api.ts

5. Add tests for cursor pagination in tests/routes/orders.test.ts

> One question: should cursor be based on the order ID (opaque, stable) or the createdAt timestamp (sortable but potentially duplicable)? I’ll assume ID-based unless you specify otherwise.

Now you can review this plan before a single line of code is written. You notice that the agent has correctly identified the cursor-versus-offset approach, has asked a useful clarifying question about the cursor field, and is planning to update the types and tests. Maybe you spot that it forgot to include updating the API documentation. Maybe the cursor question reveals an assumption you need to resolve. Either way, you correct it now, at the cost of a sentence or two, rather than after it writes 200 lines of code.

#### Plan Mode and Spec-Driven Development

Plan Mode is not SDD. It has two important limitations. First, the plan the agent produces isn’t a persistent spec document; it’s a transient artifact of a single conversation. When the session ends, that plan is gone. If a teammate picks up the task later, the plan won’t be there to inform them. Second, and more importantly, Plan Mode answers the question of how to build something, not what to build. The agent takes your description at face value and proposes an implementation approach. It doesn’t question whether your description is complete, whether the requirements are coherent, or whether you’ve considered the right constraints. A plan for “add authentication to the admin panel” will tell you which files to change and which libraries to use, but it won’t surface the dozen questions about token lifetimes, session handling, and error states that writing a spec document forces you to answer. You need a way to clarify what you’re building before you define how to build it. That’s what a spec provides. Plan Mode is the best first step toward SDD for engineers who aren’t there yet. It builds the habit of reviewing intent before implementation and trains you to notice when the agent’s understanding doesn’t match yours, a skill that carries over directly into spec writing. It also produces tangible value immediately, with no process overhead.

The progression looks like this: start with Plan Mode on every nontrivial task. Notice when you have to correct the agent’s plan: those are the moments where a spec would have prevented a misunderstanding. As the pattern becomes familiar, start capturing those corrections in a short

spec.md file before the conversation begins. Over time, the spec will becomes your natural starting point, and Plan Mode your way to verify that the agent has read and understood it. Figure 2-3 places these approaches on a spectrum from least to most structured.

![](images/page_62_image_1.jpg)

Figure 2-3. Caption to come

#### Three Levels of SDD Maturity

SDD isn’t a binary switch you flip. It’s a practice you build toward, and the value accumulates at every stage. Teams move through different levels of maturity as they invest more in SDD, and each level is useful on its own. You don’t need to reach the third level before you get value from the first. Understanding these levels helps you know where you are and where to go next.

##### 1. Spec-First: Writing Specs Before Implementation

The first level of SDD maturity (I’ll call it spec-first) is the most accessible: you write a specification before any agent writes any code. The spec doesn’t have to be long or formal. It doesn’t require a template or a framework. You just need to answer three questions before implementation begins:

1. What is the goal? (What does success look like?)

2. What are the constraints? (What must the implementation respect?)

3. What are the acceptance criteria? (How will you verify that it’s done?)

A spec that answers these three questions clearly is enough to eliminate most of the drift and misalignment that makes AI-assisted development frustrating. It gives the agent an unambiguous target and gives you a clear basis for reviewing the output. And it establishes a shared vocabulary for discussing the work.

The discipline here is writing the spec before you start the agent, not after the first draft comes back and you’re trying to figure out why it’s wrong. The habit to build is: task arrives, write spec, then prompt.

#### When to apply

Use spec-first for any task that will take more than 30 minutes of agent time, any change to a public interface, any feature with nonobvious constraints, and anything that touches shared infrastructure. Tasks that are truly simple and self-contained, like “rename this function” or “add a docstring to this file” don’t always need a spec. A good rule of thumb: if you’d want a human teammate to ask you clarifying questions before starting, write a spec.

#### A minimal spec-first spec

I’ll go much deeper on spec writing in [Link to Come] and [Link to Come], but here’s a minimal example to make the concept concrete. Suppose you’re adding rate limiting to an API endpoint.

A vague prompt might read: Add rate limiting to the /api/users endpoint.

A minimal spec-first spec might look like this:

\## Goal Add rate limiting to the /api/users endpoint to prevent abuse.

\## Constraints - Use the existing Redis instance (no new infrastructure) - Rate limit is per authenticated user, not per IP

\- Limit: 100 requests per minute per user

\- No changes to the endpoint's response schema

\## Acceptance Criteria - Requests within the rate limit return the normal response - Requests exceeding the limit return HTTP 429 with a Retry-After header - The rate limit counter resets every 60 seconds - Rate limiting does not affect unauthenticated health check endpoints

\## Out of Scope - Rate limiting for other endpoints (tracked separately) - Admin bypass for rate limits (tracked separately) - Distributed rate limiting across multiple instances (future work)

This spec took maybe ten minutes to write. It answers the three core questions. It also explicitly states what’s out of scope, which prevents the agent from “helpfully” doing more than you asked.

##### 2. Spec-Anchored: Keeping Specs During Evolution

The second level of SDD maturity introduces a different challenge: maintaining specs over time.

Writing a spec before the initial implementation is valuable. But software isn’t static. Features evolve, requirements change, constraints shift. If the spec is only accurate at the moment of initial implementation and then gradually falls out of date, its value degrades. A stale spec is worse than no spec, because it misleads both humans and agents about what the system is supposed to do.

The second level of SDD maturity, spec-anchored development, means treating the spec as a living artifact that evolves alongside the code it describes. The spec lives in the version-control repository, and changes to the spec are reflected in the same pull request (PR) as changes to the code. This sounds simple, but it requires a deliberate change to your development workflow. The natural habit is to change the code and, if you’re diligent, update the documentation afterward. Spec-anchored develop,ent inverts

this: you update the spec first, then change the code to match. The spec is always one step ahead of the implementation.

#### Why this matters for agents

When an agent is asked to extend or modify a feature, it needs to understand the original intent. Without a maintained spec, the agent reads the code and infers your intent. Code inference is imperfect: it tells you what the code does, but not why it does it that way, what constraints shaped it, or what alternatives were considered and rejected. A maintained spec provides all of that context explicitly.

Consider the difference between asking an agent to “extend the authentication feature” with and without a spec. Without a spec, the agent reads the implementation, sees JWT tokens, and produces code that extends the JWT pattern. It can’t know that the original design chose JWT specifically to stay stateless for horizontal scaling, or that there’s a constraint against adding shared state. With a maintained spec, those constraints are explicit and the agent can respect them.

#### In practice

Spec-Anchored means checking your specs into version control as firstclass artifacts, typically in a specs/ or docs/specs/ directory, or colocated with the code they describe (like spec.md in the feature’s directory). When a feature changes, the spec changes in the same PR. Code review includes reviewing the spec update. A PR that modifies a feature without touching its spec is a warning sign: either the change is so trivial it doesn’t warrant a spec update, or the spec is being left to drift. This workflow change is smaller than it sounds. In most cases, updating a spec when you change a feature takes five to ten minutes. The spec update forces you to articulate, in plain language, what’s changing and why. That’s useful not just for future readers, but for you right now. It’s a forcing function for clear thinking about the change you’re making.

For teams that practice code review, the spec update belongs in the same review as the code change. Reviewers can ask: does this spec update accurately reflect the change? Do the acceptance criteria still make sense? Does the new implementation violate any constraints? These are the kinds of questions that a code review without a spec can’t easily address, because the reviewer has to reconstruct the intent from the code rather than checking the code against an explicit statement of intent.

Treating a stale spec as a form of technical debt is the right mental model. Like dead code, commented-out sections, or outdated READMEs, a spec that no longer reflects the current behavior is a liability: it misleads anyone who reads it, including agents. Keeping specs current is part of keeping the codebase healthy. [Link to Come] covers practical patterns for maintaining specs over time, including how to detect drift and when to refactor versus append.

##### 3. Spec-as-Source: The Spec as Primary Artifact

The third level of SDD maturity is the most ambitious, and it represents a fundamental shift in how software development is organized: the spec becomes the primary artifact, and code becomes a derived artifact from it. In spec-as-source development, you don’t start with code and document it afterward or maintain the spec alongside it. You start with the spec, refine it until it’s complete and unambiguous, and then generate the implementation from it. When you need to change the feature, you change the spec. When you need to understand the feature, you read the spec. The code is almost secondary: it’s the output of the process, not the center of it.

##### What spec-as-source requires

Specs at this level need to be precise enough that an agent can produce a correct, complete implementation without much iteration. They need clear acceptance criteria that can be tested automatically and enough structural clarity that the agent can decompose the spec into tasks without guidance.

This is hard to do consistently, and not every team or feature needs to reach it. Most production systems will operate at the Spec-First or Spec-Anchored level for most features.

The philosophical shift Spec-as-source takes the principle from earlier in this chapter–that specs encode intent and intent is durable–to its logical conclusion. If your specifications are complete and correct, the implementation is recoverable. If your implementation is complete but your intentions aren’t written down anywhere, you’ve built something you can’t reliably evolve.

As of this writing, no well-recognized tool implements spec-as-source effectively on larger codebases. The pattern remains theoretical: it has not been tested against real-world codebases on a meaningful scale. The core critique is that informal specs precise enough to generate correct implementations without iteration start to resemble formal specifications, which carry their own well-documented adoption problems. Writing a spec at that level of precision can become as costly as writing the code itself, which undermines the productivity argument for the approach. For now, spec-as-source is worth understanding as a direction, but not as a practice you should adopt today. If and when the tooling matures enough to close the gap between natural-language specs and reliable code generation, this level will become practical. Until then, spec-first and spec-anchored development deliver the vast majority of the value. Figure 9-4 summarizes the three maturity levels.

Vertical stack or staircase shape with three labeled levels from bottom to top: Level 1 “Spec-First” (description: “Write a spec before implementation begins; agent implements against it”), Level 2 “Spec-Anchored” (description: “Spec lives in the repo; evolves with the code; checked into version control”), Level 3 “Spec-as-Source” (description: “Spec is the primary artifact; code is generated from it”). An arrow or staircase visual suggests progression upward. Style: clean, minimal technical diagram, black on white, suitable for a technical book.

#### What Good Specs Look Like

[Link to Come] goes deep on spec writing, including patterns for acceptance criteria, how to handle constraints and nongoals, and how to structure specs for different task types. But before closing this chapter, let me make the concept concrete with a brief example. “Write a spec” is advice that’s easy to agree with in the abstract–and hard to act on without a model to follow.

A bad spec is one that leaves the agent room to guess. A good spec is one that makes the agent’s decisions for it, explicitly.

Here’s a bad spec:

> Add a caching layer to improve performance.

And here’s a better version:

\## Goal Add in-memory caching for the /api/products endpoint to reduce database load during high-traffic periods.

\## Constraints - Use the existing in-process cache (node-cache); no new infrastructure

\- Cache TTL: 5 minutes - Cache key: product category ID (not the full query string) - Cache must be invalidated on product updates via the existing product.updated event

\## Acceptance Criteria - First request for a category returns data from the database - Subsequent requests within the TTL return data from the cache (verifiable via logging) - A product.updated event causes the relevant category's cache to be invalidated within 1 second - Cache hit/miss ratio is visible in existing monitoring dashboards

\## Out of Scope - Distributed caching across multiple instances - Caching for other endpoints - Cache warming on startup

Notice what the better version does: \* It names the specific technology to use (removing a decision the agent would otherwise make for you). \* It defines the TTL concretely. \* It specifies the cache key precisely, which is a nontrivial design decision. \* It defines how cache invalidation works and ties it to an existing event system. \* It gives acceptance criteria that are testable.

The bad spec leaves dozens of decisions to the agent: which caching library, what TTL, what the cache key is, how invalidation works, whether to cache per endpoint or per response, and whether to add observability. The agent will base each of those decisions on patterns from its training data, not on your specific system’s constraints and architecture.

This is the practical meaning of “garbage in, garbage out” for specs: the more decisions you leave to the agent, the more likely some of them will be wrong for your context. The spec is how you make those decisions yourself, before the code is written.

Both examples here are backend API tasks, but the same format (Goal, Constraints, Acceptance Criteria, Out of Scope) applies across all sorts of task types, like UI features, data migrations, infrastructure changes, and refactors. The specific constraints and acceptance criteria change, but the structure stays the same. [Link to Come] covers how to adapt the format for common patterns, including how to write testable acceptance criteria, express constraints without overspecifying implementation details, and handle specs for changes to existing systems.

### Summary

Spec-Driven Development addresses the fundamental challenge of AI-assisted engineering: that agents resolve ambiguity silently instead of asking for clarification. Writing specifications before implementation gives both you and the agent an unambiguous target, reducing the costly cycle of misalignment and correction.

The key insights from this chapter:

Agents don’t ask for clarification; they resolve ambiguity using training data patterns instead of your system’s constraints. Specs give agents an unambiguous target. Without one, the agent invents its own interpretation of what you want, and the mismatch only surfaces during review or in production.

You already write specs in other forms, like PRDs, ADRs, RFCs, and user stories. SDD extends this existing practice to AI-native engineering, with higher precision and a format agents can parse unambiguously.

Writing a spec is a discovery process, not a documentation exercise. It forces precision on your own thinking and surfaces unclear requirements before they become code. The clarity you gain compresses everything that follows: implementation, review, and future maintenance.

Specs are durable artifacts that survive tool changes. They inform new agents and new teammates, and preserve intent that code alone cannot carry. When tools change or team members rotate, specs remain the authoritative record of what was intended and why.

SDD makes human-in-the-loop oversight practical at scale. It creates clear checkpoints (spec review, plan review, verification against acceptance criteria) that let teams maintain quality even as the volume of AI-generated output grows.

Not every task needs a spec. For exploration, spikes, and prototypes, a prompt or Plan Mode conversation is the right tool. Once the spike answers your questions, the learnings become the foundation for a proper spec and a production-ready implementation.

Plan Mode is the accessible first step toward SDD. Using it builds the habit of reviewing intent before implementation, even without a formal spec. Start there, and let the practice grow naturally toward full spec-driven workflows.

There are levels of SDD maturity. The three levels (spec-first, specanchored, and spec-as-source) represent increasing investment and return. Start with spec-first. The rest follows as the practice becomes second nature.

In [Link to Come], we’ll analyze multiple approaches to implementing SDD, comparing their trade-offs so you can choose the one that fits your team and workflow.

## About the Author

**Alfonso Graziano** is a hands-on AI Tech Lead at Nearform who builds AI agents and uses edge AI tools in production every day. He is driving the adoption of AI-Native Engineering across his company’s entire engineering department, helping teams move from ad-hoc AI use to structured, production-ready workflows.

Alfonso built an MCP server for Node.js that has over 100,000 downloads on Docker Hub, giving developers a practical way to integrate AI into their environments. He has several years of experience and has delivered more than 20 conference talks across Europe on topics such as career development, deep tech topics and AI. He is active in the community, with thousands of followers on LinkedIn, where he shares practical insights on AI and software engineering.

Based in Italy, Alfonso writes and speaks from the perspective of someone who ships AI-powered systems, designs agent workflows, and coaches teams on AI-Native Engineering, making him uniquely positioned to write a book that bridges theory and production practice for professional engineers.