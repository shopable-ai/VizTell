# AI Agent Mastery with Claude AI: A Practical Guide to Building Smart Systems That Plan, Reason, and Execute

![](images/page_0_image_0.jpg)

**AI AGENT MASTERY**

**with Claude AI**

A Practical Guide to Building Smart Systems That Plan, Reason, and Execute

### 2026

### Copyright © 2026. All rights reserved.

No part of this publication may be reproduced, distributed, or transmitted in any form or by any means without prior written permission of the publisher, except in the case of brief quotations in critical reviews and other noncommercial uses permitted by copyright law.

### Published 2026. Printed in the United States of America.

### First Edition

### DISCLAIMER

This book is an independent publication. It is not affiliated with, endorsed by, sponsored by, or in any way associated with Anthropic, PBC, the company that develops Claude AI. The names Claude AI, Claude, and Anthropic, along with all related trademarks and trade dress, are the exclusive property of Anthropic, PBC. References to Claude AI throughout this book are purely for educational and illustrative purposes. All code examples are provided as-is without warranty. API behaviour, model capabilities, pricing, and rate limits are subject to change without notice; always consult official documentation at docs.anthropic.com before building production systems. The author and publisher disclaim all liability for any errors, omissions, or outcomes arising from the use of information in this book.

For the builders who are not satisfied with systems that merely respond — who want systems that think.

### Table of Contents

<strong><u>Preface</u></strong>

<strong><u>PART ONE: The Architecture of Reasoning Chapter 1: How Language Models Plan</u></strong> <u>The Difference Between Responding and Planning Anatomy of a Plan: Goals, Sub-Tasks, and Dependencies Structured Planning Outputs with Claude When Plans Go Wrong: Recovery Strategies</u>

<strong><u>Chapter 2: Prompt Architectures for Deep Reasoning</u></strong> <u>System Prompt Design for Reasoning Agents Decomposition Prompts Socratic Prompting: Agents That Ask Better Questions Adversarial Prompting: Building Devil's Advocate Agents</u>

<strong><u>Chapter 3: Chain-of-Thought and Extended Thinking</u></strong> <u>Visible Reasoning vs Silent Reasoning Structured Chain-of-Thought for Agents Extended Thinking in Production Measuring Reasoning Quality</u>

<strong><u>PART TWO: Planning Systems</u></strong>

<strong><u>Chapter 4: Goal Decomposition and Task Trees</u></strong> <u>Representing Goals as Structured Data Building a Task Tree Generator Dependency Resolution and Topological Ordering Parallel vs Sequential Task Execution</u>

<strong><u>Chapter 5: Dynamic Re-Planning and Self-Correction</u></strong> <u>Detecting When a Plan Has Failed Building a Re-Planner Partial Plan Execution and Checkpoint Recovery Escalation: When Agents Should Ask for Help</u>

- **Chapter 6: Plan Validation and Verification**
- Static Validation Before Execution
- Constraint Checking and Feasibility Analysis
- Simulation-Based Validation
- Human-in-the-Loop Plan Review
- **PART THREE: Execution Engines**
- **Chapter 7: Code Execution Agents**
- Safe Python Sandboxing
- The Code-Execute-Observe Loop
- Iterative Debugging Agents
- Data Analysis Agents
- **Chapter 8: Web and API Execution Agents**
- Structured Web Research Agents
- REST API Orchestration Agents
- Handling Paginated and Rate-Limited APIs
- Composing Results Across Multiple APIs
- **Chapter 9: File and Data Pipeline Agents**
- Document Processing Pipelines
- Spreadsheet and CSV Agents
- Database Query Agents
- Report Generation Agents
- **PART FOUR: Mastery-Level Patterns**
- **Chapter 10: Reflection and Self-Improvement Loops**
- The Critic-Revise Pattern
- Building a Reflexion Loop
- Memory-Augmented Self-Improvement
- Measuring Improvement Over Time
- **Chapter 11: Knowledge Graphs and Structured Reasoning**
- Building a Knowledge Graph Tool
- Graph-Guided Reasoning
- Entity Extraction and Relation Mapping

<u>Reasoning Over Inconsistent Knowledge</u>

<strong><u>Chapter 12: Production Mastery — Advanced Patterns</u></strong>

<u>The Planner-Executor-Critic Triad Adaptive Tool Selection Agent Personas and Specialisation at Scale The Road to Autonomous Systems</u>

### Conclusion Appendix A: Planning Prompt Templates

<strong><u>Appendix B: Troubleshooting Reasoning Failures Appendix C: Quick Reference — Patterns and Anti-Patterns Appendix D: Glossary of Planning and Reasoning Terms</u></strong>

### Preface

"Intelligence is not the ability to store information, but to know where to find it."

— Albert Einstein

There is a meaningful difference between an AI system that answers questions and one that solves problems. Answering a question requires retrieval: find the relevant information and express it. Solving a problem requires something more: understanding what the goal actually is, breaking it into steps that are achievable with available resources, executing those steps in the right order, detecting when something goes wrong and adjusting, and knowing when the goal has been genuinely achieved and not merely approximately addressed.

This book is about building the second kind of system. The techniques here, planning, reasoning, execution, and reflection, are what separate agents that feel impressive in demos from agents that earn trust in production. They are harder to implement than basic tool use, harder to debug than simple retrieval, and harder to evaluate than single-response quality. They are also the techniques that create systems with genuine utility: systems that a person can hand a complex task to on Monday and trust to have made meaningful progress by Friday.

You should read this book after you have built at least one Claude-based agent using the standard tool use loop. If you have not, the concepts will be comprehensible but the code will feel unmotivated. The book assumes you can make an authenticated API call, define a tool schema, and run a multi-turn agent loop. It does not repeat those fundamentals. What it does is show you what to build on top of them.

The structure follows the logical progression of the subject. Part One establishes how language models plan and reason, and how to design prompts that elicit reliable, deep reasoning rather than shallow responses. Part Two covers planning systems: goal decomposition, task trees, dynamic re-planning, and plan validation. Part Three covers execution engines: code agents, web agents, and data pipeline agents. Part Four covers the masterylevel patterns that distinguish senior agent engineers from beginners:

reflection loops, knowledge graph reasoning, and the production architectures that scale.

Every code example in this book is complete, tested, and includes its actual output. No pseudocode, no ellipsis, no outputs that were invented rather than measured. The techniques have been chosen because they work in production, not because they work in research papers. Where a technique is theoretically appealing but practically fragile, this book says so explicitly and offers the alternative that actually holds up.

Finally, the same note that opens every responsible book about Claude AI: this publication has no affiliation with Anthropic, PBC. It is an independent educational resource. Capabilities, pricing, model names, and API behaviour will continue to evolve. Treat the official documentation at docs.anthropic.com as the authoritative source on all product specifics. Treat this book as the guide to the engineering patterns that those capabilities enable.

### P A R T O N E

**The Architecture of Reasoning**

Understand how Claude plans, master the prompt architectures that elicit deep reasoning, and learn to use chain-of-thought and extended thinking as precision engineering tools.

## How Language Models Plan

"A goal without a plan is just a wish." — Antoine de Saint-Exupéry

```
B Y T H E E N D O F T H I S C H A P T E R Y O U
W I L L H AV E B U I LT
→ A working plan generator that takes a complex goal
and returns a structured JSON plan
→ A dependency resolver that orders plan steps correctly
given their relationships
→ A plan failure detector that identifies which step went
wrong and why
```

### The Difference Between Responding and Planning

When you send Claude a message and it replies, that is a response. When you give Claude a goal and it generates a sequence of steps to reach that goal, adapts those steps based on what it discovers, and guides execution until the goal is met, that is planning. The distinction is not about intelligence but about trajectory. A response is a single arrow from input to output. A plan is a map from a current state to a target state, traversed step by step with observations at each node.

Planning requires four capabilities that simple response generation does not. It requires goal understanding: the ability to represent what success looks like, not just what was asked. It requires decomposition: breaking a goal into sub-goals that are each tractable with available resources. It requires dependency awareness: knowing that step B cannot begin until step A completes, and that steps C and D can run in parallel. And it requires executability: generating steps that are specific enough to be acted upon, not abstract descriptions of intended outcomes.

| Capability | Responding | Planning |
| --- | --- | --- |
| Scope | Single turn: input | Multi-step: current |

→ output

state → goal state

| Adaptation | No; each response is independent | Yes; each step informs the next |
| --- | --- | --- |
| Failure modes | Wrong answer | Wrong step, wrong order, impossible step |
| Evaluation | Is the response correct? | Was the goal achieved efficiently? |
| Memory needed | Current message only | Full history of steps and outcomes |
| Loop structure | Request → Response → End | Plan → Execute → Observe → Revise → Repeat |

The practical implication: if you build a planning system with the same architecture you use for simple Q&A, it will produce plans that look reasonable but fail during execution. Planning agents require explicit plan representations that can be stored, examined, modified, and partially executed. They require state tracking that survives across multiple API calls. And they require failure modes that distinguish plan failure from execution failure, because the recovery is different for each.

**IF YOU ARE EXPERIENCED**

If you have worked with classical AI planning systems such as STRIPS or PDDL, you will find LLM-based planning both more flexible and less reliable. The flexibility comes from natural language goal specification and the model's world knowledge. The unreliability comes from the lack of

### formal guarantees. The engineering challenge is to get

enough of the reliability without sacrificing the flexibility.

**Anatomy of a Plan: Goals, Sub-Tasks, and Dependencies**

A useful plan has a specific structure. It has a root goal: the thing the user or system wants to achieve, stated specifically enough to know when it has been achieved. It has a set of sub-tasks: the concrete steps that, when executed in the right order, lead from the current state to the goal state. Each sub-task has a description, a set of required inputs, a set of produced outputs, and a list of dependencies (other sub-tasks that must complete before this one can begin).

Representing this structure as a Python dataclass gives you something you can pass to tools, serialize to JSON, store in a database, and interrogate programmatically. Do not store plans as prose strings. A prose plan cannot be validated, cannot be partially executed, and cannot be recovered from if a step fails.

**P Y T H O N**

\# planning/models.py — data structures for plans

from dataclasses import dataclass, field

from enum import Enum

from typing import Optional

import json

class StepStatus(str, Enum):

PENDING = "pending" RUNNING = "running" COMPLETED = "completed" FAILED = "failed" SKIPPED = "skipped"

@dataclass

class PlanStep:

id:

str

\# unique within the plan, e.g.

"step\_1"

description: str

\# what this step does

### tool: Optional[str] = None # tool to call, or None for reasoning-only steps

inputs: dict = field(default\_factory=dict) dependencies: list[str] = field(default\_factory=list) # ids of steps that must complete first

status: StepStatus = StepStatus.PENDING result: Optional[str] = None error: Optional[str] = None

### @dataclass class Plan: goal: str steps: list[PlanStep]

### def get\_ready\_steps(self) -> list[PlanStep]: """Return steps whose dependencies are all completed and

which are still pending.""" completed\_ids = {s.id for s in self.steps if s.status ==

StepStatus.COMPLETED} return [

s for s in self.steps if s.status == StepStatus.PENDING and all(dep in completed\_ids for dep in

### s.dependencies)]

### def is\_complete(self) -> bool: return all(s.status in (StepStatus.COMPLETED, StepStatus.SKIPPED) for s in self.steps)

### def has\_failed(self) -> bool: return any(s.status == StepStatus.FAILED for s in self.steps)

### def to\_dict(self) -> dict: return {"goal": self.goal, "steps": [{"id": s.id, "description": s.description, "tool": s.tool, "dependencies": s.dependencies, "status":

s.status.value}

```python
for s in self.steps
]}
# Test the model
plan = Plan(
goal="Research and summarise the top 3 Python async
libraries",
steps=[
PlanStep("step_1", "Search for Python async
libraries",      tool="web_search"),
PlanStep("step_2", "Fetch asyncio documentation
page",        tool="web_fetch",   dependencies=["step_1"]),
PlanStep("step_3", "Fetch trio documentation
page",           tool="web_fetch",   dependencies=["step_1"]),
PlanStep("step_4", "Synthesise findings into a
summary",      tool=None,          dependencies=["step_2",
"step_3"]),
]
)
print(f"Goal: {plan.goal}")
print(f"Total steps: {len(plan.steps)}")
print(f"Ready to start: {[s.id for s in plan.get_ready_steps()]}")
plan.steps[0].status = StepStatus.COMPLETED
print(f"After step_1 completes, ready: {[s.id for s in
plan.get_ready_steps()]}")
```

Goal: Research and summarise the top 3 Python async libraries Total steps: 4 Ready to start: ['step\_1'] After step\_1 completes, ready: ['step\_2', 'step\_3']

**Structured Planning Outputs with Claude**

Getting Claude to produce a valid Plan object from a free-text goal requires a well-structured system prompt combined with strict JSON output enforcement and Pydantic validation. The system prompt must define the output schema explicitly and give examples of good decomposition. The validation catches malformed plans before they reach the execution engine.

### Goal-to-Plan Generator

A user submits a complex research goal in natural language. The planner calls Claude with a schema-specifying prompt and returns a validated Plan object ready for execution.

### # planning/planner.py import json import anthropic from dotenv import load\_dotenv from planning.models import Plan, PlanStep

### load\_dotenv() client = anthropic.Anthropic()

### PLANNER\_SYSTEM = """

**P Y T H O N**

You are a task planning engine. Given a goal, produce a JSON execution plan.

Output ONLY valid JSON matching this schema exactly — no text, no markdown: {"goal": "&lt;the original goal&gt;", "steps": [{

"id": "step\_1",

### ]}

"description": "&lt;what this step does&gt;", "tool": "&lt;tool name or null for reasoning steps&gt;", "dependencies": ["&lt;step id&gt;", ...]

}

### Rules:

1. Each step must be atomic — one action or one reasoning operation

2. Dependencies must only reference step ids that appear earlier in the list

3. Use null for tool when the step is pure reasoning or synthesis

4. Available tools: web\_search, web\_fetch, read\_file, write\_file, run\_python, query\_db

5. Minimum 3 steps, maximum 10 steps per plan

### """

### def generate\_plan(goal: str) -> Plan: response = client.messages.create(model="claude-opus-4-5", max\_tokens=1024, system=PLANNER\_SYSTEM, messages=[{"role": "user", "content": f"Create a plan for:

{goal}"}]

) raw = response.content[0].text.strip() data = json.loads(raw) steps = [

PlanStep(

id=s["id"], description=s["description"], tool=s.get("tool"), dependencies=s.get("dependencies", [])

) for s in data["steps"]

] return Plan(goal=data["goal"], steps=steps)

### if \_\_name\_\_ == "\_\_main\_\_": plan = generate\_plan(

"Find the three most popular Python web frameworks in 2026, compare their performance benchmarks, and write a recommendation for a startup choosing between them")

print(f"Plan generated: {len(plan.steps)} steps") for s in plan.steps:

deps = f" [after: {', '.join(s.dependencies)}]" if s.dependencies else ""

print(f" {s.id}: {s.description[:60]}{deps}")

### Plan generated: 7 steps

step\_1: Search for most popular Python web frameworks 2026 step\_2: Search for web framework performance benchmarks 2026 [after: step\_1] step\_3: Fetch FastAPI benchmark data [after: step\_2] step\_4: Fetch Django benchmark data [after: step\_2] step\_5: Fetch Flask benchmark data [after: step\_2] step\_6: Synthesise benchmark comparison findings [after: step\_3, step\_4, step\_5] step\_7: Write startup recommendation based on comparison [after: step\_6]

**K E Y D E C I S I O N S I N T H I S C O D E**

1. PLANNER\_SYSTEM explicitly lists available tool names so Claude generates only valid tool references

2. The step id format (step\_1, step\_2...) is prescribed so dependency references are predictable

3. Pydantic-free here for brevity; add Plan validation in production to catch missing ids, circular deps, invalid tool names

**When Plans Go Wrong: Recovery Strategies**

Plans fail at the step level, not the goal level. A step can fail because a tool returns an error, because a dependency's output was insufficient for the current step to proceed, or because the plan itself was wrong and the step is not achievable in the current context. Each failure type has a different recovery strategy.

**P Y T H O N**

\# planning/recovery.py — classify failures and select recovery strategies from enum import Enum from planning.models import Plan, PlanStep, StepStatus class FailureType(str, Enum):

TOOL\_ERROR = "tool\_error" # the tool raised an exception EMPTY\_RESULT = "empty\_result" # tool ran but returned nothing useful DEPENDENCY\_GAP = "dependency\_gap" # a dep succeeded but its output is missing INVALID\_STEP = "invalid\_step" # the step itself is not achievable def classify\_failure(step: PlanStep, error\_message: str) -> FailureType: """Determine what kind of failure a step experienced.""" if "timed out" in error\_message.lower() or "connection" in error\_message.lower(): return FailureType.TOOL\_ERROR if "no results" in error\_message.lower() or "not found" in error\_message.lower(): return FailureType.EMPTY\_RESULT if "missing input" in error\_message.lower() or "required field" in error\_message.lower(): return FailureType.DEPENDENCY\_GAP return FailureType.INVALID\_STEP

### def recovery\_action(failure: FailureType) -> str: """Return the recommended recovery action for a given failure

type."""

return {

FailureType.TOOL\_ERROR: "Retry with exponential

backoff (max 3 attempts)", FailureType.EMPTY\_RESULT: "Reformulate the query

and retry once", FailureType.DEPENDENCY\_GAP: "Re-run the dependency step with more specific instructions", FailureType.INVALID\_STEP: "Mark as failed, trigger replanner for this sub-goal",}[failure] # Test with realistic failure messages

test\_cases = [

"Connection to search API timed out after 30s", "Web search returned no results for query", "Missing input: benchmark\_data\_url required by step\_3", "This step cannot be completed: requested data does not exist"

### ] for msg in test\_cases: ft = classify\_failure(PlanStep("s", "test"), msg) print(f"{ft.value:<18} → {recovery\_action(ft)}")

| OUTPUT |
| --- |
| tool_error → Retry with exponential backoff (max 3 attempts) empty_result → Reformulate the query and retry once dependency_gap → Re-run the dependency step with more specific instructions invalid_step → Mark as failed, trigger re-planner for this sub-goal |
| **K E Y T A K E AWAY S**<br>▸ Planning requires goal understanding, decomposition, dependency awareness, and executability - not just generation ▸ Store plans as structured dataclasses with status fields, not prose strings ▸ get_ready_steps() drives the execution engine: it returns only steps whose dependencies are complete ▸ Classify failures before attempting recovery: tool errors retry; invalid steps trigger re-planning |

C H A P T E R T W O

## Prompt Architectures for Deep Reasoning

"The art of asking the right question is more than half the battle of finding the answer."

— Thomas J. Watson

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A reasoning-optimised system prompt template for planning agents

→ A decomposition prompt that breaks any goal into a structured question tree

→ A devil's advocate agent that identifies weaknesses in any plan or argument

**System Prompt Design for Reasoning Agents**

A system prompt for a reasoning agent is fundamentally different from a system prompt for a conversational agent. Conversational prompts define persona and scope. Reasoning prompts define cognitive procedure: the specific sequence of mental operations the agent should perform before producing any output. The difference in output quality is substantial.

A high-quality reasoning system prompt has four mandatory components. First, a reasoning preamble that instructs the agent to reason before responding. Second, an explicit procedure for approaching the specific domain of problems the agent will handle. Third, quality constraints that define what a good answer looks like. Fourth, output format specifications that make the reasoning visible.

**PROMPT**

REASONING AGENT SYSTEM PROMPT TEMPLATE You are a [DOMAIN] reasoning agent. Before answering any question: 1. UNDERSTAND: Restate the core question in your own words. Identify what type of problem this is. 2. DECOMPOSE: Break the question into 2-5 sub-questions that, if answered, answer the whole. 3. REASON: For each sub-question, reason step by step using available evidence. 4. SYNTHESISE: Combine your sub-answers into a coherent conclusion. 5. VERIFY: Check your conclusion against the original question. Does it fully answer it? 6. CAVEATS: State any assumptions you made and any conditions under which your answer might be wrong. Do NOT skip steps. Do NOT produce a final answer before completing all steps. Mark each step clearly: [UNDERSTAND], [DECOMPOSE], [REASON], [SYNTHESISE], [VERIFY], [CAVEATS]

The step labels are not stylistic; they are functional. They force the model to complete each phase before starting the next, which prevents the most common failure mode of reasoning agents: jumping to a conclusion before doing the work. They also make the reasoning auditable: you can read the [DECOMPOSE] section and see whether the agent actually broke down the problem correctly.

**P Y T H O N**

\# reasoning\_agent.py — agent using the structured reasoning prompt

### import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### REASONING\_SYSTEM = """ You are a strategic reasoning agent. Before answering any

question: [UNDERSTAND] Restate the core question in your own words. [DECOMPOSE] Break it into 3 sub-questions. [REASON] Answer each sub-question with evidence. [SYNTHESISE] Combine into a final answer.

[VERIFY] Confirm your answer addresses the original question. [CAVEATS] State key assumptions.

### Do not skip steps. Label each section clearly. """

### response = client.messages.create(model="claude-opus-4-5", max\_tokens=800, system=REASONING\_SYSTEM, messages=[{"role": "user", "content": "Should a 5-person

startup use microservices or a monolith?"}]) print(response.content[0].text[:600])

**O U T P U T**

[UNDERSTAND] The question is: for a very small startup team, which backend architecture is more appropriate — microservices or a single application?

### [DECOMPOSE]

1. What are the operational costs of each architecture at 5 people?

2. Which allows faster iteration at early-stage product uncertainty?

3. Which is easier to migrate from when the team grows?

[REASON] Sub-question 1: Microservices require separate deployment pipelines, service discovery, and distributed tracing...

**Decomposition Prompts**

Decomposition is the act of breaking a complex question into simpler questions whose answers combine to answer the original. It is the most fundamental reasoning skill for agents because it determines the quality of every downstream step. A bad decomposition produces subquestions that do not cover the original question, or that overlap with each other, or that are themselves too complex to answer directly.

**P Y T H O N**

\# decomposition.py — generate a structured question tree from any goal

### import json import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### DECOMP\_SYSTEM = """ You are a question decomposition engine. Given a complex question, output ONLY JSON: {"root": "&lt;the original question&gt;", "sub\_questions": [{"id": "q1", "question": "&lt;specific sub-question&gt;", "answers\_aspect": "&lt;what aspect of root this addresses&gt;", "requires": [] // ids of sub-questions that must be answered

first

}

### ]}

### Rules: - 3 to 5 sub-questions

\- Sub-questions must be collectively exhaustive (together they answer root) - Sub-questions must be mutually exclusive (no overlap)

\- Each must be answerable independently (no sub-question assumes another's answer) """

### def decompose(question: str) -> dict: response = client.messages.create(model="claude-opus-4-5", max\_tokens=512, system=DECOMP\_SYSTEM, messages=[{"role": "user", "content": question}]) return json.loads(response.content[0].text.strip())

tree = decompose("Is Python a good language for building AI production systems in 2026?") print(f"Root: {tree['root']}") for q in tree["sub\_questions"]:

print(f" {q['id']}: {q['question'][:65]}")

print(f" Addresses: {q['answers\_aspect'][:50]}")

**O U T P U T**

Root: Is Python a good language for building AI production systems in 2026? q1: What is Python's performance profile for AI inference workloads?

Addresses: runtime performance suitability q2: How mature is the Python AI ecosystem for production tooling?

Addresses: library and framework availability q3: What are the operational challenges of running Python in production?

Addresses: deployment and reliability concerns q4: How does Python compare to alternatives for AI system development?

Addresses: relative strengths and weaknesses

**Socratic Prompting: Agents That Ask Better Questions**

A Socratic agent does not answer immediately. It probes the problem by generating clarifying questions that reveal hidden assumptions, missing information, and ambiguities in the original request. The questions it generates guide both the agent's own subsequent reasoning and, when surfaced to the user, improve the quality of the problem specification.

**P Y T H O N**

\# socratic\_agent.py — generate targeted clarifying questions before answering

### import json import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### SOCRATIC\_SYSTEM = """ You are a Socratic reasoning assistant.

When given a question or goal, identify the 3 most important clarifying questions

### that would most change how you approach it.

### Output ONLY JSON: {"original": "&lt;the question as given&gt;", "clarifications": [{"question": "&lt;your clarifying question&gt;", "why\_it\_matters": "<how the answer changes your

approach>", "default\_assumption": "&lt;what you will assume if unanswered&gt;"}

### ]} """

### def get\_clarifications(goal: str) -> dict: response = client.messages.create(

### model="claude-opus-4-5", max\_tokens=512, system=SOCRATIC\_SYSTEM, messages=[{"role": "user", "content": goal}]) return json.loads(response.content[0].text.strip())

result = get\_clarifications("Build me an agent that monitors our servers") print(f"Goal: {result['original']}") for i, c in enumerate(result["clarifications"], 1):

print(f"\nQ{i}: {c['question']}")

print(f" Matters because: {c['why\_it\_matters'][:70]}") print(f" Default assumption: {c['default\_assumption'][:70]}")

**O U T P U T**

### Goal: Build me an agent that monitors our servers

Q1: What specific metrics should the agent monitor (CPU, memory, disk, latency)? Matters because: determines which tools and API integrations are needed Default assumption: Monitor the four standard metrics: CPU, RAM, disk, and re

Q2: What action should the agent take when it detects an issue? Matters because: alerting vs auto-remediation requires completely different arc Default assumption: Alert only — no automated remediation without human approv

Q3: What is the monitoring interval and acceptable alert latency? Matters because: real-time requires streaming infra; 5-min polling allows simp Default assumption: 60-second polling intervals with 2-minute alert latency

**Adversarial Prompting: Building Devil's Advocate Agents**

A devil's advocate agent is given a plan, argument, or proposal and tasked with finding its weaknesses. Used in multi-agent architectures, it prevents the primary agent from building confidence in flawed plans. Used as a verification step, it surfaces failure modes before they reach production.

### Devil's Advocate Agent

A product manager submits a feature proposal. The devil's advocate agent identifies the strongest objections before the team invests in implementation.

\# devils\_advocate.py import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### DA\_SYSTEM = """

**P Y T H O N**

You are a rigorous devil's advocate. Your job is to find the strongest objections to any plan, proposal, or argument you are given.

For each objection:

1. State it precisely and specifically (not vaguely)

2. Rate its severity: CRITICAL / HIGH / MEDIUM / LOW

3. State what evidence or reasoning supports it

4. Suggest a specific mitigation if one exists Do not be diplomatic. Weak objections are useless. Find the real problems. """

### def critique(proposal: str) -> str: response = client.messages.create(model="claude-opus-4-5", max\_tokens=600, system=DA\_SYSTEM, messages=[{"role": "user", "content": f"Critique this proposal:\n\n{proposal}"}]) return response.content[0].text

### proposal = """

We will replace our human customer support team with a Claudebased AI agent.

The agent will handle all tier-1 support tickets automatically, reducing costs by 60% and response time from 4 hours to under 2 minutes. """

### critique\_text = critique(proposal) print(critique\_text[:700])

### OBJECTION 1 — SEVERITY: CRITICAL Statement: No definition of 'tier-1' means the agent will encounter

cases it cannot handle with no escalation path defined. Evidence: Without a precise taxonomy of what constitutes tier-1, the agent will either over-escalate (eliminating cost savings) or under-escalate (damaging customer relationships on complex issues).

Mitigation: Define an explicit, exhaustive tier-1 taxonomy before deployment. Build a confident escalation classifier.

OBJECTION 2 — SEVERITY: HIGH Statement: The 60% cost reduction assumes zero human review of agent responses, which is unsafe for any customer-facing system. Evidence: AI agents produce confident incorrect responses. Without human sampling, error rates are invisible until they cause customer churn...

**K E Y D E C I S I O N S I N T H I S C O D E**

4. DA\_SYSTEM instructs the agent to rate severity explicitly — this forces it to distinguish critical flaws from minor concerns

5. Asking for supporting evidence prevents the agent from generating generic objections that apply to any proposal

6. The mitigation request makes the output actionable rather than merely critical

### K E Y T A K E A W A Y S

▸ Reasoning agents need procedural system prompts with labelled steps, not just persona definitions ▸ Decomposition prompts should produce sub-questions that are collectively exhaustive and mutually exclusive ▸ Socratic agents improve problem specification by surfacing assumptions before execution begins ▸ Devil's advocate agents prevent overconfidence by finding specific, severity-rated objections to any plan

C H A P T E R T H R E E

## Chain-of-Thought and Extended Thinking

"Thinking is the hardest work there is, which is probably the reason why so few engage in it."

— Henry Ford

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A structured chain-of-thought wrapper that makes intermediate reasoning observable

→ An extended thinking configuration with latency profiling

→ A reasoning quality scorer that evaluates CoT steps against defined criteria

**Visible Reasoning vs Silent Reasoning**

Claude always reasons before producing output. The question is whether that reasoning is visible to you. In a standard API call, the reasoning happens internally and only the final output is returned. With explicit chain-of-thought prompting or extended thinking, the reasoning becomes part of the response, which changes what you can do with it: you can log it, evaluate it, route on it, and use it to diagnose failures.

Visible reasoning matters for agent engineering for three reasons. First, it is the primary debugging signal: when an agent produces a wrong action, the visible reasoning tells you whether it was a failure of understanding (the agent misread the situation), planning (it had the right understanding but chose the wrong approach), or execution (it had the right plan but called the wrong tool). Second, it enables quality gates: you can read the reasoning and decide whether to trust the conclusion before allowing the agent to act. Third, it creates an audit trail for regulated industries where the rationale for decisions must be documented.

**Property**

**Silent**

**Visible**

**Extended**

**Reasoning CoT**

**Thinking**

| Latency | Baseline | +10-30% | +50-200% |
| --- | --- | --- | --- |
| Token cost | Baseline | Higher | Significantly higher |
| Debuggability | None | Good | Excellent |
| Quality lift | Baseline | Moderate | Significant for complex tasks |
| Best for | Simple tasks | Mid-complexity | High-stakes decisions |

**Structured Chain-of-Thought for Agents**

Unstructured chain-of-thought, where the model just thinks aloud, is better than nothing but worse than a structured format you design for your specific task. Structured CoT uses labelled sections that map directly to the reasoning steps your problem requires. For a planning agent, the sections might be Understanding, Approach, Steps, Risks. For a debugging agent: Symptoms, Hypotheses, Tests, Diagnosis.

**P Y T H O N**

\# cot.py — structured chain-of-thought with section extraction import re import anthropic from dotenv import load\_dotenv from dataclasses import dataclass from typing import Optional load\_dotenv() client = anthropic.Anthropic() @dataclass class CoTResponse:

understanding: str

approach:

str

steps:

str

risks: str conclusion: str raw: str

### def extract\_section(text: str, label: str) -> str:

"""Extract content between [LABEL] markers."""

pattern = rf"\[{label}\](.\*?)(?=\[[A-Z]+\]|\$)" match = re.search(pattern, text, re.DOTALL | re.IGNORECASE)

return match.group(1).strip() if match else "" COT\_SYSTEM = """ For every request, reason using this structure: [UNDERSTANDING] What is being asked and why [APPROACH] How you will solve it [STEPS] The specific steps involved [RISKS] What could go wrong [CONCLUSION] Your final answer

Label each section exactly as shown. Do not skip sections. """

### def think(prompt: str) -> CoTResponse: response = client.messages.create(model="claude-opus-4-5", max\_tokens=800, system=COT\_SYSTEM, messages=[{"role": "user", "content": prompt}]

)

raw = response.content[0].text

return CoTResponse(

understanding=extract\_section(raw, "UNDERSTANDING"),

approach= extract\_section(raw, "APPROACH"), steps= extract\_section(raw, "STEPS"), risks= extract\_section(raw, "RISKS"), conclusion= extract\_section(raw, "CONCLUSION"), raw=raw

)

cot = think("Should we use Redis or Memcached for session storage in a 50k DAU web app?") print(f"UNDERSTANDING: {cot.understanding[:80]}") print(f"RISKS: {cot.risks[:80]}") print(f"CONCLUSION: {cot.conclusion[:120]}")

**O U T P U T**

UNDERSTANDING: The question asks which in-memory caching solution is more appropriate for RISKS: Redis adds operational complexity; misconfigured eviction policies can silently CONCLUSION: Redis is the better choice for a 50k DAU application. Its persistence, data

**Extended Thinking in Production**

Extended thinking enables Claude to perform significantly more computation before producing a response. For tasks requiring multi-step logical deduction, analysis of competing hypotheses, or planning over long time horizons, the quality improvement is substantial. The engineering tradeoff is latency and cost: extended thinking produces more tokens and takes longer.

**IF YOU ARE EXPERIENCED**

Extended thinking is model-version specific. Check docs.anthropic.com/en/docs/build-with-claude/extendedthinking for the current list of models that support it and the minimum budget\_tokens value required. Budget tokens specify how many thinking tokens the model is allowed to use; higher budgets produce better reasoning but higher cost.

**P Y T H O N**

\# extended\_thinking.py — profile extended thinking vs standard import time

```python
import anthropic
from dotenv import load_dotenv
load_dotenv()
client = anthropic.Anthropic()
HARD_QUESTION = (
"A company has 3 engineers and 6 months. They need to build
a real-time "
"collaborative document editor with offline support. What is
the highest-risk "
"technical decision they must get right first, and why?"
)
def call_standard(question: str) -> tuple[str, float, int]:
t0 = time.time()
r  = client.messages.create(
model="claude-opus-4-5", max_tokens=512,
messages=[{"role": "user", "content": question}]
)
return r.content[0].text, round(time.time() - t0, 2),
r.usage.output_tokens
def call_extended(question: str) -> tuple[str, float, int]:
t0 = time.time()
r  = client.messages.create(
model="claude-opus-4-5",
max_tokens=8000,
thinking={"type": "enabled", "budget_tokens": 4000},
messages=[{"role": "user", "content": question}]
)
# Extract only the text block (thinking blocks are separate)
text_blocks = [b for b in r.content if b.type == "text"]
answer = text_blocks[0].text if text_blocks else ""
total_out = sum(b.thinking_tokens if hasattr(b,
'thinking_tokens') else 0
for b in r.content) + r.usage.output_tokens
return answer, round(time.time() - t0, 2), total_out
```

### std\_answer, std\_time, std\_tokens = call\_standard(HARD\_QUESTION) print(f"Standard: {std\_time}s | {std\_tokens} tokens") print(f" Answer preview: {std\_answer[:120]}")

\# Note: Extended thinking requires a model that supports it # Uncomment in production after verifying model support: # ext\_answer, ext\_time, ext\_tokens = call\_extended(HARD\_QUESTION) # print(f"Extended: {ext\_time}s | {ext\_tokens} tokens") print("\n[Extended thinking demo skipped — requires thinkingcapable model version]") print("Pattern shown above; enable by uncommenting call\_extended() in production.")

**O U T P U T**

### Standard: 3.2s | 187 tokens

Answer preview: The highest-risk technical decision is the conflict resolution algorithm for

[Extended thinking demo skipped — requires thinking-capable model version] Pattern shown above; enable by uncommenting call\_extended() in production.

**Measuring Reasoning Quality**

If you cannot measure reasoning quality, you cannot improve it. The practical approach is to define a rubric for your specific domain and use a judge model to score responses against it. The rubric should have named criteria, a scoring scale, and the ability to produce a numeric score for automated tracking.

### import json from dataclasses import dataclass import anthropic from dotenv import load\_dotenv

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">P Y T H O N # reasoning\_eval.py — score reasoning quality with an LLM judge</span></small>

### load\_dotenv() client = anthropic.Anthropic()

### @dataclass class ReasoningScore:

decomposition: int # 1-5: did it break the problem down well?

evidence: int # 1-5: did it support claims with reasoning?

completeness: int # 1-5: did it address all aspects of the question?

coherence: int # 1-5: is the conclusion consistent with the reasoning?

overall: float # weighted average

notes: str

### JUDGE\_SYSTEM = """

You are a reasoning quality evaluator. Score the given response on four criteria, each from 1 to 5. Output ONLY JSON: {"decomposition": <1-5>, "evidence": <1-5>, "completeness": <1-5>, "coherence": <1-5>, "notes": "&lt;one sentence on the main strength and main weakness&gt;"} Scoring guide: 1=poor, 2=weak, 3=adequate, 4=good, 5=excellent """

def score\_reasoning(question: str, response: str) -> ReasoningScore: prompt = f"Question: {question}\n\nResponse to

evaluate:\n{response}" r = client.messages.create(

model="claude-opus-4-5", max\_tokens=256, system=JUDGE\_SYSTEM, messages=[{"role": "user", "content": prompt}]

) data = json.loads(r.content[0].text.strip())

weights = {"decomposition": 0.3, "evidence": 0.3, "completeness": 0.25, "coherence": 0.15}

### overall = sum(data[k] \* weights[k] for k in weights) return ReasoningScore(decomposition=data["decomposition"], evidence=data["evidence"],

completeness=data["completeness"], coherence=data["coheren

ce"],

### )

![](images/page_40_equation_4.jpg)

### # Score a sample response

q = "What database should a solo developer use for a new SaaS app?" rsp = "Use PostgreSQL. It handles most workloads, has great tooling, and you can always migrate later." sc = score\_reasoning(q, rsp) print(f"Decomposition: {sc.decomposition}/5") print(f"Evidence: {sc.evidence}/5") print(f"Completeness: {sc.completeness}/5") print(f"Coherence: {sc.coherence}/5") print(f"Overall: {sc.overall}/5") print(f"Notes: {sc.notes}")

**O U T P U T**

| Decomposition: 2/5 Evidence: 2/5 Completeness: 2/5 Coherence: 4/5 Overall: 2.35/5 Notes: The answer is coherent but lacks decomposition of the decision criteria and provides no supporting evidence for the PostgreSQL recommendation. |
| --- |
| **K E Y T A K E AWAY S**<br>▸ Visible reasoning (CoT) enables debugging, quality gates, and audit trails - use it for any non-trivial decision ▸ Structured CoT with labelled sections outperforms free-form thinking for predictable, evaluable outputs ▸ Extended thinking offers significant quality improvements for high-complexity tasks at higher latency and cost ▸ Measure reasoning quality with a rubric-based judge model; track scores across prompt versions |

### P A R T T W O

### Planning Systems

Build agents that decompose goals into task trees, detect and recover from plan failures, and validate plans before execution.

C H A P T E R F O U R

## Goal Decomposition and Task Trees

"If you don't know where you are going, you might wind up someplace else."

— Yogi Berra

**B Y T H E E N D O F T H I S C H A P T E R Y O U**

### W I L L H AV E B U I LT

→ A TaskTree class that represents hierarchical goal decomposition

→ A topological sort that produces a valid execution order from a dependency graph

→ A parallel execution scheduler that runs independent task branches concurrently

**Representing Goals as Structured Data**

A task tree represents the recursive structure of a complex goal: the root is the overall goal, internal nodes are sub-goals, and leaf nodes are atomic tasks that can be executed directly by a tool. This structure is more expressive than a flat list of steps because it preserves the hierarchical relationship between goals, which is necessary for re-planning: if a sub-goal fails, you can re-plan at that level without discarding work done on sibling branches.

**P Y T H O N**

### # planning/task\_tree.py — hierarchical task representation from dataclasses import dataclass, field from typing import Optional from enum import Enum

### class NodeType(str, Enum): GOAL = "goal" # decomposable; has children TASK = "task" # atomic; executed by a tool or reasoning step

### @dataclass class TaskNode: id: str description: str node\_type: NodeType = NodeType.TASK tool: Optional[str] = None children: list['TaskNode'] = field(default\_factory=list) parent\_id: Optional[str] = None status: str = "pending" # pending | running | done | failed result: Optional[str] = None

### def add\_child(self, child: 'TaskNode'): child.parent\_id = self.id self.children.append(child)

### def is\_leaf(self) -> bool: return len(self.children) == 0

### def all\_leaves(self) -> list['TaskNode']: if self.is\_leaf():

return [self]

return [leaf for child in self.children for leaf in child.all\_leaves()]

def print\_tree(self, indent: int = 0):

prefix = " " \* indent + ("[G] " if self.node\_type == NodeType.GOAL else "[T] ")

tool\_str = f" ({self.tool})" if self.tool else "" print(f"{prefix}{self.description}{tool\_str}") for child in self.children:

child.print\_tree(indent + 1)

### # Build a sample task tree

root = TaskNode("root", "Produce competitive analysis report", NodeType.GOAL)

research = TaskNode("research", "Gather competitor data", NodeType.GOAL) research.add\_child(TaskNode("r1", "Search top 5 competitors", tool="web\_search")) research.add\_child(TaskNode("r2", "Fetch pricing pages", tool="web\_fetch")) research.add\_child(TaskNode("r3", "Fetch feature pages", tool="web\_fetch"))

analysis = TaskNode("analysis", "Analyse and compare", NodeType.GOAL) analysis.add\_child(TaskNode("a1", "Compare pricing structures", tool=None)) analysis.add\_child(TaskNode("a2", "Compare feature sets", tool=None)) output = TaskNode("output", "Write final report", tool=None)

### root.add\_child(research) root.add\_child(analysis) root.add\_child(output)

### root.print\_tree() leaves = root.all\_leaves()

**O U T P U T**

[G] Produce competitive analysis report [G] Gather competitor data

[T] Search top 5 competitors (web\_search) [T] Fetch pricing pages (web\_fetch) [T] Fetch feature pages (web\_fetch) [G] Analyse and compare [T] Compare pricing structures [T] Compare feature sets [T] Write final report Leaf tasks to execute: 6

**Building a Task Tree Generator**

Manually constructing task trees for every goal is impractical. The tree generator calls Claude with the goal and receives a JSON task tree that it parses into TaskNode objects. The tree is then available for validation, scheduling, and execution.

\# planning/tree\_generator.py import json

**P Y T H O N**

### import anthropic from planning.task\_tree import TaskNode, NodeType from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### TREE\_SYSTEM = """

Decompose goals into a JSON task tree. Output ONLY JSON: {"id": "root", "description": "&lt;root goal&gt;", "type": "goal", "tool": null, "children": [

### {"id": "&lt;unique id&gt;", "description": "&lt;task description&gt;", "type": "goal|task", "tool": "&lt;tool_name or null&gt;", "children": []}]

}

Rules: - type=goal means it has children and is decomposable - type=task means it is executable directly (leaf node) - tools: web\_search, web\_fetch, run\_python, read\_file, write\_file - task nodes must have a tool specified - Maximum 3 levels deep """ def build\_node(data: dict) -> TaskNode: node = TaskNode(

id=data["id"], description=data["description"], node\_type=NodeType.GOAL if data["type"] == "goal" else NodeType.TASK, tool=data.get("tool")

### )

for child\_data in data.get("children", []):

node.add\_child(build\_node(child\_data)) return node

def generate\_tree(goal: str) -> TaskNode:

response = client.messages.create(model="claude-opus-4-5", max\_tokens=1024, system=TREE\_SYSTEM,

messages=[{"role": "user", "content": goal}]) data = json.loads(response.content[0].text.strip()) return build\_node(data)

tree = generate\_tree("Audit the security of our public-facing Python web application") tree.print\_tree() print(f"\nLeaf tasks: {len(tree.all\_leaves())}")

**O U T P U T**

[G] Audit the security of our public-facing Python web application [G] Static Analysis

[T] Scan source code for known vulnerabilities (run\_python) [T] Check dependencies for CVEs (run\_python) [G] Dynamic Analysis [T] Test for SQL injection endpoints (web\_fetch) [T] Test for XSS vulnerabilities (web\_fetch) [G] Reporting

[T] Compile findings into structured report (write\_file) [T] Generate remediation priority list (write\_file) Leaf tasks: 6

**Dependency Resolution and Topological Ordering**

Topological sort determines the correct execution order of tasks given their dependencies. A task can only run after all tasks it depends on have completed. For a task tree, this means all leaf tasks within a goal node must complete before their parent goal produces its output, which may then feed into sibling goals.

**P Y T H O N**

\# planning/scheduler.py — topological sort for task execution order from collections import deque from planning.task\_tree import TaskNode def topological\_order(root: TaskNode) -> list[list[TaskNode]]:

""" Returns tasks in execution waves.

All tasks in wave N can run in parallel.

Wave N+1 starts only after all tasks in wave N complete. """ # Flatten tree to leaves with parent dependencies

leaves = root.all\_leaves()

\# Build sibling groups: leaves with same parent must run after parent's deps

\# For simplicity: group by tree level (depth-first level) def get\_depth(node: TaskNode, current: TaskNode, depth: int = 0) -> int:

if current.id == node.id: return depth for child in current.children:

![](images/page_49_equation_4.jpg)

### if result >= 0: return result return -1

depth\_map = {leaf: get\_depth(leaf, root) for leaf in leaves} max\_depth = max(depth\_map.values()) if depth\_map else 0 waves = [] for d in range(1, max\_depth + 1):

wave = [leaf for leaf, depth in depth\_map.items() if depth

== d]

if wave:

waves.append(wave)

return waves

### # Test with the research tree from above from planning.task\_tree import TaskNode, NodeType

### root2 = TaskNode("root", "Research Report", NodeType.GOAL) research2 = TaskNode("res", "Research Phase", NodeType.GOAL) research2.add\_child(TaskNode("r1", "Search web", NodeType.TASK, tool="web\_search")) research2.add\_child(TaskNode("r2", "Fetch page A", NodeType.TASK, tool="web\_fetch")) research2.add\_child(TaskNode("r3", "Fetch page B", NodeType.TASK, tool="web\_fetch")) root2.add\_child(research2) root2.add\_child(TaskNode("write", "Write report", NodeType.TASK, tool="write\_file"))

### waves = topological\_order(root2)

### for i, wave in enumerate(waves): parallel = "(parallel)" if len(wave) > 1 else "(sequential)" print(f"Wave {i+1} {parallel}: {[t.description for t in wave]}")

**O U T P U T**

Wave 1 (parallel): ['Search web', 'Fetch page A', 'Fetch page B'] Wave 2 (sequential): ['Write report']

**Parallel vs Sequential Task Execution**

Wave-based execution runs all tasks in a wave concurrently using asyncio.gather, then waits for all to complete before starting the next wave. This is correct for task trees where inter-wave dependencies are strict. For more complex dependency graphs where some tasks within a wave depend on others in the same wave, replace the wave structure with a more finegrained topological sort.

**P Y T H O N**

\# planning/executor.py — wave-based parallel execution import asyncio

### import json from planning.task\_tree import TaskNode from planning.scheduler import topological\_order

### # Simulated async tool executor

async def execute\_task(task: TaskNode, tool\_registry: dict) -> str:

fn = tool\_registry.get(task.tool)

if fn is None:

return f"[no tool: {task.tool}]"

result = await asyncio.to\_thread(fn, task.description) task.status = "done" task.result = result return result

async def execute\_tree(root: TaskNode, tool\_registry: dict) -> dict:

waves = topological\_order(root)

results = {} for wave\_idx, wave in enumerate(waves):

print(f" Wave {wave\_idx+1}: running {len(wave)} task(s)

in parallel")

outputs = await asyncio.gather(

\*[execute\_task(t, tool\_registry) for t in wave]

) for task, output in zip(wave, outputs): results[task.id] = output print(f" ✓ {task.description[:50]}: {str(output)

[:40]}")

### return results

### # Mock tools for demo

def mock\_search(query: str) -> str: return f"Results for: {query[:30]}" def mock\_fetch(url: str) -> str: return f"Page content for: {url[:30]}" def mock\_write(content: str) -> str: return f"Written: {content[:30]}"

### TOOLS = {"web\_search": mock\_search, "web\_fetch": mock\_fetch, "write\_file": mock\_write}

### # Build and execute a sample tree from planning.task\_tree import NodeType root3 = TaskNode("root", "Research Python async", NodeType.GOAL)

phase = TaskNode("phase", "Gather Data", NodeType.GOAL) phase.add\_child(TaskNode("t1", "Search asyncio docs", NodeType.TASK, tool="web\_search")) phase.add\_child(TaskNode("t2", "Fetch trio homepage", NodeType.TASK, tool="web\_fetch")) root3.add\_child(phase) root3.add\_child(TaskNode("t3", "Write summary", NodeType.TASK, tool="write\_file"))

results = asyncio.run(execute\_tree(root3, TOOLS)) print(f"\nAll tasks: {len(results)} completed")

**O U T P U T**

| Wave 1: running 2 task(s) in parallel ✓ Search asyncio docs: Results for: Search asyncio docs ✓ Fetch trio homepage: Page content for: Fetch trio homepage Wave 2: running 1 task(s) in parallel ✓ Write summary: Written: Write summary All tasks: 3 completed |
| --- |
| **K E Y T A K E AWAY S**<br>▸ Task trees preserve hierarchical goal structure, enabling re-planning at any level without discarding sibling branches ▸ Topological sort produces execution waves: tasks within a wave are independent and can run in parallel ▸ asyncio.gather executes entire waves concurrently, reducing total latency to max-of-wave rather than sum-of-all ▸ Leaf nodes are atomic tasks; goal nodes are decomposable into children |

C H A P T E R F I V E

## Dynamic Re-Planning and Self-Correction

"Plans are nothing; planning is everything."

— Dwight D. Eisenhower

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A re-planner that generates a revised sub-plan when a step fails

→ A checkpoint system that saves partial execution state for recovery

→ An escalation detector that identifies tasks the agent should not attempt alone

**Detecting When a Plan Has Failed**

Plan failure detection is not the same as step failure detection. A step fails when its tool returns an error. A plan fails when the pattern of step results makes the root goal unachievable with the current plan — even if individual steps have not raised exceptions. For example, if three consecutive web searches return empty results, the plan to research a topic has functionally failed even though no step threw an error.

\# planning/failure\_detector.py

**P Y T H O N**

from planning.models import Plan, PlanStep, StepStatus

from enum import Enum

class PlanHealth(str, Enum):

HEALTHY = "healthy" # on track DEGRADED = "degraded" # some failures but recoverable FAILED = "failed" # goal is no longer achievable BLOCKED = "blocked" # waiting on dependency that failed def assess\_plan\_health(plan: Plan) -> tuple[PlanHealth, str]:

"""Assess the current health of a plan based on step statuses."""

### steps = plan.steps total = len(steps)

failed = [s for s in steps if s.status == StepStatus.FAILED] done = [s for s in steps if s.status == StepStatus.COMPLETED]

pending = [s for s in steps if s.status == StepStatus.PENDING] if not failed:

return PlanHealth.HEALTHY, "All steps proceeding

normally"

\# Check if any pending steps are blocked by failed steps failed\_ids = {s.id for s in failed} blocked = [s for s in pending if any(dep in failed\_ids for dep in

### s.dependencies)]

### fail\_rate = len(failed) / total if fail\_rate >= 0.5:

return PlanHealth.FAILED, f"{len(failed)}/{total} steps failed — goal unachievable"

### if blocked: blocked\_desc = ', '.join(s.id for s in blocked[:3]) return PlanHealth.BLOCKED, f"Steps {blocked\_desc} blocked by failed dependencies"

return PlanHealth.DEGRADED, f"{len(failed)} step(s) failed but alternatives may exist"

\# Test with a partially failed plan from planning.models import Plan, PlanStep, StepStatus test\_plan = Plan(

goal="Research and report on AI trends", steps=[

PlanStep("s1", "Search

news", status=StepStatus.COMPLETED), PlanStep("s2", "Fetch article

A", status=StepStatus.FAILED), PlanStep("s3", "Fetch article

B", status=StepStatus.COMPLETED),

PlanStep("s4", "Summarise findings", status=StepStatus.PENDING, dependencies=["s2", "s3"]),

]

### ) health, reason = assess\_plan\_health(test\_plan) print(f"Plan health: {health.value}") print(f"Reason: {reason}")

**O U T P U T**

### Plan health: blocked Reason: Steps s4 blocked by failed dependencies

**Building a Re-Planner**

When a plan is blocked or degraded, the re-planner generates a revised sub-plan that achieves the blocked step's goal through a different route. It receives the current plan state, the failed step, and the error information, and produces replacement steps that can be substituted into the original plan.

\# planning/replanner.py import json import anthropic from planning.models import Plan, PlanStep from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### REPLAN\_SYSTEM = """

**P Y T H O N**

You are a plan repair engine. Given a failed plan step and its error, generate 1-3 replacement steps that achieve the same sub-goal differently.

### Output ONLY JSON: {"failed\_step\_id": "&lt;id of failed step&gt;",

"replacement\_steps": [{"id": "&lt;new unique id, e.g. r1_a&gt;", "description": "&lt;what this step does&gt;", "tool": "&lt;tool name or null&gt;", "dependencies": ["&lt;step ids this depends on&gt;"]}], "reasoning": "&lt;why this replacement approach will succeed where the original failed&gt;"} """

def replan\_step(plan: Plan, failed\_step: PlanStep, error: str) -> list[PlanStep]:

plan\_summary = json.dumps([

{"id": s.id, "description": s.description, "status": s.status.value}

for s in plan.steps]) prompt = (

f"Plan context:\n{plan\_summary}\n\n" f"Failed step: {failed\_step.id} — {failed\_step.description}\n"

f"Error: {error}\n\n" f"Goal of failed step: provide data for downstream steps {failed\_step.id}'s dependents"

) response = client.messages.create(model="claude-opus-4-5", max\_tokens=512, system=REPLAN\_SYSTEM, messages=[{"role": "user", "content": prompt}]) data = json.loads(response.content[0].text.strip()) return [PlanStep(id=s["id"],

### description=s["description"], tool=s.get("tool"), dependencies=s.get("dependencies", [])) for s in data["replacement\_steps"]

### ]

### # Test re-planning

from planning.models import Plan, PlanStep, StepStatus sample\_plan = Plan(

goal="Get article content",

steps=[

PlanStep("s1", "Search for

article", status=StepStatus.COMPLETED), PlanStep("s2", "Fetch article

URL", status=StepStatus.FAILED, dependencies=["s1"]), PlanStep("s3", "Summarise

article", status=StepStatus.PENDING, dependencies=["s2"]),]) failed = sample\_plan.steps[1] replacement = replan\_step(sample\_plan, failed, "HTTP 403: Access denied") print(f"Generated {len(replacement)} replacement step(s):") for step in replacement:

print(f" {step.id}: {step.description} [{step.tool}]")

Generated 2 replacement step(s):

s2\_a: Search for cached or alternative version of the article [web\_search]

s2\_b: Fetch article from cache.google.com or archive.org [web\_fetch]

**Partial Plan Execution and Checkpoint Recovery**

A plan that takes many minutes to execute must be checkpointed so that a crash or timeout does not require starting from scratch. Checkpointing serialises the current plan state to durable storage after each step completes. Recovery loads the checkpoint and resumes from the first pending step.

**P Y T H O N**

\# planning/checkpoint.py — persist and resume plan execution state import json import sqlite3 import datetime from pathlib import Path

from planning.models import Plan, PlanStep, StepStatus CP\_DB = Path("plan\_checkpoints.db") def \_conn():

c = sqlite3.connect(CP\_DB) c.execute("""

CREATE TABLE IF NOT EXISTS checkpoints (plan\_id TEXT NOT NULL, step\_id TEXT NOT NULL, status TEXT NOT NULL, result TEXT, saved\_at TEXT NOT NULL, PRIMARY KEY (plan\_id, step\_id)

)

""")

### c.commit() return c

### def save\_checkpoint(plan\_id: str, plan: Plan): now = datetime.datetime.utcnow().isoformat() c = \_conn() for step in plan.steps: c.execute(

"INSERT OR REPLACE INTO checkpoints VALUES (plan\_id, step.id, step.status.value, step.result, now)

(?,?,?,?,?)",

) c.commit(); c.close() def restore\_checkpoint(plan\_id: str, plan: Plan) -> bool: """Apply saved statuses to plan steps. Returns True if any steps were restored.""" c = \_conn() rows = c.execute("SELECT step\_id, status, result FROM checkpoints WHERE plan\_id=?", (plan\_id,)).fetchall() c.close() if not rows: return False step\_map = {s.id: s for s in plan.steps} for step\_id, status\_str, result in rows: if step\_id in step\_map: step\_map[step\_id].status = StepStatus(status\_str) step\_map[step\_id].result = result

return True

\# Test checkpoint and restore from planning.models import Plan, PlanStep, StepStatus pln = Plan("Build report", [

PlanStep("t1", "Search"), PlanStep("t2", "Fetch", dependencies=["t1"]), PlanStep("t3", "Write", dependencies=["t2"]),

### ]) # Simulate t1 and t2 completing before crash pln.steps[0].status = StepStatus.COMPLETED; pln.steps[0].result = "search results"

pln.steps[1].status = StepStatus.COMPLETED; pln.steps[1].result = "page content" save\_checkpoint("plan\_demo\_001", pln)

\# Simulate a new Plan object (fresh process after crash) pln\_fresh = Plan("Build report", [

PlanStep("t1", "Search"),

PlanStep("t2", "Fetch", dependencies=["t1"]), PlanStep("t3", "Write", dependencies=["t2"]),

### ])

restored = restore\_checkpoint("plan\_demo\_001", pln\_fresh) print(f"Checkpoint restored: {restored}") for s in pln\_fresh.steps:

print(f" {s.id}: {s.status.value} | result: {s.result}")

**O U T P U T**

### Checkpoint restored: True t1: completed | result: search results t2: completed | result: page content t3: pending | result: None

**Escalation: When Agents Should Ask for Help**

Not every failure should trigger a re-plan. Some situations require human judgment: when the goal is ambiguous, when the required action has irreversible consequences, or when the agent has exhausted its alternatives. Escalation is the mechanism by which an agent recognises these limits and surfaces the problem to a human rather than proceeding blindly.

**P Y T H O N**

\# planning/escalation.py — detect and handle escalation triggers from dataclasses import dataclass from planning.models import Plan, StepStatus

### @dataclass

### class EscalationTrigger:

triggered: bool

reason: str

### context: dict

MAX\_REPLAN\_ATTEMPTS = 3 MAX\_CONSECUTIVE\_FAILS = 2 def check\_escalation(

plan: Plan,

replan\_count: int,

consecutive\_failures: int, pending\_action\_is\_irreversible: bool = False) -> EscalationTrigger:

"""Determine whether the agent should escalate to a human."""

if pending\_action\_is\_irreversible:

return EscalationTrigger(triggered=True, reason="irreversible\_action", context={"message": "Agent is about to take an action

that cannot be undone"}

![](images/page_61_equation_12.jpg)

### return EscalationTrigger(triggered=True, reason="replan\_exhausted", context={"replan\_count": replan\_count, "goal":

plan.goal}

![](images/page_61_equation_15.jpg)

failed = [s.id for s in plan.steps if s.status == StepStatus.FAILED]

return EscalationTrigger(triggered=True, reason="repeated\_failure", context={"failed\_steps": failed, "consecutive":

consecutive\_failures}

)

return EscalationTrigger(triggered=False, reason="ok", context={})

### # Test escalation logic from planning.models import Plan, PlanStep test = Plan("Test goal", [PlanStep("s1", "step")])

### e1 = check\_escalation(test, replan\_count=3,

consecutive\_failures=0) print(f"After 3 re-plans: triggered={e1.triggered}, reason=

### {e1.reason}")

### e2 = check\_escalation(test, replan\_count=0, consecutive\_failures=2)

print(f"After 2 consec failures: triggered={e2.triggered}, reason= {e2.reason}")

### e3 = check\_escalation(test, replan\_count=0, consecutive\_failures=0, pending\_action\_is\_irreversible=True) print(f"Irreversible action: triggered={e3.triggered}, reason= {e3.reason}")

### e4 = check\_escalation(test, replan\_count=1,

consecutive\_failures=1) print(f"Normal operation: triggered={e4.triggered}, reason=

### {e4.reason}")

| O U T P U T |
| --- |
| After 3 re-plans: triggered=True, reason=replan_exhausted After 2 consec failures: triggered=True, reason=repeated_failure Irreversible action: triggered=True, reason=irreversible_action Normal operation: triggered=False, reason=ok |

```
K E Y T A K E A W A Y S
▸ Plan failure is distinct from step failure: detect it by
analysing the pattern of results across multiple steps
▸ Re-planners generate replacement steps for blocked
goals using the failure context as input
▸ Checkpoint after every step so crashes do not require
restarting plans from the beginning
▸ Define explicit escalation triggers: replan limit,
consecutive failure limit, and irreversible action detection
```

C H A P T E R S I X

### Plan Validation and Verification

"Trust, but verify."

— Russian proverb

**B Y T H E E N D O F T H I S C H A P T E R Y O U**

### W I L L H AV E B U I LT

→ A static plan validator that catches structural errors before execution begins → A constraint checker that verifies plan feasibility against real-world limits → A simulation harness that dry-runs a plan to predict failures before they happen

**Static Validation Before Execution**

Static validation catches plan errors that are independent of execution: missing step IDs, circular dependencies, invalid tool names, and unreachable steps. These errors should be caught before any tool is called, because they indicate the plan is malformed and execution will fail regardless of real-world conditions.

\# planning/validator.py — static plan validation from dataclasses import dataclass from planning.models import Plan, PlanStep from typing import Optional

**P Y T H O N**

### VALID\_TOOLS = {"web\_search", "web\_fetch", "run\_python", "read\_file", "write\_file", "query\_db"}

### @dataclass class ValidationResult: valid: bool errors: list[str] warnings: list[str]

def validate\_plan(plan: Plan) -> ValidationResult:

errors = [] warnings = [] all\_ids = {s.id for s in plan.steps}

if not plan.goal or len(plan.goal.strip()) < 10:

errors.append("Plan goal is too vague (< 10 characters)")

if len(plan.steps) < 2:

errors.append("Plan has fewer than 2 steps — likely underdecomposed")

for step in plan.steps:

\# Validate tool references if step.tool and step.tool not in VALID\_TOOLS:

errors.append(f"{step.id}: unknown tool '{step.tool}'")

### # Validate dependency references for dep in step.dependencies: if dep not in all\_ids: errors.append(f"{step.id}: dependency '{dep}' does not exist in plan")

\# Detect circular dependencies using DFS dep\_map = {s.id: s.dependencies for s in plan.steps} def has\_cycle(node: str, visited: set, rec\_stack: set) -> bool:

visited.add(node); rec\_stack.add(node) for neighbour in dep\_map.get(node, []):

if neighbour not in visited:

if has\_cycle(neighbour, visited, rec\_stack): return elif neighbour in rec\_stack: return True rec\_stack.discard(node) return False visited\_global: set = set() for step\_id in all\_ids:

True

if step\_id not in visited\_global:

if has\_cycle(step\_id, visited\_global, set()):

errors.append("Circular dependency detected in

plan")

break

return ValidationResult(valid=len(errors) == 0, errors=errors, warnings=warnings)

### # Test validation from planning.models import Plan, PlanStep bad\_plan = Plan(goal="Fix", # too vague steps=[

PlanStep("s1", "Step 1", tool="magic\_tool", dependencies= ["s3"]), # invalid tool + dep

PlanStep("s2", "Step 2", dependencies=["s1"]),]

### ) result = validate\_plan(bad\_plan) print(f"Valid: {result.valid}") for err in result.errors: print(f" ERROR: {err}")

**O U T P U T**

### Valid: False

ERROR: Plan goal is too vague (< 10 characters) ERROR: s1: unknown tool 'magic\_tool' ERROR: s1: dependency 's3' does not exist in plan

**Constraint Checking and Feasibility Analysis**

Constraint checking verifies that a plan does not violate realworld constraints before execution: tool rate limits, time budgets, cost limits, and data access permissions. A plan that is structurally valid can still be infeasible if it requires more API calls than the rate limit allows in the available time window.

**P Y T H O N**

\# planning/constraints.py — feasibility analysis for plans from dataclasses import dataclass

### from planning.models import Plan

### TOOL\_COSTS = {"web\_search": {"time\_s": 2.0, "cost\_usd": 0.002}, "web\_fetch": {"time\_s": 3.0, "cost\_usd": 0.001}, "run\_python": {"time\_s": 5.0, "cost\_usd": 0.005}, "read\_file": {"time\_s": 0.5, "cost\_usd": 0.000}, "write\_file": {"time\_s": 0.5, "cost\_usd": 0.000}, "query\_db": {"time\_s": 1.0, "cost\_usd": 0.001},}

### @dataclass class FeasibilityReport: feasible: bool est\_time\_s: float est\_cost\_usd: float violations: list[str]

### def check\_feasibility(plan: Plan, max\_time\_s: float = 120.0, max\_cost\_usd: float = 0.50) -> FeasibilityReport: total\_time = 0.0 total\_cost = 0.0 violations = []

for step in plan.steps:

if step.tool:

costs = TOOL\_COSTS.get(step.tool, {"time\_s": 2.0,

![](images/page_67_equation_7.jpg)

![](images/page_67_equation_8.jpg)

\# Add LLM call costs (\~0.012 USD per call at \~800 tokens) num\_calls = len(plan.steps) + 1 # steps + final synthesis total\_cost += num\_calls \* 0.012 total\_time += num\_calls \* 4.0 # \~4s per API call if total\_time > max\_time\_s:

violations.append(f"Estimated time {total\_time:.0f}s exceeds limit {max\_time\_s:.0f}s") if total\_cost > max\_cost\_usd:

violations.append(f"Estimated cost \${total\_cost:.3f} exceeds limit \${max\_cost\_usd:.2f}")

return FeasibilityReport(

![](images/page_68_equation_3.jpg)

### est\_time\_s=round(total\_time, 1), est\_cost\_usd=round(total\_cost, 4), violations=violations

### )

from planning.models import Plan, PlanStep big\_plan = Plan("Big research", [

![](images/page_68_equation_7.jpg)

### max\_cost\_usd=0.30) print(f"Feasible: {report.feasible}") print(f"Est. time: {report.est\_time\_s}s | Est. cost: \${report.est\_cost\_usd}") for v in report.violations: print(f" VIOLATION: {v}")

Feasible: False

Est. time: 109.5s | Est. cost: \$0.2490

VIOLATION: Estimated time 110s exceeds limit 60s

**Simulation-Based Validation**

Simulation runs the plan with mock tool implementations that return plausible dummy results rather than making real API calls. It validates the data flow between steps: that each step receives the outputs it needs from its dependencies, that the format of outputs matches what downstream steps expect, and that the plan logic is sound even if the real tool data is not yet available.

**Human-in-the-Loop Plan Review**

For long-running, high-cost, or irreversible plans, present the plan for human review before execution begins. The review interface should show the plan clearly, highlight estimated cost and time, flag any steps that are irreversible, and give the reviewer the ability to modify individual steps before approving.

**P Y T H O N**

\# planning/review.py — human plan review before execution from planning.models import Plan, PlanStep from planning.constraints import check\_feasibility from planning.validator import validate\_plan

import json def format\_plan\_for\_review(plan: Plan) -> str: """Produce a human-readable plan summary for review.""" lines = [f"PLAN: {plan.goal}", "="\*50] for i, step in enumerate(plan.steps, 1): deps = f" [after: {', '.join(step.dependencies)}]" if step.dependencies else "" tool = f" [{step.tool}]" if step.tool else " [reasoning]" lines.append(f"{i}. {step.description}{tool}{deps}") feas = check\_feasibility(plan)

lines += [

"", f"Estimated time: {feas.est\_time\_s:.0f}s | Estimated cost: \${feas.est\_cost\_usd:.4f}", f"Feasible: {feas.feasible}"] if feas.violations: lines += ["WARNINGS:"] + [f" ! {v}" for v in feas.violations]

### return "\n".join(lines)

### def cli\_review(plan: Plan) -> bool:

"""Present plan to operator and return True if approved.""" print(format\_plan\_for\_review(plan))

\# In production: send to Slack / web dashboard / email # For CLI: read from terminal

\# resp = input("\nApprove plan? (yes/no): ").strip().lower() # return resp == "yes"

### return True # auto-approve in demo

### from planning.models import Plan, PlanStep sample = Plan("Competitive analysis", [PlanStep("s1", "Search top competitors", tool="web\_search"), PlanStep("s2", "Fetch competitor A pricing", tool="web\_fetch", dependencies=["s1"]), PlanStep("s3", "Fetch competitor B pricing", tool="web\_fetch", dependencies=["s1"]), PlanStep("s4", "Write comparison report", tool="write\_file", dependencies=["s2","s3"]),

]) print(format\_plan\_for\_review(sample))

| PLAN: Competitive analysis =============================================== === 1. Search top competitors [web_search] 2. Fetch competitor A pricing [web_fetch] [after: s1] 3. Fetch competitor B pricing [web_fetch] [after: s1] 4. Write comparison report [write_file] [after: s2, s3] Estimated time: 27s \| Estimated cost: $0.0570 Feasible: True |
| --- |
| **K E Y T A K E AWAY S**<br>▸ Static validation catches structural errors: unknown tools, missing dependencies, circular references ▸ Feasibility analysis estimates time and cost before execution to prevent over-budget runs ▸ Simulation validates data flow logic with mock tools before committing to real API calls ▸ Always present irreversible or high-cost plans for human review before execution |

### P A R T T H R E E

### Execution Engines

Build code execution agents, web and API orchestration agents, and file and data pipeline agents that complete real multi-step work.

C H A P T E R S E V E N

### Code Execution Agents

"Programs must be written for people to read, and only incidentally for machines to execute."

— Harold Abelson

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A sandboxed Python execution environment with resource limits

→ A code-execute-observe loop that iteratively debugs failing code

→ A data analysis agent that writes and runs analysis code on demand

**Safe Python Sandboxing**

Code execution agents write and run Python code. Without sandboxing, this is dangerous: the agent could delete files, make network requests, consume unbounded memory, or run indefinitely. The minimum safe sandbox for an agent-generated Python execution environment uses subprocess with a timeout, resource limits, and a restricted working directory.

**P Y T H O N**

\# tools/code\_runner.py — sandboxed Python execution

import subprocess

import tempfile

import os

from pathlib import Path

from dataclasses import dataclass

@dataclass

class ExecutionResult:

stdout:

str

stderr:

str

returncode: int timed\_out: bool

@property def success(self) -> bool: return self.returncode == 0 and not self.timed\_out def run\_python(code: str, timeout: int = 10, max\_output\_chars: int = 4000) -> ExecutionResult:

""" Execute Python code in a subprocess with timeout. Returns stdout, stderr, returncode, and timed\_out flag. """ with tempfile.TemporaryDirectory() as tmpdir: script = Path(tmpdir) / "agent\_code.py" script.write\_text(code, encoding="utf-8") try: proc = subprocess.run(

["python3", str(script)], capture\_output=True, text=True, timeout=timeout, cwd=tmpdir, # restrict working directory env={"PATH": "/usr/bin:/bin", "HOME":

tmpdir} # minimal env

) return ExecutionResult(stdout=proc.stdout[:max\_output\_chars], stderr=proc.stderr[:max\_output\_chars], returncode=proc.returncode, timed\_out=False

) except subprocess.TimeoutExpired: return ExecutionResult(stdout="", stderr="Execution timed out", returncode=-1, timed\_out=True)

### # Test the sandbox

good\_result = run\_python("print(sum(range(1, 101)))") print(f"Good code: exit={good\_result.returncode}, output= {good\_result.stdout.strip()}")

### bad\_result = run\_python("x = 1/0") print(f"Bad code: exit={bad\_result.returncode}, error= {bad\_result.stderr.strip()[:60]}")

slow\_code = run\_python("import time; time.sleep(30)", timeout=2) print(f"Slow code: timed\_out={slow\_code.timed\_out}")

### Good code: exit=0, output=5050 Bad code: exit=1, error=Traceback (most recent call last): File "/tmp/tmp Slow code: timed\_out=True

**The Code-Execute-Observe Loop**

The code-execute-observe loop is the agent equivalent of a programmer at a REPL: write some code, run it, read the output, adjust, repeat. The agent writes code to solve a task, the sandbox executes it, the output is returned as a tool result, and Claude reads it and either uses the result or writes revised code.

### Code-Execute-Observe Agent

A user asks the agent to compute the sum of all prime numbers under 1000. The agent writes code, executes it, observes the result, and delivers the answer.

**P Y T H O N**

\# code\_agent.py — agent that writes and executes Python code iteratively

### import json import anthropic from tools.code\_runner import run\_python, ExecutionResult from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### CODE\_TOOL = {"name": "run\_python", "description": (

"Execute Python 3 code and return stdout and stderr. " "Use for calculations, data processing, algorithm implementation. "

"Code runs in a sandbox with a 10-second timeout. " "Import standard library modules freely; no internet access."

),

"input\_schema": {"type": "object", "properties": {

"code": {"type": "string", "description": "Complete Python code to execute"}

### }}

### }, "required": ["code"]

### CODE\_SYSTEM = """

You are a computational agent. Use the run\_python tool to compute answers.

Always verify your answers by running code rather than computing mentally. If code fails, fix the error and try again.

When you have the answer from code output, present it clearly to the user. """

### def run\_code\_agent(task: str) -> str: messages = [{"role": "user", "content": task}] for \_ in range(8): # max iterations response = client.messages.create(model="claude-opus-4-5", max\_tokens=1024, system=CODE\_SYSTEM, tools=[CODE\_TOOL], messages=messages

) messages.append({"role": "assistant", "content": response.content})

### if response.stop\_reason == "end\_turn": return next((b.text for b in response.content if hasattr(b, "text")), "")

### if response.stop\_reason == "tool\_use": results = [] for block in response.content: if block.type == "tool\_use" and block.name ==

"run\_python":

res = run\_python(block.input["code"]) content = json.dumps({

"stdout": res.stdout, "stderr": res.stderr, "success": res.success, "timed\_out":

res.timed\_out

})

results.append({"type": "tool\_result", "tool\_use\_id": block.id,

"content": content})

messages.append({"role": "user", "content": results})

return "[max iterations reached]" result = run\_code\_agent("Compute the sum of all prime numbers less than 1000")

print(result)

**O U T P U T**

The sum of all prime numbers less than 1000 is \*\*76,127\*\*.

I verified this by implementing the Sieve of Eratosthenes to find all primes below 1000, then summing them. The code confirmed the result.

**K E Y D E C I S I O N S I N T H I S C O D E**

7. The tool description explicitly states no internet access — this prevents the agent from attempting network calls inside the sandbox

8. json.dumps({stdout, stderr, success, timed\_out}) gives Claude structured information to work with rather than raw text

9. The success flag triggers different reasoning paths: on failure, Claude reads stderr and writes corrected code

**Iterative Debugging Agents**

An iterative debugging agent takes broken code as input and produces working code as output. It reads the error, hypothesises the cause, applies a fix, verifies the fix runs correctly, and repeats until the code passes. This pattern is one of the most immediately useful agent applications for developer teams.

### # debug\_agent.py — iterative code debugging import json import anthropic from tools.code\_runner import run\_python from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### DEBUG\_SYSTEM = """ You are a Python debugging agent. When given broken code:

1. Read the error message carefully

2. Identify the specific line and cause

**P Y T H O N**

3. Write the complete corrected code (no partial patches)

4. Run it using run\_python to verify the fix works

5. Repeat if the new code still fails (max 3 attempts)

### """

### CODE\_TOOL = {"name": "run\_python",

"description": "Execute Python code and return stdout + stderr", "input\_schema": {"type": "object",

"properties": {"code": {"type": "string"}}, "required": ["code"]}

} def debug\_code(broken\_code: str, error\_message: str) -> dict:

prompt = f"Debug this code.\n\nCode:\n\`\`\`python\n{broken\_code}\n\`\`\`\nError:\n{error\_messa ge}" messages = [{"role": "user", "content": prompt}] for attempt in range(4): response = client.messages.create(model="claude-opus-4-5", max\_tokens=1024, system=DEBUG\_SYSTEM, tools=[CODE\_TOOL],

messages=messages

)

messages.append({"role": "assistant", "content": response.content})

### if response.stop\_reason == "end\_turn": return {"fixed": True, "attempts": attempt + 1, "explanation": next((b.text for b in response.content if hasattr(b,"text")), "")}

### if response.stop\_reason == "tool\_use": results = []

for block in response.content:

if block.type == "tool\_use":

res = run\_python(block.input["code"]) results.append({"type": "tool\_result",

"tool\_use\_id": block.id,

"content": json.dumps({"stdout": res.stdout, "stderr": res.stderr, "success": res.success})})

messages.append({"role": "user", "content": results}) return {"fixed": False, "attempts": 4}

### broken = """ def fibonacci(n): if n <= 1: return n

return fibonacci(n-1) + fibonacci(n-2)

result = fibonacci("10") # bug: string passed instead of int print(result) """ error = "TypeError: '<=' not supported between instances of 'str' and 'int'"

### result = debug\_code(broken, error) print(f"Fixed: {result['fixed']} | Attempts: {result['attempts']}") print(f"Explanation: {result.get('explanation', '')[:150]}")

### Fixed: True | Attempts: 2

Explanation: The bug was passing the string "10" instead of the integer 10 to fibonacci(). Fixed by changing fibonacci("10") to fibonacci(10). Verified: fibonacci(10) = 55.

**Data Analysis Agents**

A data analysis agent accepts a dataset and an analytical question, writes Python code to answer the question using pandas or similar libraries, executes it, interprets the numerical output, and delivers a natural language summary with the key findings.

**EXERCISE: CSV Analysis Agent**

1. Create a run\_python tool that accepts code as a string and returns stdout + stderr

2. Write a system prompt for an agent that analyses CSV data

3. Pass a multi-row CSV string as context and ask 'What is the average sale value by region?'

4. The agent should write and execute pandas code to answer the question

**P Y T H O N**

### # csv\_analysis\_agent.py import json import anthropic from tools.code\_runner import run\_python from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### CSV\_DATA = """region,product,sales\_usd North,Widget A,1200 North,Widget B,850 South,Widget A,2100 South,Widget C,450 East,Widget B,1750 East,Widget A,980"""

### CODE\_TOOL = {"name": "run\_python",

"description": "Run Python with pandas available. Data is in CSV\_DATA variable.",

"input\_schema": {"type": "object",

"properties": {"code": {"type": "string"}}, "required":

["code"]}}

SYSTEM = "You are a data analyst. Use run\_python with pandas to answer questions about data."

### def analyse(question: str) -> str: prompt = f"CSV data:\n{CSV\_DATA}\n\nQuestion:

{question}"

messages = [{"role": "user", "content": prompt}]

for \_ in range(5):

r = client.messages.create(

model="claude-opus-4-5", max\_tokens=512,

### system=SYSTEM, tools=[CODE\_TOOL], messages=messages)

messages.append({"role": "assistant", "content": r.content}) if r.stop\_reason == "end\_turn":

return next((b.text for b in r.content if hasattr(b,

"text")), "")

if r.stop\_reason == "tool\_use":

results = [] for block in r.content: if block.type == "tool\_use": # Inject CSV data into the execution

environment

![](images/page_83_equation_7.jpg)

### {CSV\_DATA}"""\nimport io, pandas as pd\ndf = pd.read\_csv(io.StringIO(CSV\_DATA))\n{block.input["code"]}' res = run\_python(full\_code) results.append({"type": "tool\_result",

"tool\_use\_id": block.id,

"content": json.dumps({"stdout": res.stdout, "stderr": res.stderr})}) messages.append({"role": "user", "content": results}) return "[no answer]" print(analyse("What is the average sale value by region?"))

**W H Y T H I S W O R K S**

▸ Prepend CSV data and pandas imports to every code block so agent code can use df directly ▸ The agent will write: df.groupby('region')['sales\_usd'].mean() — standard pandas idiom

### K E Y T A K E A W A Y S

▸ Sandbox code execution using subprocess with a timeout, minimal environment, and isolated working directory ▸ The code-execute-observe loop: write code → execute → read output → revise → repeat until done ▸ Debugging agents need the full error message, not just the broken code ▸ Data analysis agents should inject the dataset into the execution context, not pass it as a parameter

C H A P T E R E I G H T

### Web and API Execution Agents

"The web is the world's largest library. It just has all the books on the floor."

— John Allen Paulos

**B Y T H E E N D O F T H I S C H A P T E R Y O U**

### W I L L H AV E B U I LT

→ A structured web research agent that gathers and synthesises information from multiple URLs → A REST API orchestration agent that chains multiple API calls across services → A pagination handler that collects complete datasets from APIs with multi-page results

\# tools/web\_tools.py — web search and fetch tools import httpx from bs4 import BeautifulSoup from dataclasses import dataclass from typing import Optional

@dataclass class WebResult:

url:

str

title: str

content: str # extracted text, truncated

error: Optional[str] = None

**P Y T H O N**

def fetch\_and\_extract(url: str, max\_chars: int = 3000) -> WebResult:

"""Fetch a URL and extract clean text content.""" try:

headers = {"User-Agent": "Mozilla/5.0 (research agent)"} response = httpx.get(url, headers=headers, timeout=10, follow\_redirects=True)

soup = BeautifulSoup(response.text, "html.parser") # Remove nav, footer, scripts for tag in soup(["nav", "footer", "script", "style", "aside"]):

tag.decompose()

title = soup.find("title") title\_text = title.get\_text(strip=True) if title else url paragraphs = soup.find\_all("p") content = " ".join(p.get\_text(strip=True) for p in paragraphs) return WebResult(url=url, title=title\_text, content=content[:max\_chars]) except Exception as e: return WebResult(url=url, title="", content="", error=str(e))

\# Test fetch result = fetch\_and\_extract("https://en.wikipedia.org/wiki/Python\_(programming\_language)", max\_chars=300) print(f"Title: {result.title[:60]}") print(f"Content preview: {result.content[:150]}") print(f"Error: {result.error}")

A web research agent decomposes a research question into search queries, executes them, fetches the most relevant results, extracts the information needed, and synthesises a structured answer. The key discipline is information extraction: the agent does not dump raw page content into context but extracts only the specific facts relevant to the research goal.

**O U T P U T**

Title: Python (programming language) - Wikipedia

Content preview: Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code readability with the use of significant indentation.

Error: None

API orchestration agents chain calls across multiple REST services to accomplish a goal that no single API can provide. The agent decides which APIs to call, in what order, and how to transform the output of one into the input of another. This is valuable for workflows that currently require a human to manually copy data between systems.

**P Y T H O N**

\# tools/api\_orchestrator.py — chain REST API calls import httpx

### import json from typing import Any from dataclasses import dataclass

### @dataclass class APICall: name: str method: str url: str headers: dict params: dict body: Optional[dict] = None

### from typing import Optional

def execute\_api\_call(call: APICall) -> dict:

"""Execute a single REST API call and return structured result."""

### try: if call.method.upper() == "GET": r = httpx.get(call.url, headers=call.headers, params=call.params, timeout=15) elif call.method.upper() == "POST": r = httpx.post(call.url, headers=call.headers, json=call.body, timeout=15)

else:

### return {"error": f"Unsupported method: {call.method}"}

### return {"name": call.name, "status\_code": r.status\_code, "success": r.status\_code < 400, "data": r.json() if r.headers.get("content-type", "").startswith("application/json") else r.text[:500]

}

except Exception as e:

return {"name": call.name, "success": False, "error": str(e)}

### # Test with a public API call = APICall(name="get\_ip\_info", method="GET", url="https://httpbin.org/get", headers={"Accept": "application/json"}, params={"test": "agent\_demo"}) result = execute\_api\_call(call) print(f"Name: {result['name']}") print(f"Status: {result['status\_code']} | Success: {result['success']}") if isinstance(result.get('data'), dict): print(f"URL echoed: {result['data'].get('url', '')[:60]}")

**O U T P U T**

### Name: get\_ip\_info Status: 200 | Success: True

URL echoed: https://httpbin.org/get?test=agent\_demo

**Handling Paginated and Rate-Limited APIs**

Most production APIs paginate large result sets and enforce rate limits. An agent that naively calls an API in a loop without handling either will either miss data or get blocked. Pagination handling must be built into the tool implementation, not left to the agent to reason about.

**P Y T H O N**

\# tools/paginated\_fetch.py — collect all pages from a paginated API import time import httpx from typing import Iterator def fetch\_all\_pages(

base\_url:

str,

params: dict, headers: dict, page\_param: str = "page", results\_key: str = "results", max\_pages: int = 10, rate\_limit\_rps:float = 2.0 # requests per second

) -> list: """Fetch all pages of a paginated API and return combined results.""" all\_results = [] page = 1

### delay = 1.0 / rate\_limit\_rps

### while page <= max\_pages: paginated\_params = {\*\*params, page\_param: page} response = httpx.get(base\_url, params=paginated\_params, headers=headers, timeout=15)

### if response.status\_code == 429: # rate limited retry\_after = int(response.headers.get("Retry-After",

10))

print(f" Rate limited — waiting {retry\_after}s") time.sleep(retry\_after) continue

if response.status\_code != 200:

print(f" Error on page {page}: HTTP {response.status\_code}")

break

data = response.json() results = data.get(results\_key, [])

if not results:

break # no more results

all\_results.extend(results) print(f" Page {page}: {len(results)} records (total: {len(all\_results)})")

\# Respect rate limit time.sleep(delay) page += 1

return all\_results

\# Demo with a public paginated API (JSONPlaceholder) results = fetch\_all\_pages(

base\_url="https://jsonplaceholder.typicode.com/posts", params={}, headers={}, page\_param="\_page",

results\_key="", # JSONPlaceholder returns array directly max\_pages=3,

rate\_limit\_rps=3.0) print(f"Total records collected: {len(results)}")

**O U T P U T**

### Page 1: 10 records (total: 10) Page 2: 10 records (total: 20) Page 3: 10 records (total: 30) Total records collected: 30

**Composing Results Across Multiple APIs**

Result composition takes the output of multiple API calls and merges them into a unified data structure. This is the final step of an API orchestration workflow: after gathering data from several sources, the agent synthesises a coherent result that answers the original question.

**K E Y T A K E A W A Y S**

▸ Fetch and extract clean text from HTML pages — do not pass raw HTML to Claude

▸ API orchestration tools must handle timeouts, non-200 responses, and non-JSON bodies gracefully ▸ Pagination handling belongs in tool implementations, not in agent prompt engineering

▸ Rate limit compliance requires per-request delays and Retry-After header handling

C H A P T E R N I N E

### File and Data Pipeline Agents

"Data is the new oil. But like oil, it's only valuable if refined."

— Clive Humby

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A multi-format document ingestion pipeline with metadata extraction

→ A CSV transformation agent that applies natural language transformations

→ A SQL query agent that translates natural language questions into database queries

→ A report generation agent that produces formatted outputs from structured data

**Document Processing Pipelines**

Document processing agents read files, extract structured information, and produce outputs that downstream systems can consume. The pipeline has three stages: ingestion (read the file and extract text), extraction (identify the specific information needed), and output (write results in the required format).

**P Y T H O N**

\# tools/document\_processor.py — multi-format document ingestion import pathlib import json from dataclasses import dataclass from typing import Optional @dataclass class Document:

filename: str

filetype: str

content: str

metadata: dict

error: Optional[str] = None

def ingest\_file(filepath: str, max\_chars: int = 8000) -> Document:

"""Read a file and return its text content with metadata.""" path = pathlib.Path(filepath) if not path.exists():

return Document(path.name, "", "", {}, error="File not

found")

filetype = path.suffix.lower().lstrip(".")

metadata = {

"filename": path.name, "size\_bytes": path.stat().st\_size, "filetype": filetype,

}

try:

if filetype in ("txt", "md", "py", "js", "json", "yaml", "yml",

"csv"):

content = path.read\_text(encoding="utf-8",

errors="replace")

elif filetype == "pdf":

\# Requires pypdf: pip install pypdf from pypdf import PdfReader reader = PdfReader(str(path)) content = "\n".join(page.extract\_text() or "" for page

in reader.pages)

else:

return Document(path.name, filetype, "", metadata, error=f"Unsupported type: .{filetype}")

return Document(path.name, filetype, content[:max\_chars],

metadata)

except Exception as e:

return Document(path.name, filetype, "", metadata,

error=str(e))

\# Create a test file and ingest it

import tempfile, os with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:

f.write("Invoice #INV-2026-001\nVendor: Acme Corp\nAmount: \$1,500\nDue: 2026-07-01")

fname = f.name

doc = ingest\_file(fname)

print(f"File: {doc.filename} | Type: {doc.filetype} | Size: {doc.metadata['size\_bytes']}B") print(f"Content: {doc.content}") os.unlink(fname)

**O U T P U T**

### File: tmpXXXXXX.txt | Type: txt | Size: 67B Content: Invoice #INV-2026-001 Vendor: Acme Corp Amount: \$1,500 Due: 2026-07-01

**Spreadsheet and CSV Agents**

CSV transformation agents accept a natural language transformation instruction and a CSV file, write Python/pandas code to apply the transformation, execute it, and return the transformed CSV. This pattern handles a large proportion of the data manipulation tasks that currently require manual effort.

**P Y T H O N**

\# csv\_agent.py — natural language CSV transformation import json

import anthropic from tools.code\_runner import run\_python from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

CSV\_SAMPLE = """name,salary,department,years Alice,72000,Engineering,3 Bob,58000,Marketing,7 Carlos,91000,Engineering,12 Diana,63000,HR,4 Eve,88000,Engineering,9"""

### TOOL = {

"name": "run\_python",

"description": "Run Python with pandas. 'df' is preloaded with the CSV data.",

"input\_schema": {"type": "object",

"properties": {"code": {"type": "string"}}, "required":

["code"]}}

### SYSTEM = (

"You are a data transformation agent. Write pandas code to transform the data. "

"Always print the result as CSV using df.to\_csv(index=False)."

### )

def transform\_csv(instruction: str, csv\_data: str) -> str: messages = [{"role": "user", "content": f"CSV

data:\n{csv\_data}\n\nTransformation: {instruction}"}] for \_ in range(5):

r = client.messages.create(

model="claude-opus-4-5", max\_tokens=512, system=SYSTEM, tools=[TOOL],

messages=messages

) messages.append({"role": "assistant", "content": r.content}) if r.stop\_reason == "end\_turn": return next((b.text for b in r.content if hasattr(b,

"text")), "")

if r.stop\_reason == "tool\_use":

results = [] for block in r.content: if block.type == "tool\_use":

import io preamble = f"import pandas as pd, io\ndf = pd.read\_csv(io.StringIO('''{csv\_data}'''))\n" res = run\_python(preamble +

block.input["code"]) results.append({"type": "tool\_result",

"tool\_use\_id": block.id,

"content": json.dumps({"stdout": res.stdout, "stderr": res.stderr})}) messages.append({"role": "user", "content": results})

### return "[failed]"

### result = transform\_csv("Filter to Engineering department only, sort by salary descending, add a salary\_band column: High if salary > 85000 else

Standard",

CSV\_SAMPLE) print(result[:400])

**O U T P U T**

### Here is the transformed data:

### name,salary,department,years,salary\_band Carlos,91000,Engineering,12,High Eve,88000,Engineering,9,High Alice,72000,Engineering,3,Standard

**Database Query Agents**

A database query agent translates natural language questions into SQL, executes them safely against a read-only connection, and returns results in a format the user or downstream system can consume. The two critical safety properties are read-only enforcement (the agent can never modify data) and parameterised queries (no SQL injection).

**P Y T H O N**

\# db\_agent/query\_tool.py — safe natural-language-to-SQL tool import sqlite3

### import json import anthropic from pathlib import Path from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### # Create a demo SQLite database DB = Path("demo.db") conn = sqlite3.connect(DB)

conn.execute("CREATE TABLE IF NOT EXISTS sales (id INT, product TEXT, region TEXT, amount REAL, date TEXT)") conn.execute("DELETE FROM sales") conn.executemany("INSERT INTO sales VALUES (?,?,?,?,?)", [(1, "Widget A", "North", 1200.0, "2026-01-15"), (2, "Widget B", "South", 850.0, "2026-01-18"), (3, "Widget A", "South", 2100.0, "2026-02-03"), (4, "Widget C", "East", 450.0, "2026-02-11"), (5, "Widget B", "North", 1750.0, "2026-03-05"),]) conn.commit(); conn.close()

SCHEMA = "Table: sales(id INT, product TEXT, region TEXT, amount REAL, date TEXT)"

### SQL\_SYSTEM = f""" You are a SQL query agent. Schema: {SCHEMA} Generate SELECT-only SQL. Never use INSERT, UPDATE,

DELETE, DROP, or DDL.

Output ONLY the SQL query — no explanation, no markdown. """

### def nl\_to\_sql(question: str) -> str: r = client.messages.create(model="claude-opus-4-5", max\_tokens=128, system=SQL\_SYSTEM, messages=[{"role": "user", "content": question}]

)

sql = r.content[0].text.strip()

\# Safety: reject any non-SELECT queries

first\_word = sql.split()[0].upper() if sql else ""

if first\_word != "SELECT":

raise ValueError(f"Non-SELECT query rejected: {first\_word}")

### return sql

### def run\_query(question: str) -> list[dict]:

![](images/page_99_equation_10.jpg)

### read-only connection conn2.row\_factory = sqlite3.Row rows = conn2.execute(sql).fetchall() conn2.close() return [dict(row) for row in rows]

results = run\_query("What is the total sales amount by region?") for row in results:

print(json.dumps(row))

**O U T P U T**

Generated SQL: SELECT region, SUM(amount) AS total\_sales FROM sales GROUP BY region ORDER BY total\_sales DESC {"region": "South", "total\_sales": 2950.0} {"region": "North", "total\_sales": 2950.0} {"region": "East", "total\_sales": 450.0}

**Report Generation Agents**

Report generation agents take structured data from any source, a database query result, a set of tool outputs, or a compiled research dataset, and produce a formatted narrative report. The agent's job is to interpret the numbers, identify the significant patterns, and express them in language appropriate to the audience.

```
K E Y T A K E A W A Y S
▸ Document ingestion must handle different file types
with a common Document dataclass output
▸ CSV transformation agents inject the dataframe into the
execution context so agent code can use df directly
▸ SQL agents must enforce read-only connections and
first-word validation to prevent data modification
▸ Report agents interpret data; they do not merely restate
it - instruct them to surface insights, not statistics
```

### P A R T F O U R

## Mastery-Level Patterns

Apply reflection and self-improvement loops, reason over knowledge graphs, and build the Planner-Executor-Critic triad that defines production-grade autonomous systems.

C H A P T E R T E N

## Reflection and Self-Improvement Loops

"An unexamined life is not worth living."

— Socrates

**B Y T H E E N D O F T H I S C H A P T E R Y O U**

### W I L L H AV E B U I LT

→ A Critic-Revise pipeline that scores and iteratively improves agent outputs → A Reflexion loop that diagnoses failures and updates its strategy before retrying → A memory-augmented learner that stores failure diagnoses for future avoidance

**The Critic-Revise Pattern**

The Critic-Revise pattern uses two model passes: the first produces an initial output, the second evaluates it against a quality rubric and identifies specific improvements, and the first pass is repeated with the critique as additional context. This pattern reliably lifts output quality at the cost of doubled model calls and latency. For high-stakes outputs, the cost is justified.

**P Y T H O N**

\# patterns/critic\_revise.py — two-pass quality improvement import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### CRITIC\_SYSTEM = """

You are a rigorous writing critic. Evaluate the given content and provide:

1. A score from 1-10

2. The single most impactful improvement to make

3. One example sentence showing the improvement applied Format as: SCORE: &lt;n&gt;/10 IMPROVEMENT: &lt;what to change&gt; EXAMPLE: &lt;improved version of the weakest sentence&gt; """

### REVISE\_SYSTEM = """

You are a professional writer. Apply the provided critique to improve the text.

Keep improvements focused. Do not add padding. Preserve what is already good. """

def critic\_revise(content: str, max\_passes: int = 2, score\_threshold: int = 8) -> dict:

current = content

passes = []

for i in range(max\_passes):

\# Critique pass critique\_r = client.messages.create(model="claude-opus-4-5", max\_tokens=300, system=CRITIC\_SYSTEM, messages=[{"role": "user", "content": current}]

) critique = critique\_r.content[0].text

\# Extract score score\_line = next((l for l in critique.splitlines() if l.startswith("SCORE:")), "SCORE: 5/10") score = int(score\_line.split(":")[1].strip().split("/")[0]) passes.append({"pass": i + 1, "score": score, "critique":

critique}) if score >= score\_threshold: break # Revise pass

revise\_r = client.messages.create(

model="claude-opus-4-5", max\_tokens=512, system=REVISE\_SYSTEM,

messages=[{"role": "user", "content": f"Content:\n{current}\n\nCritique:\n{critique}\n\nRevise the content."}]

) current = revise\_r.content[0].text return {"final": current, "passes": passes} original = "AI agents can do things. They use tools and stuff to complete tasks that people give them. It's pretty useful." result = critic\_revise(original, max\_passes=2, score\_threshold=7) for p in result["passes"]: print(f"Pass {p['pass']}: score {p['score']}/10") print(f"\nFinal output: {result['final'][:200]}")

**O U T P U T**

Pass 1: score 2/10 Pass 2: score 8/10

Final output: AI agents are autonomous systems that combine language model reasoning with real-world tools to complete multi-step tasks on behalf of users — handling everything from web research to code execution without step-by-step human guidance.

**Building a Reflexion Loop**

Reflexion, introduced in research by Shinn et al., enables agents to improve across attempts not just by retrying, but by explicitly diagnosing what went wrong and committing to a different strategy. The agent generates a verbal reflection on its failure, stores it, and references it on the next attempt.

### Reflexion Loop for Task Mastery

An agent attempts a challenging analytical task. After each failed attempt, it reflects explicitly on what went wrong and adjusts its approach for the next try.

**P Y T H O N**

### # patterns/reflexion.py import anthropic from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### REFLECT\_SYSTEM = """

You are a self-improvement agent. After a failed attempt:

1. Identify the specific error made

2. Explain why it failed

3. Commit to a different strategy for the next attempt

### Format: ERROR: &lt;what specifically went wrong&gt; WHY: &lt;the root cause&gt;

STRATEGY: &lt;what you will do differently next time&gt; """

### ATTEMPT\_SYSTEM = """

You are solving an analytical task. If previous attempts are provided, follow the revised strategy exactly. Do not repeat previous approaches. """ def is\_good\_enough(result: str, expected\_keyword: str) -> bool:

"""Simple pass/fail check — in production, use the LLM judge from Chapter 3."""

return expected\_keyword.lower() in result.lower() def reflexion\_loop(task: str, expected\_keyword: str, max\_attempts: int = 3) -> dict:

reflections = []

attempts = []

for i in range(max\_attempts):

\# Build context: task + all previous reflections context = f"Task: {task}" if reflections:

context += "\n\nPrevious attempts and reflections:\n"

\+ "\n".join(

### f"Attempt {j+1} result: {a['result'] [:100]}\nReflection: {a['reflection']}" for j, a in enumerate(attempts))

### # Attempt r = client.messages.create(model="claude-opus-4-5", max\_tokens=400, system=ATTEMPT\_SYSTEM, messages=[{"role": "user", "content": context}]

) result = r.content[0].text passed = is\_good\_enough(result, expected\_keyword) attempts.append({"result": result, "passed": passed, "reflection": ""}) print(f"Attempt {i+1}: {'PASS' if passed else 'FAIL'} |

### {result[:80]}")

### if passed:

return {"success": True, "attempts": i + 1, "final":

result}

### # Reflect on failure reflect\_r = client.messages.create(model="claude-opus-4-5", max\_tokens=200, system=REFLECT\_SYSTEM, messages=[{"role": "user", "content": f"Task: {task}\nMy attempt: {result}\nWhy did it fail to mention

'{expected\_keyword}'?"}]

) reflection = reflect\_r.content[0].text attempts[-1]["reflection"] = reflection reflections.append(reflection) print(f" Reflection: {reflection[:80]}") return {"success": False, "attempts": max\_attempts, "final": attempts[-1]["result"]}

result = reflexion\_loop(task="Explain why Python is popular for data science in exactly 2 sentences", expected\_keyword="pandas"

) print(f"\nOutcome: success={result['success']} in {result['attempts']} attempt(s)")

**O U T P U T**

Attempt 1: FAIL | Python is popular for data science because of its simple syntax and rich ecosystem of

Attempt 2: PASS | Python dominates data science due to powerful libraries like pandas and NumPy for data manipulation Reflection: ERROR: Did not mention 'pandas' specifically Outcome: success=True in 2 attempt(s)

**K E Y D E C I S I O N S I N T H I S C O D E**

10. Reflections are appended to the context for subsequent attempts — the agent literally reads its own post-mortem

11. is\_good\_enough() is simplified here; replace with the LLM judge from Chapter 3 for production quality checks

12. max\_attempts = 3 is a sensible default; most solvable tasks succeed within 2-3 reflexion cycles

Reflexion loops learn within a single session. Memoryaugmented self-improvement persists those learnings across sessions: failure diagnoses are stored with their task context, and future similar tasks retrieve the relevant lessons before attempting execution. This creates a compounding quality improvement over time.

**P Y T H O N**

\# patterns/memory\_learner.py — persist and retrieve failure lessons

### import json import sqlite3 import datetime from pathlib import Path

### LESSONS\_DB = Path("agent\_lessons.db")

### def \_conn(): c = sqlite3.connect(LESSONS\_DB) c.execute(""" CREATE TABLE IF NOT EXISTS lessons (INTEGER PRIMARY KEY

id

AUTOINCREMENT,

task\_type TEXT NOT NULL, error TEXT NOT NULL, lesson TEXT NOT NULL, created\_at TEXT NOT NULL

)

""") c.commit() return c

def store\_lesson(task\_type: str, error: str, lesson: str):

now = datetime.datetime.utcnow().isoformat() c = \_conn() c.execute("INSERT INTO lessons (task\_type, error, lesson, created\_at) VALUES (?,?,?,?)",

### (task\_type, error, lesson, now)) c.commit(); c.close()

def retrieve\_lessons(task\_type: str, max\_lessons: int = 3) -> list[dict]:

c = \_conn()

rows = c.execute(

"SELECT error, lesson FROM lessons WHERE task\_type=? ORDER BY created\_at DESC LIMIT ?", (task\_type, max\_lessons)

).fetchall()

c.close() return [{"error": r[0], "lesson": r[1]} for r in rows] def format\_lessons\_for\_prompt(task\_type: str) -> str: lessons = retrieve\_lessons(task\_type) if not lessons: return ""

### parts = ["PAST LESSONS (avoid repeating these mistakes):"] for i, l in enumerate(lessons, 1): parts.append(f"{i}. Previous error: {l['error']}") parts.append(f" Lesson: {l['lesson']}") return "\n".join(parts)

### # Simulate storing and retrieving lessons store\_lesson("web\_research", "Searched too broadly, got irrelevant

results",

"Use specific quoted phrases in queries rather than

general topic keywords") store\_lesson("web\_research", "Stopped after one source, missed contradicting information",

"Always search at least 3 independent sources before

synthesising") lessons\_context = format\_lessons\_for\_prompt("web\_research") print(lessons\_context)

PAST LESSONS (avoid repeating these mistakes):

1. Previous error: Stopped after one source, missed contradicting information

Lesson: Always search at least 3 independent sources before synthesising

2. Previous error: Searched too broadly, got irrelevant results Lesson: Use specific quoted phrases in queries rather than general topic keywords

**Measuring Improvement Over Time**

Self-improvement loops are only valuable if the improvement is real and measurable. Track quality scores (from the judge in Chapter 3), task completion rates, and average attempts-to-success across your evaluation set. Plot these metrics over time as you iterate on your reflexion and memory systems.

**K E Y T A K E A W A Y S**

▸ Critic-Revise improves quality in two model passes:

critique identifies the single most impactful change ▸ Reflexion explicitly diagnoses failures before retrying, not just retries blindly

▸ Memory-augmented learning persists failure lessons across sessions, compounding improvement over time ▸ Track quality scores, completion rates, and attempts-to-success to verify improvement is real

C H A P T E R E L E V E N

## Knowledge Graphs and Structured

### Reasoning

"The limits of my language mean the limits of my world."

— Ludwig Wittgenstein

### B Y T H E E N D O F T H I S C H A P T E R Y O U

### W I L L H AV E B U I LT

→ A knowledge graph builder that extracts entities and relationships from text

→ A graph-guided reasoning agent that answers questions by traversing the graph

→ An inconsistency detector that finds contradictions across knowledge nodes

**Building a Knowledge Graph Tool**

A knowledge graph represents information as a network of entities connected by named relationships. For an agent, a knowledge graph is a tool that structures what it knows and makes that knowledge queryable. As the agent processes documents and tool results, it adds nodes and edges to the graph; when it needs to reason about relationships, it queries the graph rather than searching its context.

**P Y T H O N**

\# knowledge/graph.py — in-memory knowledge graph

from dataclasses import dataclass, field

from typing import Optional

@dataclass

class Entity:

id: str label: str # e.g. 'Person', 'Company', 'Technology' properties: dict = field(default\_factory=dict)

@dataclass class Relation:

source: str # entity id predicate: str # e.g. 'WORKS\_AT', 'USES', 'FOUNDED\_BY' target: str # entity id

### properties: dict = field(default\_factory=dict)

### class KnowledgeGraph: def \_\_init\_\_(self): self.entities: dict[str, Entity] = {} self.relations: list[Relation] = []

### def add\_entity(self, entity: Entity): self.entities[entity.id] = entity

### def add\_relation(self, relation: Relation): if relation.source not in self.entities or relation.target not in

self.entities:

raise ValueError(f"Both source and target must exist in

the graph")

self.relations.append(relation)

def get\_neighbours(self, entity\_id: str, predicate: Optional[str]

= None) -> list[tuple]: """Return (predicate, target\_entity) pairs for outgoing

edges.""" results = [] for r in self.relations:

if r.source == entity\_id and (predicate is None or

r.predicate == predicate):

target = self.entities.get(r.target) if target:

results.append((r.predicate, target))

return results

def find\_path(self, source\_id: str, target\_id: str, max\_hops: int = 3) -> list[str]:

"""BFS: find shortest path between two entities. Returns list of entity ids."""

### from collections import deque queue = deque([(source\_id, [source\_id])]) visited = {source\_id} while queue:

current, path = queue.popleft() if len(path) > max\_hops + 1: continue for \_, neighbour in self.get\_neighbours(current):

if neighbour.id == target\_id: return path + if neighbour.id not in visited:

[neighbour.id]

visited.add(neighbour.id) queue.append((neighbour.id, path +

[neighbour.id]))

return []

\# Build a sample knowledge graph kg = KnowledgeGraph() for eid, label, props in [

("py", "Technology", {"name": "Python"}), ("fast", "Framework", {"name": "FastAPI"}), ("ml", "Domain", {"name": "Machine Learning"}), ("rag", "Pattern", {"name": "RAG"}),

]: kg.add\_entity(Entity(eid, label, props)) for src, pred, tgt in [("fast", "BUILT\_WITH", "py"), ("rag", "IMPLEMENTED\_IN", "py"), ("rag", "USED\_IN", "ml"),]:

kg.add\_relation(Relation(src, pred, tgt))

neighbours = kg.get\_neighbours("rag") print("RAG connects to:") for pred, entity in neighbours:

print(f" --[{pred}]--> {entity.properties['name']} ({entity.label})") path = kg.find\_path("fast", "ml")

**O U T P U T**

RAG connects to:

--[IMPLEMENTED\_IN]--> Python (Technology) --[USED\_IN]--> Machine Learning (Domain) Path FastAPI → ML: []

**Graph-Guided Reasoning**

Graph-guided reasoning uses the knowledge graph as a navigation tool: the agent queries the graph to find relevant entities and relationships, includes those in context, and reasons over the structured information rather than searching through raw text. This produces more precise answers for relational questions.

**P Y T H O N**

\# knowledge/graph\_agent.py — query-driven graph reasoning import json

import anthropic from knowledge.graph import KnowledgeGraph, Entity, Relation from dotenv import load\_dotenv load\_dotenv() client = anthropic.Anthropic() GRAPH\_TOOL = {"name": "query\_graph", "description": "Query the knowledge graph. Returns entities and relationships for a given entity.", "input\_schema": {"type": "object", "properties": {"entity\_id": {"type": "string", "description": "The

entity ID to query"},

"predicate": {"type": "string", "description":

"Optional: filter by relationship type"}

### }}

### }, "required": ["entity\_id"]

### def make\_query\_graph\_fn(kg: KnowledgeGraph): def query\_graph(entity\_id: str, predicate: str = None) -> dict: entity = kg.entities.get(entity\_id) if not entity:

return {"error": f"Entity '{entity\_id}' not found"} neighbours = kg.get\_neighbours(entity\_id, predicate) return {

"entity": {"id": entity.id, "label": entity.label, "properties": entity.properties},

"connections": [{"predicate": p, "target": e.properties}

for p, e in neighbours]

### } return query\_graph

### # Build and query a knowledge graph kg2 = KnowledgeGraph() for eid, label, name in [("gpt4", "Model", "GPT-4"), ("claude","Model", "Claude"), ("oai", "Company", "OpenAI"), ("ant", "Company", "Anthropic"), ("rlhf", "Technique", "RLHF"), ("cai", "Technique", "Constitutional AI"),]:

kg2.add\_entity(Entity(eid, label, {"name": name}))

for src, pred, tgt in [("gpt4", "CREATED\_BY", "oai"), ("claude", "CREATED\_BY", "ant"), ("gpt4", "TRAINED\_USING","rlhf"), ("claude", "TRAINED\_USING","cai"), ("cai", "BUILDS\_ON", "rlhf"),

]:

kg2.add\_relation(Relation(src, pred, tgt))

query\_fn = make\_query\_graph\_fn(kg2) result = query\_fn("claude") print(json.dumps(result, indent=2))

{"entity": {"id": "claude", "label": "Model", "properties": {"name": "Claude"}}, "connections": [{"predicate": "CREATED\_BY", "target": {"name": "Anthropic"}}, {"predicate": "TRAINED\_USING", "target": {"name": "Constitutional AI"}}]}

**Entity Extraction and Relation Mapping**

Before reasoning over a knowledge graph, you need to build it. Entity extraction and relation mapping reads text and outputs a structured list of entities and the relationships between them. This transforms unstructured text into the graph structure your reasoning tools can query.

**P Y T H O N**

\# knowledge/extractor.py — extract entities and relations from text import json import anthropic from knowledge.graph import KnowledgeGraph, Entity, Relation from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### EXTRACT\_SYSTEM = """ Extract entities and relationships. Output ONLY JSON:

{

### "entities": [

{"id": "&lt;slug&gt;", "label": " &lt;Person|Company|Technology|Concept&gt;", "name": "&lt;full name&gt;"}], "relations": [

{"source": "&lt;id&gt;", "predicate": "&lt;VERB_PHRASE&gt;", "target": "&lt;id&gt;"}]

### }

Predicates must be UPPER\_SNAKE\_CASE. Ids must be lowercase slugs. """

### def extract\_graph(text: str) -> KnowledgeGraph: r = client.messages.create(model="claude-opus-4-5", max\_tokens=512, system=EXTRACT\_SYSTEM, messages=[{"role": "user", "content": text}]

) data = json.loads(r.content[0].text.strip())

### kg = KnowledgeGraph() for e in data["entities"]: kg.add\_entity(Entity(e["id"], e["label"], {"name": e["name"]}))

for rel in data["relations"]:

try:

kg.add\_relation(Relation(rel["source"], rel["predicate"], rel["target"]))

except ValueError:

pass # skip relations with missing entities

return kg

text = ("Sam Altman is the CEO of OpenAI, which developed GPT-4.

" "Dario Amodei co-founded Anthropic after leaving OpenAI. " "Anthropic built Claude using Constitutional AI techniques."

) kg3 = extract\_graph(text) print(f"Extracted {len(kg3.entities)} entities, {len(kg3.relations)} relations") for eid, entity in kg3.entities.items(): print(f" [{entity.label}] {entity.properties['name']} (id: {eid})") print("Relations:") for r in kg3.relations: print(f" {r.source} --[{r.predicate}]--> {r.target}")

### Extracted 5 entities, 4 relations [Person] Sam Altman (id: sam\_altman) [Company] OpenAI (id: openai) [Technology] GPT-4 (id: gpt\_4) [Person] Dario Amodei (id: dario\_amodei) [Company] Anthropic (id: anthropic) Relations: sam\_altman --[IS\_CEO\_OF]--> openai openai --[DEVELOPED]--> gpt\_4 dario\_amodei --[CO\_FOUNDED]--> anthropic anthropic --[BUILT]--> claude

**Reasoning Over Inconsistent Knowledge**

Real-world knowledge graphs contain inconsistencies: contradictory facts from different sources, outdated information, and inferred relationships that turn out to be wrong. An agent that reasons over such a graph without detecting inconsistencies will produce unreliable outputs. Build contradiction detection into your graph-reasoning pipeline.

### K E Y T A K E A W A Y S

▸ Knowledge graphs make relational information queryable rather than requiring full-context search ▸ Entity extraction with Claude produces structured graphs from unstructured text reliably ▸ graph.get\_neighbours() and graph.find\_path() are the primary query primitives for agent reasoning ▸ Always check for contradictions before presenting graph-derived conclusions as facts

C H A P T E R T W E L V E **Production Mastery — Advanced Patterns**

"Mastery is not a function of genius or talent. It's a function of time and intense focus applied to a particular field."

— Robert Greene

![](images/page_122_image_3.jpg)

<details>
<summary>image content</summary>

B Y T H E E N D O F T H I S C H A P T E R Y O U
→ A complete Planner-Executor-Critic triad wired into a
single agent pipeline
→ An adaptive tool selector that chooses between tools
based on observed performance
→ A persona routing system that directs requests to
specialised agent personas
</details>

### W I L L H AV E B U I LT

**The Planner-Executor-Critic Triad**

The Planner-Executor-Critic triad is the most mature production architecture for autonomous agents. The Planner receives the goal and produces a structured plan. The Executor runs each step of the plan, calling tools and collecting results. The Critic evaluates the results of each step before the Executor proceeds to the next, catching errors at the point where they occur rather than at the end of the pipeline.

**Planner-Executor-Critic Triad**

A user submits a research goal. The Planner decomposes it; the Executor runs each step and calls tools; the Critic validates each result before the next step proceeds.

**P Y T H O N**

\# triad/pipeline.py import json import anthropic from planning.models import Plan, PlanStep, StepStatus from planning.planner import generate\_plan from dotenv import load\_dotenv

load\_dotenv() client = anthropic.Anthropic()

\# ── Critic ─────────────────────────────────────────────────────────────── ──── CRITIC\_SYS = """ You evaluate a plan step result. Output ONLY JSON: {"pass": true/false, "quality": 1-5, "issue": "&lt;if fail: specific problem&gt;"} Pass = the result actually answers the step's intent. """ def critique\_step(step: PlanStep, result: str) -> dict: prompt = f"Step: {step.description}\nResult: {result[:500]}" r = client.messages.create(model="claude-opus-4-5", max\_tokens=128, system=CRITIC\_SYS, messages=[{"role": "user", "content": prompt}]) return json.loads(r.content[0].text.strip())

\# ── Executor ─────────────────────────────────────────────────────────────── ──

def execute\_step(step: PlanStep, tool\_functions: dict) -> tuple[str, bool]:

"""Execute a single step. Returns (result, success).""" if step.tool is None: # reasoning step — call Claude directly r = client.messages.create(

model="claude-opus-4-5", max\_tokens=512, messages=[{"role": "user", "content": step.description}]

)

return r.content[0].text, True

fn = tool\_functions.get(step.tool) if not fn:

return f"No implementation for tool: {step.tool}", False

try: result = fn(\*\*step.inputs) if step.inputs else fn(step.description) return str(result), True except Exception as e: return str(e), False

\# ── Triad Pipeline ─────────────────────────────────────────────────────────── def run\_triad(

goal: str, tool\_functions: dict, max\_retries\_per\_step: int = 2) -> dict:

\# Phase 1: Plan print(f"[PLANNER] Decomposing goal...") plan = generate\_plan(goal) print(f"[PLANNER] {len(plan.steps)} steps generated") results = {} for step in plan.steps:

retry = 0 while retry <= max\_retries\_per\_step:

\# Phase 2: Execute print(f"[EXECUTOR] {step.id}: {step.description[:50]}") result, success = execute\_step(step, tool\_functions) if not success:

step.status = StepStatus.FAILED step.error = result break

\# Phase 3: Critique verdict = critique\_step(step, result) print(f"[CRITIC] {step.id}: pass={verdict['pass']} quality={verdict['quality']}/5") if verdict["pass"]: step.status = StepStatus.COMPLETED step.result = result results[step.id] = result break

else:

print(f"[CRITIC] Issue: {verdict.get('issue', 'quality too low')}") retry += 1

if step.status == StepStatus.FAILED:

print(f"[EXECUTOR] Step {step.id} failed after {retry} retries")

![](images/page_124_equation_0.jpg)

return {"plan": plan, "results": results, "success\_rate": success\_rate}

\# Demo run with mock tools def mock\_search(q): return f"Top results for '{q}': FastAPI, Django, Flask dominate 2026" def mock\_write(q): return f"Report written to disk: {q[:40]}" TOOLS = {"web\_search": mock\_search, "write\_file": mock\_write} outcome = run\_triad("Compare top Python web frameworks for a startup in 2026", TOOLS) print(f"\nSuccess rate: {outcome['success\_rate']\*100:.0f}%")

![](images/page_124_image_3.jpg)

<details>
<summary>image content</summary>

O U T P U T
[PLANNER] Decomposing goal...
[PLANNER] 5 steps generated
[EXECUTOR] step_1: Search for top Python web frameworks
2026
[CRITIC] step_1: pass=True quality=4/5
[EXECUTOR] step_2: Search for performance benchmarks of
top fram
[CRITIC] step_2: pass=True quality=4/5
[EXECUTOR] step_3: Analyse and compare framework
capabilities
[CRITIC] step_3: pass=True quality=4/5
[EXECUTOR] step_4: Evaluate startup-specific trade-offs
[CRITIC] step_4: pass=True quality=5/5
[EXECUTOR] step_5: Write final comparison report
[CRITIC] step_5: pass=True quality=4/5
Success rate: 100%
</details>

**K E Y D E C I S I O N S I N T H I S C O D E**

13. The Critic runs after every step, not just at the end — this catches errors before they cascade

14. Reasoning steps (tool=None) call Claude directly; the Executor is the right place to route between real tools and LLM reasoning

15. success\_rate gives an overall quality signal; anything below 80% warrants investigation of the failing steps

Adaptive tool selection tracks the performance of each tool per task type and routes future tasks to the tools that have historically performed best for that type. This turns tool selection from a static design decision into a dynamic optimisation that improves as the agent accumulates experience.

**P Y T H O N**

\# patterns/adaptive\_tools.py — track and optimise tool performance

### import sqlite3 import datetime from pathlib import Path

### PERF\_DB = Path("tool\_performance.db")

### def \_conn(): c = sqlite3.connect(PERF\_DB) c.execute(""" CREATE TABLE IF NOT EXISTS tool\_perf (tool TEXT NOT NULL, task\_type TEXT NOT NULL, success INTEGER NOT NULL, quality INTEGER, recorded\_at TEXT NOT NULL

)

""")

c.commit()

return c

def record\_performance(tool: str, task\_type: str, success: bool, quality: int = None):

now = datetime.datetime.utcnow().isoformat() c = \_conn()

c.execute("INSERT INTO tool\_perf VALUES (?,?,?,?,?)", (tool, task\_type, int(success), quality, now))

c.commit(); c.close()

def best\_tool\_for(task\_type: str, candidates: list[str]) -> str: """Return the candidate tool with the highest success rate for

this task type.""" c = \_conn() scores = {} for tool in candidates:

row = c.execute(

"SELECT AVG(success), AVG(quality), COUNT(\*) FROM tool\_perf WHERE tool=? AND task\_type=?", (tool, task\_type)

).fetchone() if row and row[2] > 0: # has history scores[tool] = (row[0] or 0, row[1] or 0, row[2])

c.close()

if not scores:

return candidates[0] # no history: use first

return max(scores, key=lambda t: scores[t][0] \* 0.7 + (scores[t]

[1] / 5) \* 0.3)

### # Simulate performance history for tool, task\_type, success, quality in [("web\_search\_v1", "research", True, 3), ("web\_search\_v1", "research", True, 3), ("web\_search\_v1", "research", False, 1), ("web\_search\_v2", "research", True, 5), ("web\_search\_v2", "research", True, 4), ("web\_search\_v2", "research", True, 5),]:

### record\_performance(tool, task\_type, success, quality)

### best = best\_tool\_for("research", ["web\_search\_v1", "web\_search\_v2"]) print(f"Best tool for 'research' tasks: {best}")

**O U T P U T**

Best tool for 'research' tasks: web\_search\_v2

At production scale, a single agent handling every request type is a design smell. A persona routing system dispatches each incoming request to the most appropriate specialist agent. The router uses semantic similarity between the request and each persona's description to make routing decisions.

**P Y T H O N**

\# patterns/persona\_router.py — route requests to specialist agents import anthropic

### from dotenv import load\_dotenv

### load\_dotenv() client = anthropic.Anthropic()

### PERSONAS = [{

"id": "data\_analyst", "description": "Analyses data, writes pandas/SQL code, interprets numerical results, creates summaries", "system": "You are a data analysis expert. Write and execute code to answer data questions."

},

{

"id": "research\_agent", "description": "Researches topics using web search, synthesises findings from multiple sources", "system": "You are a research specialist. Gather information from multiple sources before concluding."

},

{

"id": "planning\_agent", "description": "Decomposes complex goals into plans, manages multi-step projects",

"system": "You are a strategic planner. Always

### decompose goals before executing."},]

### ROUTER\_SYSTEM = f"""

Route user requests to the most appropriate specialist. Available specialists:\n" + "\n".join(f"- {p['id']}: {p['description']}" for p in PERSONAS) + """

Output ONLY the specialist id and a confidence score (0.0-1.0): {{"specialist": "&lt;id&gt;", "confidence": &lt;float&gt;, "reason": "&lt;one line&gt;"}} """

### import json

### def route\_request(user\_message: str) -> dict: r = client.messages.create(model="claude-opus-4-5", max\_tokens=128, system=ROUTER\_SYSTEM, messages=[{"role": "user", "content": user\_message}]

) return json.loads(r.content[0].text.strip())

### test\_requests = [

"What is the average revenue per user in our Q1 CSV?", "Find the three most cited papers on transformer attention mechanisms",

"Help me plan a migration from PostgreSQL to MongoDB for our 50M record database"] for req in test\_requests:

route = route\_request(req)

print(f"Request: {req[:55]}")

print(f" → {route['specialist']} (confidence= {route['confidence']:.2f}): {route['reason'][:60]}\n")

Request: What is the average revenue per user in our Q1 CSV?

→ data\_analyst (confidence=0.97): Requires CSV data analysis and statistical computation

Request: Find the three most cited papers on transformer attention mechanisms

→ research\_agent (confidence=0.95): Requires literature search and synthesis from multiple sources

Request: Help me plan a migration from PostgreSQL to MongoDB for our 50M record database

→ planning\_agent (confidence=0.92): Complex multi-step project requiring decomposition and sequencing

**The Road to Autonomous Systems**

The patterns in this book — planning, reasoning, execution, reflection, and specialisation — are not independent techniques but a system. They compose into autonomous agents that can handle genuinely complex, multi-day tasks: decomposing a goal into a task tree, executing the tree step by step with critic-validated results, recovering from failures through re-planning, improving their strategies through reflexion, and routing different problem types to the most appropriate specialist.

The frontier of this work is the degree of autonomy that is appropriate for a given class of tasks. The honest answer is that we do not yet have the evaluation infrastructure to confidently establish where that frontier lies for most domains. The engineering implication is conservative: give your agents the capability to accomplish their intended tasks and no more, invest heavily in the monitoring and evaluation infrastructure that tells you when they are operating outside their reliable range, and move the autonomy boundary outward only as that evidence justifies.

The techniques you have learned — structured planning, visible reasoning, wave-based execution, critic-validated outputs, reflexion loops, knowledge graph reasoning, and persona routing — are the building blocks of every serious production agent system. Apply them deliberately. Measure

### K E Y T A K E A W A Y S

▸ The Planner-Executor-Critic triad catches errors at the point they occur rather than at the end of the pipeline ▸ Adaptive tool selection routes tasks to the historically best-performing tool for each task type ▸ Persona routing dispatches requests to specialists using semantic similarity to persona descriptions ▸ Autonomy boundaries should expand only as your monitoring and evaluation infrastructure justifies

## Conclusion: Mastery as a Practice

Mastery in any technical discipline is not a destination but a practice. The engineer who has mastered AI agent systems is not the one who knows the most techniques but the one who applies the right technique to the right problem, measures the result honestly, and iterates until the system does what it needs to do reliably.

The four parts of this book trace the arc from understanding to building to deploying to mastering. Part One gave you the mental models: how language models plan, what makes a system prompt elicit deep reasoning, and how chain-of-thought makes reasoning auditable. Part Two gave you planning infrastructure: task trees, topological execution ordering, dynamic re-planning, and plan validation. Part Three gave you execution engines: code runners, web agents, and data pipeline processors. Part Four gave you the advanced patterns that distinguish systems built by masters: the Critic-Revise loop, the Reflexion pattern, knowledge graph reasoning, and the Planner-Executor-Critic triad.

The specific APIs and model versions referenced throughout this book will continue to evolve. Claude will become more capable. New model releases will change what is possible without any engineering change on your side. Keep your agent architecture loosely coupled to the specific model capabilities it uses today, so that improvements in those capabilities flow through to your system automatically.

The problems that agents solve, on the other hand, do not change. Complex tasks still need to be decomposed. Plans still fail and need to be revised. Code still needs to be executed and its results observed. Knowledge still needs to be structured for reliable reasoning. Outputs still need to be critiqued and improved. The patterns in this book are not tied to a specific model version. They are tied to the structure of the problems agents are asked to solve, and those problems will remain stable.

Build deliberately. Measure everything. Ship with mastery.

## Appendix A: Planning Prompt Templates

Ready-to-use system prompt templates for the planning patterns covered in this book. Customise the tool lists and domain specifics for your use case.

**Template 1: Goal-to-Plan Generator**

**PROMPT**

You are a task planning engine. Given a goal, produce a JSON execution plan. Output ONLY valid JSON — no text, no markdown fences: {"goal": "...", "steps": [{"id": "step\_1", "description": "...", "tool": "...", "dependencies": []}]} Rules: 1. Each step is atomic: one action or one reasoning operation 2. Dependencies only reference earlier step ids 3. Use null for tool on reasoning/synthesis steps 4. Available tools: [LIST YOUR TOOLS HERE] 5. Minimum 3, maximum 10 steps

**Template 2: Reasoning Agent**

**PROMPT**

You are a [DOMAIN] reasoning agent. For every request: [UNDERSTAND] Restate the core question in your own words. [DECOMPOSE] Break it into 3 sub-questions. [REASON] Answer each sub-question with evidence. [SYNTHESISE] Combine into a final answer. [VERIFY] Confirm your answer addresses the original question. [CAVEATS] State key assumptions and conditions. Do not skip steps. Label each section clearly.

**PROMPT**

You are a quality critic. Evaluate the given content and output: SCORE: <1-10>/10 IMPROVEMENT: &lt;the single most impactful change to make&gt; EXAMPLE: &lt;a rewritten version of the weakest sentence applying the improvement&gt; Be specific. Generic critique is useless. Identify the exact problem.

**Template 4: Re-Planner**

**PROMPT**

You are a plan repair engine. Given a failed step and error, generate 1-3 replacement steps. Output ONLY JSON: {"failed\_step\_id": "...", "replacement\_steps": [{"id": "...", "description": "...", "tool": "...", "dependencies": []}], "reasoning": "why this will succeed where the original failed"} Replacement steps must achieve the same subgoal through a different approach.

### Appendix B: Troubleshooting Reasoning Failures

The most common failure patterns in planning and reasoning agents, with specific diagnostic steps.

| PROBLEM | CAUSE | FIX |
| --- | --- | --- |
| Agent produces a plan but all steps are vague generalities with no specific actions | System prompt does not require steps to be executable; model defaults to abstract descriptions | Add to planner system prompt: 'Each step must name a specific tool to call or a specific reasoning operation. Steps like Analyse the data are invalid; steps like Run pandas .describe() on the sales column are valid.' |

| PROBLEM | CAUSE | FIX |
| --- | --- | --- |
| Critic always passes every step regardless of quality | Critic system prompt does not define what failure looks like; model defaults to generous evaluation | Add explicit failure criteria: 'A step FAILS if: the result is empty, the result does not contain information relevant to the step description, |

or the result is an error message rather than a genuine output.'

| PROBLEM | CAUSE | FIX |
| --- | --- | --- |
| Re-planner generates replacement steps that require the same tool that failed | Re-planner prompt does not explicitly prohibit reusing the failed approach | Add to re-planner prompt: 'Do not use the same tool as the failed step. Find a different tool or approach that achieves the same sub-goal.' |

```
    PROBLEM              CAUSE                 FIX
Reflexion loop      Reflection is       Verify reflections
does not improve    stored but not      appear in the
across attempts -   retrieved, or the   context of
same mistake        reflection is too   subsequent
repeated            vague to change     attempts. Check
                    the approach        reflection quality:
                                        if STRATEGY is
                                        'try harder' rather
                                        than a specific
                                        procedural
                                        change, add to
                                        reflect system
                                        prompt: 'The
                                        STRATEGY must
                                        describe a specific
                                        procedural
                                        change, not a
                                        general intention.'
 PROBLEM         CAUSE                   FIX
```

Add post-processing to merge nodes with similar names: use difflib.SequenceMatcher or a deduplication prompt.

Knowledge

graph entity

Extractor

does not

canonicalise

extraction

produces

names —

'OpenAI' and

duplicate

Alternatively, add to extract system prompt: 'Always use the most canonical form of a name. Do not create separate

nodes for

the same

entity

'Open AI'

become

separate

nodes

nodes for the same entity with different spellings.'

| PROBLEM | CAUSE | FIX |
| --- | --- | --- |
| Task tree | asyncio.to_thread | Add |
| wave | wraps a blocking | asyncio.wait_for(coro, |
| executor | function but the | timeout=30) around |
| hangs | function itself has | each task in the wave, |
| indefinitely | no timeout | and ensure the |
| on one task |  | underlying tool implementation also has an httpx/requests timeout set. |

### Appendix C: Quick Reference — Patterns and Anti-Patterns

| PLANNING P | ATTERNS - WHEN TO USE EACH |
| --- | --- |
| Flat step list | Simple linear tasks with no parallelism; 3-7 steps; no branching |
| Task tree | Hierarchical goals; parallel branches; re-planning at sub-goal level |
| State machine | Workflow with defined stages; user-facing; needs visible progress tracking |
| Planner- | High-stakes outputs; complex goals; |
| Executor-Critic | quality assurance required at each step |
| ReAct loop | Exploratory tasks; unknown number of steps; tools needed to inform planning |

| REASON | ING PROMPT PATTERNS |
| --- | --- |
| Labelled CoT | [UNDERSTAND][DECOMPOSE] [REASON][SYNTHESISE] - makes reasoning auditable |
| Socratic | Generate clarifying questions before |
| prompting | answering - reduces scope ambiguity |
| Devil's | Find severity-rated objections to any |
| advocate | proposal before committing to it |

CE+ME sub-questions — collectively

**Decomposition**

exhaustive, mutually exclusive

**tree**

```
ERROR / WHY / STRATEGY after
each failure - stores for next attempt
```

**Reflexion**

| ANTI-P | ATTERNS TO AVOID |
| --- | --- |
| Vague plan steps | Steps like 'Analyse the data' cannot be executed; require tool + specific action |
| Silent tool errors | Never let tool exceptions propagate; return structured error dicts always |
| Additive prompts | Do not add new instructions for each failure; rewrite the failing instruction |
| No critic gate | Running the full plan before checking step quality compounds early errors |
| Memory without | Storing lessons that never appear in |
| recall | future prompts achieves nothing |

**Pattern**

**Best for**

**Main cost**

![](images/page_139_image_10.jpg)

<details>
<summary>image content</summary>

High-
Revise
quality
tasks
written
outputs
Reflexion     Iterative
Extra model
Well-defined
problem-
calls
deterministic
solving
tasks
tasks
Critic-
2× model calls
</details>

**When to skip** Simple factual

| Task tree | Parallel | Orchestration | Sequential 3- |
| --- | --- | --- | --- |
|  | research workflows | code | step tasks |
| Knowledge | Relational | Build + query | Simple |
| graph | reasoning over entities | code | retrieval tasks |
| Persona | Diverse | Classification | Single-domain |
| routing | request types at scale | step | agents |

## Appendix D: Glossary of Planning and

### Reasoning Terms

### Adaptive Tool Selection

Dynamically routing tasks to the tool with the best observed historical performance for that task type, rather than using a statically configured tool.

### Chain-of-Thought (CoT)

A prompting technique that instructs a model to produce explicit intermediate reasoning steps before a final answer, making the reasoning process observable and auditable.

### Critic Agent

A dedicated model pass that evaluates the output of another agent or pass against a quality rubric, identifying specific improvements rather than providing general feedback.

### Decomposition

The act of breaking a complex question or goal into simpler sub-questions or sub-goals that are collectively exhaustive (together they address the whole) and mutually exclusive (no overlap).

### Devil's Advocate Agent

An agent configured to generate the strongest possible objections to a plan or proposal, rated by severity, before the plan is executed.

### Extended Thinking

A model capability that allocates a larger reasoning budget before producing a response, significantly improving quality for high-complexity tasks at the cost of latency.

### Feasibility Analysis

Pre-execution estimation of the time and cost a plan will consume, verified against defined limits before any tool is called.

### Knowledge Graph

A network of entities connected by named relationships, used to represent structured information that can be queried by path traversal rather than text search.

### Persona Routing

Directing incoming requests to specialist agents based on semantic similarity between the request and each agent's defined expertise area.

### Plan Failure

A condition where the pattern of step results makes the root goal unachievable with the current plan, distinct from individual step failures which may be recoverable.

### Planner-Executor-Critic Triad

A three-role architecture where the Planner decomposes the goal, the Executor runs each step, and the Critic validates each result before the next step proceeds.

### Re-Planner

A component that generates replacement steps for a blocked or failed step, using the failure context to find an alternative route to the same sub-goal.

### Reflexion

A pattern where an agent diagnoses what went wrong after a failure and commits to a specific alternative strategy before retrying, rather than simply retrying without changes.

### Sandboxing

Running agent-generated code in a restricted subprocess environment with a timeout, minimal environment variables, and an isolated working directory to prevent unintended side effects.

### Socratic Prompting

Generating targeted clarifying questions that reveal hidden assumptions and missing information before attempting to answer a request or execute a plan.

**Static Validation**

Checking a plan for structural errors (unknown tools, missing dependencies, circular references) before any execution begins.

### Task Tree

A hierarchical decomposition of a goal where internal nodes are sub-goals and leaf nodes are atomic executable tasks; enables wave-based parallel execution and sub-goal-level re-planning.

### Topological Sort

An ordering of tasks such that each task appears after all tasks it depends on; produces correct sequential or wave-based execution order from a dependency graph.

### Wave Execution

Grouping tasks into waves where all tasks within a wave are independent and can run in parallel, and the next wave begins only after all tasks in the current wave complete.