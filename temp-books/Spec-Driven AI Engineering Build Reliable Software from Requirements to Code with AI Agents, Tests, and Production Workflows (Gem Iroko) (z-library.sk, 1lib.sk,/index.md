![](assets/image_rsrcR03.jpg)

![插图](assets/image_rsrcR03.jpg)

Spec-Driven AI Engineering

Build Reliable Software from Requirements to Code with AI Agents, Tests, and Production Workflows

By Gem Iroko

A practical, self-contained guide to turning ideas into reliable software with specifications, AI agents, tests, reviews, deployment, and monitoring.

Copyright (c) 2026 Gem Iroko. All rights reserved.

No part of this publication may be reproduced, stored in a retrieval system, or transmitted in any form or by any means without prior written permission from the publisher or author, except for brief quotations used in reviews or educational commentary.

This book is written for educational and professional learning purposes. The examples, workflows, templates, and code-like structures are provided as practical guidance, not as a guarantee of fitness for any particular production system.

Technology changes quickly. Before you use any tool, command, package, platform, or workflow in a live environment, review the current documentation for that tool and test the workflow in a safe environment first.

All product names, trademarks, and registered trademarks mentioned in this book belong to their respective owners. Their use here is for identification and educational explanation only.

First Edition.\
Publisher: Gem Iroko\
Printed edition prepared for black-and-white paperback readability.

# Dedication

To every builder who wants AI to make software engineering clearer, safer, and more reliable - not more chaotic.

May this book help you turn vague ideas into well-specified systems, and may every project you build become easier to understand, test, review, deploy, and maintain.

# Acknowledgments

This book exists because software work is changing. Product managers are writing more technical requests. Developers are reviewing more AI-generated code. Teams are learning that speed without structure can create hidden risk. Spec-driven engineering is one practical answer to that challenge.

I am grateful to the engineers, product thinkers, testers, security reviewers, technical writers, and AI practitioners whose daily work shows that good software begins long before implementation.

Special appreciation goes to every reader who approaches AI-assisted development with discipline. When you choose clear requirements, measurable acceptance criteria, traceable tasks, and reviewable changes, you help make AI-assisted engineering more professional and dependable.

Finally, thank you to the builders who are not satisfied with shallow prompting. This book is for you: the reader who wants to understand the system, control the workflow, and build software that can survive real use.

Table of Contents

Dedication

Acknowledgments

Preface

How to Use This Book

Who This Book Is For

What You Will Build Throughout This Book

Recommended Tools and Development Environment

Suggested Project Workspace

PART I

Foundations of Spec-Driven AI Engineering

Chapter 1

Why Spec-Driven AI Engineering Matters

Chapter 2

From Ideas to Engineering Intent

Chapter 3

The Spec-Driven AI Engineering Lifecycle

Chapter 4

Setting Up the Spec-Driven AI Engineering Workspace

Part II

Requirements, Specifications, and System Design

Chapter 5

Writing Clear Software Requirements

Chapter 6

Building a Product Requirements Document

Chapter 7

Creating Technical Specifications

Chapter 8

Designing Software Architecture with AI Support

Chapter 9

Data Models, APIs, and Integration Specs

Chapter 10

Requirements Traceability from Spec to Code

Part III

AI Agents, Prompts, and Controlled Spec-to-Code Workflows

Chapter 11

Working with AI Coding Agents

Chapter 12

Context Engineering for AI Development

Chapter 13

Prompting from Specifications

Chapter 14

Turning Specifications into Engineering Tasks

Chapter 15

GitHub and Version Control for AI Agent Workflows

Chapter 16

Building the Spec-to-Code Pipeline

Part IV

Test-Driven and Quality-Driven AI Engineering

Chapter 17

Test Planning Before Code Generation

Chapter 18

Using AI to Generate and Improve Tests

Chapter 19

Debugging AI-Generated Software

Chapter 20

Code Review and Refactoring with AI Agents

Part V

Security, Reliability, and Production Workflows

Chapter 21

Security-First Spec-Driven Engineering

Chapter 22

Reliability and Error Handling

Chapter 23

Deployment Planning and DevOps Workflows

Chapter 24

Monitoring, Maintenance, and Spec Drift

Part VI

Real-World Spec-Driven AI Engineering Projects

Chapter 25

Project 1 - Building a Task Management App from Requirements to Tested Code

Chapter 26

Project 2 — Building an AI Customer Support System from Specs to Deployment

Chapter 27

Project 3 - Building a SaaS Analytics Dashboard with a Spec-First Workflow

Chapter 28

Capstone Project - Building a Production-Ready AI-Powered Web Application

Part VII

Scaling Spec-Driven AI Engineering

Chapter 29

Working with Product Managers, Developers, and AI Agents

Chapter 30

Building a Repeatable Spec-Driven AI Engineering System

A Small Request from the Author

Appendices

# Preface

AI coding agents can generate code quickly, but speed alone does not create reliable software. A fast agent can also create the wrong feature, miss a security rule, ignore an edge case, or produce code that looks correct until the first real user touches it.

This book gives you a disciplined way to use AI in software engineering. Instead of starting with a vague prompt and hoping for good code, you begin with intent, requirements, specifications, tasks, tests, review rules, deployment plans, and monitoring expectations. The AI agent becomes a builder inside your engineering system, not the system itself.

Spec-driven AI engineering is not about making the process heavy. It is about making the process clear. You write just enough structure to guide the work, reduce confusion, and make every AI-generated output easier to inspect.

Throughout this book, you will move from idea to requirements, from requirements to specifications, from specifications to tasks and tests, and from tested implementation to review, deployment, monitoring, and maintenance. Each step links to the next so you can build repeatable workflows for any project.

The examples are self-contained. You do not need an external repository to follow the book. When version control or GitHub-style workflows appear, they are explained as optional collaboration layers. The main value is the discipline: version your specs, connect changes to requirements, review AI output, and keep the system aligned after release.

<table class="class_s5A">
<thead class="class-0">
<tr>
<th class="class_s56-1">Core Promise of This Book<br />
You will learn how to control AI-assisted software development with clear artifacts: intent, requirements, specs, tasks, tests, code review rules, deployment plans, and maintenance loops.</th>
</tr>
</thead>
&#10;</table>

| Old Habit | Spec-Driven Alternative |
|----|----|
| Prompt the AI and accept the result | Write acceptance criteria, tests, and review rules before implementation |
| Treat generated code as finished | Treat generated code as a draft that must be tested and reviewed |
| Fix problems after users complain | Define logging, monitoring, and maintenance expectations early |
| Let requirements live in chat history | Store requirements and specs in reusable project documents |

# How to Use This Book

Read this book as a practical workflow, not as a collection of separate theory chapters. Each part builds on the one before it. If you follow the sequence, you will move from planning to implementation to production in a controlled way.

When you see a template, copy it into your project notes and fill it out. When you see a prompt box, adapt it to your own project. When you see a checklist, use it before accepting AI-generated work. The goal is not to memorize the book. The goal is to build a repeatable engineering habit.

You can use any AI coding assistant with this book. The method does not depend on one platform. What matters is that you give the agent clear context, boundaries, acceptance criteria, tests, and review instructions.

| If You Are... | Best Reading Path |
|----|----|
| New to AI-assisted software development | Read Chapters 1-16 in order, then complete Project 1 before moving to production topics. |
| Already using AI coding tools | Focus on Chapters 5-16, then use Chapters 17-24 to strengthen testing, review, security, deployment, and monitoring. |
| Building a real product | Start with the templates, complete the requirements and specs, then follow the project chapters as working examples. |
| Leading a team | Read Parts V-VII carefully and adapt the team workflow template for product, engineering, testing, and security review. |

<table class="class_s81">
<thead class="class-0">
<tr>
<th id="page_13" class="class_s56-1">Recommended Practice<br />
Do not ask an AI agent to build a feature until you can explain the requirement, acceptance criteria, expected tests, failure states, and review standard.</th>
</tr>
</thead>
&#10;</table>

# Who This Book Is For

This book is for you if you want to use AI coding agents without losing engineering discipline. You do not need to be an expert architect, but you should be willing to think before you generate code.

| Audience | What You Will Gain |
|----|----|
| Solo developer or indie builder | A complete process for turning ideas into structured, testable, deployable software. |
| Product manager | A practical bridge between product goals, requirements, acceptance criteria, and engineering execution. |
| Software developer | A safer way to prompt AI agents, review generated code, and refactor without breaking features. |
| QA or test engineer | A clear method for turning requirements into test plans before implementation begins. |
| Engineering lead | A repeatable workflow for team alignment, handoffs, review, quality gates, and spec maintenance. |
| Student or career switcher | A professional software engineering workflow that teaches how real systems move from idea to release. |

This book is not for someone who wants a magic prompt that replaces thinking. AI can accelerate implementation, but you still need judgment, structure, testing, and review.

# What You Will Build Throughout This Book

You will build more than code. You will build an engineering system. The chapters guide you through a chain of artifacts that make AI-generated work easier to control and improve.

![Image: image1.png](assets/image_rsrcR04.jpg)

Figure FM.1 - The book roadmap from idea to monitored production system.

| Part | Main Outcome |
|----|----|
| Part I - Foundations | You understand why specifications make AI-assisted development safer and more repeatable. |
| Part II - Requirements, Specs, and Design | You create engineering intent, PRDs, technical specs, architecture notes, APIs, data models, and traceability. |
| Part III - Agents, Prompts, and Workflows | You learn to give AI agents structured context, turn specs into tasks, and manage implementation work. |
| Part IV - Test and Quality | You plan tests before code, improve AI-generated tests, debug failures, and review/refactor safely. |
| Part V - Security and Production | You define security, reliability, deployment, monitoring, and maintenance expectations before release. |
| Part VI - Real-World Projects | You complete three project workflows and a capstone using the same spec-first method. |
| Part VII - Scaling the System | You adapt the method for teams, handoffs, quality metrics, and long-term repeatable use. |

# Recommended Tools and Development Environment

You can complete the book with a simple local setup. Use the tools you already know when possible. The workflow matters more than the brand of tool.

| Tool Area | Recommended Choice | Purpose |
|----|----|----|
| Text and specs | Any document editor or markdown editor | Write intent documents, PRDs, technical specs, checklists, and review notes. |
| Code editor | Any modern code editor | Edit source files, inspect generated code, run tests, and review changes. |
| AI assistant | Any AI coding or chat assistant | Generate drafts, propose tests, explain errors, and assist with implementation. |
| Version control | Local Git or another change-tracking method | Track specs, tasks, tests, code changes, and review decisions. |
| Runtime | Python and/or Node.js, depending on the project | Run examples, simple APIs, tests, and scripts. |
| Database | SQLite for learning; PostgreSQL for production-style thinking | Model application data and practice migration planning. |
| API testing | Browser, terminal, or API testing client | Check endpoints, payloads, errors, and authentication behavior. |
| Containerization | Docker-compatible container tooling, optional | Package and test deployment behavior in a repeatable environment. |

<table class="class_s81">
<thead class="class-0">
<tr>
<th class="class_s56-1">No External Repository Required<br />
This book is designed to be self-contained. You may use GitHub or another hosting service if you want collaboration features, but the core workflow can be practiced locally with the templates and examples inside the book.</th>
</tr>
</thead>
&#10;</table>

# Suggested Project Workspace

A clean project workspace keeps your specifications, tasks, tests, and code connected. The folder names below are suggestions. You may rename them, but keep the separation clear.

<table class="class_sEV">
<thead class="class-0">
<tr>
<th class="class_sER-2">spec-driven-project/<br />
  docs/<br />
    01-engineering-intent/<br />
    02-product-requirements/<br />
    03-technical-spec/<br />
    04-api-and-data-design/<br />
    05-test-specification/<br />
    06-security-and-reliability/<br />
    07-deployment-and-monitoring/<br />
    08-maintenance-and-spec-drift/<br />
  tasks/<br />
    agent-task-list.md<br />
    review-notes.md<br />
  app/<br />
    source-code-goes-here/<br />
  tests/<br />
    unit/<br />
    integration/<br />
    end-to-end/<br />
  changelog/<br />
    release-notes.md<br />
 </th>
</tr>
</thead>
&#10;</table>

You are now ready to begin the main book. Start with the first chapter and keep the central rule in mind: AI should not guess the engineering system. You define the system first, then use AI to help build within it.

<table class="class_sF3">
<thead class="class-0">
<tr>
<th class="class_s56-1">The One Rule to Remember<br />
Before code, write the spec. Before accepting code, run the tests. Before release, review the risks. After release, update the spec when reality changes.</th>
</tr>
</thead>
&#10;</table>

# PART I

# Foundations of Spec-Driven AI Engineering

# Chapter 1

# Why Spec-Driven AI Engineering Matters

Build reliable software by linking requirements, specifications, tasks, tests, code, review, and deployment.

AI can help you move faster, but speed without structure can produce fragile software. This chapter gives you the foundation for the entire book: you will learn why random AI coding breaks down, why requirements must come before implementation, and how a spec-driven workflow helps you guide AI agents toward reliable software instead of unpredictable output.

You will not start with a large system. You will start with a simple idea and learn how that idea becomes a requirement, a specification, a task, a test, and finally reviewed code. This step-by-step chain is the heart of Spec-Driven AI Engineering.

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Explain the difference between random AI coding and spec-driven AI engineering. | You need to know why structure improves AI output before you can apply the workflow. |
| Describe why vague prompts create weak software. | You will avoid asking AI agents to guess requirements, architecture, and quality rules. |
| Trace a simple feature from requirement to code. | You will see how every later chapter connects to the next stage of engineering work. |
| Understand your new role when working with AI coding agents. | You stay responsible for direction, constraints, quality, review, and release decisions. |
| Use the complete workflow that guides this book. | You will follow the same path in every project: idea, requirements, specs, tasks, tests, code, review, and deployment. |

<table class="class_sHF">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Learning Note: How to read this chapter</p>
<p>Read this chapter as your map for the whole book. Do not rush past the workflow. Every later chapter expands one part of the chain introduced here.</p></th>
</tr>
</thead>
&#10;</table>

## 1.1 The Problem with Random AI Coding

Random AI coding happens when you ask an AI assistant or coding agent to build software before you clearly define what the software must do. The prompt may sound simple: "Build me a task management app" or "Create a login system." The problem is that those prompts hide too many decisions.

A task management app can mean many things. It may need personal tasks, team tasks, priorities, due dates, comments, notifications, file uploads, permissions, reports, or admin controls. A login system may need password reset, account lockout, two-factor authentication, session expiry, email verification, audit logs, and role-based access. If you do not define those details, the AI fills the gaps with assumptions.

Assumptions are dangerous because they are invisible at first. The generated code may run, but you may later discover that it does not match the real product need. That is how fast code becomes expensive rework.

<table class="class_sHV">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Spec-Driven Rule: You cannot review what you never defined</p>
<p>If the requirement is vague, the code cannot be judged fairly. You may dislike the result, but the AI had no clear target. Spec-driven work gives the target first, then asks the AI to help you move toward it.</p></th>
</tr>
</thead>
&#10;</table>

| Random AI coding symptom | What it causes | Spec-driven correction |
|----|----|----|
| You start with a vague prompt. | The AI invents missing product rules. | Write the requirement before asking for code. |
| You ask for a complete app at once. | The AI produces too much code to review safely. | Break the work into small tasks. |
| You skip acceptance criteria. | You cannot tell whether the feature is finished. | Define success conditions before implementation. |
| You test only after the code exists. | Bugs are discovered late and are harder to isolate. | Plan tests from requirements before coding. |
| You accept changes without review. | Hidden security, data, and logic issues enter the project. | Review code against the spec before moving forward. |

The goal of this book is not to slow you down with paperwork. The goal is to help you move faster without losing control. A small, clear specification can prevent hours of debugging, rewriting, and arguing with AI-generated code.

![Image: image1.png](assets/image_rsrcR05.jpg)

Figure 1.1 Random AI coding moves quickly but depends on hidden assumptions. Spec-driven AI engineering gives the AI a structured path to follow.

## 1.2 Why "Vibe Coding" Breaks Down in Real Projects

"Vibe coding" is a casual way of describing software work where you keep prompting the AI until the result feels right. This can be useful for experiments, prototypes, or learning. It becomes weak when the project must serve real users, handle real data, or survive future changes.

A prototype can tolerate rough edges. A real project cannot. Once users depend on your software, you need predictable behavior. You need to know what each feature is supposed to do, what it must not do, what errors it should handle, and how you will prove it works.

The breakdown usually happens in stages. First, the AI produces something impressive. Then you ask for changes. The new changes conflict with earlier assumptions. You ask for fixes. The fixes create new issues. The project grows, but the structure does not grow with it. Eventually, nobody knows which behavior is intentional and which behavior is accidental.

| Prototype thinking | Production thinking |
|----|----|
| "Make it work quickly." | "Make it work correctly, safely, and repeatedly." |
| The AI can decide many details. | Important decisions must be written and reviewed. |
| Manual testing is enough. | Tests must verify defined requirements. |
| Architecture can be adjusted later. | Architecture choices affect security, scale, and maintenance. |
| If it looks good, it is probably fine. | If it matches the spec and passes tests, it is ready to review. |

This does not mean you should never explore with AI. Exploration is valuable. The mistake is treating exploration as engineering. In this book, you will use AI for both discovery and implementation, but you will separate the two activities. First you explore and clarify. Then you specify and build.

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Practical Rule: Exploration is not implementation</p>
<p>You can use AI to brainstorm features, compare designs, or discover edge cases. But once you decide what the project should do, you must turn that decision into a clear requirement before asking for implementation.</p></th>
</tr>
</thead>
&#10;</table>

## 1.3 What Spec-Driven AI Engineering Means

Spec-Driven AI Engineering is a practical workflow for building software with AI support by using specifications as the source of direction. A specification does not need to be a huge document. It can be a focused, structured description of what must be built, how it should behave, how it will be tested, and what limits the AI must respect.

The key idea is simple: before the AI writes or changes code, you give it a clear engineering target. That target may be a requirement, a product specification, a technical design, a task card, a test plan, or a review checklist. Each document narrows the work and reduces guessing.

In this book, spec-driven work follows this chain:

- Idea: the rough thing you want to build.
- Requirement: the behavior or quality the software must provide.
- Product specification: the user-facing scope, flows, and acceptance criteria.
- Technical specification: the architecture, data, APIs, security rules, and constraints.
- Task: the small engineering work item an AI agent or developer can complete.
- Test: the proof that the task satisfies the requirement.
- Code: the implementation that follows the spec.
- Review: the check that code, tests, and behavior match the original intent.
- Deployment: the controlled release of the reviewed work.

That chain gives you a simple way to measure progress. You are not finished because the AI generated files. You are finished when the implementation can be traced back to the requirement and verified by tests.

<table class="class_sPR">
<thead class="class-0">
<tr>
<th class="class_sPK-0"><p>Mini Example: One idea moving through the chain</p>
<p>Raw idea:<br />
Create a simple app where users can manage personal tasks.<br />
</p>
<p>Requirement:<br />
REQ-001: A signed-in user must be able to create a task with a title, optional description, and due date.<br />
</p>
<p>Acceptance criteria:<br />
- The title is required.<br />
- The due date is optional.<br />
- The task belongs only to the user who created it.<br />
- The app shows a clear error if the title is missing.<br />
</p>
<p>Implementation task:<br />
Build the task creation endpoint and validation logic for REQ-001.<br />
</p>
<p>Test case:<br />
When the title is missing, the endpoint returns a validation error and no task is saved.</p></th>
</tr>
</thead>
&#10;</table>

## 1.4 From Prompting to Engineering Discipline

Prompting is useful, but prompting alone is not a software engineering process. A prompt is an instruction. Engineering discipline is the system that tells you what to instruct, when to instruct it, how to verify the result, and how to prevent uncontrolled changes.

When you move from prompting to engineering discipline, you stop asking AI to own the project. You use AI as a capable assistant inside a controlled workflow. You define the goal. You define the boundaries. You decide what is acceptable. The AI helps you move faster inside those boundaries.

This is the difference between asking for a whole product and asking for one verified step.

| Weak prompt | Spec-driven prompt |
|----|----|
| Build a login system. | Using REQ-001 and the authentication technical spec below, implement only the email/password login endpoint. Do not add password reset, social login, or account roles. Generate unit tests for the acceptance criteria before implementation. |
| Make the app better. | Review the task creation workflow against the acceptance criteria. List missing validations first. Then propose only the smallest code changes needed to satisfy the requirement. |
| Fix the bugs. | Use the failing test output and the requirement below to identify the root cause. Explain the mismatch between expected behavior and current behavior before suggesting a patch. |

Notice the difference. The weak prompt gives the AI a large open space. The spec-driven prompt gives the AI a bounded job. It also tells the AI what not to do. Boundaries matter because AI agents are often helpful beyond the task, and that helpfulness can become uncontrolled scope creep.

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Key Idea: A good prompt is not a replacement for a good specification</p>
<p>The prompt tells the AI what to do next. The specification tells the AI what the software is supposed to become. You need both.</p></th>
</tr>
</thead>
&#10;</table>

## 1.5 Why Requirements Must Come Before Code

Requirements come before code because they define the standard that the code must satisfy. Without requirements, you may still get working code, but you cannot know whether it is the right code.

A requirement should be specific enough that you can test it. For example, "users should manage tasks" is not strong enough. It does not say what managing means. A better requirement says: "A signed-in user must be able to create, update, complete, and delete only their own tasks." That requirement tells you more about behavior, ownership, permissions, and future tests.

Requirements also protect you from accidental feature growth. If the requirement says personal tasks only, the AI should not add teams, comments, file uploads, or billing. Those may be useful later, but they are not part of the current scope.

| Requirement element | Beginner-friendly meaning | Example |
|----|----|----|
| Actor | Who uses the feature. | A signed-in user |
| Action | What the actor must be able to do. | create a task |
| Object | What the action affects. | a personal task |
| Rule | What must always be true. | the task belongs only to the creator |
| Acceptance criterion | How you know the feature works. | missing title returns a validation error |

A useful requirement becomes the seed for every later document. The product specification expands the user behavior. The technical specification explains the implementation approach. The task card defines the work. The test plan proves the behavior. The code implements the decision. The review checks that nothing drifted away from the original need.

![Image: image2.png](assets/image_rsrcR06.jpg)

Figure 1.2 A feature should be traceable from requirement to specification, task, test, code, and review.

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Quality Rule: Testability is the first quality filter</p>
<p>If you cannot test a requirement, rewrite it. A requirement that cannot be tested will eventually become a debate instead of an engineering target.</p></th>
</tr>
</thead>
&#10;</table>

## 1.6 How AI Agents Change Software Development

AI agents change software development because they can do more than answer questions. Depending on the tool you use, an agent may inspect files, propose changes, edit code, generate tests, run commands, explain failures, and suggest improvements. This makes the agent powerful, but it also increases the need for control.

A simple chatbot usually waits for your next message. A coding agent may continue working across several files. If your instruction is vague, the agent may make broad changes. If your instruction is specific, the agent can become a disciplined implementation partner.

In spec-driven AI engineering, you do not treat the agent as the project owner. You treat the agent as an assistant that receives bounded work. The specification is the boundary. The task card is the next move. The test plan is the proof. Your review is the quality gate.

| Agent capability | Risk without specs | How you control it |
|----|----|----|
| Generate code quickly | The code may solve the wrong problem. | Give the requirement and acceptance criteria first. |
| Modify several files | The agent may change unrelated areas. | Limit the task to specific files or modules. |
| Generate tests | The tests may only confirm the current implementation. | Ask for tests from requirements before code. |
| Explain errors | The explanation may guess without enough context. | Provide logs, expected behavior, and the related requirement. |
| Refactor code | The refactor may break hidden behavior. | Require tests and a clear refactoring goal. |

![Image: image3.png](assets/image_rsrcR07.jpg)

Figure 1.3 AI agents are most useful when requirements, specs, tasks, and tests act as guardrails.

This is why the book does not teach you to simply "ask better prompts." It teaches you to build a complete working system around the prompts. The prompt is only one part of the process.

## 1.7 The New Role of the Developer in AI-Assisted Engineering

AI does not remove your responsibility as a developer. It changes where your responsibility is most valuable. Instead of spending all your effort typing every line of code, you spend more effort defining the right problem, shaping the design, controlling the workflow, reviewing output, and protecting quality.

This new role requires discipline. You must be able to say: "This is the requirement. This is the scope. This is the design constraint. This is the test. This is the smallest safe change. This is not part of the task."

| Old emphasis | New emphasis with AI agents |
|----|----|
| Writing most code manually. | Directing, reviewing, and improving AI-assisted implementation. |
| Starting from implementation details. | Starting from requirements and acceptance criteria. |
| Testing after the feature is built. | Planning tests before code generation. |
| Relying on memory for project decisions. | Writing decisions into specs, task cards, and checklists. |
| Fixing issues after they spread. | Using traceability and review to catch drift early. |

You still need technical judgment. In fact, AI makes judgment more important. The faster code appears, the faster mistakes can enter the project. Your job is to make sure speed does not outrun clarity.

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Professional Rule: You are the engineer, not the passenger</p>
<p>An AI agent can draft, implement, test, and explain. But you are still responsible for direction, correctness, safety, and release decisions.</p></th>
</tr>
</thead>
&#10;</table>

## 1.8 The Complete Spec-Driven AI Engineering Workflow

The workflow used throughout this book is simple enough for beginners and structured enough for serious software work. You will use it repeatedly until it becomes natural.

- Step 1 - Capture the idea: Write the rough product or feature idea in plain language.
- Step 2 - Define requirements: Convert the idea into specific behavior, rules, constraints, and acceptance criteria.
- Step 3 - Write the product specification: Clarify the user flow, feature scope, out-of-scope items, and success conditions.
- Step 4 - Write the technical specification: Define architecture, data, APIs, validation, security, and error handling.
- Step 5 - Create tasks: Break the work into small, ordered, testable units.
- Step 6 - Plan tests: Write the checks that prove each requirement is satisfied.
- Step 7 - Generate or write code: Implement one task at a time using the spec and test plan as context.
- Step 8 - Review the result: Compare the implementation against the requirement, spec, and tests.
- Step 9 - Prepare for deployment: Check configuration, errors, logging, rollback, and production readiness.
- Step 10 - Maintain the spec: Update documentation when decisions or behavior change.

| Stage | Main question | Output you create |
|----|----|----|
| Idea | What are you trying to build? | Project brief |
| Requirements | What must the software do? | Requirement list with acceptance criteria |
| Product spec | How should the user experience work? | Product requirements document |
| Technical spec | How should the system be built? | Architecture, data, API, and security notes |
| Tasks | What is the next small change? | Agent-friendly task list |
| Tests | How will you prove it works? | Unit, integration, and user-flow tests |
| Code | What implements the task? | Focused implementation |
| Review | Does it match the spec? | Review notes and fixes |
| Deployment | Can it run safely outside your machine? | Deployment checklist |
| Maintenance | Did the spec stay current? | Updated documentation and decision log |

You can use this workflow whether you are working alone or with a team, whether the project is small or large, and whether you use a simple AI assistant or a more advanced coding agent. The important thing is that you never ask AI to guess the whole project at once.

<table class="class_sPR">
<thead class="class-0">
<tr>
<th class="class_sPK-0"><p>Template: A small task card an AI agent can follow</p>
<p>Spec-driven task card:<br />
</p>
<p>Task ID: TASK-001<br />
Related requirement: REQ-001<br />
Goal: Implement task creation for signed-in users.<br />
Scope:<br />
- Create task with title, optional description, and optional due date.<br />
- Save the task under the current user's account.<br />
- Return validation error when title is missing.<br />
Out of scope:<br />
- Team tasks<br />
- Notifications<br />
- File attachments<br />
Tests required:<br />
- Valid task is created successfully.<br />
- Missing title returns validation error.<br />
- User cannot create a task for another account.<br />
Review checklist:<br />
- Code matches REQ-001.<br />
- No unrelated feature was added.<br />
- Tests pass.<br />
- Error messages are clear.</p></th>
</tr>
</thead>
&#10;</table>

## 1.9 What You Will Learn in This Book

This book will guide you through the full journey from a rough idea to a production-ready software workflow. You will not be asked to depend on external companion files. The templates, prompts, examples, task cards, checklists, and project materials you need will be included directly in the book.

You will begin by learning how to write requirements and product specifications. Then you will learn how to create technical specifications, architecture decisions, data models, API contracts, task plans, and test plans. After that, you will learn how to use AI agents within those boundaries to implement features, debug failures, review code, prepare deployment, and maintain the system after release.

The goal is not to make you dependent on AI. The goal is to help you become a better engineering leader for AI-assisted work. You will learn how to direct the machine instead of being directed by its output.

As you move through the book, keep one question in mind:

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>Reflection: The central question</p>
<p>Can this feature be traced from requirement to specification, task, test, code, review, and deployment? If the answer is yes, you are practicing Spec-Driven AI Engineering. If the answer is no, there is a gap to fix.</p></th>
</tr>
</thead>
&#10;</table>

### Key Takeaways

- Random AI coding is fast, but it often hides assumptions that become bugs, rework, and confusion.
- Spec-driven AI engineering gives the AI a clear target before it writes or changes code.
- Requirements must come before code because they define what correct behavior means.
- A good workflow connects idea, requirement, specification, task, test, code, review, deployment, and maintenance.
- AI agents are powerful, but they need guardrails: specs, task cards, test plans, and human review.
- Your role shifts from typing every line to directing, constraining, reviewing, and improving the work.

### Review Questions

1.  Why does a vague prompt often produce weak software?
2.  What is the difference between exploration and implementation?
3.  Why should a requirement be testable?
4.  What is the purpose of a task card in an AI-assisted workflow?
5.  How does traceability help you find missing or incomplete work?
6.  What responsibilities remain with you even when an AI agent writes code?

### Practical Exercises

Use these exercises to practice the core idea of the chapter. Keep your answers short and specific. The purpose is not to write a long document. The purpose is to make the next engineering step clear.

| Exercise | Your task | Suggested direction |
|----|----|----|
| 1\. Rewrite a vague prompt | Turn "Build me a notes app" into one clear requirement with acceptance criteria. | Define the actor, action, object, business rule, and success condition. |
| 2\. Create a task card | Create one small task for implementing the note creation feature. | State the scope, out-of-scope items, required tests, and review checklist. |
| 3\. Find hidden assumptions | List five questions the AI would need answered before building the notes app. | Think about authentication, storage, validation, permissions, and deletion rules. |
| 4\. Trace one feature | Trace note creation from requirement to test. | Write REQ-001, TASK-001, and one test case. |

<table class="class_s14F">
<thead class="class-0">
<tr>
<th class="class_sPK-0"><p>Model Answer: A vague prompt rewritten as a requirement</p>
<p>Suggested answer for Exercise 1:<br />
</p>
<p>REQ-001: A signed-in user must be able to create a personal note with a required title and optional body text.<br />
</p>
<p>Acceptance criteria:<br />
- The title is required.<br />
- The body text is optional.<br />
- The note belongs only to the signed-in user.<br />
- The system returns a clear validation error when the title is missing.<br />
- The new note appears in the user's personal notes list after creation.</p></th>
</tr>
</thead>
&#10;</table>

### Chapter Checklist

- You can explain why random AI coding creates risk.
- You can describe the spec-driven workflow in the correct order.
- You can turn a rough idea into one clear requirement.
- You can explain why tests should be planned before implementation.
- You can describe how an AI agent should be controlled with specs, tasks, and review.
- You understand that every chapter in this book builds on the requirement-to-code chain.

### In Summary

Spec-Driven AI Engineering helps you move from unpredictable AI output to controlled software delivery. Instead of asking an AI agent to guess the product, you define requirements, specifications, tasks, and tests first. This chapter showed why vague prompts create hidden assumptions, why requirements must come before code, and why AI agents become safer when they work inside guardrails. In the next chapter, you will take the first practical step: turning a rough idea into clear engineering intent.

# Chapter 2

# From Ideas to Engineering Intent

Turn a rough idea into a clear build direction before you ask an AI agent to create software.

In Chapter 1, you saw why random AI coding creates fragile software. This chapter gives you the first practical skill in the spec-driven workflow: turning a rough idea into engineering intent.

Engineering intent is the clear build direction that sits between an idea and a formal specification. It does not describe every screen, database table, or function. Instead, it explains what problem you are solving, who you are solving it for, what outcome matters, what constraints must be respected, and what kind of system should be built next.

You will use this chapter every time you begin a new project. Before you write requirements, before you prompt an AI agent, and before you create tasks, you will first clarify intent.

<table class="class_s15G">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>BEGINNER RULE</p>
<p>Do not ask an AI agent to build from a vague idea. First, convert the idea into engineering intent. A clear intent document becomes the starting point for requirements, specifications, tasks, tests, and code.</p></td>
</tr>
</tbody>
</table>

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Separate a raw idea from a build-ready direction. | You avoid asking AI to guess important product decisions. |
| Define the real problem before choosing features. | You reduce waste and avoid building the wrong system. |
| Identify users, goals, and constraints. | You make the software useful, realistic, and testable. |
| Write an Engineering Intent Document. | You create the bridge from idea to requirements. |
| Turn one rough app idea into a clear build direction. | You practice the same workflow used throughout the book. |

![A diagram showing raw idea moving through clarified problem and users, goals, constraints to engineering intent.](assets/image_rsrcR08.jpg)

Figure 2.1: A raw idea becomes useful only after you clarify the problem, users, goals, and constraints.

## 2.1 Understanding the Raw Product Idea

Every software project starts as a rough idea. The idea may come from a business owner, a customer complaint, a team meeting, your own observation, or a quick message such as, "I need an app that helps people manage tasks."

That sentence sounds useful, but it is not ready for engineering work. It does not tell you who will use the app, what problem it solves, what features are required, what must be excluded, how success will be measured, or what limits the system must respect.

A raw idea is valuable because it contains direction. It is risky because it also hides assumptions. Your first job is not to code. Your first job is to make the hidden assumptions visible.

| Raw idea question | What you are trying to uncover |
|----|----|
| Who is this for? | The actual user, not just the person requesting the system. |
| What problem hurts enough to solve? | The business or user pain behind the project. |
| What outcome should improve? | The measurable result the software should produce. |
| What must the system not do? | Boundaries that prevent scope creep. |
| What constraints already exist? | Budget, time, device, data, security, process, or team limits. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt box 2.1 — Clarify a raw idea</p>
<p>You are helping me clarify a raw software idea before writing requirements.<br />
Idea: [paste the idea here]<br />
Ask me the smallest set of questions needed to identify the problem, users, goals, constraints, and scope boundaries. Do not design the solution yet.</p></td>
</tr>
</tbody>
</table>

## 2.2 Separating Vision from Implementation

A common beginner mistake is to mix the product vision with implementation decisions too early. Vision explains what the software should achieve. Implementation explains how you might build it.

For example, "small businesses need to track customer orders more accurately" is vision. "Build it with a dashboard, a PostgreSQL database, and a payment integration" is implementation. Both matter, but they do not belong in the same thinking stage.

If you jump into implementation too early, you may choose tools, screens, or data structures before you understand the real problem. Spec-driven AI engineering slows you down at the right moment so that you can move faster later.

![A diagram comparing vision with implementation decisions.](assets/image_rsrcR09.jpg)

Figure 2.2: Keep the vision clear before you commit to implementation choices.

| Vision statement | Implementation statement |
|----|----|
| You want customers to place orders without calling the office. | You may need an order form, database, notifications, and admin dashboard. |
| You want students to find class materials faster. | You may need search, categories, file upload, and access control. |
| You want support agents to answer repeated questions faster. | You may need a knowledge base, retrieval workflow, and conversation logs. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>PRACTICAL RULE</p>
<p>Write the vision in plain language first. Then write possible implementation ideas separately. This protects you from forcing a solution before the problem is clear.</p></td>
</tr>
</tbody>
</table>

## 2.3 Defining the Problem Clearly

A weak project begins with a feature request. A strong project begins with a problem statement. A feature request says what someone thinks should be built. A problem statement explains why something needs to be built.

You can use a simple formula: Who is affected, what difficulty do they face, what happens because of that difficulty, and what improvement should the software create?

This formula keeps you focused on the real need. It also gives your AI agent better context later because the agent can reason from the problem instead of guessing from a feature name.

| Weak problem statement | Stronger problem statement |
|----|----|
| We need a task app. | Small project teams lose track of task ownership and deadlines, which causes missed work and repeated status meetings. The system should help each person see assigned work, due dates, and progress clearly. |
| We need a chatbot. | Support staff answer the same basic questions every day, which slows response time. The system should help customers get accurate answers from approved knowledge before escalating to a person. |
| We need a dashboard. | Managers cannot see sales, refunds, and customer activity in one place, which delays decisions. The system should summarize key metrics in a clear daily view. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt box 2.2 — Improve a problem statement</p>
<p>Rewrite this vague software request as a clear problem statement.<br />
Request: [paste request]<br />
Use this structure: affected user, current difficulty, consequence, desired improvement. Keep it specific and do not invent features.</p></td>
</tr>
</tbody>
</table>

## 2.4 Identifying Users, Goals, and Constraints

After you define the problem, you need to identify three things: users, goals, and constraints. These three elements prevent the project from becoming too broad.

Users tell you who the system must serve. Goals tell you what success looks like. Constraints tell you what limits the design. Without these three elements, your specification will look complete while still being unclear.

Do not describe users as "everyone." A system built for everyone usually satisfies no one well. Start with the primary user, then add secondary users only when their needs are different enough to matter.

| Element | Question to answer | Example |
|----|----|----|
| Primary user | Who uses the system most often? | A project team member who updates assigned tasks. |
| Secondary user | Who reviews, manages, or supports the system? | A team lead who checks progress and deadlines. |
| Goal | What should improve after the system exists? | Fewer missed deadlines and clearer task ownership. |
| Constraint | What must limit the design? | The first version must work on mobile and desktop browsers. |
| Risk | What could make the project fail? | Users may ignore the app if updating tasks takes too long. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>IMPORTANT DISTINCTION</p>
<p>A goal is not the same as a feature. "Create task comments" is a feature. "Make task discussions easier to follow" is a goal. Features are design choices. Goals explain the result you want.</p></td>
</tr>
</tbody>
</table>

## 2.5 Turning Business Needs into Software Direction

Business needs are usually written in human language: reduce delays, improve reporting, serve customers faster, avoid errors, save money, increase trust, or make work easier. Your job is to translate those needs into software direction.

Software direction does not yet mean final code. It means you can now say what type of system should be specified. You can identify the main capabilities, the important data, the user actions, and the quality expectations.

This step is where the project starts becoming buildable. The business need becomes a product direction, the product direction becomes requirements, and the requirements later become tasks and tests.

| Business need | Software direction |
|----|----|
| Reduce missed deadlines. | Build task ownership, due date tracking, reminders, and progress visibility. |
| Answer customer questions faster. | Build a controlled support assistant that retrieves answers from approved knowledge. |
| Improve daily decision-making. | Build a dashboard that summarizes the most important metrics and changes. |
| Reduce manual approval delays. | Build a workflow system with status tracking, review steps, and audit history. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt box 2.3 — Translate business need into software direction</p>
<p>Convert this business need into software direction.<br />
Business need: [paste need]<br />
Return: primary users, main capabilities, key data, quality expectations, and what should be excluded from the first version.</p></td>
</tr>
</tbody>
</table>

## 2.6 Avoiding Ambiguous Project Requests

Ambiguity is one of the biggest causes of poor AI-generated software. AI agents are very good at filling gaps. The problem is that they may fill those gaps differently from what you actually need.

Your goal is not to remove every unknown before you start. That would be unrealistic. Your goal is to remove dangerous ambiguity: the type of unclear statement that can cause the wrong feature, wrong workflow, wrong data model, or wrong security behavior.

When a request feels simple, test it by asking what could be interpreted in more than one way. If different people could build different systems from the same sentence, the request is not clear enough yet.

| Ambiguous request | Why it is dangerous | Clearer version |
|----|----|----|
| Users can create tasks. | It does not define fields, ownership, deadlines, or permissions. | A signed-in user can create a task with title, description, due date, priority, and assignee. |
| Admins can manage users. | It does not say what manage means. | An admin can view users, deactivate accounts, reset roles, and see account status. |
| The dashboard should show reports. | It does not define the reports or time period. | The dashboard shows daily totals for active users, completed tasks, overdue tasks, and new comments. |
| The app should be secure. | It is too broad to test. | The app requires login, role-based access, input validation, and safe error messages. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>AMBIGUITY TEST</p>
<p>Before moving forward, ask: Could two competent developers build two different things from this instruction? If yes, the instruction needs more detail.</p></td>
</tr>
</tbody>
</table>

## 2.7 Writing an Engineering Intent Document

The Engineering Intent Document is the first formal artifact in your spec-driven workflow. It is shorter than a product requirements document and simpler than a technical specification. Its job is to capture the build direction before you expand it into detailed requirements.

Think of it as a one-page agreement with yourself. It tells you what you are trying to build, why it matters, who it is for, what success means, what should be included first, what should wait, and what limits the project.

This document is also a strong input for AI. Instead of prompting from a vague idea, you can give the AI agent a clear intent document and ask it to help generate requirements, user stories, acceptance criteria, or a technical specification.

![A diagram showing the core parts of an Engineering Intent Document.](assets/image_rsrcR0A.jpg)

Figure 2.3: The Engineering Intent Document gives every later specification a stable foundation.

| Engineering Intent field | What to write |
|----|----|
| Project name | A simple working name for the system. |
| Problem statement | The pain, consequence, and desired improvement. |
| Primary users | The people who will use the system most often. |
| Business or user goals | The outcomes the system should improve. |
| Core capabilities | The first set of capabilities the system must support. |
| Out of scope | Features or ideas you will not build in the first version. |
| Constraints | Limits involving time, device, data, security, budget, or process. |
| Success criteria | How you will know the first version is useful. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt box 2.4 — Create an Engineering Intent Document</p>
<p>Use the information below to draft an Engineering Intent Document.<br />
Project idea: [paste idea]<br />
Known users: [paste users]<br />
Known business need: [paste business need]<br />
Known constraints: [paste constraints]<br />
Return a concise document with: problem statement, users, goals, core capabilities, out of scope, constraints, risks, and success criteria.</p></td>
</tr>
</tbody>
</table>

## 2.8 Practical Example: Turning a Rough App Idea into a Clear Build Direction

Now you will walk through the full process using a simple example. The rough idea is: "Build an app that helps small teams manage tasks."

This idea is useful, but it is not ready for AI coding. If you gave it directly to an AI agent, the agent would probably create a generic task app. It might work, but it may not match the team problem you actually care about.

The step-by-step improvement below shows how the idea becomes engineering intent.

| Step | Question | Answer for the example |
|----|----|----|
| 1 | Who is affected? | Small teams with 3 to 15 members. |
| 2 | What problem do they face? | They lose track of task ownership, due dates, and progress. |
| 3 | What happens because of the problem? | Deadlines are missed and meetings are spent asking for status updates. |
| 4 | What outcome should improve? | Each team member should know what to do next and team leads should see progress quickly. |
| 5 | What should the first version include? | Tasks, assignees, due dates, status, priority, comments, and a basic dashboard. |
| 6 | What should wait? | File uploads, chat, billing, calendar sync, and advanced automation. |
| 7 | What constraints matter? | The first version should be simple enough for a small team to start using without training. |

| Engineering Intent Document | Filled example |
|----|----|
| Project name | TeamTask Lite |
| Problem statement | Small teams lose track of task ownership, due dates, and progress. This causes missed deadlines and repeated status meetings. The system should make responsibilities and progress visible in one simple workspace. |
| Primary users | Team members who create, update, and complete tasks. |
| Secondary users | Team leads who review progress and identify blocked work. |
| Core capabilities | Create tasks, assign owners, set due dates, set status, add priority, comment on tasks, and view a simple progress dashboard. |
| Out of scope | Billing, file uploads, private chat, calendar sync, advanced analytics, and mobile app store release. |
| Constraints | The first version must be simple, browser-based, and understandable without formal training. |
| Success criteria | A team member can create and update a task in under one minute, and a team lead can see overdue and completed tasks from the dashboard. |

At this point, you still have not written code. That is intentional. You now have enough direction to write requirements. You know the problem, users, first version, exclusions, constraints, and success criteria.

In the next chapter, this kind of intent becomes part of the full Spec-Driven AI Engineering lifecycle. Later, you will expand it into requirements, product specifications, technical design, task lists, tests, and implementation steps.

<table class="class_s1NW">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>SELF-CHECK</p>
<p>If your Engineering Intent Document does not make the next step easier, it is too vague. A good intent document should make requirements easier to write, not harder.</p></td>
</tr>
</tbody>
</table>

## Key takeaways

• A raw idea is not ready for engineering work until you clarify the problem, users, goals, constraints, and scope.

• Vision explains what outcome the software should create; implementation explains how you might build it.

• A clear problem statement is stronger than a feature request because it explains why the software matters.

• Ambiguity is dangerous because AI agents will fill gaps with assumptions.

• The Engineering Intent Document is the bridge between a rough idea and formal requirements.

## Chapter checklist

| Before you move to requirements, confirm that you have: | Done |
|---------------------------------------------------------|------|
| A clear problem statement.                              | ☐    |
| Defined primary and secondary users.                    | ☐    |
| Separated vision from implementation details.           | ☐    |
| Listed first-version capabilities.                      | ☐    |
| Listed what is out of scope.                            | ☐    |
| Identified constraints and risks.                       | ☐    |
| Defined simple success criteria.                        | ☐    |

## Review questions

1\. Why should you avoid prompting an AI agent directly from a raw idea?

2\. What is the difference between vision and implementation?

3\. Why is a problem statement usually stronger than a feature request?

4\. What makes a project request ambiguous?

5\. What is the purpose of an Engineering Intent Document?

## Practical exercises

| Exercise | What you should produce |
|----|----|
| Take a vague idea such as "build a school management app" and rewrite it as a problem statement. | One clear problem statement using affected user, difficulty, consequence, and desired improvement. |
| List users, goals, and constraints for a small inventory app. | A three-column table with at least two users, three goals, and three constraints. |
| Write your own Engineering Intent Document for a project you want to build. | A concise one-page document using the template from this chapter. |

## In Summary

This chapter showed you how to turn a rough idea into engineering intent. You learned that a raw idea is useful but incomplete. It needs clarification before it can become requirements, specifications, tasks, tests, or code.

You also learned how to separate vision from implementation, define the problem clearly, identify users, goals, and constraints, and avoid ambiguous project requests. The Engineering Intent Document gives you a simple but powerful bridge between the idea stage and the specification stage.

In the next chapter, you will connect this intent to the full Spec-Driven AI Engineering lifecycle so you can see how each artifact leads to the next one.

# Chapter 3

# The Spec-Driven AI Engineering Lifecycle

Move step by step from intent to requirements, specs, tasks, tests, code, deployment, and continuous improvement.

In Chapter 2, you learned how to turn a rough idea into an Engineering Intent Document. That document gives you the first stable direction for a project. This chapter shows you what happens next.

The Spec-Driven AI Engineering lifecycle is a step-by-step workflow that helps you move from intent to requirements, product specification, technical design, task planning, test planning, implementation, review, deployment, and maintenance. Each stage creates an artifact that supports the next stage.

You do not need to master every stage at once. You will learn the full path first, then practice the stages deeply in later chapters. The goal here is simple: you should always know where you are in the workflow and what the next useful document should be.

<table class="class_s15G">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>BEGINNER RULE</p>
<p>Do not let the AI agent choose the lifecycle for you. You decide the stage, provide the correct artifact, and ask the agent to help only with the current step.</p></th>
</tr>
</thead>
&#10;</table>

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Explain the full Spec-Driven AI Engineering lifecycle. | You understand how each stage connects to the next. |
| Identify the purpose of each stage. | You know what should be created before moving forward. |
| Connect requirements, specs, tasks, tests, and code. | You prevent missing features and weak implementation. |
| Use stage gates to control AI-assisted development. | You reduce guessing, drift, and uncontrolled code changes. |
| Place AI agents correctly inside the lifecycle. | You use AI as an assistant without giving up engineering control. |

![Diagram showing the Spec-Driven AI Engineering lifecycle from engineering intent through maintenance and improvement.](assets/image_rsrcR0B.jpg)

Figure 3.1: The lifecycle keeps your AI-assisted project moving through controlled stages instead of random coding sessions.

## 3.1 The Role of Specifications in Modern Software

A specification is a written agreement about what the software should do, how it should behave, and what limits it must respect. In traditional development, specifications help people coordinate. In AI-assisted development, specifications do something even more important: they control what the AI is allowed to assume.

Modern software is rarely one file or one feature. It includes users, permissions, workflows, data, APIs, errors, tests, deployment settings, and future maintenance. If you ask an AI agent to build from a vague prompt, it may create code that looks useful but does not match the real project.

A good specification gives you memory, control, and traceability. It remembers decisions. It controls implementation choices. It lets you trace a feature from the original need to the final code and tests.

| Specification role | What it gives you | Why AI needs it |
|----|----|----|
| Project memory | A record of decisions, constraints, and expected behavior. | The agent does not have to guess what was already decided. |
| Control system | Boundaries for what should and should not be built. | The agent is less likely to add random features. |
| Communication tool | A shared source of truth for product, design, code, and testing. | The agent receives clearer context and fewer mixed instructions. |
| Quality reference | A way to check whether the software matches the intent. | The output can be reviewed against something concrete. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>KEY IDEA</p>
<p>Specifications are not extra paperwork. In AI engineering, specifications are the steering wheel. Without them, the agent may move quickly in the wrong direction.</p></th>
</tr>
</thead>
&#10;</table>

## 3.2 The Requirements Stage

The requirements stage answers the question: What must the system do? It is the first stage where your project becomes testable. You take the Engineering Intent Document and convert it into clear statements of expected behavior.

A requirement should be specific enough that you can later decide whether it has been satisfied. If a requirement cannot be tested, it is usually too vague.

At this stage, avoid implementation details. Do not decide the database, framework, or deployment method yet. Focus on user actions, system behavior, business rules, permissions, constraints, and acceptance criteria.

| Input | Main work | Output | Done when |
|----|----|----|----|
| Engineering Intent Document | Convert goals and capabilities into clear required behavior. | Requirements list with acceptance criteria. | You can test each requirement later. |

| Weak requirement | Better requirement |
|----|----|
| The app should manage tasks. | A signed-in user can create a task with title, description, assignee, due date, priority, and status. |
| The dashboard should be useful. | A team lead can view overdue, completed, and in-progress tasks from one dashboard screen. |
| The system should be secure. | Only authenticated users can access project tasks, and only project members can view tasks in that project. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 3.1 - Draft requirements from intent</p>
<p>Use this Engineering Intent Document to draft clear software requirements.<br />
Intent: [paste intent document]<br />
Return functional requirements, non-functional requirements, business rules, permissions, constraints, and acceptance criteria. Do not choose implementation tools yet.</p></th>
</tr>
</thead>
&#10;</table>

## 3.3 The Product Specification Stage

The product specification stage answers the question: How should the software work for the user? Requirements tell you what the system must do. The product specification explains the user experience, feature scope, workflows, and success conditions.

This stage is important because software is not only logic. It is also the way a user moves through a task. If the workflow is unclear, the AI agent may create screens or interactions that satisfy the requirement technically but feel confusing in practice.

Your product specification should describe user roles, user journeys, major screens, feature boundaries, and first-version priorities. It should also make clear what is not included yet.

| Product spec element | Question it answers                                 |
|----------------------|-----------------------------------------------------|
| User role            | Who is using this part of the system?               |
| User goal            | What is the user trying to accomplish?              |
| User journey         | What steps does the user take from start to finish? |
| Feature scope        | What belongs in the first version?                  |
| Out of scope         | What should the AI not build yet?                   |
| Success measure      | How will you know the experience works?             |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>STAGE GATE</p>
<p>Do not move into technical design until the main user flows and first-version scope are clear. If the workflow is unclear, the architecture will be built on unstable assumptions.</p></th>
</tr>
</thead>
&#10;</table>

## 3.4 The Technical Design Stage

The technical design stage answers the question: How should the system be built? This is where you translate product behavior into engineering structure.

You define the architecture, data model, API contracts, validation rules, authentication approach, error handling, performance expectations, and important trade-offs. You do not need to over-design. You need enough structure so implementation does not become guesswork.

This is also where AI can be useful as a reviewer. You can ask it to compare possible designs, identify missing risks, or check whether your design matches the requirements. You should still make the final engineering decision.

| Technical design area | What you define |
|----|----|
| Architecture | Major parts of the system and how they interact. |
| Data model | Entities, fields, relationships, and constraints. |
| APIs | Endpoints, request data, response data, and errors. |
| Security | Authentication, authorization, validation, and sensitive data handling. |
| Reliability | Expected failures, recovery paths, logs, and retries. |
| Performance | Expected load, response time goals, and bottlenecks to avoid. |

![Diagram showing stages from intent to review with traceability across artifacts.](assets/image_rsrcR0C.jpg)

Figure 3.2: Each stage produces an artifact that supports the next stage and preserves traceability.

## 3.5 The Task Planning Stage

The task planning stage answers the question: What should be built first, second, and next? A technical specification may describe the system, but an AI agent still needs small, controlled work items.

A good task is small enough to complete and review. It has a clear purpose, a clear input, a clear expected output, and a clear test or acceptance check. This matters because large vague tasks encourage the agent to change too much at once.

Task planning turns the technical specification into an ordered build path. It protects the project from scope creep and makes review easier.

| Task field          | What to write                               |
|---------------------|---------------------------------------------|
| Task ID             | A short label such as TASK-001.             |
| Goal                | The specific outcome of the task.           |
| Related requirement | The requirement this task supports.         |
| Files or modules    | Where the change should happen, when known. |
| Acceptance check    | How you will know the task is complete.     |
| Do not change       | Boundaries that prevent unnecessary edits.  |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 3.2 - Turn a spec into tasks</p>
<p>Use the technical specification below to create an ordered task plan.<br />
Technical specification: [paste spec]<br />
Each task must include: task ID, goal, related requirement, expected output, acceptance check, and do-not-change boundaries. Keep each task small enough to review.</p></th>
</tr>
</thead>
&#10;</table>

## 3.6 The Test Planning Stage

The test planning stage answers the question: How will you prove the software works? This stage should happen before implementation because tests force you to clarify expected behavior.

You do not need to write every final test before coding starts, but you should know what must be verified. At minimum, you need acceptance tests for the main requirements, unit tests for important logic, integration tests for connected parts, and failure tests for risky behavior.

When you plan tests before implementation, you give the AI agent a target. The agent is no longer just writing code that looks correct. It is writing code that must satisfy defined checks.

| Test type | What it checks | Example |
|----|----|----|
| Acceptance test | The requirement works from the user or business view. | A team member can create a task and assign it to another user. |
| Unit test | A small piece of logic behaves correctly. | A due-date validator rejects dates in the past. |
| Integration test | Two or more parts work together. | The task form saves data through the API and returns the created task. |
| Failure test | The system handles errors safely. | A non-member cannot view a private project task. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>QUALITY RULE</p>
<p>If you cannot describe how to test a requirement, you probably do not understand the requirement well enough yet.</p></th>
</tr>
</thead>
&#10;</table>

## 3.7 The Implementation Stage

The implementation stage answers the question: How will the planned tasks become working software? This is the stage where coding finally happens.

In spec-driven AI engineering, implementation is not the beginning of the project. It is the result of earlier clarification. The agent should receive a focused task, the related requirements, the relevant design section, the expected tests, and the boundaries for what should not change.

Work in small steps. After each task, review the result before moving to the next one. This keeps the project stable and makes mistakes easier to find.

| Before implementation | During implementation | After implementation |
|----|----|----|
| Provide task, requirement, design notes, and tests. | Limit the agent to the task and relevant files. | Review output against the requirement and tests. |
| Confirm what should not be changed. | Ask for explanation of important choices. | Update the task status and record any spec changes. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 3.3 - Implement one controlled task</p>
<p>Implement only this task.<br />
Task: [paste task]<br />
Related requirement: [paste requirement]<br />
Relevant design notes: [paste design notes]<br />
Expected tests or checks: [paste tests]<br />
Boundaries: Do not change unrelated files, do not add unrequested features, and explain any assumption before applying it.</p></th>
</tr>
</thead>
&#10;</table>

## 3.8 The Review and Deployment Stage

The review and deployment stage answers the question: Is the software safe and ready to run outside your development environment? Review comes before deployment because working code is not always correct code.

Review checks whether the implementation matches the requirements, follows the technical design, passes the test plan, handles errors safely, and avoids unapproved changes. Deployment prepares the system to run in a real environment with configuration, data, logs, and rollback planning.

For a beginner, the most important idea is this: do not deploy simply because the code runs. Deploy only after you can connect the code back to the spec and show that the expected checks pass.

| Review question | What you are checking |
|----|----|
| Does it match the requirement? | The implemented behavior satisfies the original requirement. |
| Does it follow the design? | The implementation respects the planned architecture and data model. |
| Do the tests pass? | Expected behavior and important failures are verified. |
| Were unrelated changes made? | The agent did not modify areas outside the task. |
| Is deployment prepared? | Configuration, environment variables, data migration, logs, and rollback are considered. |

## 3.9 The Maintenance and Improvement Stage

The maintenance and improvement stage answers the question: How will the system stay correct after it changes? Software does not stop evolving after deployment. Users find problems, business needs change, bugs appear, and new features become necessary.

This is where many projects lose their connection to the original plan. The code changes, but the specs stay old. Over time, nobody knows whether the documentation describes the current system or a past version. This is called spec drift.

To prevent spec drift, update the relevant requirement, product spec, technical spec, task list, or test plan whenever the behavior changes. You do not need to rewrite everything. You need to keep the important artifacts aligned with reality.

| Change type | Artifact to update |
|----|----|
| A new user behavior is added. | Requirements and product specification. |
| A data field or relationship changes. | Technical specification and data model. |
| A new security rule is added. | Requirements, technical specification, and test plan. |
| A bug reveals missing expected behavior. | Requirement, test plan, and task history. |
| Deployment process changes. | Deployment checklist and maintenance notes. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>MAINTENANCE RULE</p>
<p>When behavior changes, update the spec. If the spec does not change with the system, it slowly stops being useful.</p></th>
</tr>
</thead>
&#10;</table>

## 3.10 How AI Agents Fit into Each Stage

AI agents can help at every stage, but they should not control every stage. You remain responsible for direction, approval, and judgment. The agent can ask questions, draft documents, suggest tasks, generate tests, write code, explain errors, and review outputs against the spec.

The safest way to use an agent is to assign it a stage-specific role. Do not say, "Build the whole app." Say, "Review this Engineering Intent Document for missing users, goals, and constraints," or "Generate test cases from these acceptance criteria."

A stage-specific instruction keeps the agent focused. It also makes the output easier to review because you know what kind of help you requested.

![Diagram showing that you direct the work, specs constrain the work, and AI agents assist.](assets/image_rsrcR0D.jpg)

Figure 3.3: You direct the work, specifications constrain the work, and AI agents assist inside those boundaries.

| Lifecycle stage | Useful AI role | What you should review |
|----|----|----|
| Engineering intent | Clarifying assistant | Missing users, goals, constraints, and scope boundaries. |
| Requirements | Requirements drafter | Vague, untestable, or conflicting requirements. |
| Product specification | Workflow assistant | User journeys, scope, and out-of-scope features. |
| Technical design | Design reviewer | Architecture risks, missing data, APIs, and security gaps. |
| Task planning | Task planner | Task size, order, dependencies, and acceptance checks. |
| Test planning | Test generator | Shallow tests, missing failure cases, and unclear expected results. |
| Implementation | Coding assistant | Unapproved changes, missing tests, and design violations. |
| Review/deployment | Review assistant | Requirement coverage, risks, deployment readiness, and rollback needs. |
| Maintenance | Change analyst | Spec drift, missing documentation updates, and regression risks. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 3.4 - Stage gate review</p>
<p>Act as a spec-driven AI engineering reviewer.<br />
Current stage: [stage name]<br />
Artifact: [paste artifact]<br />
Check whether this artifact is ready for the next stage. Identify missing information, vague statements, risky assumptions, and the exact corrections needed. Do not move to implementation.</p></th>
</tr>
</thead>
&#10;</table>

## Lifecycle map you can reuse

| Stage | Main question | Main artifact | Move forward when |
|----|----|----|----|
| Intent | Why should this exist? | Engineering Intent Document | The problem, users, goals, scope, and constraints are clear. |
| Requirements | What must it do? | Requirements list | Each requirement is specific and testable. |
| Product spec | How should it work for users? | Product specification | User flows and feature boundaries are clear. |
| Technical design | How should it be built? | Technical specification | Architecture, data, APIs, security, and errors are defined. |
| Tasks | What should be built next? | Task plan | Tasks are small, ordered, and reviewable. |
| Tests | How will it be verified? | Test plan | Expected behavior and failure cases are covered. |
| Implementation | What code should change? | Working code | The task is completed within its boundaries. |
| Review/deployment | Is it ready to run? | Review and deployment checklist | Code matches the spec and deployment risks are handled. |
| Maintenance | How will it stay correct? | Updated specs and maintenance notes | Changes are reflected in the right artifacts. |

## Key takeaways

\- The lifecycle gives you a controlled path from intent to working software.

\- Each stage should produce an artifact that supports the next stage.

\- Requirements define what the system must do; product specs define how it should work for users; technical specs define how it should be built.

\- Task planning and test planning protect you from large, vague AI coding requests.

\- Implementation should happen in small controlled tasks, not broad uncontrolled prompts.

\- Maintenance keeps specs aligned with the real system and prevents spec drift.

\- AI agents are assistants inside the lifecycle, not replacements for your engineering judgment.

## Chapter checklist

| Before you move to the next chapter, confirm that you can:    | Done  |
|---------------------------------------------------------------|-------|
| Explain the purpose of each lifecycle stage.                  | \[ \] |
| Name the main artifact created by each stage.                 | \[ \] |
| Describe how requirements connect to tasks, tests, and code.  | \[ \] |
| Explain why implementation should not come first.             | \[ \] |
| Use a stage gate review before moving forward.                | \[ \] |
| Explain how an AI agent should assist without taking control. | \[ \] |

## Review questions

1\. Why does spec-driven AI engineering use stages instead of jumping directly into code?

2\. What is the difference between requirements, product specification, and technical design?

3\. Why should test planning happen before implementation?

4\. What is spec drift, and why is it dangerous?

5\. How should you use AI agents safely at each lifecycle stage?

## Practical exercises

| Exercise | What you should produce |
|----|----|
| Choose a simple app idea and place it into the lifecycle. | A one-row summary for each stage: intent, requirements, product spec, technical design, tasks, tests, implementation, review, and maintenance. |
| Take one requirement and trace it through the lifecycle. | A short chain showing requirement -\> task -\> test -\> implementation review. |
| Write a stage gate prompt for the requirements stage. | A prompt that asks an AI agent to review requirements for clarity, testability, missing rules, and ambiguity. |

## In Summary

This chapter showed you the full Spec-Driven AI Engineering lifecycle. You saw how the Engineering Intent Document leads into requirements, product specifications, technical design, task planning, test planning, implementation, review, deployment, and maintenance.

The key lesson is that each stage should create something useful for the next stage. When you follow this chain, you reduce ambiguity and make AI-assisted development easier to control.

In the next chapter, you will set up the workspace that supports this lifecycle. You will organize project folders, specification files, task files, test files, and agent instruction files so everything stays contained inside your project.

# Chapter 4

# Setting Up the Spec-Driven AI Engineering Workspace

Create a clean local workspace where specs, tasks, tests, code, and agent instructions stay organized from the first day.

In Chapter 3, you learned the full lifecycle: intent, requirements, product specification, technical design, tasks, tests, implementation, review, deployment, and maintenance. This chapter turns that lifecycle into a practical workspace you can use immediately.

A workspace is more than a folder on your computer. It is the place where you keep the project direction, the specifications, the task list, the test plan, the code, and the rules that guide your AI assistant. If the workspace is messy, the AI assistant receives messy context and produces messy output.

Everything in this chapter stays inside the book and inside your local project folder. You do not need an external repository, a companion download, or an online platform to follow the workflow. You will build a repeatable structure that can support any small or medium software project.

<table class="class_s15G">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>BEGINNER RULE</p>
<p>Do not start a new AI-assisted project with only a blank prompt. Start with a workspace that separates intent, specs, tasks, tests, code, and review notes.</p></th>
</tr>
</thead>
&#10;</table>

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Choose an AI coding assistant based on the kind of work you need. | You avoid treating every tool as if it does the same job. |
| Set up a clean local project workspace. | You keep documents, tasks, tests, and code from becoming mixed together. |
| Create folders for specs, tasks, tests, agent context, review, and operations. | You make it easier for both you and the AI assistant to find the right context. |
| Write an agent instruction file. | You give the AI assistant clear rules before it touches the project. |
| Use local change tracking without depending on any external repository. | You can preserve history, compare changes, and stay in control. |
| Apply a reusable workspace template. | You can begin new projects with less confusion and fewer missing pieces. |

![Diagram of a local spec-driven workspace with folders for docs, tasks, tests, source code, review, agent instructions, and operations.](assets/image_rsrcR0E.jpg)

Figure 4.1: A clean workspace separates specifications, tasks, tests, code, agent instructions, review notes, and operations files.

## 4.1 Choosing Your AI Coding Assistant

Your AI coding assistant is the tool that helps you draft specifications, create tasks, generate tests, write code, explain errors, and review changes. You do not need the most advanced tool to learn spec-driven AI engineering. You need a tool you can control.

A beginner mistake is choosing a tool only because it can generate code quickly. Speed is useful, but control is more important. The assistant should allow you to provide project context, ask focused questions, review output, and stop before it changes too much.

Think of the assistant as a skilled junior teammate. It can help you move faster, but it needs clear instructions, boundaries, examples, and review.

| Assistant type | Best use | Watch out for |
|----|----|----|
| Chat assistant | Explaining concepts, drafting requirements, improving prompts, reviewing small snippets. | It may not understand your full project unless you paste the right context. |
| Editor assistant | Suggesting code inside your editor and helping with small implementation tasks. | It can produce local improvements while missing larger design rules. |
| Agentic coding assistant | Planning and changing multiple files under instruction. | It can overreach if task boundaries are weak. |
| Testing assistant | Drafting unit, integration, and failure test cases from requirements. | It may generate shallow tests unless acceptance criteria are clear. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>SELECTION RULE</p>
<p>Choose the simplest assistant that can help with the current stage. You do not need an agentic tool for every task. Sometimes a normal chat assistant is safer for requirements and review.</p></th>
</tr>
</thead>
&#10;</table>

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 4.1 - Compare AI assistant fit</p>
<p>I am setting up a spec-driven AI engineering workflow.<br />
Project type: [describe project]<br />
My skill level: beginner<br />
Current stage: [intent, requirements, specs, tasks, tests, code, review]<br />
Compare what type of AI assistant is appropriate for this stage and explain the safest way to use it. Do not recommend external files or downloads.</p></th>
</tr>
</thead>
&#10;</table>

## 4.2 Setting Up the Project Repository

In this book, a project repository simply means your local project workspace: the folder where your documents, tasks, tests, code, and notes live together. It does not mean you must publish anything online.

Your goal is to create one controlled place for the project. If your requirements are in one folder, your prompts are in another app, your tasks are in a note file, and your code is somewhere else, you will lose traceability. The AI assistant will also receive incomplete context.

Start every project with a local root folder. Give it a short name that describes the product, not the technology. For example, use task-manager instead of react-fastapi-test because the product identity will last longer than the first technology choice.

| Workspace rule | Good example | Weak example |
|----|----|----|
| Use one project root. | task-manager/ | files scattered across Desktop, Downloads, and Notes. |
| Name by product purpose. | support-ticket-system/ | python-ai-app-v2-final-new/. |
| Keep specs beside code. | project/docs and project/src. | requirements in a separate document nobody updates. |
| Keep tasks small and visible. | project/tasks/TASK-001.md. | a long prompt history with no task records. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Local project root example</p>
<p>task-manager/<br />
  docs/<br />
  tasks/<br />
  tests/<br />
  src/<br />
  review/<br />
  agent/<br />
  ops/</p></th>
</tr>
</thead>
&#10;</table>

## 4.3 Creating a Clean Project Folder Structure

A clean folder structure helps you answer one question quickly: Where does this kind of information belong? When every artifact has a home, the project becomes easier to review, easier to explain, and easier to give to an AI assistant as context.

Do not create too many folders at the beginning. You need enough structure to separate responsibilities, but not so much structure that a beginner gets lost. The recommended structure below is intentionally simple.

The structure works because it mirrors the lifecycle from Chapter 3. Your docs folder holds intent and specs. Your tasks folder holds work items. Your tests folder holds quality checks. Your src folder holds implementation. Your review folder records what was accepted, rejected, or changed.

| Folder | Purpose | Typical contents |
|----|----|----|
| /docs | Stores project direction and specifications. | intent.md, requirements.md, product-spec.md, technical-spec.md. |
| /tasks | Stores small controlled work items for you or the AI assistant. | TASK-001.md, TASK-002.md, task-index.md. |
| /tests | Stores test plans, expected checks, and test cases. | test-plan.md, acceptance-tests.md, failure-tests.md. |
| /src | Stores the application code. | frontend, backend, scripts, modules, or app files. |
| /review | Stores review notes and decision records. | review-log.md, change-log.md, decisions.md. |
| /agent | Stores AI assistant instructions and context summaries. | AGENT.md, context-pack.md, prompt-library.md. |
| /ops | Stores deployment and maintenance notes. | deployment-checklist.md, maintenance-notes.md. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>KEEP IT SIMPLE</p>
<p>You can add more folders later, but do not begin with a complex enterprise structure. Start with the folders that support the workflow you are actually using.</p></th>
</tr>
</thead>
&#10;</table>

## 4.4 Creating a /docs Folder for Specifications

The /docs folder is the memory of your project. It keeps the documents that explain why the software exists, what it must do, how it should work, and how it should be built.

For a beginner, the most important rule is this: do not put every idea into one giant document. Separate documents by purpose. This makes it easier to give the AI assistant only the context it needs for the current task.

You can write these documents in plain text, Markdown, or a word processor. The format matters less than clarity and consistency. The book will include the full templates directly in later chapters and appendices.

| File | Purpose | When you use it |
|----|----|----|
| intent.md | Captures problem, users, goals, scope, and constraints. | Before writing requirements. |
| requirements.md | Lists functional and non-functional requirements. | Before product and technical specs. |
| product-spec.md | Explains user flows, feature scope, and user experience. | Before design and implementation. |
| technical-spec.md | Defines architecture, data, APIs, security, and errors. | Before task planning and coding. |
| traceability.md | Links requirements to tasks, tests, and code areas. | Throughout the project. |
| decisions.md | Records important design trade-offs. | Whenever you choose one option over another. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>/docs starter files</p>
<p>docs/<br />
  intent.md<br />
  requirements.md<br />
  product-spec.md<br />
  technical-spec.md<br />
  traceability.md<br />
  decisions.md</p></th>
</tr>
</thead>
&#10;</table>

## 4.5 Creating a /tasks Folder for Agent Work Items

The /tasks folder holds the small work items that guide implementation. This folder is important because AI assistants perform better when you give them one focused task at a time.

A task file should not be a vague instruction like build authentication. It should explain the goal, the related requirement, the expected output, the boundaries, and the checks that prove the task is complete.

When you keep tasks as separate files, you also create a useful history of what the project attempted. This makes review easier and prevents the same unclear request from being repeated again and again.

| Task file section | What you write |
|----|----|
| Task ID | A short identifier such as TASK-001. |
| Goal | The specific outcome you want. |
| Related requirement | The requirement this task supports. |
| Inputs | Spec sections, files, or test notes the assistant should use. |
| Expected output | What should exist after the task is complete. |
| Boundaries | What the assistant must not change. |
| Acceptance check | How you will verify completion. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>TASK-001.md starter template</p>
<p># TASK-001: [short task name]<br />
</p>
<p>Goal:<br />
[what this task should accomplish]<br />
</p>
<p>Related requirement:<br />
[REQ-ID and short description]<br />
</p>
<p>Inputs:<br />
- [spec section]<br />
- [test note]<br />
</p>
<p>Expected output:<br />
[what should exist after the task]<br />
</p>
<p>Boundaries:<br />
- Do not change unrelated files.<br />
- Do not add unrequested features.<br />
</p>
<p>Acceptance check:<br />
[how you will verify the task]</p></th>
</tr>
</thead>
&#10;</table>

## 4.6 Creating a /tests Folder for Quality Control

The /tests folder holds the checks that prove the software behaves correctly. Even before you write code, you can use this folder to describe what must be tested.

Do not wait until the end of a project to think about testing. In spec-driven AI engineering, tests are part of the design. They help you clarify expected behavior before implementation begins.

Your first test files can be simple written checklists. Later, those checklists can become automated tests. The key is to make expected behavior visible early.

| Test file | Purpose |
|----|----|
| test-plan.md | Summarizes the overall testing strategy. |
| acceptance-tests.md | Checks whether requirements work from the user or business view. |
| unit-tests.md | Lists important logic that should be tested in isolation. |
| integration-tests.md | Checks whether connected parts work together. |
| failure-tests.md | Checks invalid inputs, permissions, missing data, and error paths. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 4.2 - Create a test checklist from requirements</p>
<p>Use the requirements below to create a beginner-friendly test checklist.<br />
Requirements: [paste requirements]<br />
Return acceptance tests, unit test ideas, integration test ideas, and failure tests. Each test must say what action is performed and what result is expected.</p></th>
</tr>
</thead>
&#10;</table>

## 4.7 Creating Agent Instruction Files

An agent instruction file tells your AI assistant how to behave inside the project. It is one of the most important files in a spec-driven workspace because it sets the rules before code generation starts.

You can name the file AGENT.md, assistant-rules.md, or project-instructions.md. The name is less important than the content. The file should explain the project goal, the current stage, the folders to use, the style rules, the testing expectations, and the boundaries.

The instruction file should be short enough to reuse often. If it becomes too long, the assistant may ignore parts of it. Keep the rules practical and direct.

![Diagram showing how an agent instruction file receives project context and creates guardrails for allowed tasks, do-not-change rules, and review checklists.](assets/image_rsrcR0F.jpg)

Figure 4.2: The agent instruction file turns project context and boundaries into practical guardrails for AI-assisted work.

<table class="class_s2X8">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>AGENT.md starter template</p>
<p># AGENT INSTRUCTIONS<br />
</p>
<p>Project goal:<br />
[one paragraph describing the product]<br />
</p>
<p>Current stage:<br />
[intent, requirements, specification, task planning, testing, implementation, review]<br />
</p>
<p>Use these folders:<br />
- docs/ for specifications<br />
- tasks/ for work items<br />
- tests/ for quality checks<br />
- src/ for code<br />
- review/ for review notes<br />
</p>
<p>Rules:<br />
1. Follow the current task only.<br />
2. Do not add unrequested features.<br />
3. Do not change unrelated files.<br />
4. Ask before making assumptions that affect scope, security, data, or architecture.<br />
5. Explain important changes in simple language.<br />
6. Connect every implementation change to a requirement and a test check.<br />
</p>
<p>Output format:<br />
- Summary of changes<br />
- Files affected<br />
- Requirement covered<br />
- Tests or checks to run<br />
- Risks or assumptions</p></th>
</tr>
</thead>
&#10;</table>

<table class="class_s2XF">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 4.3 - Improve an agent instruction file</p>
<p>Review this agent instruction file for a beginner spec-driven AI engineering project.<br />
Instruction file: [paste AGENT.md]<br />
Find vague rules, missing boundaries, missing test expectations, and anything that could allow the assistant to make uncontrolled changes. Return a cleaner version.</p></th>
</tr>
</thead>
&#10;</table>

## 4.8 Using Git to Track Specs, Code, and Changes

Git is a version control tool. You can use it locally on your own computer to track changes in specs, tasks, tests, code, and review notes. This book does not require GitHub or any external repository.

You can still learn the core idea even if you do not use Git yet: every important change should leave a record. When a requirement changes, record it. When an agent completes a task, record it. When you accept or reject a change, record why.

If you choose to use Git locally, think of it as a project time machine. It lets you save meaningful checkpoints and return to earlier versions if something goes wrong.

| Tracking method | Best for beginners | How to use it |
|----|----|----|
| Simple change log | If you are not ready for Git. | Write dated entries in review/change-log.md. |
| Local Git | If you want version history without publishing online. | Commit after meaningful spec, task, test, or code changes. |
| Manual snapshots | If you need a simple backup method. | Copy the project folder before major changes and label it clearly. |

| Change type | Suggested local commit or log message |
|----|----|
| New intent document | Add engineering intent for task manager project. |
| Updated requirements | Refine task creation requirements and acceptance criteria. |
| New task file | Add TASK-001 for task creation API. |
| Test plan added | Add acceptance and failure tests for task creation. |
| Implementation completed | Implement TASK-001 task creation workflow. |
| Review notes added | Record review results for TASK-001. |

![Diagram showing a local change tracking loop from updating specs to creating tasks, running the agent, testing, reviewing changes, recording decisions, and committing locally.](assets/image_rsrcR0G.jpg)

Figure 4.3: Local change tracking helps you keep specs, tasks, tests, code, and review notes aligned without depending on an external repository.

<table class="class_s1NW">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>NO EXTERNAL DEPENDENCY</p>
<p>This book will not ask you to download a repository or depend on an online platform. Local tracking is enough for learning the workflow and completing the projects inside the book.</p></th>
</tr>
</thead>
&#10;</table>

## 4.9 Recommended Workspace Template

You now have the pieces of a complete workspace. The template below is the starting point you can reuse for every project in this book.

Do not worry if some files are empty at the beginning. Empty files are placeholders that remind you what needs to be created as the project moves through the lifecycle.

The most important habit is consistency. Use the same structure each time so your project remains easy to understand, easy to review, and easy to guide with AI assistance.

<table class="class_s30F">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Recommended workspace template</p>
<p>project-name/<br />
  docs/<br />
    intent.md<br />
    requirements.md<br />
    product-spec.md<br />
    technical-spec.md<br />
    traceability.md<br />
    decisions.md<br />
  tasks/<br />
    task-index.md<br />
    TASK-001.md<br />
  tests/<br />
    test-plan.md<br />
    acceptance-tests.md<br />
    unit-tests.md<br />
    integration-tests.md<br />
    failure-tests.md<br />
  src/<br />
    README.md<br />
  review/<br />
    change-log.md<br />
    review-log.md<br />
  agent/<br />
    AGENT.md<br />
    context-pack.md<br />
    prompt-library.md<br />
  ops/<br />
    deployment-checklist.md<br />
    maintenance-notes.md</p></th>
</tr>
</thead>
&#10;</table>

| When you start a new project | What to do first |
|----|----|
| Step 1 | Create the project-name folder. |
| Step 2 | Create the seven main folders: docs, tasks, tests, src, review, agent, and ops. |
| Step 3 | Write the Engineering Intent Document in docs/intent.md. |
| Step 4 | Create AGENT.md with project rules and boundaries. |
| Step 5 | Create task-index.md so every future task has a record. |
| Step 6 | Create test-plan.md before implementation begins. |
| Step 7 | Use change-log.md to record important changes and decisions. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt box 4.4 - Generate a workspace plan</p>
<p>I am starting a new spec-driven AI engineering project.<br />
Project idea: [describe idea]<br />
Create a local workspace plan using docs, tasks, tests, src, review, agent, and ops. For each folder, list the first files I should create and what each file should contain. Keep everything self-contained inside the book workflow.</p></th>
</tr>
</thead>
&#10;</table>

## Key takeaways

\- A clean workspace gives your AI assistant clean context.

\- A project repository in this book means a local project workspace, not an external online repository.

\- Separate folders help you keep intent, requirements, specs, tasks, tests, code, review notes, agent instructions, and operations notes organized.

\- The /docs folder is the memory of the project.

\- The /tasks folder keeps AI work small, focused, and reviewable.

\- The /tests folder makes expected behavior visible before implementation.

\- The agent instruction file gives your AI assistant boundaries and output rules.

\- Local change tracking is enough for learning and for completing the projects inside this book.

## Chapter checklist

| Before you move to the next chapter, confirm that you can: | Done |
|----|----|
| Explain why a clean workspace matters in AI-assisted development. | \[ \] |
| Choose a suitable AI assistant for the current stage. | \[ \] |
| Create a local project root folder. | \[ \] |
| Create docs, tasks, tests, src, review, agent, and ops folders. | \[ \] |
| Write a starter AGENT.md instruction file. | \[ \] |
| Create a simple change-log.md file for tracking decisions. | \[ \] |
| Explain how local Git can track changes without using an external repository. | \[ \] |

## Review questions

1\. Why should specs, tasks, tests, and code be stored in separate places?

2\. What is the difference between a local project workspace and an external online repository?

3\. Why is an agent instruction file important before implementation starts?

4\. What should be included in a good task file?

5\. How can you track important changes even if you do not use Git?

## Practical exercises

| Exercise | What you should produce |
|----|----|
| Create a workspace for a task manager app. | A folder tree with docs, tasks, tests, src, review, agent, and ops. |
| Write a starter AGENT.md file. | A one-page instruction file with project goal, current stage, folders, rules, and output format. |
| Create TASK-001.md for a simple feature. | A task file with goal, related requirement, inputs, expected output, boundaries, and acceptance check. |
| Create a test-plan.md checklist. | Acceptance, unit, integration, and failure test ideas for one feature. |

## In Summary

This chapter showed you how to set up the workspace that supports spec-driven AI engineering. You learned how to choose an assistant, create a local project root, separate folders by purpose, create specification files, write task files, plan tests, and define agent instructions.

The main lesson is simple: structure comes before assistance. If your workspace is clear, your AI assistant receives better context and produces more controllable output.

In the next chapter, you will begin writing clear software requirements. The workspace you created here will give those requirements a proper home and connect them to the rest of the engineering workflow.

# Part II

# Requirements, Specifications, and System Design

# Chapter 5

# Writing Clear Software Requirements

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<table class="class_s1NW">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>CHAPTER PROMISE</p>
<p>By the end of this chapter, you will know how to turn a loose idea into clear software requirements that an AI assistant can understand, that you can test, and that you can carry into product specs, technical design, tasks, and code without losing control.</p></td>
</tr>
</tbody>
</table>

In Chapter 4, you set up a workspace where specifications, tasks, tests, and code can stay organized. Now you will fill that workspace with the most important input of all: clear requirements. A requirement tells you what the software must do, how well it must work, who it must serve, and what limits it must respect.

This chapter keeps the process beginner-friendly. You will start with simple wording, then add structure. You will learn how to write functional requirements, non-functional requirements, user roles, business rules, constraints, and acceptance criteria. These pieces will become the foundation for the product requirements document in Chapter 6.

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Write useful requirements using clear, testable language. | AI agents produce better output when your instructions are specific. |
| Separate functional and non-functional requirements. | You avoid mixing features with quality expectations. |
| Define user roles and permissions before design begins. | You prevent access-control confusion later in development. |
| Capture business rules and system constraints. | You keep policy decisions separate from code decisions. |
| Write acceptance criteria for each requirement. | You can test whether the software actually meets the requirement. |

<table class="class_s377">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>HOW THIS CHAPTER CONNECTS</p>
<p>Chapter 2 gave you the Engineering Intent Document. Chapter 3 showed the full lifecycle. Chapter 4 gave you the workspace. In this chapter, you create the first serious engineering artifact inside that workspace: requirements.md. In Chapter 6, you will use these requirements to build a Product Requirements Document.</p></td>
</tr>
</tbody>
</table>

![Image: image1.png](assets/image_rsrcR0H.jpg)

Figure 5.1: A useful requirement must be clear, testable, bounded, and traceable.

## 5.1 What Makes a Requirement Useful

A requirement is not just a wish. It is a clear statement about what the software must do or how it must behave. If you cannot test it, limit it, or connect it to later work, it is not ready for AI-assisted development.

A useful requirement has four qualities. It is clear, so you can understand it without guessing. It is testable, so you can prove whether it has been satisfied. It is bounded, so it does not secretly expand into many features. It is traceable, so you can connect it to tasks, tests, and code later.

| Weak wording | Stronger requirement | Why the stronger version is better |
|----|----|----|
| The app should be easy to use. | The app must allow a new user to create an account in three steps or fewer. | It replaces vague quality language with observable behavior. |
| Users should manage tasks. | A team member must be able to create, edit, complete, and delete their own tasks. | It states the actor and the actions clearly. |
| The system should be fast. | The task list page must load within two seconds for up to 500 tasks. | It makes performance measurable. |

<table class="class_s377">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>BEGINNER RULE</p>
<p>Write each requirement as if a careful developer, tester, or AI agent will ask: Who is this for? What exactly must happen? How will I know it works? What is outside the scope?</p></td>
</tr>
</tbody>
</table>

![Image: image2.png](assets/image_rsrcR0J.jpg)

Figure 5.2: Clear software direction comes from several requirement types working together.

## 5.2 Functional Requirements

Functional requirements describe what the system must do. They are the feature-level behaviors you expect the software to provide. When you ask an AI agent to build a feature, functional requirements become the main source of direction.

A good functional requirement usually includes an actor, an action, an object, and a result. For example: “A project manager must be able to assign a task to a team member so the team member can see their responsibility.”

| Element | Question to ask | Example |
|----|----|----|
| Actor | Who performs the action? | Project manager |
| Action | What must they do? | Assign a task |
| Object | What is being acted on? | A task record |
| Result | What should happen after the action? | The assigned user can see the task |

<table class="class_s2N5">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Functional requirement format</p>
<p>REQ-F-001: [Actor] must be able to [action] [object] so that [business or user outcome].<br />
</p>
<p>Example:<br />
REQ-F-001: A team member must be able to create a task with a title, description, due date, and status so that work can be tracked clearly.</p></td>
</tr>
</tbody>
</table>

## 5.3 Non-Functional Requirements

Non-functional requirements describe how well the system must work. They do not usually describe a feature. Instead, they describe quality conditions such as speed, security, reliability, accessibility, usability, privacy, and maintainability.

Many beginner projects fail because non-functional requirements are ignored until the end. In spec-driven AI engineering, you state them early so the AI assistant does not build something that works only in the easiest situation.

| Category | Requirement example |
|----|----|
| Performance | The dashboard must load within three seconds for a workspace with up to 1,000 tasks. |
| Security | Only authenticated users may access workspace data. |
| Reliability | If task creation fails, the system must show an error and preserve the user’s input. |
| Usability | A new user must be able to create their first task without reading a separate manual. |
| Maintainability | Task-related logic must be separated from user-authentication logic. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>DO NOT WRITE IMPOSSIBLE QUALITY CLAIMS</p>
<p>Avoid statements such as “the app must never fail” or “the system must always be fast.” Replace them with measurable expectations, known limits, and graceful failure behavior.</p></td>
</tr>
</tbody>
</table>

## 5.4 User Roles and Permissions

User roles define who uses the system. Permissions define what each role can do. If you skip this step, the AI assistant may build features that expose data to the wrong users or allow actions that should be restricted.

You do not need a complex permission system at the beginning. You need a clear table that shows each role, what the role can do, and what the role must not do.

| Role | Can do | Cannot do |
|----|----|----|
| Owner | Create workspace, invite users, manage billing, delete workspace. | Bypass audit rules or view another workspace. |
| Project manager | Create projects, assign tasks, update project settings. | Manage billing or delete the workspace. |
| Team member | Create tasks, update assigned tasks, comment on work. | Invite users or change workspace settings. |
| Viewer | Read permitted projects and tasks. | Create, edit, delete, or assign tasks. |

<table class="class_s2N5">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Role requirement example</p>
<p>REQ-R-001: The system must support four roles: Owner, Project Manager, Team Member, and Viewer.<br />
REQ-R-002: A Viewer must be able to read assigned project information but must not create, edit, assign, or delete tasks.</p></td>
</tr>
</tbody>
</table>

## 5.5 Business Rules

Business rules are decisions about how the organization or product should operate. They are not just technical choices. They describe policies the software must enforce.

A business rule should be written separately from code instructions. This helps you avoid hiding policy decisions inside implementation details. When the rule changes, you can update the spec first, then update the affected tests and code.

| Business rule | Why it matters |
|----|----|
| A completed task cannot be edited unless it is reopened. | Protects completed work from accidental changes. |
| Only an Owner can delete a workspace. | Prevents destructive actions by lower-permission users. |
| A task due date cannot be earlier than today when the task is created. | Prevents invalid planning data. |
| A user can belong to multiple workspaces, but workspace data must remain separate. | Protects data boundaries. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt Box: Extract Business Rules</p>
<p>You are helping me prepare software requirements.<br />
</p>
<p>Project idea:<br />
[paste the project idea]<br />
</p>
<p>List the business rules that the system should enforce.<br />
Do not write code.<br />
For each rule, explain what user behavior it controls and what could go wrong if the rule is missing.</p></td>
</tr>
</tbody>
</table>

## 5.6 System Constraints

A constraint is a fixed condition that limits the solution. Constraints may come from budget, deadlines, technology choices, compliance needs, device support, team skills, hosting limits, or integration requirements.

Constraints are important because AI agents often invent ideal solutions. Your job is to state the real-world limits before implementation begins.

| Constraint type | Example |
|----|----|
| Technology | The frontend must be built with plain HTML, CSS, and JavaScript for the first version. |
| Time | The first working version must be small enough to build in one week. |
| Data | The system must not store payment card details. |
| Environment | The application must run on a low-cost cloud instance. |
| Integration | The system must export task data as CSV. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>PRACTICAL WARNING</p>
<p>Do not let a constraint become an excuse for poor design. A constraint should guide the solution, not lower your quality standards.</p></td>
</tr>
</tbody>
</table>

## 5.7 Acceptance Criteria

Acceptance criteria describe how you will know a requirement has been met. They turn a requirement into something testable. Without acceptance criteria, you may think a feature is done while the AI assistant has only built part of it.

A simple way to write acceptance criteria is the Given-When-Then format. Given describes the starting condition. When describes the action. Then describes the expected result.

| Requirement | Acceptance criteria |
|----|----|
| A team member must be able to create a task. | Given a signed-in team member, when they submit a valid task form, then the task is saved and shown in the task list. |
| A viewer must not edit tasks. | Given a signed-in viewer, when they open a task, then edit controls are hidden or disabled. |
| Task creation must handle errors. | Given a network failure, when the user submits the form, then the system shows an error and keeps the typed values. |

<table class="class_s3J7">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Acceptance criteria format</p>
<p>AC-001:<br />
Given [starting condition],<br />
When [user action or system event],<br />
Then [expected result].<br />
</p>
<p>AC-002:<br />
Given [edge case or failure condition],<br />
When [action occurs],<br />
Then [safe behavior or error response].</p></td>
</tr>
</tbody>
</table>

![Image: image3.png](assets/image_rsrcR0K.jpg)

Figure 5.3: A requirement becomes useful when it can lead to criteria, tasks, tests, and code.

## 5.8 Common Requirement Mistakes

Most requirement problems begin before code exists. If the requirement is vague, too large, untestable, or mixed with hidden assumptions, the AI assistant will fill the gaps. That is how random features, broken flows, and inconsistent behavior enter a project.

| Mistake | Weak example | Better approach |
|----|----|----|
| Vague wording | The dashboard should be nice. | State what the dashboard must show and how users will use it. |
| No actor | Tasks can be deleted. | Say which role can delete tasks and under what condition. |
| No boundary | Users can manage projects. | List the allowed project actions for each role. |
| No acceptance criteria | Users can reset passwords. | Add the expected email flow, token expiry, and failure behavior. |
| Implementation hidden in requirement | Use a modal with React state. | Describe the behavior first; save implementation details for the technical spec. |

<table class="class_s19R">
<tbody class="class-0">
<tr>
<td class="class_sHB"><p>THE SAFEST HABIT</p>
<p>Before you send requirements to an AI agent, read each one and ask: “Could two people interpret this differently?” If the answer is yes, rewrite it.</p></td>
</tr>
</tbody>
</table>

## 5.9 Requirement Template for AI-Assisted Development

Use the following template whenever you need to define requirements for a feature. Keep it inside your /docs folder as requirements.md. The goal is not to create bureaucracy. The goal is to give yourself and the AI assistant a clear source of truth.

<table class="class_s2X8">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>requirements.md starter template</p>
<p># Requirements Document<br />
</p>
<p>Project name:<br />
[Name of the project]<br />
</p>
<p>Problem statement:<br />
[What problem this software solves]<br />
</p>
<p>Primary users:<br />
- [Role 1]<br />
- [Role 2]<br />
</p>
<p>Functional requirements:<br />
REQ-F-001: [Actor] must be able to [action] [object] so that [outcome].<br />
REQ-F-002: [Actor] must be able to [action] [object] so that [outcome].<br />
</p>
<p>Non-functional requirements:<br />
REQ-NF-001: [Quality condition with measurable limit].<br />
REQ-NF-002: [Security, reliability, usability, or performance expectation].<br />
</p>
<p>User roles and permissions:<br />
- [Role]: [allowed actions] / [restricted actions]<br />
</p>
<p>Business rules:<br />
BR-001: [Policy or product rule the system must enforce].<br />
BR-002: [Another rule].<br />
</p>
<p>System constraints:<br />
CON-001: [Technology, budget, time, environment, or integration limit].<br />
</p>
<p>Acceptance criteria:<br />
AC-001:<br />
Given [starting condition],<br />
When [action happens],<br />
Then [expected result].<br />
</p>
<p>Open questions:<br />
- [Anything that must be clarified before design or coding begins].</p></td>
</tr>
</tbody>
</table>

## Practical Example: Writing Requirements for a Task Management App

Assume your engineering intent is simple: you want to build a small task management app for a consulting team. Do not begin with screens or code. Begin with requirements.

| Requirement type | Example requirement |
|----|----|
| Functional | REQ-F-001: A team member must be able to create a task with a title, description, due date, and status. |
| Functional | REQ-F-002: A project manager must be able to assign a task to one team member. |
| Non-functional | REQ-NF-001: The task list must load within two seconds for up to 500 tasks. |
| Role rule | REQ-R-001: A viewer must not create, edit, assign, or delete tasks. |
| Business rule | BR-001: A completed task cannot be edited unless it is reopened. |
| Constraint | CON-001: The first version must support web use only. |
| Acceptance criteria | AC-001: Given a signed-in team member, when they submit a valid task form, then the task is saved and displayed in the task list. |

<table class="class_s18G">
<tbody class="class-0">
<tr>
<td class="class_s18C"><p>Prompt Box: Requirements Review</p>
<p>Act as a strict software requirements reviewer.<br />
</p>
<p>Review the requirements below for ambiguity, missing actors, missing acceptance criteria, hidden implementation details, and untestable language.<br />
</p>
<p>Return your response in three sections:<br />
1. Problems found<br />
2. Revised requirements<br />
3. Questions that must be answered before design begins<br />
</p>
<p>Requirements:<br />
[paste your requirements here]</p></td>
</tr>
</tbody>
</table>

## A Simple Requirement Writing Workflow

1.    Start with the problem statement from your Engineering Intent Document.

2.    List the primary user roles before listing features.

3.    Write functional requirements using actor, action, object, and outcome.

4.    Add non-functional requirements that define quality expectations.

5.    Write business rules separately from implementation choices.

6.    List constraints so the AI assistant does not invent unrealistic solutions.

7.    Add acceptance criteria for every important requirement.

8.    Review the document for ambiguity before moving to the product requirements document.

## Requirement Quality Checklist

| Check | Question |
|----|----|
| Clear | Can you understand the requirement without guessing? |
| Actor defined | Does the requirement say who performs the action? |
| Action defined | Does it say exactly what must happen? |
| Bounded | Does it avoid hidden extra features? |
| Testable | Can you prove whether it works? |
| Traceable | Can it become a task, test, and code change later? |
| No implementation leak | Does it avoid technical decisions that belong in the technical spec? |

## Key Takeaways

- A requirement is useful when it is clear, testable, bounded, and traceable.
- Functional requirements describe what the system must do.
- Non-functional requirements describe how well the system must work.
- Roles and permissions must be written before implementation begins.
- Business rules capture policy decisions that the software must enforce.
- Acceptance criteria turn requirements into testable expectations.

## Review Questions

1.    Why is “the app should be easy to use” not a strong requirement?

2.    What is the difference between a functional requirement and a non-functional requirement?

3.    Why should roles and permissions be defined before coding starts?

4.    What is the purpose of acceptance criteria?

5.    How can a vague requirement cause an AI assistant to produce the wrong output?

## Practical Exercises

- Rewrite this weak requirement: “Users should manage projects.” Make it specific, testable, and role-based.
- Write three functional requirements for a simple appointment booking app.
- Write three non-functional requirements for the same appointment booking app.
- Create a small roles and permissions table with Admin, Staff, and Customer roles.
- Choose one requirement and write two acceptance criteria using Given-When-Then format.

## In Summary

Clear requirements are the first real control point in spec-driven AI engineering. They protect your project from vague prompts, random AI output, hidden assumptions, and incomplete features. When you define what the software must do, how well it must work, who can use it, what rules it must follow, and how success will be tested, you give both yourself and the AI assistant a reliable path forward.

In the next chapter, you will take these requirements and organize them into a Product Requirements Document. That document will connect the problem, users, goals, feature scope, out-of-scope decisions, and success measures into a clear product direction before technical design begins.

# Chapter 6

# Building a Product Requirements Document

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<table class="class_s1NW">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>CHAPTER PROMISE</p>
<p>By the end of this chapter, you will know how to turn clear requirements into a Product Requirements Document, or PRD, that explains what you are building, who it is for, what is in scope, what is out of scope, how features are prioritized, and how success will be measured.</p></th>
</tr>
</thead>
&#10;</table>

In Chapter 5, you learned how to write clear software requirements. Those requirements explained what the system must do, how well it must work, who can use it, what rules it must follow, and how success can be tested. Now you will organize those requirements into a Product Requirements Document.

A PRD helps you move from scattered requirements to a focused product direction. It does not replace technical design. Instead, it prepares you for technical design by answering the product questions first: What problem are you solving? Who are you solving it for? Which features matter most? What will you deliberately leave out for now?

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Explain what a PRD does in spec-driven AI engineering. | You will know why product direction must come before technical design. |
| Define product goals and measurable success metrics. | You avoid building features that do not support a clear outcome. |
| Describe user personas, use cases, stories, and flows. | You help yourself and the AI assistant understand real user behavior. |
| Separate feature scope from out-of-scope work. | You keep the project focused and prevent unnecessary expansion. |
| Prioritize features for a first useful version. | You build the most valuable parts before adding extras. |
| Complete a self-contained PRD template. | You can prepare a practical product document without external files. |

<table class="class_s377">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>HOW THIS CHAPTER CONNECTS</p>
<p>Chapter 5 gave you requirements. This chapter turns those requirements into product direction. Chapter 7 will use the PRD as input for the technical specification, where you will decide how the system should be designed and built.</p></th>
</tr>
</thead>
&#10;</table>

![Image: image1.png](assets/image_rsrcR0M.jpg)

Figure 6.1: The PRD bridges clear requirements and later technical design.

## 6.1 What a Product Requirements Document Does

A Product Requirements Document explains the product direction before you ask anyone, including an AI agent, to design or build the system. It gathers the product goal, target users, use cases, scope, user stories, flows, priorities, and success metrics in one place.

Think of the PRD as the product agreement. It says, “This is the problem. These are the users. This is the value we want. These are the features we will build now. These are the features we will not build yet.”

| A PRD should answer | Simple meaning |
|----|----|
| Why are you building this? | The product goal and business reason. |
| Who is it for? | The users, roles, and main use cases. |
| What will it include? | The features and behaviors in scope. |
| What will it exclude? | The features you will not build in this version. |
| How will users experience it? | The user stories and user flows. |
| How will you know it worked? | The success metrics and acceptance signals. |

<table class="class_s377">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>BEGINNER RULE</p>
<p>Do not use the PRD to describe database tables, frameworks, endpoints, or file structure. Save those decisions for the technical specification. The PRD should explain the product clearly before the technical solution begins.</p></th>
</tr>
</thead>
&#10;</table>

![Image: image2.png](assets/image_rsrcR0N.jpg)

Figure 6.2: A strong PRD combines goals, users, scope, stories, flows, priorities, and metrics.

## 6.2 Product Goals and Success Metrics

A product goal describes the outcome you want the software to create. A success metric tells you how you will measure whether that outcome is happening. Without goals and metrics, you may build many features without knowing whether the product is actually useful.

A strong product goal is specific enough to guide decisions. It does not need to be complicated. It only needs to explain the result you want for the user or business.

| Weak goal | Stronger goal | Possible success metric |
|----|----|----|
| Build a task app. | Help small teams create, assign, and track daily work in one place. | 80 percent of new users create their first task within five minutes. |
| Make customer support better. | Help support teams answer repeated questions faster with an AI-assisted knowledge base. | Average first response time is reduced by 30 percent. |
| Create an analytics dashboard. | Help managers see key business numbers without opening spreadsheets. | Managers can view the five core metrics on one dashboard. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Goal and metric format</p>
<p>Product goal:<br />
[This product helps] [target user] [achieve outcome] [under important constraint or context].<br />
</p>
<p>Success metrics:<br />
- Metric 1: [measurable user or business result]<br />
- Metric 2: [quality or adoption signal]<br />
- Metric 3: [failure or risk signal to monitor]</p></th>
</tr>
</thead>
&#10;</table>

## 6.3 User Personas and Use Cases

A persona is a simple description of a user type. It helps you remember that software is not built for an abstract crowd. It is built for people with goals, frustrations, limits, and responsibilities.

A use case describes what a user needs to accomplish with the product. Personas help you understand who the user is. Use cases help you understand what the user is trying to do.

| Persona field | Example |
|----|----|
| Name or role | Project manager |
| Goal | Assign work and know what is delayed. |
| Frustration | Tasks are scattered across messages and notebooks. |
| Main use cases | Create project, assign task, review task status, follow up on overdue work. |
| Success condition | Can see all active work without asking every team member. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt Box: Create Personas and Use Cases</p>
<p>You are helping me prepare a Product Requirements Document.<br />
</p>
<p>Project idea:<br />
[paste the project idea]<br />
</p>
<p>Known requirements:<br />
[paste the requirements]<br />
</p>
<p>Create 3 user personas. For each persona, include goal, frustration, main use cases, and success condition. Keep the wording simple and practical. Do not invent technical implementation details.</p></th>
</tr>
</thead>
&#10;</table>

## 6.4 Feature Scope

Feature scope defines what you will build in the current version. Scope matters because every feature consumes time, attention, testing effort, and maintenance. If everything is included, the project becomes hard to finish.

A useful scope statement should describe the feature, the user it supports, and the reason it belongs in the version you are building now.

| Feature | In-scope behavior | Why it belongs now |
|----|----|----|
| Task creation | A signed-in user can create a task with title, description, status, and due date. | The product has no value if work cannot be captured. |
| Task list | A user can view tasks assigned to them or created by them. | Users need a simple place to see current work. |
| Basic assignment | A project manager can assign a task to one team member. | Team work requires ownership. |
| Status update | A user can mark a task as pending, in progress, or complete. | Progress tracking is core to the product. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>SCOPE CONTROL HABIT</p>
<p>For every feature you include, write one sentence explaining why it belongs in this version. If you cannot explain the value, move it to later work.</p></th>
</tr>
</thead>
&#10;</table>

## 6.5 Out-of-Scope Features

Out-of-scope features are features you deliberately choose not to build in the current version. This section is not negative. It protects your project from becoming too large and helps an AI assistant avoid adding features you did not approve.

When a feature is out of scope, say whether it is excluded permanently, delayed to a later version, or waiting for more information.

| Out-of-scope item | Reason | Future status |
|----|----|----|
| Real-time chat | The first version focuses on task tracking, not conversation. | Possible later version. |
| Mobile app | The first version will be web-only to reduce complexity. | Future version after web workflow is stable. |
| Advanced reporting | Basic task status is enough for the first version. | Consider after users request specific reports. |
| Multiple assignees per task | Single ownership is simpler for version 1. | Revisit after testing real team workflows. |

## 6.6 User Stories

A user story describes a feature from the user’s point of view. It connects a user, a need, and a reason. User stories are useful because they prevent features from becoming disconnected technical tasks.

The classic format is simple: As a \[user\], I want \[capability\], so that \[benefit\]. Do not make the story too large. A story should describe one useful user outcome.

| Weak story | Stronger story |
|----|----|
| As a user, I want tasks. | As a team member, I want to create a task with a due date so that I can record work that needs attention. |
| As an admin, I want control. | As an owner, I want to invite team members so that work can be shared inside one workspace. |
| As a manager, I want reports. | As a project manager, I want to see overdue tasks so that I can follow up quickly. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>User story format</p>
<p>US-001:<br />
As a [specific user role],<br />
I want [one clear capability],<br />
so that [specific benefit].<br />
</p>
<p>Acceptance link:<br />
This story supports requirement [REQ-ID] and will later produce task [TASK-ID] and test [TEST-ID].</p></th>
</tr>
</thead>
&#10;</table>

## 6.7 User Flows

A user flow shows the steps a user takes to complete a goal. You do not need a complex design tool. For this book, a clear written flow is enough. The goal is to understand the path before screens and code are created.

A good flow includes the start point, the user action, the system response, the success path, and at least one failure path. Failure paths matter because real users make mistakes, lose connection, forget fields, or lack permission.

| Flow step | Example: Create a task |
|----|----|
| Start | Team member opens the task dashboard. |
| Action | Team member selects Add Task. |
| Input | Team member enters title, description, due date, and status. |
| System response | System validates required fields. |
| Success path | Task is saved and appears in the task list. |
| Failure path | If the title is missing, the system shows a clear error and keeps the typed values. |

![Image: image3.png](assets/image_rsrcR0P.jpg)

Figure 6.3: A user story becomes stronger when it is linked to flow, scope, priority, and success.

## 6.8 Prioritizing Features

Prioritization helps you decide what to build first. In a spec-driven workflow, this is especially important because AI can generate a lot of code quickly. Speed can become dangerous if you build low-value features before the core product works.

Use a simple priority model: Must-have, Should-have, Could-have, and Later. This gives you enough structure without turning the PRD into a complicated planning system.

| Priority | Meaning | Example |
|----|----|----|
| Must-have | The first useful version fails without it. | Create and view tasks. |
| Should-have | Important, but the product can still be tested without it. | Filter tasks by status. |
| Could-have | Useful improvement if time allows. | Add task labels. |
| Later | Not needed for the first version. | Advanced analytics and real-time chat. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>PRACTICAL PRIORITIZATION TEST</p>
<p>Ask: If this feature is missing, can you still test the main product idea? If the answer is yes, it may not be a must-have for the first version.</p></th>
</tr>
</thead>
&#10;</table>

## 6.9 Product Requirements Document Template

Use the following PRD template inside your book workflow. You do not need an external file or online repository. Copy the structure into your own project document and fill it in step by step.

<table class="class_s2X8">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>prd.md starter template</p>
<p># Product Requirements Document<br />
</p>
<p>Product name:<br />
[Name of the product]<br />
</p>
<p>1. Product summary<br />
[Explain the product in 3 to 5 sentences.]<br />
</p>
<p>2. Problem statement<br />
[What problem are you solving and why does it matter?]<br />
</p>
<p>3. Product goal<br />
[This product helps] [target user] [achieve outcome].<br />
</p>
<p>4. Success metrics<br />
- [Metric 1]<br />
- [Metric 2]<br />
- [Metric 3]<br />
</p>
<p>5. Primary users<br />
Persona 1:<br />
- Role:<br />
- Goal:<br />
- Frustration:<br />
- Main use cases:<br />
- Success condition:<br />
</p>
<p>6. Feature scope<br />
In scope for this version:<br />
- [Feature 1 and reason]<br />
- [Feature 2 and reason]<br />
- [Feature 3 and reason]<br />
</p>
<p>7. Out of scope<br />
Not included in this version:<br />
- [Feature or capability and reason]<br />
- [Feature or capability and reason]<br />
</p>
<p>8. User stories<br />
US-001: As a [role], I want [capability], so that [benefit].<br />
US-002: As a [role], I want [capability], so that [benefit].<br />
</p>
<p>9. User flows<br />
Flow name:<br />
- Start:<br />
- Action:<br />
- System response:<br />
- Success path:<br />
- Failure path:<br />
</p>
<p>10. Feature priorities<br />
Must-have:<br />
- [Feature]<br />
Should-have:<br />
- [Feature]<br />
Could-have:<br />
- [Feature]<br />
Later:<br />
- [Feature]<br />
</p>
<p>11. Open questions<br />
- [Question that must be answered before technical design]<br />
</p>
<p>12. Links to requirements<br />
- Supports REQ-F-001<br />
- Supports REQ-NF-001<br />
- Supports BR-001</p></th>
</tr>
</thead>
&#10;</table>

## 6.10 Practical Example: Writing a PRD for a SaaS Application

Now you will turn a rough SaaS idea into a compact PRD. The product is a small task management application for consulting teams. The goal is not to design every technical detail. The goal is to create a clear product direction that can later become a technical specification.

| PRD section | Example content |
|----|----|
| Product summary | A web-based task management tool that helps small consulting teams create, assign, track, and complete work in one shared workspace. |
| Problem statement | Small teams often track work in scattered chats, notebooks, and spreadsheets. This causes missed deadlines and unclear ownership. |
| Product goal | Help consulting teams capture work, assign ownership, and track progress without complex project-management setup. |
| Success metrics | A new user creates a task within five minutes; a manager can see overdue tasks; task list loads within two seconds for 500 tasks. |
| Primary users | Owner, project manager, team member, viewer. |
| Must-have scope | Create task, view task list, assign task, update task status, enforce basic permissions. |
| Out of scope | Mobile app, real-time chat, advanced reporting, multi-assignee tasks. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt Box: PRD Review</p>
<p>Act as a strict product requirements reviewer.<br />
</p>
<p>Review the PRD below for unclear goals, missing users, weak success metrics, bloated scope, missing out-of-scope decisions, vague user stories, and missing user flows.<br />
</p>
<p>Return your response in four sections:<br />
1. Problems found<br />
2. Suggested improvements<br />
3. Missing questions<br />
4. Revised compact PRD<br />
</p>
<p>PRD:<br />
[paste your PRD here]</p></th>
</tr>
</thead>
&#10;</table>

### A Simple PRD Writing Workflow

1.    Start with the requirements document from Chapter 5.

2.    Write a short product summary in plain language.

3.    Define one main product goal before listing features.

4.    Add two or three success metrics that can be observed or measured.

5.    Describe the main personas and their use cases.

6.    Separate in-scope features from out-of-scope features.

7.    Write user stories for the most important user outcomes.

8.    Write simple user flows for the must-have features.

9.    Prioritize features before moving to the technical specification.

### PRD Quality Checklist

| Check | Question |
|----|----|
| Clear product goal | Can you explain the product outcome in one sentence? |
| Known users | Have you identified the primary users and their goals? |
| Useful success metrics | Can you tell whether the product is working for users? |
| Controlled scope | Does the PRD clearly state what is included now? |
| Protected focus | Does it clearly state what is out of scope? |
| User stories | Are the most important features written from the user point of view? |
| User flows | Can you follow the user path from start to success or failure? |
| Ready for technical spec | Can a technical designer use this PRD without guessing the product direction? |

### Key Takeaways

- A PRD turns clear requirements into product direction before technical design begins.
- A good PRD explains the problem, users, goals, scope, stories, flows, priorities, and success metrics.
- Out-of-scope decisions are just as important as in-scope decisions because they protect focus.
- User stories explain value from the user point of view, while user flows explain the path a user takes.
- Feature prioritization helps you build the first useful version before adding extra complexity.

### Review Questions

1.    What does a Product Requirements Document do in a spec-driven AI engineering workflow?

2.    Why should a PRD avoid technical implementation details?

3.    What is the difference between a product goal and a success metric?

4.    Why should out-of-scope features be written clearly?

5.    How does a user story differ from a user flow?

### Practical Exercises

- Write a product goal for a simple appointment booking application.
- Create three success metrics for the appointment booking application.
- Write two personas for the same application: one customer and one staff member.
- List five in-scope features and five out-of-scope features for version 1.
- Write one user story and one user flow for booking an appointment.

### In Summary

A Product Requirements Document gives your project a clear product direction before design and coding begin. It helps you explain what you are building, who you are building it for, what value it should create, what belongs in the current version, and what should wait until later.

In the next chapter, you will use this PRD to create a technical specification. That is where you will translate product direction into system structure, frontend behavior, backend responsibilities, database needs, API requirements, security expectations, and error-handling rules.

# Chapter 7

# Creating Technical Specifications

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<table class="class_s1NW">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>CHAPTER PROMISE</p>
<p>By the end of this chapter, you will know how to turn a Product Requirements Document into a practical Technical Specification that explains the system overview, architecture, frontend, backend, database, API, security, performance, and error-handling decisions before implementation begins.</p></th>
</tr>
</thead>
&#10;</table>

In Chapter 6, you learned how to write a Product Requirements Document. The PRD explains what you are building, who it serves, what belongs in the product, what is out of scope, and how success will be measured. The next step is to decide how the product should be designed technically.

A Technical Specification, or tech spec, turns product direction into build direction. It gives you enough structure to guide an AI coding assistant without letting it guess the architecture, database design, API contracts, security rules, performance targets, or error behavior.

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Explain what a Technical Specification must cover. | You will know what belongs in the document before code begins. |
| Write a clear system and architecture overview. | You give yourself and your AI assistant a stable design map. |
| Define frontend, backend, database, and API requirements. | You reduce guessing during implementation. |
| Document security, performance, and error-handling rules. | You build quality into the system before code is written. |
| Use a complete Technical Specification template. | You can prepare a self-contained build document inside the book workflow. |

<table class="class_s377">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>HOW THIS CHAPTER CONNECTS</p>
<p>Chapter 6 gave you the PRD. This chapter turns that PRD into technical direction. Chapter 8 will use the technical specification to reason about architecture more deeply, compare design options, and record architecture decisions.</p></th>
</tr>
</thead>
&#10;</table>

![Diagram showing PRD to technical spec to tasks, tests, and code.](assets/image_rsrcR0R.jpg)

Figure 7.1: The technical specification bridges product direction and controlled implementation.

## 7.1 What a Technical Specification Must Explain

A Technical Specification explains how the system will be organized and how the main parts should behave. It is not a full code listing. It is a design document that prepares you to generate tasks, tests, and implementation work with much less confusion.

You should write the tech spec before asking an AI assistant to build a feature. Without it, the assistant may choose its own architecture, invent missing data fields, create inconsistent endpoints, or ignore important security and error-handling rules.

| Question the tech spec answers | What you should define |
|----|----|
| What is the system? | The purpose, users, boundaries, and main capabilities. |
| How is it organized? | The architecture style, layers, components, and data flow. |
| What does the user interact with? | Screens, forms, states, and validation rules. |
| What logic runs behind the scenes? | Services, workflows, permissions, background jobs, and integrations. |
| How is data stored? | Entities, relationships, constraints, indexes, and retention rules. |
| How do parts communicate? | API endpoints, request formats, response formats, and status codes. |
| How is quality protected? | Security, performance, reliability, and error-handling requirements. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>BEGINNER RULE</p>
<p>A PRD says what product you want. A Technical Specification says how the system should be structured so that product can be built safely and consistently.</p></th>
</tr>
</thead>
&#10;</table>

## 7.2 System Overview

The system overview is the starting point of your tech spec. It gives a simple technical description of the software without going too deep into implementation. You use it to state what the system is, who uses it, what it connects to, and where its boundaries are.

A good system overview prevents a common AI coding problem: the assistant builds more than you asked for because the system boundary was unclear. Boundaries tell the assistant what belongs inside this project and what should remain outside.

| System overview field | What to write |
|----|----|
| System name | The working name of the application or feature. |
| Purpose | The main technical purpose of the system in one or two sentences. |
| Primary users | The roles that interact with the system. |
| Core capabilities | The main actions the system must support. |
| System boundary | What this system will handle and what it will not handle. |
| External dependencies | Services, APIs, file systems, email providers, payment systems, or AI models it may depend on. |
| Assumptions | Conditions you are accepting for this version. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>System overview mini-template</p>
<p>System name:<br />
[Name]<br />
</p>
<p>Purpose:<br />
[One or two sentences describing what the system does technically]<br />
</p>
<p>Primary users:<br />
- [Role 1]<br />
- [Role 2]<br />
</p>
<p>Core capabilities:<br />
- [Capability 1]<br />
- [Capability 2]<br />
</p>
<p>System boundary:<br />
This system includes [included areas].<br />
This system does not include [excluded areas].<br />
</p>
<p>External dependencies:<br />
- [Dependency 1]<br />
- [Dependency 2]<br />
</p>
<p>Assumptions:<br />
- [Assumption 1]<br />
- [Assumption 2]</p></th>
</tr>
</thead>
&#10;</table>

## 7.3 Architecture Overview

The architecture overview explains how the system is divided into major parts. You do not need advanced architecture language to start. You only need to show the main pieces, their responsibilities, and how data moves between them.

For many beginner projects, a simple layered architecture is enough: user interface, API layer, application logic, database, and external services. The important thing is not to sound complex. The important thing is to make responsibility clear.

![Diagram showing areas covered by a technical specification.](assets/image_rsrcR0S.jpg)

Figure 7.2: The core areas covered by a practical technical specification.

| Architecture item | Decision to document |
|----|----|
| Architecture style | For example: simple web app, modular monolith, client-server app, or service-based design. |
| Main components | Frontend, backend, database, worker, external service, or AI model layer. |
| Responsibility of each component | What each part owns and what it must not own. |
| Data flow | How data moves from user action to response. |
| State ownership | Where important state is stored and updated. |
| Trade-offs | Why this design is acceptable for the current version. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt Box: Explore Architecture Options</p>
<p>You are helping me write a Technical Specification.<br />
</p>
<p>Product Requirements Document:<br />
[paste the PRD]<br />
</p>
<p>Suggest 2 simple architecture options for this project. For each option, explain:<br />
1. Main components<br />
2. Data flow<br />
3. Advantages<br />
4. Risks<br />
5. Which option is better for a beginner-friendly first version<br />
</p>
<p>Do not write code yet. Do not add features outside the PRD.</p></th>
</tr>
</thead>
&#10;</table>

## 7.4 Frontend Requirements

Frontend requirements describe what the user sees and how the interface should behave. You are not designing every pixel. You are defining the screens, forms, states, validations, and user interactions that must exist for the product to work.

When frontend requirements are missing, an AI assistant may build screens that look reasonable but do not support the actual workflow. Your job is to tell the assistant what screens matter and what each screen must allow the user to do.

| Frontend requirement area | What you should specify |
|----|----|
| Screens or pages | Dashboard, login page, settings page, list view, detail view, or form page. |
| Components | Navigation, table, card, modal, form, search bar, filter, or status badge. |
| Form fields | Required fields, optional fields, input type, placeholder, and validation rule. |
| UI states | Loading, empty, error, success, disabled, and permission-denied states. |
| User actions | Create, edit, delete, save, cancel, search, filter, export, or retry. |
| Accessibility basics | Readable labels, keyboard-friendly navigation, and clear error messages. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Frontend requirement example</p>
<p>Screen: Create Task<br />
Purpose: Allow a signed-in team member to create a new task.<br />
</p>
<p>Fields:<br />
- Title: required, text, maximum 120 characters<br />
- Description: optional, text area<br />
- Due date: optional, date input<br />
- Assignee: required, selected from workspace members<br />
</p>
<p>States:<br />
- Loading: show saving indicator<br />
- Success: return to task list and show the new task<br />
- Error: explain what failed and keep the user input on screen</p></th>
</tr>
</thead>
&#10;</table>

## 7.5 Backend Requirements

Backend requirements describe the server-side behavior that supports the product. This includes business logic, permission checks, data validation, service operations, background work, and integrations with other systems.

The backend should not simply accept anything the frontend sends. It must enforce the rules of the system. If the frontend forgets to validate a field, the backend still needs to protect the data and reject invalid requests.

| Backend area | Example decision |
|----|----|
| Business logic | A task cannot be marked complete if it has no title. |
| Authorization | Only workspace members can view tasks in that workspace. |
| Validation | The backend rejects invalid due dates and missing required fields. |
| Service layer | Task creation is handled by a task service, not scattered across routes. |
| Background jobs | Daily reminder jobs may run separately from normal requests. |
| Integrations | Email notification service is called only after task creation succeeds. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>BACKEND DISCIPLINE</p>
<p>Write backend rules in plain language first. Later, each rule can become a task, a test, and then code. This is how spec-driven work stays connected.</p></th>
</tr>
</thead>
&#10;</table>

## 7.6 Database Requirements

Database requirements describe the information the system must store, how that information is related, and what rules protect it from becoming inconsistent. You do not need a perfect schema at first, but you need a clear data model before implementation begins.

Start with entities. An entity is a thing your system needs to remember, such as a user, workspace, project, task, invoice, file, or message. Then define the fields, relationships, constraints, and deletion rules.

| Database requirement area | What to define |
|----|----|
| Entities | The main things stored by the system. |
| Fields | The information each entity contains. |
| Relationships | How entities connect to each other. |
| Constraints | Required fields, unique fields, valid values, and limits. |
| Indexes | Fields that should be searchable or frequently filtered. |
| Retention and deletion | What happens when data is deleted or archived. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Database requirement example</p>
<p>Entity: Task<br />
Purpose: Stores a unit of work inside a project.<br />
</p>
<p>Fields:<br />
- id: unique task identifier<br />
- project_id: required, links task to project<br />
- title: required, max 120 characters<br />
- description: optional<br />
- status: pending, in_progress, completed<br />
- assignee_id: optional, links task to user<br />
- due_date: optional<br />
- created_at: required timestamp<br />
</p>
<p>Relationship:<br />
One project can have many tasks.<br />
One user can be assigned many tasks.</p></th>
</tr>
</thead>
&#10;</table>

## 7.7 API Requirements

API requirements define how the frontend, backend, and other parts of the system communicate. A clear API specification prevents inconsistent routes, unclear request bodies, mixed response formats, and weak error handling.

For each endpoint, define the method, path, purpose, authentication rule, request body, success response, error responses, and validation rules. This gives your AI assistant a contract to follow instead of letting it invent one.

| Endpoint item | Example |
|----|----|
| Method and path | POST /api/tasks |
| Purpose | Create a task inside a project. |
| Authentication | Signed-in workspace member required. |
| Request body | project_id, title, description, due_date, assignee_id. |
| Success response | 201 Created with the created task object. |
| Error responses | 400 for invalid input, 401 for missing login, 403 for no access, 404 for project not found. |
| Validation | Title is required and cannot exceed 120 characters. |

<table class="class_s2N5">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>API contract example</p>
<p>POST /api/tasks<br />
Purpose: Create a new task.<br />
Auth: Required<br />
</p>
<p>Request:<br />
{<br />
  "project_id": "string",<br />
  "title": "string",<br />
  "description": "string",<br />
  "due_date": "YYYY-MM-DD",<br />
  "assignee_id": "string"<br />
}<br />
</p>
<p>Success response: 201 Created<br />
Error responses: 400, 401, 403, 404</p></th>
</tr>
</thead>
&#10;</table>

## 7.8 Security Requirements

Security requirements describe how the system protects users, data, permissions, secrets, and important actions. Security should not be added as an afterthought. You should define security expectations before implementation because AI-generated code may otherwise choose weak defaults.

For beginner projects, focus on the basics: authentication, authorization, input validation, sensitive data handling, secrets management, and safe error messages.

| Security area | Requirement example |
|----|----|
| Authentication | Users must sign in before accessing private project data. |
| Authorization | Users can only view tasks in workspaces they belong to. |
| Input validation | All user input must be validated on the backend before storage. |
| Sensitive data | Passwords must never be stored as plain text. |
| Secrets | API keys and tokens must not appear in source files or examples. |
| Safe errors | Error messages must not reveal stack traces or private data to users. |

## 7.9 Performance Requirements

Performance requirements define how fast or efficient the system should be under expected conditions. You do not need enterprise-level performance targets for every small project, but you should define practical expectations so the system is not designed blindly.

Good performance requirements are measurable. Avoid vague phrases such as “the app should be fast.” Instead, define simple targets that match the size of your first version.

| Weak performance statement | Stronger performance requirement |
|----|----|
| The dashboard should load fast. | The task dashboard should load within 2 seconds for a workspace with up to 1,000 tasks. |
| Search should be quick. | Task search should return results within 1 second for common filters. |
| The app should support many users. | The first version should support 50 active users in one workspace without visible slowdown. |

<table class="class_s19R">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>PERFORMANCE TIP</p>
<p>Set realistic targets for the version you are building now. Overengineering performance too early can make the system harder to finish and harder to understand.</p></th>
</tr>
</thead>
&#10;</table>

## 7.10 Error Handling Requirements

Error handling requirements explain what should happen when something goes wrong. This includes invalid input, missing permission, network failure, database failure, unavailable services, duplicate actions, and unexpected server errors.

Good error handling protects the user experience and helps you debug the system. The user should receive a clear message. The system should log enough information for diagnosis. Private technical details should not be exposed publicly.

![Diagram showing technical decision to requirement, API rule, test case, and expected result.](assets/image_rsrcR0T.jpg)

Figure 7.3: Technical decisions should lead to rules that can be implemented, reviewed, and tested.

| Error situation | Expected behavior |
|----|----|
| Missing required field | Reject the request, explain the missing field, and keep the user input on screen. |
| Not signed in | Return 401 and ask the user to sign in. |
| No permission | Return 403 and explain that the user cannot access the resource. |
| Resource not found | Return 404 with a safe message. |
| External service failure | Retry if safe, otherwise show a temporary failure message. |
| Unexpected server error | Return a general error message and log the details internally. |

## 7.11 Technical Specification Template

Use the following template whenever you need to turn a PRD into build direction. You can copy it inside your own project document and fill it section by section. Keep the first version simple. A clear simple tech spec is better than a large document nobody can follow.

<table class="class_s2X8">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Technical Specification Template</p>
<p>1. System Overview: name; purpose; users; capabilities; boundaries; dependencies; assumptions.<br />
2. Architecture Overview: style; components; responsibilities; data flow; trade-offs.<br />
3. Frontend Requirements: screens; components; forms; validation; UI states; accessibility basics.<br />
4. Backend Requirements: services; business rules; authorization rules; validation; jobs; integrations.<br />
5. Database Requirements: entities; fields; relationships; constraints; indexes; retention/deletion rules.<br />
6. API Requirements: endpoint; method; path; purpose; auth rule; request; success response; errors.<br />
7. Security Requirements: authentication; authorization; input validation; sensitive data; secrets; safe errors.<br />
8. Performance Requirements: expected users/data size; response targets; search targets; known limits.<br />
9. Error Handling Requirements: user messages; internal logging; retry rules; fallback behavior.<br />
10. Open Questions: question; decision owner; whether it must be answered before implementation.</p></th>
</tr>
</thead>
&#10;</table>

## Practical Example: Technical Spec for a Task Creation Feature

Here is a compact example that shows how one PRD feature becomes technical direction. Notice that it does not attempt to write all the code. It defines enough structure for the next stage: task planning, test planning, and implementation.

| Spec area | Example decision |
|----|----|
| Feature | Create a task inside a project. |
| Frontend | Create Task screen with title, description, assignee, due date, and save button. |
| Backend | Task service validates input, checks project membership, and creates the task. |
| Database | Task belongs to one project and may be assigned to one user. |
| API | POST /api/tasks creates a task and returns 201 on success. |
| Security | Only signed-in project members can create tasks in that project. |
| Performance | Task creation should complete within 1 second under normal use. |
| Errors | Missing title returns 400; unauthorized access returns 403; missing project returns 404. |

<table class="class_s18G">
<thead class="class-0">
<tr>
<th class="class_s18C"><p>Prompt Box: Draft a Technical Spec from a PRD</p>
<p>You are helping me create a Technical Specification.<br />
</p>
<p>Use this PRD:<br />
[paste PRD]<br />
</p>
<p>Create a concise Technical Specification with these sections:<br />
1. System Overview<br />
2. Architecture Overview<br />
3. Frontend Requirements<br />
4. Backend Requirements<br />
5. Database Requirements<br />
6. API Requirements<br />
7. Security Requirements<br />
8. Performance Requirements<br />
9. Error Handling Requirements<br />
10. Open Questions<br />
</p>
<p>Rules:<br />
- Do not write implementation code yet.<br />
- Do not add features outside the PRD.<br />
- Use beginner-friendly language.<br />
- Make each decision clear enough to become tasks and tests later.</p></th>
</tr>
</thead>
&#10;</table>

## Chapter Checklist

- You can explain the difference between a PRD and a Technical Specification.
- You can write a simple system overview with boundaries and assumptions.
- You can describe the architecture at the component level without overcomplicating it.
- You can define frontend, backend, database, and API requirements clearly.
- You can document security, performance, and error-handling expectations before coding.
- You can use the Technical Specification template as a complete in-book workflow tool.

## Key Takeaways

- A Technical Specification turns product direction into build direction.
- The tech spec reduces AI guessing by defining architecture, data, APIs, security, performance, and errors upfront.
- You do not need complex language to write a useful tech spec. You need clear decisions.
- Every important technical decision should later connect to a task and a test.

## Review Questions

1.    What is the main difference between a PRD and a Technical Specification?

2.    Why should you define system boundaries before implementation begins?

3.    What information should an API requirement include?

4.    Why should security and error handling be included before code generation?

5.    How does a Technical Specification help control an AI coding assistant?

## Practical Exercises

1.    Choose a small app idea and write a one-paragraph system overview for it.

2.    List the main frontend screens the app needs in its first version.

3.    Create one database entity with fields, relationships, and constraints.

4.    Write one API endpoint specification using method, path, purpose, request, response, and errors.

5.    Write three security requirements and three error-handling requirements for the same app.

## In Summary

In this chapter, you moved from product direction to technical direction. You learned what a Technical Specification must explain, how to define the system overview, how to describe architecture, and how to document frontend, backend, database, API, security, performance, and error-handling requirements.

You also received a complete Technical Specification template that you can use inside the book workflow. In the next chapter, you will go deeper into software architecture with AI support so you can compare design options, identify trade-offs, and make architecture decisions that are easier to explain, test, and maintain.

# Chapter 8

# Designing Software Architecture with AI Support

In Chapter 7, you learned how a Technical Specification turns product decisions into build direction. This chapter takes the next step: you will learn how to shape the structure of the software before any code is generated.

Architecture is not a decoration added after coding. It is the map that tells you where responsibilities belong, how parts communicate, what should stay separate, and what rules an AI assistant must follow when it creates code.

## Learning Objectives

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s52F-0">By the end of this chapter, you will be able to</th>
<th class="class_s52F-1">Why it matters</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s52S-0">Explain why architecture should be decided before implementation.</td>
<td class="class_s52S-1">You prevent AI-generated code from becoming scattered and hard to maintain.</td>
</tr>
<tr>
<td class="class_s52S-0">Compare monoliths, modular monoliths, and microservices.</td>
<td class="class_s52S-1">You choose a structure that fits the real project instead of copying trends.</td>
</tr>
<tr>
<td class="class_s52S-0">Define components and boundaries clearly.</td>
<td class="class_s52S-1">You help AI place code in the right part of the system.</td>
</tr>
<tr>
<td class="class_s52S-0">Use AI to explore architecture options without losing control.</td>
<td class="class_s52S-1">You treat AI as a design assistant, not as the final decision-maker.</td>
</tr>
<tr>
<td class="class_s52S-0">Write an Architecture Decision Record.</td>
<td class="class_s52S-1">You preserve the reason behind important decisions for future work.</td>
</tr>
<tr>
<td colspan="2" class="class_s53M">Beginner Mindset: Architecture answers one simple question: how should this system be organized so you can build it, test it, change it, and trust it later?</td>
</tr>
</tbody>
</table>

![Image: image1.png](assets/image_rsrcR0U.jpg)

Figure 8.1: Architecture turns intent into build direction.

## 8.1 Why Architecture Should Not Be Left to Guesswork

When you ask an AI assistant to build without architecture guidance, it may still produce code that appears to work. The problem is that working code is not the same as well-organized software.

Without architecture, the assistant may put business rules inside screen components, mix database logic with user interface code, duplicate validation in different places, or create files that do not follow a clear structure. These mistakes may not look serious at first, but they make future changes harder.

Architecture gives your project a shape before implementation begins. It helps you decide where each responsibility belongs. It also gives your AI assistant rules to follow instead of forcing it to guess.

| Random AI coding | Spec-driven architecture |
|----|----|
| The assistant decides the structure as it writes code. | You define the structure before implementation starts. |
| Files grow based on convenience. | Files are organized around responsibilities. |
| Rules are scattered across the project. | Rules live in predictable modules or layers. |
| Changes become risky because dependencies are unclear. | Changes are safer because boundaries are visible. |

## 8.2 Choosing the Right Architecture Style

The right architecture is not always the most advanced one. It is the one that matches your project size, team skill, expected growth, and operational capacity.

For a beginner, the safest question is not, “What architecture is popular?” The better question is, “What architecture gives this project enough structure without creating unnecessary complexity?”

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s55F-0">Decision question</th>
<th class="class_s55K">What you are checking</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s55T-0">How large is the first version?</td>
<td class="class_s55X">A small product usually needs a simple structure first.</td>
</tr>
<tr>
<td class="class_s55T-0">How many people will work on it?</td>
<td class="class_s55X">More developers may need clearer module boundaries.</td>
</tr>
<tr>
<td class="class_s55T-0">Will features change often?</td>
<td class="class_s55X">Frequent changes require separation between areas.</td>
</tr>
<tr>
<td class="class_s55T-0">How much deployment complexity can you manage?</td>
<td class="class_s55X">Microservices create operational responsibilities.</td>
</tr>
<tr>
<td class="class_s55T-0">What must be protected?</td>
<td class="class_s55X">Security-sensitive features need strong boundaries.</td>
</tr>
<tr>
<td colspan="2" class="class_s56S"><p>Prompt Box 8.1 - Ask AI to compare architecture options</p>
<p>Given this project summary, compare three architecture options: monolith, modular monolith, and microservices. For each option, explain the benefits, risks, complexity level, and when I should avoid it. Do not choose for me until you have compared the trade-offs.</p></td>
</tr>
</tbody>
</table>

## 8.3 Monoliths, Modular Monoliths, and Microservices

A monolith is one deployable application. It can be a good starting point because it is simple to build, run, and understand. The risk is that it can become messy if you do not separate responsibilities inside it.

A modular monolith is also one deployable application, but the inside is organized into clear modules. This is often the best choice for a serious beginner project because it keeps deployment simple while still giving the code a disciplined structure.

Microservices split the system into separate services. This can be powerful for large systems, but it also introduces network calls, service communication, independent deployments, monitoring complexity, and more failure points.

![Image: image2.png](assets/image_rsrcR0V.jpg)

Figure 8.2: Monolith, modular monolith, and microservices compared for beginners.

| Architecture style | Best use | Beginner warning |
|----|----|----|
| Monolith | Small tools, MVPs, internal apps, simple products. | Do not allow all logic to mix in one file or layer. |
| Modular monolith | Growing SaaS apps, dashboards, business systems. | You must define modules and respect their boundaries. |
| Microservices | Large systems with independent teams and scaling needs. | Do not choose it only because it sounds advanced. |

## 8.4 Designing Components and Boundaries

A component is a meaningful part of the system with a clear responsibility. A boundary explains what that component owns and what it should not touch directly.

Boundaries are important because AI assistants often connect things too quickly. If you do not define boundaries, the assistant may allow any part of the system to depend on any other part. That creates hidden coupling.

A beginner-friendly way to design boundaries is to use three questions: What does this part own? What does it need from other parts? What is it forbidden to do?

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s58U-0">Component</th>
<th class="class_s58Y-0">Owns</th>
<th class="class_s58Y-1">Must not do</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s597-2">User Interface</td>
<td class="class_s59B-0">Screens, forms, display states, user actions.</td>
<td class="class_s59B-1">Must not contain database queries or secret business rules.</td>
</tr>
<tr>
<td class="class_s597-2">API Layer</td>
<td class="class_s59B-0">Routes, request validation, response formatting.</td>
<td class="class_s59B-1">Must not hide complex domain logic inside route handlers.</td>
</tr>
<tr>
<td class="class_s597-2">Domain Module</td>
<td class="class_s59B-0">Business rules and core decisions.</td>
<td class="class_s59B-1">Must not depend directly on screen layout.</td>
</tr>
<tr>
<td class="class_s597-2">Data Layer</td>
<td class="class_s59B-0">Database access, queries, persistence.</td>
<td class="class_s59B-1">Must not decide user-facing business behavior.</td>
</tr>
<tr>
<td colspan="3" class="class_s5A8-0">Architecture Rule: A boundary is useful only when you can tell whether a piece of code belongs inside or outside it.</td>
</tr>
</tbody>
</table>

## 8.5 Creating Architecture Diagrams

An architecture diagram does not need to be beautiful. It needs to be understandable. Your goal is to show the important parts of the system, how they communicate, and where responsibilities are separated.

For this book, diagrams are kept black-and-white friendly so they remain readable in paperback. When you create your own diagrams, use large labels, simple boxes, clear arrows, and short names.

| Diagram element | Use it to show |
|----|----|
| Box | A component, module, service, database, or external system. |
| Arrow | A dependency or communication path. |
| Boundary line | Where one responsibility area ends and another begins. |
| Short label | The purpose of the component, not every implementation detail. |

![Image: image3.png](assets/image_rsrcR0W.jpg)

Figure 8.3: A simple SaaS architecture with clear components and boundaries.

## 8.6 Using AI to Explore Architecture Options

AI is useful during architecture work because it can quickly compare options, expose missing concerns, and suggest risks you may not have considered. However, you should not let AI make architecture decisions silently.

Your job is to guide the comparison. Give the AI your requirements, expected users, constraints, security concerns, and deployment limits. Then ask it to explain trade-offs before suggesting an option.

<table class="class_s186">
<tbody class="class-0">
<tr>
<td colspan="2" class="class_s56S"><p>Prompt Box 8.2 - Use AI as an architecture reviewer</p>
<p>Review the architecture below. Identify missing components, unclear boundaries, security risks, performance risks, and places where business logic may become scattered. Explain your reasoning in beginner-friendly language. Do not rewrite the architecture until you have listed the issues.</p></td>
</tr>
<tr class="class-3">
<td class="class_s5C3">You provide</td>
<td class="class_s5C7">AI should return</td>
</tr>
<tr>
<td class="class_s5CC">Project goal</td>
<td class="class_s5CG">Architecture options that fit the goal.</td>
</tr>
<tr>
<td class="class_s5CC">User roles</td>
<td class="class_s5CG">Security and permission concerns.</td>
</tr>
<tr>
<td class="class_s5CC">Feature list</td>
<td class="class_s5CG">Suggested modules and boundaries.</td>
</tr>
<tr>
<td class="class_s5CC">Data needs</td>
<td class="class_s5CG">Database and integration concerns.</td>
</tr>
<tr>
<td class="class_s5CC">Constraints</td>
<td class="class_s5CG">Trade-offs and risks.</td>
</tr>
</tbody>
</table>

## 8.7 Comparing Architecture Trade-Offs

Every architecture decision has a cost. A simple design may be easier to build but harder to scale later. A distributed design may scale better but become harder to deploy and debug. Spec-driven AI engineering helps you make these choices deliberately.

A trade-off comparison should not only say which option is best. It should explain why the option fits the current project and what risk you accept by choosing it.

<table class="class_s186">
<thead class="class-1">
<tr>
<th id="page_146" class="class_s5DE">Option</th>
<th class="class_s5DJ-0">Strength</th>
<th class="class_s5DJ-1">Cost</th>
<th class="class_s5DJ-2">When to choose it</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s5DY">Simple monolith</td>
<td class="class_s5E2-0">Fast to build and easy to run.</td>
<td class="class_s5E2-1">Can become messy without internal structure.</td>
<td class="class_s5E2-2">Choose it for very small applications.</td>
</tr>
<tr>
<td class="class_s5DY">Modular monolith</td>
<td class="class_s5E2-0">Balanced structure with simple deployment.</td>
<td class="class_s5E2-1">Requires discipline around modules.</td>
<td class="class_s5E2-2">Choose it for most early SaaS and business apps.</td>
</tr>
<tr>
<td class="class_s5DY">Microservices</td>
<td class="class_s5E2-0">Independent scaling and ownership.</td>
<td class="class_s5E2-1">More infrastructure and coordination.</td>
<td class="class_s5E2-2">Choose it only when scale or team structure demands it.</td>
</tr>
<tr>
<td colspan="4" class="class_s5EZ">Practical Guidance: For most beginner-to-intermediate projects, start with a modular monolith. It gives you structure without forcing you into advanced deployment complexity too early.</td>
</tr>
</tbody>
</table>

## 8.8 Writing Architecture Decision Records

An Architecture Decision Record, or ADR, is a short document that explains an important architecture decision. It does not need to be long. It needs to capture the context, the options considered, the decision made, and the consequences of that decision.

ADRs are valuable when you work with AI because they become durable instructions. Instead of explaining the same decision repeatedly, you can include the ADR in your project context and tell the assistant to follow it.

| ADR section | What you write |
|----|----|
| Title | A short name for the decision. |
| Status | Proposed, accepted, replaced, or rejected. |
| Context | The problem and constraints behind the decision. |
| Options considered | The realistic choices you compared. |
| Decision | The option you selected. |
| Consequences | The benefits, costs, and responsibilities created by the decision. |

### Architecture Decision Record Template

ADR-001: \[Decision Title\]\

Status: Proposed \| Accepted \| Replaced \| Rejected\

Context:\
\[Explain the problem, project constraints, and why a decision is needed.\]\

Options Considered:\
1. \[Option A\] - \[Benefit and cost\]\
2. \[Option B\] - \[Benefit and cost\]\
3. \[Option C\] - \[Benefit and cost\]\

Decision:\
\[State the selected option clearly.\]\

Reason:\
\[Explain why this option fits the current project.\]\

Consequences:\
- \[Positive consequence\]\
- \[Trade-off or limitation\]\
- \[Rule the AI assistant must follow during implementation\]\
 

<table class="class_s5HA">
<tbody class="class-0">
<tr>
<td class="class_s5H6"><p>Prompt Box 8.3 - Generate an ADR draft</p>
<p>Using the project requirements and technical specification below, draft an Architecture Decision Record for the architecture style. Include context, options considered, decision, reason, consequences, and implementation rules for the AI assistant.</p></td>
</tr>
</tbody>
</table>

## 8.9 Practical Example: Designing a SaaS Application Architecture

Now you will connect the chapter concepts into a small example. Imagine you are building a SaaS task management application for small teams. Users can create projects, assign tasks, invite team members, and view activity updates.

| Decision area | Example decision |
|----|----|
| Architecture style | Use a modular monolith because the first version needs structure without microservice complexity. |
| Frontend | Use separate screens for dashboard, projects, tasks, members, and settings. |
| Backend | Use modules for authentication, projects, tasks, members, notifications, and reporting. |
| Database | Use tables for users, teams, projects, tasks, assignments, comments, and audit events. |
| Security | Use role-based access: owner, admin, member, and viewer. |
| Performance | Paginate task lists and activity logs to avoid slow pages. |
| Error handling | Return clear validation messages and log unexpected failures. |

### Example ADR

ADR-001: Use a Modular Monolith for the SaaS Task App\

Status: Accepted\

Context:\
The first version must support projects, tasks, roles, and team collaboration. The system needs clear organization, but the team does not need separate deployments for each feature yet.\

Options Considered:\
1. Simple monolith - fast, but risks mixing responsibilities.\
2. Modular monolith - one deployment with clear internal boundaries.\
3. Microservices - flexible, but too complex for the first version.\

Decision:\
Use a modular monolith.\

Reason:\
This gives the project enough structure for long-term growth while keeping development, testing, and deployment simple.\

Consequences:\
- Each feature area must live inside a named module.\
- Route handlers must not contain complex business rules.\
- The AI assistant must place business logic in domain modules, not inside UI components.\
 

## Chapter Checklist

| Check | Question |
|----|----|
| \[ \] | Have you chosen an architecture style based on real project needs? |
| \[ \] | Have you defined the main components of the system? |
| \[ \] | Have you described what each component owns? |
| \[ \] | Have you identified what each component must not do? |
| \[ \] | Have you compared architecture trade-offs before deciding? |
| \[ \] | Have you written at least one ADR for the main architecture decision? |
| \[ \] | Have you created rules that an AI assistant can follow during implementation? |

## Key Takeaways

- Architecture gives your software a clear shape before code is generated.
- A modular monolith is often the best starting point for serious beginner projects.
- Component boundaries tell you where responsibilities belong and where they do not belong.
- Architecture diagrams should be simple, readable, and useful in black-and-white print.
- AI can compare architecture options, but you must make the final decision.
- ADRs preserve the reason behind important architecture choices.

## Review Questions

1.  Why is working code not always the same as well-architected software?
2.  When might a monolith be a better choice than microservices?
3.  What makes a modular monolith useful for early SaaS products?
4.  Why should you define component boundaries before using an AI coding assistant?
5.  What should an Architecture Decision Record include?

## Practical Exercises

| Exercise | What you should produce |
|----|----|
| Exercise 1 | Choose an architecture style for a small online booking app and explain why. |
| Exercise 2 | List five components for the booking app and define what each one owns. |
| Exercise 3 | Write one ADR explaining your chosen architecture style. |
| Exercise 4 | Create a simple text-based architecture diagram using boxes and arrows. |

## In Summary

Architecture is how you turn product and technical direction into an organized system. When you design architecture before implementation, you reduce confusion, guide your AI assistant more clearly, and make the project easier to test, change, and maintain.

You do not need to over-engineer the first version. You need a structure that fits the project, protects important boundaries, and gives every part of the system a clear responsibility. In the next chapter, you will continue this design work by planning data models, APIs, and integration specifications.

# Chapter 9

# Data Models, APIs, and Integration Specs

## \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

In Chapter 8, you learned how architecture gives your system a clear structure. This chapter takes that structure deeper: you will learn how to design the data the system must store, the APIs that expose that data, and the integration rules that connect your system to outside services.

Data and API design are where vague product ideas become concrete engineering contracts. If these contracts are unclear, an AI assistant may invent fields, create inconsistent endpoints, skip validation, or connect services in unsafe ways. Your goal is to remove guesswork before implementation begins.

## Learning Objectives

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s52F-2">By the end of this chapter, you will be able to</th>
<th class="class_s52F-3">Why it matters</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s52S-2">Explain why data design should happen before coding.</td>
<td class="class_s52S-3">You prevent hidden assumptions from becoming broken tables and endpoints.</td>
</tr>
<tr>
<td class="class_s52S-2">Model core entities and relationships.</td>
<td class="class_s52S-3">You define what the system must remember and how items connect.</td>
</tr>
<tr>
<td class="class_s52S-2">Plan a beginner-friendly database schema.</td>
<td class="class_s52S-3">You give implementation a stable storage structure.</td>
</tr>
<tr>
<td class="class_s52S-2">Write API endpoint specifications and contracts.</td>
<td class="class_s52S-3">You make requests and responses predictable before code is generated.</td>
</tr>
<tr>
<td class="class_s52S-2">Define validation, integration, and versioning rules.</td>
<td class="class_s52S-3">You protect reliability as the system grows and changes.</td>
</tr>
<tr>
<td colspan="2" class="class_s53M">Beginner Mindset: Data design answers this question: what must your software remember, protect, validate, and return consistently?</td>
</tr>
</tbody>
</table>

![Image: image1.png](assets/image_rsrcR0X.jpg)

Figure 9.1: Data and API design connects user needs to implementation and tests.

## 9.1 Why Data Design Matters Early

Data design matters early because most software features are built around information. A task app stores users, projects, tasks, comments, due dates, and permissions. A support system stores customers, tickets, messages, labels, and status changes.

If you start coding before you understand the data, the AI assistant may create tables and fields based on convenience instead of meaning. That can produce duplicated data, missing relationships, weak validation, and endpoints that are difficult to test.

Good data design gives every later step a foundation. Requirements tell you what the software must do. Data design tells you what the software must remember. API design tells you how other parts of the system will read and change that information.

| Weak start | Spec-driven start |
|----|----|
| "Build project management features." | "Store users, projects, tasks, roles, assignments, and status changes." |
| AI invents fields while coding. | You define fields before implementation. |
| Validation is added only after bugs appear. | Validation rules are written before endpoints are built. |
| API responses vary from feature to feature. | Every response follows a clear contract. |

## 9.2 Entity Modeling

An entity is something your system needs to remember. In a task management application, common entities include User, Project, Task, Comment, Team, and Notification.

Entity modeling is not the same as database coding. At this stage, you are identifying the important objects, their key details, and how they relate to one another. You are still designing meaning before implementation.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s5U2">Question</th>
<th class="class_s5U6">Example answer</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s5UC">What objects must the system remember?</td>
<td class="class_s5UG">Users, projects, tasks, and comments.</td>
</tr>
<tr>
<td class="class_s5UC">What details describe each object?</td>
<td class="class_s5UG">A task has a title, status, due date, and project.</td>
</tr>
<tr>
<td class="class_s5UC">How do objects relate?</td>
<td class="class_s5UG">A project contains many tasks. A user can own many projects.</td>
</tr>
<tr>
<td class="class_s5UC">What rule must always be true?</td>
<td class="class_s5UG">A task cannot exist without a project.</td>
</tr>
<tr>
<td colspan="2" class="class_s56S"><p>Prompt Box 9.1 - Ask AI to identify entities</p>
<p>Using the requirements below, list the main entities this system must store. For each entity, identify important fields, relationships, and business rules. Do not create database tables yet. Focus only on meaning and relationships.</p></td>
</tr>
</tbody>
</table>

![Image: image2.png](assets/image_rsrcR0Y.jpg)

Figure 9.2: A simple User, Project, and Task entity model.

## 9.3 Database Schema Planning

A database schema turns your entity model into a storage plan. It defines tables, fields, data types, relationships, unique constraints, indexes, and deletion rules.

For a beginner, the safest schema is simple, explicit, and easy to test. Do not design clever storage that you cannot explain. Each table should represent one clear idea. Each relationship should support a real requirement.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s58U-1">Schema item</th>
<th class="class_s55F-1">What it means</th>
<th class="class_s5VR-0">Example</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s597-0">Primary key</td>
<td class="class_s55T-1">A unique identifier for one row.</td>
<td class="class_s5W3-0">users.id</td>
</tr>
<tr>
<td class="class_s597-0">Foreign key</td>
<td class="class_s55T-1">A field that points to another table.</td>
<td class="class_s5W3-0">tasks.project_id</td>
</tr>
<tr>
<td class="class_s597-0">Unique constraint</td>
<td class="class_s55T-1">A rule that prevents duplicates.</td>
<td class="class_s5W3-0">users.email must be unique</td>
</tr>
<tr>
<td class="class_s597-0">Index</td>
<td class="class_s55T-1">A helper that makes common lookups faster.</td>
<td class="class_s5W3-0">index tasks by project_id</td>
</tr>
<tr>
<td class="class_s597-0">Status field</td>
<td class="class_s55T-1">A controlled value that shows state.</td>
<td class="class_s5W3-0">todo, doing, done</td>
</tr>
<tr>
<td colspan="3" class="class_s5A8-1">Beginner Rule: A schema should make invalid data harder to store. Do not rely only on code to protect important rules.</td>
</tr>
</tbody>
</table>

## 9.4 API Endpoint Specification

An API endpoint is a named way for another part of the system to ask for data or request an action. In a web application, the frontend may call an endpoint to create a task, list projects, update a status, or delete a comment.

An endpoint specification should make the behavior clear before code is written. It should explain the method, path, purpose, required permission, request body, response body, validation rules, and possible errors.

| Endpoint part | Example |
|----|----|
| Method and path | POST /api/v1/projects/{project_id}/tasks |
| Purpose | Create a new task inside a project. |
| Permission | Only project members with write access. |
| Request body | title, description, assignee_id, due_date |
| Success response | 201 Created with the new task object. |
| Error responses | 400 validation error, 403 forbidden, 404 project not found. |

## 9.5 Request and Response Contracts

A contract defines the exact shape of data that enters and leaves an endpoint. Contracts are important because they let the frontend, backend, tests, and AI assistant agree on the same structure.

A request contract explains what the client must send. A response contract explains what the API will return. A good contract also explains what happens when the request is invalid.

![Image: image3.png](assets/image_rsrcR0Z.jpg)

Figure 9.3: An API contract defines what enters, what is validated, and what returns.

### Example Request Contract

The following request creates a task. Keep examples like this inside your technical specification so the AI assistant does not invent a different shape later.

POST /api/v1/projects/{project_id}/tasks\
Content-Type: application/json\

{\
  "title": "Prepare launch checklist",\
  "description": "Confirm release tasks before deployment.",\
  "assignee_id": "user_102",\
  "due_date": "2026-07-15"\
}

### Example Success Response Contract

201 Created\

{\
  "id": "task_501",\
  "project_id": "project_200",\
  "title": "Prepare launch checklist",\
  "status": "todo",\
  "assignee_id": "user_102",\
  "due_date": "2026-07-15",\
  "created_at": "2026-06-26T10:15:00Z"\
}

### Example Error Response Contract

400 Bad Request\

{\
  "error": {\
    "code": "VALIDATION_ERROR",\
    "message": "The task title is required.",\
    "field": "title"\
  }\
}

## 9.6 Validation Rules

Validation rules protect the system from bad or incomplete data. They also make the API predictable. Without validation, invalid information can enter the database and create bugs that are hard to trace later.

Validation should happen before data is saved. It should check required fields, length limits, allowed values, ownership rules, date rules, and permission rules.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s5ZJ">Rule type</th>
<th class="class_s5ZP-0">Example rule</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s5ZW">Required field</td>
<td class="class_s600-0">A task title is required.</td>
</tr>
<tr>
<td class="class_s5ZW">Length rule</td>
<td class="class_s600-0">A task title must be 3 to 120 characters.</td>
</tr>
<tr>
<td class="class_s5ZW">Allowed value</td>
<td class="class_s600-0">Status must be todo, doing, blocked, or done.</td>
</tr>
<tr>
<td class="class_s5ZW">Relationship rule</td>
<td class="class_s600-0">The assignee must belong to the project.</td>
</tr>
<tr>
<td class="class_s5ZW">Permission rule</td>
<td class="class_s600-0">Only members with write access can create tasks.</td>
</tr>
<tr>
<td class="class_s5ZW">Date rule</td>
<td class="class_s600-0">Due date cannot be before the project start date.</td>
</tr>
<tr>
<td colspan="2" class="class_s56S"><p>Prompt Box 9.2 - Ask AI to review validation coverage</p>
<p>Review the API endpoint below. List all validation rules that should exist before data is saved. Group them into required fields, allowed values, relationship rules, permission rules, and error responses. Do not write code yet.</p></td>
</tr>
</tbody>
</table>

## 9.7 External Service Integration

An integration connects your system to something outside it. Examples include payment services, email providers, calendar systems, identity providers, storage services, analytics tools, and AI model APIs.

You should specify integrations before implementation because outside services can fail, change, rate-limit requests, or return unexpected responses. Your specification should explain what you send, what you receive, what you store, and what happens when the external service fails.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s618">Integration spec item</th>
<th class="class_s5ZP-1">What you define</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s61H">Provider</td>
<td class="class_s600-1">The external service being used.</td>
</tr>
<tr>
<td class="class_s61H">Purpose</td>
<td class="class_s600-1">Why the system needs the service.</td>
</tr>
<tr>
<td class="class_s61H">Data sent</td>
<td class="class_s600-1">The exact fields sent out of your system.</td>
</tr>
<tr>
<td class="class_s61H">Data received</td>
<td class="class_s600-1">The exact fields returned to your system.</td>
</tr>
<tr>
<td class="class_s61H">Failure behavior</td>
<td class="class_s600-1">Retry, show message, log error, or queue for later.</td>
</tr>
<tr>
<td class="class_s61H">Security rule</td>
<td class="class_s600-1">How secrets, tokens, and sensitive data are protected.</td>
</tr>
<tr>
<td colspan="2" class="class_s53M">Security Reminder: Never design an integration that exposes secrets to the frontend or stores tokens in plain text.</td>
</tr>
</tbody>
</table>

## 9.8 Versioning and Compatibility

Versioning protects your API when the system changes. If other parts of the application depend on an endpoint, changing its response shape without warning can break existing features.

A simple beginner-friendly approach is to place a version in the API path, such as /api/v1/tasks. You can then introduce /api/v2/tasks later if the contract changes in a breaking way.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s5VR-1">Change type</th>
<th class="class_s58U-2">Usually safe?</th>
<th class="class_s55F-2">Example</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s5W3-1">Add optional field</td>
<td class="class_s597-1">Usually safe</td>
<td class="class_s55T-2">Add priority to a task response.</td>
</tr>
<tr>
<td class="class_s5W3-1">Rename field</td>
<td class="class_s597-1">Breaking change</td>
<td class="class_s55T-2">Change due_date to deadline.</td>
</tr>
<tr>
<td class="class_s5W3-1">Remove field</td>
<td class="class_s597-1">Breaking change</td>
<td class="class_s55T-2">Remove assignee_id from task response.</td>
</tr>
<tr>
<td id="page_162" class="class_s5W3-1">Change data type</td>
<td class="class_s597-1">Breaking change</td>
<td class="class_s55T-2">Return due_date as an object instead of a string.</td>
</tr>
<tr>
<td class="class_s5W3-1">Add new endpoint</td>
<td class="class_s597-1">Usually safe</td>
<td class="class_s55T-2">Add GET /api/v1/tasks/{id}/history.</td>
</tr>
<tr>
<td colspan="3" class="class_s64A"><p>Prompt Box 9.3 - Ask AI to check compatibility risk</p>
<p>Review this API change and tell me whether it is backward compatible. Identify any frontend, test, documentation, or integration updates that may be needed. If it is a breaking change, suggest a safer versioning strategy.</p></td>
</tr>
</tbody>
</table>

## 9.9 Practical Example: Designing a User, Project, and Task API

Now you will combine the chapter into one practical example. Imagine you are building a task management application. Users can create projects, add tasks to projects, assign tasks to users, and update task status.

### Step 1: Define the Entities

| Entity | Purpose | Key fields |
|----|----|----|
| User | Represents a person using the system. | id, name, email, role, created_at |
| Project | Groups tasks around a goal. | id, owner_id, name, status, created_at |
| Task | Represents work inside a project. | id, project_id, title, status, assignee_id, due_date |

### Step 2: Draft the Database Schema

users\
- id: string, primary key\
- name: string, required\
- email: string, required, unique\
- role: string, required\
- created_at: datetime, required\

projects\
- id: string, primary key\
- owner_id: string, foreign key to users.id\
- name: string, required\
- status: string, required\
- created_at: datetime, required\

tasks\
- id: string, primary key\
- project_id: string, foreign key to projects.id\
- title: string, required\
- status: string, required\
- assignee_id: string, optional foreign key to users.id\
- due_date: date, optional\
- created_at: datetime, required

### Step 3: Specify the Endpoints

| Endpoint | Purpose | Main validation |
|----|----|----|
| GET /api/v1/projects | List projects visible to the current user. | User must be authenticated. |
| POST /api/v1/projects | Create a new project. | Name is required and must be unique for the owner. |
| GET /api/v1/projects/{id}/tasks | List tasks in a project. | User must be a project member. |
| POST /api/v1/projects/{id}/tasks | Create a task in a project. | Title is required and assignee must belong to project. |
| PATCH /api/v1/tasks/{id}/status | Update task status. | Status must be an allowed value. |

### Step 4: Write the Contract Rules

| Rule | Specification |
|----|----|
| Response consistency | Every success response returns a predictable object shape. |
| Error consistency | Every error response uses code, message, and optional field. |
| Permission check | Every project and task endpoint checks user access before returning data. |
| Validation timing | Validation happens before saving data. |
| Audit trail | Important create and status-change events should be recorded. |

### Technical Specification Template: Data, API, and Integration

Use this template when you need to describe data and API behavior before implementation.

Data and API Specification Template\

1\. Feature Name:\
\[Name of the feature or module\]\

2\. Entities:\
- \[Entity name\]: \[Purpose\]\
- Key fields: \[Field list\]\
- Relationships: \[How it connects to other entities\]\

3\. Database Rules:\
- Primary keys:\
- Foreign keys:\
- Unique constraints:\
- Required indexes:\
- Deletion behavior:\

4\. API Endpoints:\
- Method and path:\
- Purpose:\
- Permission:\
- Request body:\
- Success response:\
- Error responses:\

5\. Validation Rules:\
- Required fields:\
- Allowed values:\
- Relationship checks:\
- Permission checks:\

6\. Integration Rules:\
- External service:\
- Data sent:\
- Data received:\
- Failure behavior:\
- Security requirements:\

7\. Versioning Rules:\
- Current version:\
- Breaking-change policy:\
- Compatibility notes:

## Chapter Checklist

| Check | Question |
|----|----|
| \[ \] | Have you identified the core entities the system must remember? |
| \[ \] | Have you defined relationships between entities clearly? |
| \[ \] | Have you planned database fields, keys, constraints, and indexes? |
| \[ \] | Have you written endpoint specs before implementation? |
| \[ \] | Have you defined request and response contracts? |
| \[ \] | Have you written validation rules before code is generated? |
| \[ \] | Have you documented external integration behavior and failure handling? |
| \[ \] | Have you considered versioning before changing API contracts? |

## Key Takeaways

- Data design tells you what your software must remember and protect.
- Entity modeling helps you define meaning before database implementation.
- Database schema planning should include fields, relationships, constraints, and indexes.
- API endpoint specifications make behavior clear before code is generated.
- Request and response contracts keep frontend, backend, tests, and AI agents aligned.
- Validation rules protect your system from bad data before it reaches the database.
- Versioning helps you change APIs without breaking existing behavior.

## Review Questions

1.  Why should you design data before asking AI to generate implementation code?
2.  What is the difference between an entity model and a database schema?
3.  What should an API endpoint specification include?
4.  Why are request and response contracts important?
5.  What makes an API change a breaking change?

## Practical Exercises

| Exercise | What you should produce |
|----|----|
| Exercise 1 | Choose a simple app idea and list its five most important entities. |
| Exercise 2 | Create a table of relationships between those entities. |
| Exercise 3 | Write three API endpoint specifications for one feature. |
| Exercise 4 | Write request, success response, and error response contracts for one endpoint. |
| Exercise 5 | List validation rules and versioning risks for the endpoint you designed. |

## In Summary

Data models and API contracts turn your architecture into something the system can actually build. They tell you what must be stored, how information connects, how clients request changes, and how the system should respond.

When you specify entities, schemas, endpoints, validation rules, integrations, and versioning before implementation, you give your AI assistant a clear path to follow. In the next chapter, you will learn how to connect these requirements, decisions, tasks, tests, and code through requirements traceability.

# Chapter 10

# Requirements Traceability from Spec to Code

## \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

In the previous chapters, you learned how to move from product requirements to technical specifications, architecture decisions, data models, and API contracts. This chapter shows you how to connect those pieces so nothing gets lost. You will build a traceability chain that follows each requirement from its original statement to the design decision, task, test, and code that satisfies it.

This matters because AI-generated software can look complete while quietly missing important behavior. Traceability gives you a simple way to check whether every important requirement has actually been designed, planned, tested, and implemented.

## Learning Objectives

|  |  |
|----|----|
| By the end of this chapter, you will be able to | Why it matters |
| Explain requirements traceability in simple terms. | You need a clear way to connect business needs to working software. |
| Link requirements to design decisions, tasks, tests, and code. | You can control AI-assisted development instead of trusting vague output. |
| Create a Requirements Traceability Matrix. | You can see what is complete, missing, or unclear. |
| Use traceability to find missing features. | You can catch gaps before review or deployment. |

![](assets/image_rsrcR10.jpg)

Figure 10.1: A traceability chain connects requirements to the work that proves and implements them.

## 10.1 What Requirements Traceability Means

Requirements traceability means you can follow a requirement through the whole engineering process. You do not leave the requirement as a sentence in a document. You connect it to the design decision that supports it, the task that implements it, the test that verifies it, and the code location where it lives.

Think of traceability as a chain of evidence. When you say, “The system allows users to sign in securely,” you should be able to point to the technical design, the work item, the test case, and the code that make that statement true.

<table class="class_s6EP">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Note: Beginner mental model</p>
<p>A requirement is a promise. Traceability is how you prove that the promise did not disappear while the software was being built.</p></td>
</tr>
</tbody>
</table>

|                   |                                     |
|-------------------|-------------------------------------|
| Traceability item | Simple question it answers          |
| Requirement       | What must the system do?            |
| Design decision   | How will the system support it?     |
| Task              | What work must be completed?        |
| Test              | How will you verify it?             |
| Code reference    | Where is it implemented?            |
| Review status     | Is the chain complete and approved? |

## 10.2 Why Traceability Matters in AI-Generated Software

AI agents can generate large amounts of code quickly. That speed is useful, but it can also hide mistakes. An agent may implement a feature partly, misunderstand a rule, skip an edge case, or create a different solution from the one your specification required.

Traceability helps you slow the project down at the right points. You are not slowing down the whole build. You are creating checkpoints that force the work to stay aligned with the original intent.

<table class="class_s6EP">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Rule: AI control point</p>
<p>Never ask an AI agent to “just build the feature” when the requirement has not been linked to a task and a test. A task tells the agent what to do. A test tells you whether the result is acceptable.</p></td>
</tr>
</tbody>
</table>

|  |  |
|----|----|
| AI risk | Traceability response |
| The agent builds a related but wrong feature. | Check whether the task links back to the exact requirement. |
| The agent skips an edge case. | Check whether the acceptance criteria produced a test case. |
| The code passes basic tests but breaks a rule. | Check whether business rules appear in the test links. |
| The implementation changes the architecture silently. | Check whether the code still follows the design decision. |

## 10.3 Linking Requirements to Design Decisions

A requirement explains what the system must achieve. A design decision explains how you will support that requirement. Without this link, an AI agent may choose a convenient implementation that does not match your intended architecture.

Use this simple pattern:

Requirement ID: REQ-AUTH-001\
Requirement: A registered user must be able to sign in with an email and password.\
Design Decision ID: DD-AUTH-001\
Decision: Use server-side authentication with hashed passwords and a short-lived session token.\
 

The requirement says what must happen. The design decision tells the implementation how to approach it. You are not writing every line of code yet. You are removing dangerous freedom before the agent starts building.

<table class="class_s6HS">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Checkpoint: Practical check</p>
<p>If a requirement has no design decision, ask: “Can this requirement be implemented in multiple ways?” If the answer is yes, document the chosen direction before moving to tasks.</p></td>
</tr>
</tbody>
</table>

## 10.4 Linking Design Decisions to Tasks

A task turns a design decision into a small piece of work. This is where you make the work agent-friendly. A good task should be narrow enough that an AI assistant can complete it without guessing across the whole project.

|  |  |
|----|----|
| Weak task | Better task |
| Build login. | Create a POST /auth/login endpoint that accepts email and password, validates input, checks the password hash, and returns a session token on success. |
| Add errors. | Return a safe invalid-credentials error without revealing whether the email exists. |
| Make sessions work. | Create session expiration logic and reject expired tokens. |

The better tasks are still short, but they are specific. They link back to the design decision and reduce the chance that the agent will invent behavior outside the spec.

## 10.5 Linking Tasks to Tests

Every task should have at least one test that proves it was completed correctly. This is one of the strongest habits in spec-driven AI engineering: you do not only ask the agent to build; you ask it to build something that can be checked.

|  |  |  |
|----|----|----|
| Task ID | Task summary | Linked test |
| TASK-AUTH-01 | Validate login request body. | TEST-AUTH-01: missing email or password returns 400. |
| TASK-AUTH-02 | Check password hash and create session token. | TEST-AUTH-02: valid credentials return token. |
| TASK-AUTH-03 | Return safe login failure. | TEST-AUTH-03: invalid credentials return generic error. |
| TASK-AUTH-04 | Reject expired session token. | TEST-AUTH-04: expired token returns unauthorized. |

<table class="class_s6EP">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Warning: Why this matters</p>
<p>A task without a test may still produce code, but you have no clear proof that the code satisfies the requirement.</p></td>
</tr>
</tbody>
</table>

## 10.6 Linking Tests to Code

After the test exists, you link it to the code that makes the test pass. This does not need to be complicated. You can use file names, function names, module names, or short code references. The goal is to make the implementation easy to locate later.

Test ID: TEST-AUTH-02\
Test: Valid credentials return a session token.\
Code link: auth/login.py -\> login_user()\
Supporting code: auth/passwords.py -\> verify_password_hash()\
Status: Passing\
 

This link becomes useful during review. If a test fails, you know where to inspect first. If a requirement changes, you know which code area is affected.

## 10.7 Creating a Requirements Traceability Matrix

A Requirements Traceability Matrix, often called an RTM, is a table that shows the complete chain. It does not need special software. You can create it as a normal table in your specification document. For a beginner, the best version is simple and readable.

![](assets/image_rsrcR11.jpg)

Figure 10.2: A Requirements Traceability Matrix shows each requirement and the work connected to it.

### Requirements Traceability Matrix Template

|  |  |  |  |  |  |  |
|----|----|----|----|----|----|----|
| Req ID | Requirement | Design ID | Task ID | Test ID | Code link | Status |
| REQ-\_\_\_ | Write the requirement in one clear sentence. | DD-\_\_\_ | TASK-\_\_\_ | TEST-\_\_\_ | file/function | Draft / Ready / Done |
| REQ-\_\_\_ | Add one row for each important requirement. | DD-\_\_\_ | TASK-\_\_\_ | TEST-\_\_\_ | file/function | Draft / Ready / Done |

Keep the matrix close to the requirement document or technical specification. If it is hidden in another tool, you are less likely to maintain it. Since this book is self-contained, you can copy the template directly into your own project document.

<table class="class_s6HS">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Prompt: Prompt Box: Generate a first traceability matrix</p>
<p>Use this prompt after you have written your requirements and technical specification:<br />
</p>
<p>“Using the requirements and technical specification below, create a Requirements Traceability Matrix. For each requirement, include a requirement ID, linked design decision, suggested engineering task, suggested test case, likely code area, and status. Do not invent features outside the provided specification.”</p></td>
</tr>
</tbody>
</table>

## 10.8 Using Traceability to Find Missing Features

The matrix becomes a quality tool when you look for gaps. A gap is any missing link. You may find a requirement with no test, a task with no requirement, or code that does not connect back to any approved feature.

![](assets/image_rsrcR12.jpg)

Figure 10.3: Blank links in the matrix help you find missing or unclear work before the build is trusted.

|  |  |  |
|----|----|----|
| Gap found | What it may mean | What you should do |
| Requirement has no design link. | The implementation approach is unclear. | Write or confirm the design decision. |
| Design has no task. | The work has not been planned. | Create a small agent-friendly task. |
| Task has no test. | You cannot verify completion. | Write at least one test case. |
| Test has no code link. | The implementation may be missing or hard to locate. | Add file/function reference after implementation. |
| Code has no requirement. | The agent may have added unapproved behavior. | Remove it or document and approve it. |

## 10.9 Practical Example: Tracking a Login Feature from Requirement to Code

Now you will trace a small login feature. The goal is not to build a full authentication system in this chapter. The goal is to see how one feature moves from requirement to code without losing meaning.

### Step 1: Start with the requirement

REQ-AUTH-001\
A registered user must be able to sign in using an email address and password.\
 

### Step 2: Link the design decision

DD-AUTH-001\
Use server-side email/password authentication.\
Passwords must be stored as hashes.\
A successful login returns a short-lived session token.\
 

### Step 3: Create implementation tasks

|  |  |
|----|----|
| Task ID | Task |
| TASK-AUTH-001 | Create the login request contract with email and password fields. |
| TASK-AUTH-002 | Validate email and password input before checking credentials. |
| TASK-AUTH-003 | Verify the password hash and create a session token. |
| TASK-AUTH-004 | Return a safe error message for invalid credentials. |

### Step 4: Create tests before trusting the code

|  |  |  |
|----|----|----|
| Test ID | Test case | Expected result |
| TEST-AUTH-001 | Missing password in request. | Return 400 with validation error. |
| TEST-AUTH-002 | Valid email and password. | Return 200 with session token. |
| TEST-AUTH-003 | Wrong password. | Return 401 with generic error. |

### Step 5: Link the code

\# auth/login.py\

def login_user(email, password):\
    if not email or not password:\
        return {"error": "email and password are required"}, 400\

user = find_user_by_email(email)\
    if user is None or not verify_password_hash(password, user.password_hash):\
        return {"error": "invalid email or password"}, 401\

token = create_session_token(user.id)\
    return {"token": token}, 200\
  

This code is intentionally small so you can focus on the traceability chain. In a production project, you would also include rate limiting, audit logging, session expiration, secure cookie settings, and stronger security review. Those additions should appear as separate requirements, tasks, and tests rather than hidden assumptions.

### Step 6: Complete the traceability row

|  |  |  |  |  |  |
|----|----|----|----|----|----|
| Req ID | Design ID | Task IDs | Test IDs | Code link | Status |
| REQ-AUTH-001 | DD-AUTH-001 | TASK-AUTH-001 to 004 | TEST-AUTH-001 to 003 | auth/login.py -\> login_user() | Ready for review |

<table class="class_s6EP">
<tbody class="class-0">
<tr>
<td class="class_s6EJ"><p>Checkpoint: Review question for the example</p>
<p>What is missing from the login feature? A good answer is session expiration. If session expiration matters, it should become a new requirement, not a hidden assumption inside the same row.</p></td>
</tr>
</tbody>
</table>

## Traceability Review Checklist

• Every important requirement has a unique ID.

• Every requirement links to at least one design decision or implementation approach.

• Every design decision links to one or more small tasks.

• Every task links to at least one test case.

• Every implemented feature has a code link.

• Any code without a requirement has been removed, documented, or approved.

• Any blank matrix cell has been reviewed before moving forward.

## Key Takeaways

• Traceability turns requirements into a chain of evidence.

• AI-generated software needs traceability because fast output can hide missing behavior.

• A Requirements Traceability Matrix can be simple and still powerful.

• Blank links in the matrix help you find missing design, tasks, tests, or code.

• You should treat code with no requirement as suspicious until it is approved.

## Review Questions

1\. In your own words, what does requirements traceability mean?

2\. Why is traceability especially useful when AI agents generate code?

3\. What is the difference between a requirement and a design decision?

4\. Why should every task have a linked test?

5\. What should you do when you find code that does not link back to an approved requirement?

## Practical Exercises

|  |  |
|----|----|
| Exercise | What to do |
| 1\. Trace one requirement | Choose one requirement from a project idea and link it to a design decision, task, test, and code location. |
| 2\. Find missing links | Create a small traceability matrix with five rows. Leave two cells blank, then explain what risk each blank cell creates. |
| 3\. Improve an AI prompt | Write a prompt that asks an AI assistant to generate implementation tasks only from approved requirements. |

## In Summary

Requirements traceability helps you keep control of the build. Instead of hoping that your AI agent understood the requirement, you create a visible chain from requirement to design decision, task, test, and code. This makes missing features easier to find, reviews easier to perform, and changes safer to manage.

In the next chapter, you will move deeper into working with AI coding agents. You will learn what they can do, what they should not be trusted to do without guidance, and how to use your specifications as guardrails for agent-driven work.

# Part III

# AI Agents, Prompts, and Controlled Spec-to-Code Workflows

# Chapter 11

# Working with AI Coding Agents

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

In the previous chapter, you learned how traceability connects a requirement to design decisions, tasks, tests, and code. This chapter shows you how to bring AI coding agents into that chain without losing control of the project.

You will learn what an AI coding agent can do, where it can fail, how it reads context, and how to give it rules that keep its work aligned with your specifications. The goal is not to let the agent “take over.” The goal is to make the agent useful, narrow, reviewable, and safe.

## Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters |
|----|----|
| Explain the difference between a chat assistant and an AI coding agent. | You will know which tool to use for thinking, drafting, editing, and implementation. |
| Give an agent useful project context. | Better context reduces guessing and improves the quality of generated code. |
| Write clear instructions that limit what the agent may change. | This helps you prevent surprise edits, broken files, and unapproved scope expansion. |
| Use specifications as guardrails for agent work. | The agent will follow your requirements instead of inventing behavior. |
| Build a reusable agent instruction file. | You will have a standard starting point for every controlled AI development task. |

![Image: image1.png](assets/image_rsrcR13.jpg)

Figure 11.1: A chat assistant helps you think and draft; a coding agent can change project files, so it needs stronger guardrails.

## 11.1 What AI Coding Agents Can and Cannot Do

An AI coding agent is a software assistant that can work across a project, not just inside a single answer. Depending on the tool, it may read files, suggest edits, create code, update tests, run commands, and summarize what changed.

This sounds powerful, but you should treat the agent as a fast junior collaborator, not as an independent engineer. It can move quickly, but it does not automatically understand your business rules, hidden constraints, long-term architecture, or quality standard unless you give those things clearly.

| Agents are good at... | Agents are weak at... |
|----|----|
| Generating boilerplate code from clear instructions. | Reading your mind when requirements are vague. |
| Following small, well-scoped implementation tasks. | Knowing which trade-off your business prefers. |
| Creating tests from acceptance criteria. | Detecting every security or performance risk without guidance. |
| Explaining code and proposing refactors. | Understanding undocumented legacy behavior. |
| Speeding up repetitive edits. | Protecting your architecture if you give it no boundaries. |

<table class="class_s72M">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>NOTE: Beginner rule</p>
<p>Do not ask an agent to “build the whole app.” Ask it to complete one specific task that is linked to a requirement, a design decision, and a test expectation.</p></th>
</tr>
</thead>
&#10;</table>

## 11.2 Chat-Based Assistants vs Coding Agents

A chat-based assistant is best when you want explanation, planning, comparison, review, or help writing a document. A coding agent is best when you want controlled changes inside a project workspace.

You can use both, but you should not confuse their roles. First, use chat to think through the problem. Then use the agent to perform a narrow, approved implementation task.

| Situation | Use a chat assistant when... | Use a coding agent when... |
|----|----|----|
| Planning | You need to understand options, risks, or structure. | You already have a task and need changes applied. |
| Specification work | You are drafting requirements, PRDs, or technical specs. | You want the agent to update local spec files from approved text. |
| Implementation | You want pseudocode or an explanation before building. | You want code changes made in approved files. |
| Review | You want an independent critique of a design or code snippet. | You want the agent to run checks and report mismatches. |

## 11.3 How Agents Read Context

An agent does not understand your project the way you do. It builds a working picture from the context you provide: instructions, specifications, task files, existing code, tests, and review notes. If that context is incomplete, the agent fills gaps by guessing.

Good context should answer five questions: What is this project? What task should be done now? Which files matter? What must not change? How will you know the work is correct?

![Image: image2.png](assets/image_rsrcR14.jpg)

Figure 11.2: The agent context stack should move from stable project rules to the exact task you want completed now.

<table class="class_s74V">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>NOTE: Context is not volume</p>
<p>Giving an agent more text is not always better. Give it the right documents, the exact task, the relevant files, and the rules that limit the work.</p></th>
</tr>
</thead>
&#10;</table>

## 11.4 Giving Agents the Right Instructions

A weak instruction tells the agent what you want in broad language. A strong instruction tells the agent the task, the boundary, the source of truth, the expected output, and the review standard.

Use this pattern when you assign work:

Task: \[State the exact task\]\
Source of truth: \[Requirement ID, spec section, or task file\]\
Allowed files: \[List files or folders the agent may inspect or edit\]\
Do not change: \[List files, behavior, or design choices that are off-limits\]\
Expected output: \[Code, tests, documentation, or review notes\]\
Completion check: \[How the work will be verified\]

| Weak instruction | Stronger instruction |
|----|----|
| Add authentication. | Implement REQ-AUTH-001 only: email-and-password login. Use the existing user model. Do not add social login. Add validation and tests. |
| Fix the dashboard. | Fix TASK-DASH-004: the project count should exclude archived projects. Update the service function and its unit test only. |
| Improve the API. | Update the POST /projects contract to require name and ownerId. Do not change response fields. Add validation errors for missing fields. |

## 11.5 Preventing Agents from Making Unapproved Changes

An agent may try to be helpful by changing more than you asked. That can create hidden risk. Your job is to reduce the agent’s freedom until the task is small enough to review clearly.

Use a simple approval loop: first ask the agent to explain the planned change; then approve or correct the plan; then allow implementation; then review the result against the requirement and tests.

![Image: image3.png](assets/image_rsrcR15.jpg)

Figure 11.3: A controlled agent workflow keeps every change small, approved, testable, and reviewable.

| Control rule | How you apply it |
|----|----|
| One task at a time | Do not combine login, registration, password reset, and roles in one request. |
| Approved files only | Tell the agent which folders or files it may edit. |
| Plan before edit | Ask for a short plan before allowing implementation. |
| No silent assumptions | Require the agent to report unclear requirements before coding. |
| Tests required | Every behavior change should include or update a test. |
| Review before next task | Do not move to the next task until you have checked the current result. |

## 11.6 Using Specs as Guardrails

A specification is a guardrail because it limits what the agent is allowed to build. Without a spec, the agent may choose its own behavior. With a spec, the agent must follow an approved source of truth.

When you assign a task, point the agent to the exact requirement, technical decision, API contract, or acceptance criterion that controls the work. This helps you avoid features that sound good but were never approved.

| Spec artifact | How it guards the agent |
|----|----|
| Requirement | Defines the behavior that must exist. |
| Acceptance criteria | Defines how you know the behavior is correct. |
| Technical specification | Defines the system design the agent must follow. |
| API contract | Defines request fields, response fields, and error rules. |
| Traceability matrix | Shows whether the task, test, and code are linked to the requirement. |

## 11.7 Defining Agent Workflow Rules

Workflow rules tell the agent how to behave before, during, and after implementation. These rules should be simple enough to reuse in every project.

For beginner-friendly control, use three stages: prepare, implement, and report. The agent should not skip any stage.

| Stage | Agent must do this | You check this |
|----|----|----|
| Prepare | Restate the task, list relevant files, and identify assumptions. | The agent understands the scope and is not expanding it. |
| Implement | Change only approved files and keep the solution small. | The code matches the spec and does not create surprise behavior. |
| Report | Summarize changes, tests, risks, and unresolved questions. | You can review the work without hunting through every file blindly. |

<table class="class_s72M">
<thead class="class-0">
<tr>
<th class="class_sHB"><p>NOTE: Practical rule</p>
<p>If an agent cannot explain what it changed, why it changed it, and how to verify it, the task is not complete.</p></th>
</tr>
</thead>
&#10;</table>

## 11.8 Building an Agent Instruction File

An agent instruction file is a reusable set of rules you keep inside the project workspace. It tells the agent how to behave every time it works on the project.

Because this book is fully self-contained, you do not need an external repository to use this idea. You can create a local file such as /docs/agent-instructions.md and copy the following template into it.

\# Agent Instruction File\

\## Project rule\
You are assisting with a spec-driven AI engineering project. Do not invent features. Follow the approved requirements, specifications, tasks, and tests.\

\## Source-of-truth order\
1. Engineering Intent Document\
2. Product Requirements Document\
3. Technical Specification\
4. API and Database Specs\
5. Current Task File\
6. Existing Code and Tests\

\## Workflow rule\
Before making changes, restate the task, list the files you plan to inspect, and identify assumptions. Wait for approval if the task is unclear.\

\## Change rule\
Change only files needed for the approved task. Do not refactor unrelated code. Do not rename public interfaces unless the task explicitly requires it.\

\## Testing rule\
For behavior changes, add or update tests. If tests cannot be run, explain what should be tested manually.\

\## Reporting rule\
After the work, report: files changed, reason for each change, tests added or updated, risks, and unanswered questions.

| Instruction section | Purpose |
|----|----|
| Project rule | Sets the overall behavior expectation. |
| Source-of-truth order | Tells the agent which document wins when information conflicts. |
| Workflow rule | Forces planning before editing. |
| Change rule | Stops unnecessary edits and scope expansion. |
| Testing rule | Connects implementation to quality control. |
| Reporting rule | Makes review easier after the agent finishes. |

## Practical Mini Workflow: Assigning One Safe Agent Task

Use the following example when you want the agent to implement a small login validation rule from Chapter 10’s traceability example.

Task: Implement REQ-AUTH-001 validation for login.\
Source of truth: Requirements section REQ-AUTH-001 and API error rules.\
Allowed files: auth-service, login-controller, login-validation-test.\
Do not change: user registration, password reset, database schema, or user roles.\
Expected output: validation logic and tests for missing email and missing password.\
Completion check: tests pass and error responses match the API contract.

Notice how this task does not say “build authentication.” It says exactly which part of authentication to work on. This is the difference between uncontrolled AI coding and spec-driven agent work.

## Chapter Checklist

| Before you let an agent work, confirm that... | Done |
|----|----|
| The task is linked to a requirement, specification, or traceability row. | \[ \] |
| The task is small enough to review in one sitting. | \[ \] |
| The agent knows which files it may change. | \[ \] |
| The agent knows what not to change. | \[ \] |
| The agent must explain its plan before implementation. | \[ \] |
| The expected tests or manual checks are clear. | \[ \] |
| The agent must summarize changes, risks, and open questions. | \[ \] |

## Key Takeaways

- AI coding agents are useful, but they need boundaries because they can make project-wide changes.
- A chat assistant helps you think; a coding agent helps you apply controlled changes.
- Context quality controls output quality. Give the agent the right specs, task, files, constraints, and review standard.
- Specs act as guardrails by telling the agent what is approved and what is not approved.

## Review Questions

1.  Why should you treat an AI coding agent differently from a chat-based assistant?
2.  What five questions should good agent context answer?
3.  Why is “plan before edit” an important rule?
4.  How does a specification act as a guardrail?
5.  What should an agent report after completing a task?

## Practical Exercises

### Exercise 1: Rewrite a weak instruction

Take this weak instruction: “Improve the project dashboard.” Rewrite it using task, source of truth, allowed files, do-not-change rules, expected output, and completion check.

### Exercise 2: Create your first agent instruction file

Using the template in this chapter, create a local instruction file for a simple task management application. Keep it under one page.

### Exercise 3: Build a safe task request

Choose one requirement from Chapter 5 or Chapter 6 and write an agent task request that is narrow, testable, and reviewable.

## In Summary

AI coding agents can speed up implementation, but they must work inside a controlled process. You should not give an agent a vague request and hope it builds the right thing. You should give it a clear task, approved context, specific boundaries, and a review standard.

In this chapter, you learned how agents differ from chat assistants, how agents read context, how to prevent unapproved changes, and how to write a reusable agent instruction file.

# Chapter 12

# Context Engineering for AI Development

## \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

In Chapter 11, you learned that an AI coding agent is only useful when you control its instructions, permissions, and workflow. In this chapter, you go one level deeper: you learn how to control the context the agent receives. Context is the background information, project structure, requirements, technical decisions, and task details that guide the agent before it writes or changes code.

A beginner mistake is to give an agent everything at once or almost nothing at all. Both approaches cause problems. Too little context makes the agent guess. Too much context makes the agent confused. Your goal is to give the agent the right information, in the right order, for the current task.

By the end of this chapter, you will be able to build a compact project context pack that helps an AI agent produce focused, aligned, and reviewable work without depending on any external repository or companion files.

## Learning Objectives

|  |  |
|----|----|
| By the end of this chapter, you will be able to... | Why it matters |
| Explain why context controls AI output quality. | You will know why better prompts fail when the project background is weak. |
| Create a useful project background for an agent. | You will reduce guessing before the agent begins work. |
| Supply requirements, specs, file maps, and coding standards clearly. | You will help the agent follow your actual design instead of inventing one. |
| Keep context small but useful. | You will avoid confusing the agent with unnecessary information. |
| Update context safely as the project changes. | You will prevent old assumptions from causing new defects. |
| Build a complete project context pack. | You will have a reusable template you can apply in later chapters. |

## 12.1 Why Context Controls AI Output Quality

When you ask an AI agent to build or change software, the agent does not automatically understand your whole project. It works from the information you provide, the files it can inspect, and the instructions you give it. That information becomes its working context.

Context engineering means deliberately shaping that information so the agent can make better decisions. It is not just prompting. Prompting tells the agent what to do now. Context tells the agent what world it is working inside.

For example, the instruction “build the login page” is weak by itself. The agent does not know your user roles, your authentication rules, your file structure, your naming style, your error handling rules, or what already exists. A better instruction gives the task and the relevant context around the task.

<table class="class_s7HK">
<tbody class="class-0">
<tr>
<td class="class_s7HF"><p>RULE: Beginner Rule</p>
<p>Before you ask an agent to write code, ask yourself: “What does the agent need to know to avoid guessing?” If the answer is not in the prompt, context pack, or visible files, the agent may invent it.</p></td>
</tr>
</tbody>
</table>

![Image: image1.png](assets/image_rsrcR16.jpg)

Figure 12.1: The quality of the agent output depends on the quality of the context it receives.

## 12.2 Giving the Agent the Right Project Background

Project background is the short explanation that tells the agent what the system is, who it is for, and what problem it solves. This should be short enough to read quickly but specific enough to guide decisions.

A useful project background usually answers five questions:

- What are you building?
- Who will use it?
- What problem does it solve?
- What is the current stage of the project?
- What should the agent avoid changing?

Notice the last question. Context is not only about what the agent should do. It also defines what the agent should not touch. This protects existing decisions and keeps the project stable.

### Weak Background vs Useful Background

|  |  |
|----|----|
| Weak background | Useful background |
| Build a dashboard app. | You are building a small SaaS dashboard for project teams. Users can create projects, add tasks, assign tasks, and view basic progress. |
| Make it simple. | The first version must support only three roles: owner, manager, and member. Do not add billing, chat, or advanced analytics yet. |
| Use normal coding style. | Use clear function names, small modules, server-side validation, simple error messages, and the existing folder structure shown below. |

## 12.3 Supplying Requirements and Technical Specs

The agent should not receive only a general idea. It should receive the specific requirement or technical decision related to the current work. You do not need to paste the entire book-sized project plan into every prompt. You need to supply the relevant slice.

A relevant slice includes the requirement being implemented, the acceptance criteria, the technical decision that affects the implementation, and the expected output. This creates a straight line from spec to work.

<table class="class_s7K9">
<tbody class="class-0">
<tr>
<td class="class_s7HF"><p>PATTERN: Context Slice Pattern</p>
<p>Use this pattern when you give an agent a focused task:</p>
<p>1. Current goal: what you want done now.</p>
<p>2. Relevant requirement: the requirement being implemented.</p>
<p>3. Technical rule: architecture, API, database, or style constraint.</p>
<p>4. Acceptance criteria: how you will judge the result.</p>
<p>5. Restrictions: what the agent must not change.</p></td>
</tr>
</tbody>
</table>

Here is a compact example for a login feature:

<table class="class_s7KH">
<tbody class="class-0">
<tr>
<td class="class_sPK-1">Current goal: Implement the login validation logic.<br />
Relevant requirement: Users must log in with email and password.<br />
Acceptance criteria:<br />
- Email is required and must be valid.<br />
- Password is required.<br />
- Invalid credentials return a safe error message.<br />
Technical rule: Do not reveal whether the email or password was wrong.<br />
Restriction: Do not change the database schema in this task.</td>
</tr>
</tbody>
</table>

## 12.4 Supplying File Structure and Coding Standards

An AI agent can damage a project when it does not understand where files belong. It may create duplicate folders, place code in the wrong layer, or ignore the structure you already chose. A simple file map prevents this.

The file map does not need to list every file in a large project. For a beginner-friendly workflow, list the folders the agent needs for the current task and explain what belongs in each folder.

<table class="class_s7KH">
<tbody class="class-0">
<tr>
<td class="class_sPK-1">project-board/<br />
  docs/<br />
    requirements.md        # user-facing and system requirements<br />
    technical-spec.md      # architecture, API, data, and security decisions<br />
    context-pack.md        # compact agent context for current work<br />
  src/<br />
    pages/                 # screen-level frontend pages<br />
    components/            # reusable interface pieces<br />
    api/                   # API route handlers or client calls<br />
    services/              # business logic<br />
    data/                  # data access and schema helpers<br />
  tests/<br />
    unit/                  # small behavior tests<br />
    integration/           # API and workflow tests</td>
</tr>
</tbody>
</table>

Coding standards tell the agent how to write work that matches your project. Keep them short. The goal is not to write a full style manual. The goal is to prevent avoidable inconsistency.

|  |  |
|----|----|
| Standard area | Example rule |
| Naming | Use clear names such as createProject, validateTaskInput, and getUserById. |
| Functions | Prefer small functions that do one job. |
| Validation | Validate inputs before saving or processing data. |
| Errors | Return safe user-facing messages. Do not expose internal details. |
| Tests | Add or update tests for every behavior change. |

## 12.5 Keeping Context Small but Useful

Good context is not the same as maximum context. If you give the agent too much information, it may focus on the wrong part of the project, follow old instructions, or mix unrelated decisions together. Your job is to make the useful context easy to find.

Use the smallest context that still allows the agent to complete the task safely. If the agent is working on the task creation API, it probably needs task requirements, relevant data fields, the API contract, validation rules, and test expectations. It does not need the full deployment plan.

|  |  |  |
|----|----|----|
| Task type | Include | Usually exclude |
| Frontend screen | User story, UI behavior, component rules, error states | Database migration details |
| API endpoint | Request/response contract, validation rules, auth rule, tests | Full product roadmap |
| Database change | Entity fields, relationships, constraints, migration notes | UI copy and screen layout |
| Test writing | Acceptance criteria, expected behavior, edge cases | Unrelated features |

![Image: image2.png](assets/image_rsrcR17.jpg)

Figure 12.2: A useful context pack is layered, focused, and task-specific.

## 12.6 Preventing Context Confusion

Context confusion happens when the agent receives mixed, stale, incomplete, or conflicting information. The agent may then follow the wrong instruction even when your current prompt seems clear.

For example, your earlier spec may say that tasks only have two statuses: open and done. Later, you decide to use three statuses: todo, in progress, and done. If both instructions remain in the agent context, the agent may choose either one. That is context conflict.

<table class="class_s7K9">
<tbody class="class-0">
<tr>
<td class="class_s7HF"><p>WATCH OUT: Common Context Confusion Triggers</p>
<p>- Old requirements that were never removed.</p>
<p>- Two different names for the same feature.</p>
<p>- A prompt that conflicts with the technical specification.</p>
<p>- File maps that no longer match the actual structure.</p>
<p>- Acceptance criteria that are not linked to the current task.</p></td>
</tr>
</tbody>
</table>

To prevent confusion, use a simple rule: when a decision changes, update the context before you ask the agent for more work. Do not rely on the agent to guess which instruction is newer.

## 12.7 Updating Agent Context as the Project Changes

A project context pack is not permanent. It should change as your project changes. But you should update it carefully so it remains a trusted source of direction.

The safest method is to update context after review, not during uncontrolled generation. First, let the agent complete a small task. Next, review the output. Then decide whether any requirement, design decision, file map, or rule needs to change. Finally, update the context pack before the next task begins.

![Image: image3.png](assets/image_rsrcR18.jpg)

Figure 12.3: Update the context only after you review what changed.

### Context Update Checklist

- Did the requirement change?
- Did the technical decision change?
- Did the file structure change?
- Did a new rule need to be added?
- Did an old rule become false?
- Does the next task need a smaller context slice?

## 12.8 Practical Example: Creating a Project Context Pack

Now you will create a project context pack for a small SaaS application called ProjectBoard. The goal is not to include every detail. The goal is to give the agent enough context to work safely on one feature at a time.

Assume you want the agent to implement the task creation API. Your context pack should include the project background, the current goal, the relevant requirements, the technical decisions, the file map, the coding standards, and the restrictions.

### Project Context Pack Template

<table class="class_s7KH">
<tbody class="class-0">
<tr>
<td class="class_sPK-0"><p># Project Context Pack<br />
</p>
<p>## 1. Project Background<br />
Project name: [Name]<br />
Purpose: [What the system helps users do]<br />
Primary users: [User roles]<br />
Current stage: [Planning / building / testing / improving]<br />
</p>
<p>## 2. Current Task<br />
Task: [One focused task]<br />
Expected output: [What should be created or changed]<br />
Do not change: [Files, schema, features, or decisions to protect]<br />
</p>
<p>## 3. Relevant Requirements<br />
Requirement ID: [REQ-###]<br />
Requirement statement: [What the system must do]<br />
Acceptance criteria:<br />
- [Criterion 1]<br />
- [Criterion 2]<br />
- [Criterion 3]<br />
</p>
<p>## 4. Technical Decisions<br />
Architecture rule: [Relevant architecture decision]<br />
Data rule: [Relevant database or model rule]<br />
API rule: [Relevant endpoint or contract rule]<br />
Security rule: [Relevant authentication or authorization rule]<br />
</p>
<p>## 5. File Map<br />
[Show only the folders and files relevant to this task]<br />
</p>
<p>## 6. Coding Standards<br />
- Keep functions small and readable.<br />
- Validate all inputs.<br />
- Return safe error messages.<br />
- Add or update tests for changed behavior.<br />
</p>
<p>## 7. Review Rules<br />
Before finishing, explain:<br />
- What changed<br />
- Which requirement was implemented<br />
- Which tests should pass<br />
- Any assumption made</p></td>
</tr>
</tbody>
</table>

### Completed Example: ProjectBoard Task Creation API

<table class="class_s7KH">
<tbody class="class-0">
<tr>
<td class="class_sPK-0"><p># Project Context Pack<br />
</p>
<p>## 1. Project Background<br />
Project name: ProjectBoard<br />
Purpose: Helps small teams create projects, add tasks, assign work, and track progress.<br />
Primary users: owner, manager, member<br />
Current stage: Building the first working version<br />
</p>
<p>## 2. Current Task<br />
Task: Create the API behavior for adding a new task to a project.<br />
Expected output: API handler logic, validation rules, and unit tests.<br />
Do not change: User authentication, project schema, or dashboard UI.<br />
</p>
<p>## 3. Relevant Requirements<br />
Requirement ID: REQ-TASK-001<br />
Requirement statement: A manager can create a task inside an existing project.<br />
Acceptance criteria:<br />
- Title is required.<br />
- Project ID is required.<br />
- Due date is optional.<br />
- Status defaults to "todo".<br />
- A member cannot create tasks unless given manager permission.<br />
</p>
<p>## 4. Technical Decisions<br />
Architecture rule: Keep API handling separate from business logic.<br />
Data rule: Task belongs to one project and may be assigned to one user.<br />
API rule: POST /api/projects/{projectId}/tasks creates a task.<br />
Security rule: Check the current user's role before creating the task.<br />
</p>
<p>## 5. File Map<br />
src/api/tasks/createTaskHandler.js      # request handling<br />
src/services/tasks/createTask.js        # business logic<br />
src/services/tasks/validateTaskInput.js # validation rules<br />
tests/unit/createTask.test.js           # unit tests<br />
</p>
<p>## 6. Coding Standards<br />
- Keep validation separate from request handling.<br />
- Use clear error messages.<br />
- Do not expose internal database errors.<br />
- Add tests for valid input, missing title, missing project ID, and unauthorized user.<br />
</p>
<p>## 7. Review Rules<br />
Before finishing, explain what changed and show how the work maps to REQ-TASK-001.</p></td>
</tr>
</tbody>
</table>

<table class="class_s7SU">
<tbody class="class-0">
<tr>
<td class="class_s7HF"><p>PROMPT: Prompt You Can Use</p>
<p>Using the Project Context Pack above, implement only the current task. Do not add unrelated features. Do not change protected files or decisions. After completing the work, summarize what changed, list the requirement implemented, and identify the tests that should pass.</p></td>
</tr>
</tbody>
</table>

## Chapter Checklist

- You can explain why context controls AI output quality.
- You can write a short project background for an AI agent.
- You can supply only the requirements and specs needed for the current task.
- You can describe a file map and coding standards clearly.
- You can keep context small without making it incomplete.
- You can identify and fix context confusion.
- You can update a context pack as the project changes.
- You can create a complete project context pack inside the book workflow.

## Key Takeaways

- Context is the project knowledge an agent uses before it acts.
- Prompting tells the agent what to do now; context tells the agent what world it is working in.
- Too little context causes guessing; too much context causes confusion.
- A good context pack includes background, requirements, technical decisions, file map, standards, current task, and review rules.
- Context should be updated after review so old assumptions do not damage new work.

## Review Questions

1.  What is the difference between a prompt and context?
2.  Why can too much context create weak AI output?
3.  What should you include in a project background?
4.  How does a file map help an AI coding agent?
5.  What is context confusion?
6.  When should you update the context pack?

## Practical Exercises

Exercise 1: Write a project background: Choose a simple app idea and write a five-sentence background that explains what you are building, who will use it, and what the agent must avoid changing.

Exercise 2: Create a context slice: Pick one feature from your idea. Write the current goal, relevant requirement, acceptance criteria, technical rule, and restrictions.

Exercise 3: Build a mini context pack: Use the template in this chapter to create a one-page context pack for one task. Keep it focused and remove unrelated details.

## In Summary

Context engineering is how you control what an AI coding agent understands before it works. You learned that better output does not come from longer prompts alone. It comes from focused project background, relevant requirements, clear technical decisions, useful file maps, coding standards, restrictions, and review rules.

You also learned how to keep context small but useful, how to prevent stale or conflicting instructions, and how to update the context pack as your project changes. In the next chapter, you will use this context foundation to write stronger prompts directly from specifications.

# Chapter 13

# Prompting from Specifications

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_AI does not become reliable because you write longer prompts. It becomes more useful when your prompt is connected to clear specifications. In this chapter, you will learn how to turn requirements, product specs, technical specs, API contracts, and test plans into focused instructions that an AI coding agent can follow without guessing.

In Chapter 12, you learned how to prepare context for an AI agent. Now you will learn how to turn that context into precise prompts. A prompt is not a replacement for a specification. A prompt is the short instruction that tells the agent what to do with the specification.

This chapter keeps the workflow beginner friendly. You will start with weak prompts, improve them step by step, and then build reusable prompt templates that you can use inside your own project folder.

## Learning Objectives

|  |  |
|----|----|
| By the end of this chapter, you will be able to | Why it matters |
| Explain why normal prompts often produce weak code | You will avoid asking AI for software without giving it a clear source of truth. |
| Prompt from requirements, product specs, and technical specs | You will guide the agent using documents you already created earlier in the book. |
| Prompt from API contracts and test expectations | You will make AI output easier to verify. |
| Ask for refactoring without breaking behavior | You will improve existing code while protecting approved functionality. |
| Use reusable prompt templates | You will create repeatable workflows instead of rewriting instructions every time. |

![Image: image1.png](assets/image_rsrcR19.jpg)

Figure 13.1: The spec-driven prompt pipeline.

## 13.1 Why Normal Prompts Produce Weak Code

A normal prompt is usually written as a request. It may say, "Build a login page" or "Create a task API." That kind of prompt is easy to write, but it gives the AI agent too much room to guess.

When the agent guesses, it may choose the wrong fields, ignore security rules, create extra features, or build code that does not match your product direction. The problem is not always the AI model. Often, the problem is that the prompt does not tell the agent what the software must do, what it must not do, and how the output will be checked.

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s5H6"><p>Rule: Prompting rule</p>
<p>Do not ask the agent to invent the product. Ask it to implement a specific part of an already defined product.</p></td>
</tr>
</tbody>
</table>

A weak prompt starts with the desired output. A strong prompt starts with the approved specification. This means you should first show the agent the requirement, feature scope, technical constraints, and expected result. Then you ask for a specific deliverable.

### Weak prompt

|                                   |
|-----------------------------------|
| Build a login feature for my app. |

### Stronger spec-driven prompt

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-1">Using the login requirements below, create only the backend login endpoint.<br />
Do not create the frontend. Do not add social login.<br />
Follow the API contract and validation rules exactly.<br />
Return the endpoint code, the validation logic, and a short explanation of how the code satisfies each acceptance criterion.</td>
</tr>
</tbody>
</table>

The second prompt is better because it controls scope, references the specification, sets boundaries, and defines the output format.

## 13.2 How to Prompt with Requirements

A requirement tells the agent what the system must do. When you prompt from requirements, your goal is to make sure the agent implements the required behavior and does not add unrelated behavior.

Use this simple structure: state the requirement, state the task, state the boundary, and state the acceptance check.

<table class="class_sHV">
<tbody class="class-0">
<tr class="class-3">
<td class="class_s7WR">Prompt part</td>
<td class="class_s7WV">What you include</td>
<td class="class_s7WZ">Example</td>
</tr>
<tr>
<td class="class_s7X4">Requirement</td>
<td class="class_s7X8">The approved behavior</td>
<td class="class_s7XC">Users must log in with email and password.</td>
</tr>
<tr>
<td class="class_s7X4">Task</td>
<td class="class_s7X8">The exact work to complete</td>
<td class="class_s7XC">Create the login validation function.</td>
</tr>
<tr>
<td class="class_s7X4">Boundary</td>
<td class="class_s7X8">What not to change</td>
<td class="class_s7XC">Do not modify registration or password reset.</td>
</tr>
<tr>
<td class="class_s7X4">Check</td>
<td class="class_s7X8">How you will verify it</td>
<td class="class_s7XC">Return how each acceptance criterion is handled.</td>
</tr>
<tr>
<td colspan="3" class="class_s7YA"><p>Prompt Template: Requirement-to-Implementation<br />
</p>
<p>You are working from this approved requirement:<br />
[PASTE REQUIREMENT]<br />
</p>
<p>Your task:<br />
[STATE ONE SMALL TASK]<br />
</p>
<p>Boundaries:<br />
- Do not change: [LIST FILES OR FEATURES]<br />
- Do not add: [LIST OUT-OF-SCOPE ITEMS]<br />
</p>
<p>Acceptance criteria:<br />
[PASTE ACCEPTANCE CRITERIA]<br />
</p>
<p>Output required:<br />
- Implementation steps<br />
- Code or structured draft<br />
- A short traceability note showing how the output satisfies the requirement</p></td>
</tr>
</tbody>
</table>

## 13.3 How to Prompt with Product Specs

A product specification explains why the feature exists, who uses it, what is in scope, and what is outside the current release. When you prompt from a product spec, you help the agent understand the user experience and the business goal behind the feature.

This matters because a feature can be technically correct but still wrong for the product. For example, a dashboard may work, but if it shows the wrong metrics for the target user, the product requirement is not satisfied.

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s5H6"><p>Tip: Product-spec prompt focus</p>
<p>When you use a product spec, ask the agent to respect user goals, feature scope, out-of-scope items, and success metrics.</p></td>
</tr>
</tbody>
</table>

<table class="class_s7Z3">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Prompt Template: Product-Spec-to-Feature Plan<br />
</p>
<p>Using the product requirements below, create a feature plan for [FEATURE NAME].<br />
</p>
<p>Product goal:<br />
[PASTE PRODUCT GOAL]<br />
</p>
<p>Target user:<br />
[PASTE USER PERSONA]<br />
</p>
<p>In scope:<br />
[PASTE FEATURE SCOPE]<br />
</p>
<p>Out of scope:<br />
[PASTE OUT-OF-SCOPE ITEMS]<br />
</p>
<p>Return:<br />
1. The feature behavior in simple steps<br />
2. The screens or endpoints needed<br />
3. The main user flow<br />
4. Risks or unclear points that must be clarified before coding</p></td>
</tr>
</tbody>
</table>

## 13.4 How to Prompt with Technical Specs

A technical specification tells the agent how the software should be built. It includes architecture, frontend rules, backend rules, database decisions, security expectations, performance expectations, and error-handling behavior.

When prompting from a technical spec, do not simply ask the agent to "build the feature." Ask it to implement one technical unit while following the relevant constraints.

![Image: image2.png](assets/image_rsrcR1A.jpg)

Figure 13.2: A complete prompt stack.

<table class="class_s7ZS">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Prompt Template: Technical-Spec-to-Code<br />
</p>
<p>Use the technical specification below as the source of truth.<br />
</p>
<p>Technical area to work on:<br />
[FRONTEND / BACKEND / DATABASE / API / SECURITY]<br />
</p>
<p>Approved technical decisions:<br />
[PASTE RELEVANT TECHNICAL SPEC EXCERPT]<br />
</p>
<p>Task:<br />
[STATE ONE SMALL IMPLEMENTATION TASK]<br />
</p>
<p>Constraints:<br />
- Follow the existing folder structure.<br />
- Use the existing naming style.<br />
- Do not change unrelated modules.<br />
- Do not introduce a new library unless the spec says so.<br />
</p>
<p>Return:<br />
- The proposed files to create or edit<br />
- The implementation<br />
- A short explanation of how the code follows the technical spec</p></td>
</tr>
</tbody>
</table>

## 13.5 How to Prompt with API Contracts

An API contract defines how one part of the system talks to another. It should describe the endpoint, method, request body, response body, status codes, validation rules, and error messages.

API contract prompts are useful because they reduce disagreement between frontend and backend work. If the frontend expects one response format and the backend returns another, the system breaks even if both sides are individually well written.

<table class="class_sHV">
<tbody class="class-0">
<tr class="class-3">
<td class="class_s7UA-1">API contract item</td>
<td class="class_s7UE">What your prompt should preserve</td>
</tr>
<tr>
<td class="class_s7UK-0">Endpoint and method</td>
<td class="class_s7UR">The exact route and HTTP method</td>
</tr>
<tr>
<td class="class_s7UK-0">Request body</td>
<td class="class_s7UR">The required and optional fields</td>
</tr>
<tr>
<td class="class_s7UK-0">Validation rules</td>
<td class="class_s7UR">What must be accepted or rejected</td>
</tr>
<tr>
<td class="class_s7UK-0">Response body</td>
<td class="class_s7UR">The exact data shape the client expects</td>
</tr>
<tr>
<td class="class_s7UK-0">Error responses</td>
<td class="class_s7UR">The status codes and messages for failure cases</td>
</tr>
<tr>
<td colspan="2" class="class_s81B"><p>Prompt Template: API Contract Implementation<br />
</p>
<p>Implement the API endpoint using this contract only:<br />
</p>
<p>Endpoint:<br />
[PASTE ENDPOINT AND METHOD]<br />
</p>
<p>Request contract:<br />
[PASTE REQUEST BODY]<br />
</p>
<p>Response contract:<br />
[PASTE RESPONSE BODY]<br />
</p>
<p>Validation rules:<br />
[PASTE VALIDATION RULES]<br />
</p>
<p>Error behavior:<br />
[PASTE ERROR RESPONSES]<br />
</p>
<p>Important boundaries:<br />
- Do not change the contract.<br />
- Do not rename fields.<br />
- Do not add extra response fields.<br />
- If something is unclear, list the question before writing code.<br />
</p>
<p>Return:<br />
- Endpoint logic<br />
- Validation logic<br />
- Example success response<br />
- Example error response</p></td>
</tr>
</tbody>
</table>

## 13.6 How to Prompt for Tests

Tests are where your specifications become measurable. If a requirement says "a user must receive a clear error when the password is wrong," then a test should prove that behavior.

When prompting for tests, do not ask for generic tests. Ask for tests that map to acceptance criteria, edge cases, error cases, and expected outputs. This keeps the tests connected to the requirement instead of becoming shallow checks.

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Prompt Template: Acceptance-Criteria-to-Tests<br />
</p>
<p>Create tests from the acceptance criteria below.<br />
Do not test behavior that is not listed.<br />
</p>
<p>Feature:<br />
[FEATURE NAME]<br />
</p>
<p>Acceptance criteria:<br />
[PASTE ACCEPTANCE CRITERIA]<br />
</p>
<p>Edge cases:<br />
[PASTE EDGE CASES]<br />
</p>
<p>Error cases:<br />
[PASTE ERROR CASES]<br />
</p>
<p>Return a table with:<br />
- Test ID<br />
- Scenario<br />
- Input<br />
- Expected result<br />
- Requirement ID covered<br />
</p>
<p>Then provide the test code or test pseudocode.</p></td>
</tr>
</tbody>
</table>

### Mini example

|  |  |  |  |  |
|----|----|----|----|----|
| Test ID | Scenario | Input | Expected result | Req ID |
| T-LOGIN-01 | Valid login | Correct email and password | Return success and user session | REQ-LOGIN-01 |
| T-LOGIN-02 | Wrong password | Correct email, wrong password | Return authentication error | REQ-LOGIN-02 |
| T-LOGIN-03 | Missing email | No email provided | Return validation error | REQ-LOGIN-03 |

## 13.7 How to Prompt for Refactoring

Refactoring means improving the structure of existing code without changing its approved behavior. This is one of the places where AI agents can be helpful, but it is also risky. If the prompt is too broad, the agent may rewrite working code, remove edge cases, or change public behavior.

A safe refactoring prompt must include the existing behavior, the reason for refactoring, the boundaries, and the tests that must still pass.

![Image: image3.png](assets/image_rsrcR1B.jpg)

Figure 13.3: Safe refactoring from a specification.

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Prompt Template: Safe Refactoring<br />
</p>
<p>Refactor the code below without changing its approved behavior.<br />
</p>
<p>Current behavior that must remain true:<br />
[PASTE REQUIREMENTS OR ACCEPTANCE CRITERIA]<br />
</p>
<p>Reason for refactoring:<br />
[SIMPLIFY / REMOVE DUPLICATION / IMPROVE NAMING / IMPROVE ERROR HANDLING]<br />
</p>
<p>Boundaries:<br />
- Do not change public function names unless requested.<br />
- Do not change request or response formats.<br />
- Do not remove validation rules.<br />
- Do not introduce unrelated features.<br />
</p>
<p>Tests that must still pass:<br />
[PASTE TEST LIST]<br />
</p>
<p>Return:<br />
1. Refactored code<br />
2. Explanation of what changed<br />
3. Confirmation of what behavior stayed the same<br />
4. Any risk that still needs manual review</p></td>
</tr>
</tbody>
</table>

## 13.8 Prompt Templates for Spec-Driven AI Engineering

You do not need to write every prompt from scratch. You can keep a small prompt library inside your book workflow or project folder. The goal is not to create fancy prompts. The goal is to create repeatable prompts that connect to specifications.

### Template 1: Clarify before building

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Before writing code, review the specification below.<br />
List any missing details, contradictions, risky assumptions, or unclear requirements.<br />
Do not implement anything yet.<br />
</p>
<p>Specification:<br />
[PASTE SPEC]<br />
</p>
<p>Return:<br />
- Missing details<br />
- Contradictions<br />
- Questions I should answer<br />
- Safe assumptions, if any</p></td>
</tr>
</tbody>
</table>

### Template 2: Generate implementation plan

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Using the approved specification below, create a step-by-step implementation plan.<br />
Do not write code yet.<br />
</p>
<p>Specification:<br />
[PASTE SPEC]<br />
</p>
<p>Return:<br />
- Files or modules likely involved<br />
- Tasks in the correct order<br />
- Tests to write before or during implementation<br />
- Risks to review before coding</p></td>
</tr>
</tbody>
</table>

### Template 3: Implement one task

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Implement this one task only:<br />
[TASK ID AND TASK DESCRIPTION]<br />
</p>
<p>Source of truth:<br />
[PASTE REQUIREMENT / TECHNICAL SPEC / API CONTRACT]<br />
</p>
<p>Boundaries:<br />
- Do not work on other tasks.<br />
- Do not change unrelated files.<br />
- Do not add features outside the specification.<br />
</p>
<p>Return:<br />
- Code changes<br />
- Short explanation<br />
- Requirement IDs covered<br />
- Suggested tests</p></td>
</tr>
</tbody>
</table>

### Template 4: Review against the spec

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Review the output below against the approved specification.<br />
Do not rewrite the whole solution unless necessary.<br />
</p>
<p>Approved specification:<br />
[PASTE SPEC]<br />
</p>
<p>Output to review:<br />
[PASTE CODE OR PLAN]<br />
</p>
<p>Return:<br />
- What matches the spec<br />
- What is missing<br />
- What is extra or out of scope<br />
- What should be corrected first</p></td>
</tr>
</tbody>
</table>

## Practical Example: Prompting for the ProjectBoard Login Feature

Now connect the full idea. Suppose you are building ProjectBoard, a small project management app used throughout this book. You already have a login requirement and an API contract. Your job is not to ask the agent to build "authentication" in general. Your job is to ask for one controlled piece of work.

<table class="class_sNR">
<tbody class="class-0">
<tr>
<td class="class_s7W5-0"><p>Approved requirement:<br />
REQ-LOGIN-01: A registered user must be able to log in with email and password.<br />
REQ-LOGIN-02: The system must reject missing fields and incorrect credentials.<br />
REQ-LOGIN-03: The login response must not expose the password or password hash.<br />
</p>
<p>API contract:<br />
POST /api/login<br />
Request: { "email": string, "password": string }<br />
Success response: { "userId": string, "name": string, "token": string }<br />
Error response: { "error": string }<br />
</p>
<p>Prompt:<br />
Implement only the backend login endpoint for the contract above.<br />
Follow the requirements exactly.<br />
Do not build registration, password reset, social login, or frontend screens.<br />
Return the validation logic, endpoint logic, success response example, error response examples, and a traceability note for REQ-LOGIN-01 to REQ-LOGIN-03.</p></td>
</tr>
</tbody>
</table>

This prompt is controlled because it gives the agent the exact requirements, the exact API contract, the exact boundary, and the exact output format. You can review the result without guessing what the agent was trying to do.

## Prompt Quality Checklist

☐ Have you provided the approved requirement or specification?

☐ Have you limited the task to one clear unit of work?

☐ Have you stated what the agent must not change?

☐ Have you included acceptance criteria or review criteria?

☐ Have you requested a clear output format?

☐ Have you asked the agent to identify unclear details before coding?

☐ Have you connected the output back to requirement IDs or spec sections?

## Key Takeaways

• A prompt is strongest when it is connected to a specification.

• Requirements tell the agent what behavior must exist.

• Product specs keep the work aligned with user goals and scope.

• Technical specs control architecture, file structure, and implementation rules.

• API contracts prevent mismatches between parts of the system.

• Test prompts should come from acceptance criteria, edge cases, and error cases.

• Refactoring prompts must protect existing behavior.

## Review Questions

1\. Why does a normal prompt often produce weak or unpredictable code?

2\. What should you include when prompting from a requirement?

3\. How does a product specification change the way you prompt an AI agent?

4\. Why should API contract prompts forbid field renaming or extra response fields?

5\. What makes a refactoring prompt safer?

## Practical Exercises

### Exercise 1: Rewrite a weak prompt

Take the prompt "Build a dashboard" and rewrite it using a product goal, scope boundary, and output format.

### Exercise 2: Create a test prompt

Write a prompt that turns three acceptance criteria into a table of test cases.

### Exercise 3: Make a safe refactoring prompt

Write a prompt that asks an agent to simplify a function without changing request or response behavior.

## In Summary

In this chapter, you learned how to prompt from specifications instead of prompting from vague ideas. You saw how requirements, product specs, technical specs, API contracts, test expectations, and refactoring goals each require a slightly different prompt style. The main lesson is simple: your prompt should not carry the whole project in its words. Your specifications should carry the project, and your prompt should tell the AI agent exactly how to use them.

In the next chapter, you will turn specifications into engineering tasks. That is where the work becomes smaller, safer, and easier for both you and the AI agent to complete step by step.

# Chapter 14

# Turning Specifications into Engineering Tasks

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

A specification explains what the software must do. A task explains what you or an AI coding agent should build next. If the task is too large, vague, or unordered, the agent may change too many files, skip important details, or build features that do not match the approved specification.

In this chapter, you will learn how to turn a feature specification into small, testable, ordered engineering tasks. You will also learn how to define dependencies, set implementation priorities, prevent scope creep, and write task lists that are safe for AI-assisted development.

## Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters |
|----|----|
| Break a feature specification into engineering tasks | You can move from planning to implementation without guessing. |
| Create small, testable work units | You reduce AI mistakes and make each change easier to review. |
| Define task dependencies | You build in the correct order instead of asking the agent to do everything at once. |
| Prioritize implementation work | You focus on the most important foundation before polishing secondary details. |
| Write agent-friendly task lists | You give the agent clear boundaries, inputs, outputs, and done criteria. |
| Prevent scope creep | You stop new ideas from entering the build without approval. |

![Image: image1.png](assets/image_rsrcR1C.jpg)

Figure 14.1: A specification becomes useful when it is broken into small, ordered, testable engineering tasks.

## 14.1 Why Task Breakdown Controls Project Quality

Task breakdown is the point where your specification becomes executable. Before this stage, you know what the system should do. After this stage, you know what should be built first, what should be tested, and what should not be touched yet.

AI agents perform better when work is narrow. A broad instruction such as "build the login system" can cause the agent to edit many files, invent missing rules, or ignore security details. A narrow task such as "create the login request validator according to API-LOGIN-002" gives the agent a clear boundary.

Good task breakdown improves quality because it gives you control over sequence, scope, testing, review, and rollback. If a task goes wrong, you can fix one small area instead of untangling a large uncontrolled change.

## 14.2 Breaking Features into Engineering Tasks

Start with one approved feature from your specification. Do not begin with the whole product. A feature is easier to manage when you split it into the pieces needed to make it real: data, rules, API behavior, interface behavior, tests, and review.

For example, a login feature may contain a user table, password rules, a login endpoint, error responses, a frontend form, validation behavior, and tests. Each of those pieces should become a task or a small group of related tasks.

Use this question as your guide: "What is the smallest useful piece of work that can be completed, tested, and reviewed without building the entire feature?"

| Feature area | Possible task | Output | Test signal |
|----|----|----|----|
| Data | Create user table fields | Schema or model | User record can be stored |
| Rules | Define password validation | Validation function | Invalid password is rejected |
| API | Create login endpoint | Endpoint contract | Correct response is returned |
| UI | Build login form | Screen or component | User can submit credentials |
| Error handling | Map login errors | Error response rules | Wrong credentials return safe message |

## 14.3 Creating Small, Testable Work Units

A work unit is small when it has one clear outcome. It is testable when you can prove whether it works. It is ready for an AI agent when the instruction includes the source requirement, expected files, constraints, and done criteria.

Avoid tasks that use broad words such as "handle everything", "make it robust", or "finish the feature". Those phrases sound helpful, but they leave too much room for interpretation. Replace them with specific expected behavior.

A useful task should answer five questions: What should be changed? Why is it needed? Which spec does it come from? How will you know it is done? What should not be changed?

<table class="class_s8BN">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Rule: The one-outcome rule</p>
<p>If one task has more than one major outcome, split it. A task that creates a database model, endpoint, screen, and tests is not one task. It is a mini-project.</p></td>
</tr>
</tbody>
</table>

## 14.4 Defining Dependencies

A dependency is a task that must happen before another task can be completed correctly. If the database model is not defined, the API cannot be implemented safely. If the API contract is not approved, the frontend may call the wrong endpoint.

Dependencies help you avoid building in the wrong order. They also help you explain work to an AI agent without giving it permission to improvise. You can say, "Complete Task 14-03 only after Task 14-01 and Task 14-02 are complete."

When you are unsure whether one task depends on another, ask: "Can this task be tested correctly if the earlier task does not exist?" If the answer is no, there is a dependency.

![Image: image2.png](assets/image_rsrcR1D.jpg)

Figure 14.2: A dependency map helps you build tasks in the right order instead of asking the agent to complete everything at once.

## 14.5 Prioritizing Implementation Order

After you define dependencies, you need a practical build order. Priority is not only about what is exciting. It is about what unlocks the rest of the work. Foundation tasks usually come first: data models, contracts, validation rules, and security rules.

A simple priority system is enough for most projects: P0 means required before anything else can work; P1 means required for the feature to be usable; P2 means useful improvement; P3 means polish or future enhancement.

When using an AI agent, start with P0 and P1 tasks. Do not give it P2 or P3 work until the foundation is implemented, tested, and reviewed.

| Priority | Meaning | Example |
|----|----|----|
| P0 | Must exist before related work can begin | User model, database table, API contract |
| P1 | Required for the feature to be usable | Login endpoint, form validation, error behavior |
| P2 | Useful improvement after core behavior works | Remember-me option, better loading state |
| P3 | Future or polish item | Animation, theme variation, optional shortcut |

## 14.6 Creating Agent-Friendly Task Lists

An agent-friendly task list is not a normal to-do list. It gives the agent instructions in a format that reduces guessing. Each task should include an ID, source spec, goal, files likely to change, constraints, steps, done criteria, and review notes.

The task should also tell the agent what not to do. This is important. Many AI coding mistakes happen because the instruction only says what to build, not what to preserve. If authentication exists, the task should say whether to reuse it, extend it, or leave it unchanged.

The best task list is boring, specific, and controlled. It may not look exciting, but it protects your project.

<table class="class_s8E2">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>PROMPT BOX: Ask an AI agent to turn a spec into tasks</p>
<p>Using the approved specification below, create a controlled engineering task list.<br />
</p>
<p>For each task, include: task ID, source requirement, goal, expected files, constraints, dependencies, done criteria, and review notes.<br />
</p>
<p>Do not add features that are not in the specification. If something is unclear, mark it as a question instead of inventing behavior.</p></td>
</tr>
</tbody>
</table>

## 14.7 Preventing Scope Creep

Scope creep happens when new features enter the work without being approved in the specification. With AI agents, scope creep can happen quickly because the agent may "helpfully" add extra fields, extra screens, or extra logic that was never requested.

To prevent this, every task must point back to an approved requirement or design decision. If a requested change has no matching spec entry, pause the implementation. Either reject it, defer it, or update the spec first.

This rule keeps your project honest: no new code without a matching approved reason.

![Image: image3.png](assets/image_rsrcR1E.jpg)

Figure 14.3: New ideas should pass through the specification before they become implementation tasks.

## Task Planning Template for Spec-Driven AI Engineering

Use this template whenever you turn a specification into implementation work. You can copy it directly into your project notes, your agent instruction file, or your task document.

<table class="class_s8ER">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>Agent-Friendly Engineering Task Template</p>
<p>Task ID:<br />
Task title:<br />
Source requirement or spec section:<br />
Business reason:<br />
Goal:<br />
Expected files or components:<br />
Inputs:<br />
Outputs:<br />
Dependencies:<br />
Constraints:<br />
Step-by-step instructions:<br />
Done criteria:<br />
Tests to run or create:<br />
Review checklist:<br />
Out of scope:<br />
 </p></td>
</tr>
</tbody>
</table>

## 14.8 Practical Example: Turning a Feature Spec into a Developer Task Plan

Now you will turn a simple login feature specification into a task plan. This example continues the same beginner-friendly chain used across the book: requirement, specification, task, test, code, and review.

Assume the approved requirement is: "A registered user must be able to log in using an email address and password. The system must reject invalid credentials with a safe error message and must not reveal whether the email address exists."

### Login Feature Task Plan

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_s8EZ-0">Task ID</th>
<th class="class_s8EZ-1">Task title</th>
<th class="class_s8EZ-2">Depends on</th>
<th class="class_s8EZ-3">Done criteria</th>
<th class="class_s8EZ-4">Out of scope</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_s8FH-0">AUTH-01</td>
<td class="class_s8FH-1">Define user credential fields</td>
<td class="class_s8FH-2">None</td>
<td class="class_s8FH-3">Email and password fields are defined with constraints</td>
<td class="class_s8FH-4">No UI work</td>
</tr>
<tr>
<td class="class_s8FH-0">AUTH-02</td>
<td class="class_s8FH-1">Write password validation rules</td>
<td class="class_s8FH-2">AUTH-01</td>
<td class="class_s8FH-3">Weak passwords are rejected by rule</td>
<td class="class_s8FH-4">No password reset</td>
</tr>
<tr>
<td class="class_s8FH-0">AUTH-03</td>
<td class="class_s8FH-1">Create login API contract</td>
<td class="class_s8FH-2">AUTH-01</td>
<td class="class_s8FH-3">Request and response shapes are documented</td>
<td class="class_s8FH-4">No token refresh</td>
</tr>
<tr>
<td class="class_s8FH-0">AUTH-04</td>
<td class="class_s8FH-1">Implement login endpoint</td>
<td class="class_s8FH-2">AUTH-02, AUTH-03</td>
<td class="class_s8FH-3">Valid credentials return success; invalid ones return safe error</td>
<td class="class_s8FH-4">No registration</td>
</tr>
<tr>
<td class="class_s8FH-0">AUTH-05</td>
<td class="class_s8FH-1">Create login form behavior</td>
<td class="class_s8FH-2">AUTH-03</td>
<td class="class_s8FH-3">Form submits email and password to approved endpoint</td>
<td class="class_s8FH-4">No visual redesign</td>
</tr>
<tr>
<td class="class_s8FH-0">AUTH-06</td>
<td class="class_s8FH-1">Create login tests</td>
<td class="class_s8FH-2">AUTH-04, AUTH-05</td>
<td class="class_s8FH-3">Happy path and failure cases are covered</td>
<td class="class_s8FH-4">No unrelated auth tests</td>
</tr>
<tr>
<td colspan="5" class="class_s8HY"><p>PROMPT BOX: Generate only the next safe task</p>
<p>You are working from the approved login specification.<br />
</p>
<p>Generate the implementation instructions for Task AUTH-04 only.<br />
</p>
<p>Use these constraints:<br />
- Do not create registration, password reset, or profile features.<br />
- Do not change the user table unless the task requires it.<br />
- Follow the approved API contract.<br />
- Include tests for valid login, invalid password, missing email, and safe error messages.<br />
</p>
<p>Return: files to edit, steps, done criteria, and review checklist.</p></td>
</tr>
</tbody>
</table>

<table class="class_s8J8">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Why this works: What makes this example safe</p>
<p>The task plan is controlled because each item has a source, dependency, done criteria, and out-of-scope boundary. The agent can work, but it cannot freely redesign the feature.</p></td>
</tr>
</tbody>
</table>

## Task Breakdown Checklist

\[ \] Each task has one clear outcome.

\[ \] Each task points back to a requirement, specification, or design decision.

\[ \] Each task has done criteria that can be checked.

\[ \] Dependencies are listed before implementation begins.

\[ \] P0 and P1 tasks are completed before optional improvements.

\[ \] Each task says what is out of scope.

\[ \] No task gives the agent permission to rewrite unrelated code.

\[ \] Tests are planned before or alongside implementation.

## Key Takeaways

• A specification becomes useful when you convert it into small, ordered, testable tasks.

• Task breakdown controls quality because it limits what the AI agent is allowed to change.

• Dependencies protect your build order and prevent the agent from working on missing foundations.

• Priority helps you focus on core behavior before optional improvements.

• Scope creep is prevented by linking every task back to an approved spec entry.

## Review Questions

1\. Why is "build the login system" too broad as an AI agent task?

2\. What five questions should a good task answer?

3\. How do dependencies improve task order?

4\. What is the difference between P0 and P2 work?

5\. Why should every task include an out-of-scope section?

## Practical Exercises

1\. Choose one feature from your own idea and split it into at least five engineering tasks.

2\. Write dependencies for those tasks and mark each task as P0, P1, P2, or P3.

3\. Rewrite one vague task into an agent-friendly task using the template in this chapter.

4\. Add an out-of-scope section to each task to prevent the agent from building extra features.

## In Summary

In this chapter, you learned how to turn specifications into engineering tasks that are small, testable, ordered, and safe for AI-assisted development. You saw why task breakdown controls project quality and why a vague task can lead to uncontrolled AI output.

You also learned how to define dependencies, prioritize implementation work, create agent-friendly task lists, and prevent scope creep. The key lesson is simple: do not ask an AI agent to build a feature until you have converted the specification into clear work units with boundaries, tests, and done criteria.

In the next chapter, you will build on this task discipline by learning how to manage code changes and version control in a controlled spec-driven workflow.

# Chapter 15

GitHub and Version Control for AI Agent Workflows

AI coding agents can change files quickly. That speed is useful only when you can see what changed, connect each change to a requirement, review the result, and safely return to a previous state when something goes wrong. This chapter teaches you how to use version control discipline to keep AI-generated work organized and reviewable.

<table class="class_sNR">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Beginner Note</p>
<p>This chapter uses Git and GitHub because they are common tools for tracking software changes. You do not need an external repository to understand the workflow. Every command, template, and review habit you need is included inside this chapter.</p></th>
</tr>
</thead>
&#10;</table>

In the last chapter, you learned how to turn a specification into small engineering tasks. Now you need a safe way to manage the changes produced by those tasks. A task plan tells the agent what to do. Version control shows you what the agent actually changed.

## Learning Objectives

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Explain why AI-generated code needs strict change control | You can prevent hidden changes, broken files, and uncontrolled scope expansion. |
| Set up a clean Git repository for a spec-driven project | You can track requirements, specs, tasks, tests, and code together. |
| Write useful commit messages tied to requirements | You can understand why a change exists months later. |
| Use branches and review steps safely | You can isolate AI work before it affects stable code. |
| Connect issues, pull requests, and specs | You can trace every code change back to the original requirement. |

![Black-and-white chapter diagram](assets/image_rsrcR1F.jpg)

Figure 15.1: A controlled change loop keeps AI work tied to requirements, tests, review, and commits.

## 15.1 Why AI Coding Needs Version Control Discipline

When you work manually, you usually change one or two files at a time. An AI coding agent may change routes, components, tests, configuration files, and documentation in one attempt. Without version control, you may not know exactly what changed or why it changed.

Version control gives you a safety record. It does not replace specifications, tests, or code review. Instead, it gives those practices a place to live. A good commit should answer three simple questions: what changed, why it changed, and which requirement caused it.

| AI coding risk | Version control response |
|----|----|
| The agent changes more files than expected | Review the diff before accepting the change. |
| The agent mixes multiple features together | Use one branch or change set per task. |
| The agent removes working behavior | Compare against the previous commit and restore safely. |
| The agent fixes a bug but breaks a requirement | Run tests and check the requirement ID before merging. |
| You forget why a file changed | Use clear commit messages linked to specs and tasks. |

<table class="class_sHF">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Working Rule</p>
<p>Do not let the agent make a large uncontrolled change and then ask you to trust it. Let the agent work in small steps. Review each step. Commit only the work you understand.</p></th>
</tr>
</thead>
&#10;</table>

## 15.2 Setting Up a Clean Git Repository

A Git repository is a folder whose changes are tracked. In a spec-driven project, you should track more than code. You should also track the documents that explain why the code exists.

A simple beginner-friendly structure looks like this:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-1">projectboard/<br />
  docs/<br />
    requirements.md<br />
    product-requirements.md<br />
    technical-spec.md<br />
    traceability-matrix.md<br />
  tasks/<br />
    task-plan.md<br />
  tests/<br />
    test-plan.md<br />
  src/<br />
    app code goes here<br />
  README.md<br />
  .gitignore</th>
</tr>
</thead>
&#10;</table>

You can initialize Git from inside the project folder:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-1">git init<br />
git status<br />
git add docs tasks tests src README.md .gitignore<br />
git commit -m "chore(project): create initial spec-driven workspace"</th>
</tr>
</thead>
&#10;</table>

The first commit should not contain random code. It should create a clean baseline: folders, starter documentation, and a clear place for future work. This gives you a safe point to return to before the AI agent starts changing files.

## 15.3 Writing Useful Commit Messages

A commit message is not decoration. It is a short engineering record. Weak messages such as "fix stuff" or "update code" do not help you understand the project later. A strong commit message connects the change to a feature, requirement, or task.

Use this simple format:

<table class="class_s8S0">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>type(scope): action linked to requirement ID<br />
</p>
<p>Examples:<br />
feat(auth): add failed login lockout for REQ-AUTH-006<br />
test(auth): add lockout tests for REQ-AUTH-006<br />
docs(spec): update auth error handling for REQ-AUTH-006<br />
fix(api): return 401 for invalid login credentials</p></th>
</tr>
</thead>
&#10;</table>

| Weak commit message | Better commit message |
|----|----|
| update login | feat(auth): add login validation for REQ-AUTH-002 |
| fix bug | fix(api): reject missing project name for REQ-PROJ-003 |
| tests | test(tasks): add due-date validation tests for REQ-TASK-004 |
| changes | docs(spec): update task status rules after review |

## 15.4 Working with Feature Branches

A branch lets you isolate work before it affects your stable code. Think of a branch as a safe workspace for one feature or one task. If the agent makes a mistake, the mistake stays inside that branch until you choose what to keep.

![Black-and-white chapter diagram](assets/image_rsrcR1G.jpg)

Figure 15.2: A feature branch isolates AI-generated work until review and tests are complete.

A simple branch workflow looks like this:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>git checkout main<br />
git pull                 # if you use a remote repository<br />
git checkout -b feature/REQ-AUTH-006-login-lockout<br />
</p>
<p># Let the agent work on one task.<br />
# Review the files.<br />
# Run the tests.<br />
</p>
<p>git status<br />
git diff<br />
git add src tests docs<br />
git commit -m "feat(auth): add login lockout for REQ-AUTH-006"</p></th>
</tr>
</thead>
&#10;</table>

If you are not using a remote repository, you can still use branches locally. The important habit is not the hosting platform. The important habit is isolation, review, and traceability.

## 15.5 Connecting Issues to Requirements

An issue is a work request. In spec-driven AI engineering, an issue should not be vague. It should point to the requirement, the expected behavior, the files likely involved, and the acceptance criteria.

Use this issue template inside the book, a local document, or a GitHub issue:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-1">Issue Title: Implement failed login lockout<br />
Requirement ID: REQ-AUTH-006<br />
Spec Source: docs/technical-spec.md, Authentication section<br />
Goal: Lock the account for 10 minutes after 5 failed login attempts.<br />
Acceptance Criteria:<br />
- Failed attempts are counted per user account.<br />
- The sixth attempt within the window is blocked.<br />
- A locked account receives a safe error message.<br />
- A successful login resets the failed-attempt count.<br />
Files likely affected:<br />
- src/auth/login.py<br />
- src/auth/models.py<br />
- tests/test_login_lockout.py</th>
</tr>
</thead>
&#10;</table>

This issue gives the agent a controlled target. It also gives you a clear review checklist before you accept the change.

## 15.6 Creating Pull Requests for AI-Generated Changes

A pull request is a review packet. It collects the code changes, test evidence, requirement links, and review notes before work is merged into the stable branch. Do not treat it as a formality. Treat it as your final safety gate.

![Black-and-white chapter diagram](assets/image_rsrcR1H.jpg)

Figure 15.3: A good review packet connects requirements, issues, commits, tests, and spec updates.

Use this pull request template:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>Pull Request Title: Implement REQ-AUTH-006 login lockout<br />
</p>
<p>Requirement Link:<br />
- REQ-AUTH-006: Failed login lockout<br />
</p>
<p>What Changed:<br />
- Added failed-attempt tracking.<br />
- Added account lockout rule.<br />
- Added tests for lockout and reset behavior.<br />
</p>
<p>How I Tested It:<br />
- Ran unit tests for authentication.<br />
- Tested 5 failed attempts followed by a blocked attempt.<br />
- Tested successful login reset.<br />
</p>
<p>Files Changed:<br />
- src/auth/login.py<br />
- src/auth/models.py<br />
- tests/test_login_lockout.py<br />
- docs/traceability-matrix.md<br />
</p>
<p>Review Notes:<br />
- Confirm error message does not reveal sensitive details.<br />
- Confirm lockout duration matches the technical spec.</p></th>
</tr>
</thead>
&#10;</table>

<table class="class_s7Z3">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Important</p>
<p>If a pull request cannot explain what changed and why, it is not ready to merge. The review packet should make the work understandable without guessing.</p></th>
</tr>
</thead>
&#10;</table>

## 15.7 Reviewing Agent Changes Before Merging

AI-generated changes should be reviewed in a fixed order. If you review randomly, you may miss hidden scope changes. Start with the requirement, then inspect the diff, then check tests, then update the traceability records.

1.  Read the requirement and acceptance criteria again.

2.  Check the list of changed files before reading the code.

3.  Inspect the diff for unexpected deletions or unrelated edits.

4.  Run or review the tests connected to the requirement.

5.  Check error handling, validation, and security-sensitive paths.

6.  Update the traceability matrix and specs if the implementation changed a documented decision.

7.  Commit or merge only after you understand the change.

You can ask the agent to explain its work before you merge:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-1">Review your own changes before I accept them.<br />
Explain:<br />
1. Every file you changed.<br />
2. Which requirement each change supports.<br />
3. Which tests prove the change works.<br />
4. Any assumptions you made.<br />
5. Any files you changed that were not listed in the task plan.</th>
</tr>
</thead>
&#10;</table>

## 15.8 Updating Specs After Code Changes

Sometimes implementation reveals something the specification did not say clearly. For example, you may discover that a lockout rule needs a time window, a maximum attempt count, and a reset condition. When this happens, do not leave the code and spec separated. Update the spec so future work remains aligned.

| When this happens | Update this document |
|----|----|
| A rule becomes clearer during implementation | Update the requirements document. |
| A design decision changes | Update the technical specification or ADR. |
| A new test case is discovered | Update the test plan. |
| A task produces extra work | Update the task plan and traceability matrix. |
| A behavior is removed or postponed | Update scope and out-of-scope notes. |

<table class="class_sHF">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Spec Drift Warning</p>
<p>Spec drift happens when the code changes but the specification stays behind. The longer you allow drift, the harder it becomes to trust the book of truth for your project.</p></th>
</tr>
</thead>
&#10;</table>

## 15.9 Practical Example: Managing an AI-Built Feature with GitHub

Now connect the full workflow with a simple feature: failed login lockout for a SaaS application. You will start from a requirement, create a work request, isolate the change, ask the agent to implement it, review the result, and update the spec.

| Step | Action | Output |
|----|----|----|
| 1 | Write the requirement | REQ-AUTH-006: Lock account for 10 minutes after 5 failed attempts. |
| 2 | Create the issue | A focused work request with acceptance criteria and likely files. |
| 3 | Create the branch | feature/REQ-AUTH-006-login-lockout |
| 4 | Prompt the agent | A controlled implementation request tied to the spec. |
| 5 | Review the diff | Confirm only auth code, tests, and traceability files changed. |
| 6 | Run tests | Authentication tests pass. |
| 7 | Commit the work | feat(auth): add login lockout for REQ-AUTH-006 |
| 8 | Open the pull request | A review packet with requirement, tests, files, and notes. |
| 9 | Update specs | Traceability matrix and technical spec match the final behavior. |

Here is the agent prompt you can use for the implementation step:

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>You are working on requirement REQ-AUTH-006.<br />
</p>
<p>Goal:<br />
Implement failed login lockout for user accounts.<br />
</p>
<p>Rules:<br />
- Lock the account for 10 minutes after 5 failed login attempts.<br />
- A successful login resets the failed-attempt count.<br />
- Do not change unrelated authentication behavior.<br />
- Do not modify files outside the listed scope unless you explain why first.<br />
</p>
<p>Likely files:<br />
- src/auth/login.py<br />
- src/auth/models.py<br />
- tests/test_login_lockout.py<br />
</p>
<p>Before coding:<br />
1. Summarize the requirement.<br />
2. List the files you plan to change.<br />
3. List the tests you will add.<br />
</p>
<p>After coding:<br />
1. Summarize the changes.<br />
2. Explain how each change maps to REQ-AUTH-006.<br />
3. Explain how the tests prove the behavior.</p></th>
</tr>
</thead>
&#10;</table>

This prompt gives the agent context, boundaries, and a reporting structure. It also protects you from silent scope expansion.

## Chapter Checklist

- You can explain why AI coding needs version control discipline.
- You can create a clean Git repository for specs, tasks, tests, and code.
- You can write useful commit messages tied to requirement IDs.
- You can use a feature branch to isolate AI-generated work.
- You can connect requirements to issues, commits, pull requests, and spec updates.
- You can review agent changes before merging them into stable code.

## Key Takeaways

- Version control is your safety system when AI changes code quickly.
- A good branch keeps one task separate from unrelated work.
- A good commit explains what changed and why it changed.
- A good pull request connects requirements, code, tests, and review evidence.
- Specs must be updated when implementation changes the documented truth.

## Review Questions

1.  Why is it risky to let an AI agent make large unreviewed changes?

2.  What information should a useful commit message contain?

3.  Why should one branch usually focus on one requirement or task?

4.  What should a pull request explain before you merge it?

5.  What is spec drift, and why is it dangerous?

## Practical Exercises

1.  Write three commit messages for a password reset feature using the format shown in this chapter.

2.  Create an issue template for a task creation feature using a requirement ID, acceptance criteria, and likely files.

3.  Write a pull request description for a feature that adds project archiving.

4.  Create a short review checklist for an AI-generated API change.

5.  Update a sample traceability row after a code change reveals a new validation rule.

## In Summary

AI agents can produce code quickly, but you should not measure engineering quality by speed alone. You need a controlled workflow that lets you trace every change from requirement to task, test, commit, review, and spec update. Git gives you a change history. GitHub can give you a structured review layer. Together, they help you turn AI-generated code into accountable engineering work.

In the next chapter, you will connect these habits into the complete spec-to-code pipeline. You will see how requirements, specifications, tasks, tests, implementation, review, and deployment fit into one repeatable workflow.

# Chapter 16

Building the Spec-to-Code Pipeline

A spec-to-code pipeline is the complete path from a project idea to reviewed, deployable software. It helps you avoid a common beginner mistake: asking an AI agent to code before you have decided what the software must do, how it should behave, and how you will prove it works.

In this chapter, you will connect the pieces you have already learned. You will start with a project brief, turn it into requirements, convert those requirements into product and technical specifications, break the work into tasks, plan tests, implement carefully, review the result, and prepare it for deployment. Everything stays inside the book: templates, prompts, examples, and review checks are included here.

The previous chapters taught you how to write requirements, product documents, technical specifications, context packs, prompts, and task lists. This chapter shows you how to connect them into one repeatable system. Instead of treating each document as separate paperwork, you will treat every artifact as controlled input for the next engineering step.

## Learning Objectives

|  |  |
|----|----|
| By the end of this chapter, you will be able to... | Why it matters |
| Explain the full spec-to-code process from brief to deployment. | You need a reliable path before you ask an AI agent to make changes. |
| Convert one artifact into the next artifact without losing context. | Each stage should reduce confusion, not create more documents. |
| Use quality gates before moving to implementation and deployment. | Quality gates catch missing requirements before they become broken code. |
| Build a reusable workflow you can apply to any future project. | A repeatable pipeline helps you move faster without losing control. |

![Image: image7.png](assets/image_rsrcR1J.jpg)

Figure 16.1: The spec-to-code pipeline turns one controlled artifact into the next.

## 16.1 The End-to-End Spec-to-Code Process

The end-to-end process is simple in shape but powerful in practice. You begin with a short project brief. That brief becomes requirements. The requirements become a product specification. The product specification becomes a technical design. The technical design becomes tasks. The tasks become tests. The tests guide implementation. The implementation is reviewed against the original intent before deployment.

This order matters because AI agents are very sensitive to missing context. If you give an agent only a vague request, it may invent architecture, ignore edge cases, skip validation, or change files outside the intended scope. If you give it a clear pipeline, the agent has less room to guess.

<table class="class_s92X">
<tbody class="class-0">
<tr>
<td class="class_s92T-0"><p>Beginner Rule</p>
<p>Do not ask an AI agent to build the whole project at once. Ask it to work from one approved artifact at a time. Your job is to control the sequence: brief, requirements, product spec, technical spec, tasks, tests, code, review, deployment.</p></td>
</tr>
</tbody>
</table>

## 16.2 Project Brief to Requirements

A project brief explains the idea in plain language. It does not need to be technical. It should answer four beginner-friendly questions: what are you building, who is it for, what problem does it solve, and what result should exist at the end?

Requirements turn that brief into clear statements of expected behavior. A good requirement is specific, testable, and tied to a user or system need. This stage prevents you from building features that sound interesting but do not support the actual goal.

|  |  |
|----|----|
| Brief statement | Requirement created from it |
| Users need a simple way to manage project tasks. | The system shall allow an authenticated user to create, update, and delete tasks. |
| Teams need to know what work is overdue. | The system shall mark a task as overdue when its due date has passed and its status is not complete. |
| Managers need a quick summary of progress. | The system shall display counts for open, in-progress, blocked, and completed tasks. |

<table class="class_s946">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>PROJECT BRIEF TEMPLATE</p>
<p>Project name:</p>
<p>Problem you want to solve:</p>
<p>Primary users:</p>
<p>Main outcome:</p>
<p>Must-have features:</p>
<p>Out-of-scope features:</p>
<p>Known constraints:</p>
<p>Success signal:</p></td>
</tr>
</tbody>
</table>

## 16.3 Requirements to Product Specification

Requirements say what the system must do. A product specification explains why those requirements matter to the user and how the feature should feel from the user side. This is where you connect behavior to value.

A product specification should not describe code structure. It should describe goals, users, user flows, feature scope, out-of-scope items, and success metrics. When you move from requirements to product specification, ask: what experience should this create for you or your users?

|  |  |
|----|----|
| Requirement | Product spec detail |
| Users can create tasks. | A user can add a task from the project page using a short form with title, description, due date, and priority. |
| Tasks can be assigned. | A project member can assign a task to another member so responsibility is visible. |
| Overdue tasks are visible. | The dashboard should show overdue work clearly so teams can act quickly. |

<table class="class_s946">
<tbody class="class-0">
<tr>
<td class="class_s92T-0"><p>Prompt Box: Requirement to Product Spec</p>
<p>Use this prompt inside your workflow:</p>
<p>You are helping me turn requirements into a product specification. Use only the requirements below. Do not invent new features. For each requirement, explain the user goal, user flow, success metric, and out-of-scope notes. Return a concise product spec section.</p></td>
</tr>
</tbody>
</table>

## 16.4 Product Specification to Technical Design

The technical design explains how the system will support the product specification. This is where you decide the architecture, components, data model, APIs, validation rules, security requirements, and error handling approach.

The technical design should not be a mystery document. You should be able to point to a product requirement and show which technical decision supports it. For example, if the product spec says users can only see projects they belong to, the technical design must include authentication, authorization, and database relationships that make this possible.

|  |  |
|----|----|
| Product need | Technical design response |
| Only project members can view a project. | Use authentication plus project_members table for access checks. |
| Task data must load quickly. | Add indexes on project_id, status, due_date, and assignee_id. |
| Errors must be clear. | Return structured API errors with code, message, and field details. |

## 16.5 Technical Design to Task List

A task list turns design into action. Each task should be small enough to complete and review. If a task is too large, the agent may change too much code at once. If a task is too vague, the agent may guess.

A strong engineering task includes a task ID, source requirement, goal, files likely to change, implementation notes, acceptance criteria, and test expectation. This connects the task back to the specification and forward to the test plan.

<table class="class_s558">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>ENGINEERING TASK TEMPLATE</p>
<p>Task ID:</p>
<p>Source requirement:</p>
<p>Goal:</p>
<p>Files or modules likely to change:</p>
<p>Implementation notes:</p>
<p>Acceptance criteria:</p>
<p>Required tests:</p>
<p>Do not change:</p>
<p>Review checklist:</p></td>
</tr>
</tbody>
</table>

|  |  |
|----|----|
| Weak task | Better task |
| Build task assignment. | TASK-04: Add task assignment using assignee_id, enforce project membership, update create/update task API, and add tests for valid and invalid assignees. |
| Make errors better. | TASK-07: Return structured validation errors for task create/update requests using code, message, and field values. |
| Add dashboard. | TASK-09: Add dashboard counts for task status categories using existing task status values only. |

## 16.6 Task List to Test Plan

A test plan explains how you will prove that each task works. In spec-driven AI engineering, tests are not an afterthought. They are a safety layer that prevents the agent from producing code that looks correct but fails important behavior.

For every task, write tests for the happy path, failure path, edge cases, and permission rules. You do not need hundreds of tests for a small feature. You need the right tests tied to the requirement.

|  |  |
|----|----|
| Task | Test focus |
| Create task | Valid task creates successfully; missing title fails; unauthenticated request fails. |
| Assign task | Valid project member can be assigned; non-member cannot be assigned. |
| Overdue tasks | Past due incomplete task is overdue; completed task is not overdue. |
| Dashboard counts | Counts match task status values for the current project only. |

<table class="class_s946">
<tbody class="class-0">
<tr>
<td class="class_s92T-0"><p>Quality Gate</p>
<p>Before you implement a task, confirm that the test plan answers this question: How will I know this task works without trusting the AI agent blindly?</p></td>
</tr>
</tbody>
</table>

## 16.7 Test Plan to Implementation

Implementation should begin only after the task and test plan are clear. Your prompt should tell the agent the exact task, the source requirement, the files it may edit, the tests it must create or update, and the behavior it must not change.

This is where the pipeline protects you. The agent is no longer responding to a vague request like "build the task feature." It is responding to a controlled task with a testable outcome.

<table class="class_s92X">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>IMPLEMENTATION PROMPT TEMPLATE</p>
<p>You are implementing one task from the approved spec-to-code pipeline.</p>
<p>Task ID:</p>
<p>Source requirement:</p>
<p>Technical design reference:</p>
<p>Allowed files to change:</p>
<p>Files not allowed to change:</p>
<p>Expected behavior:</p>
<p>Required tests:</p>
<p>Acceptance criteria:</p>
<p>Instructions:</p>
<p>1. Make the smallest safe change.</p>
<p>2. Do not add unrelated features.</p>
<p>3. Explain changed files after implementation.</p>
<p>4. Show how the tests prove the requirement.</p></td>
</tr>
</tbody>
</table>

## 16.8 Implementation to Review

Review is where you compare the implemented work against the original intent. You are not only checking whether the code runs. You are checking whether the code satisfies the requirement, respects the technical design, passes the planned tests, and avoids unintended changes.

A useful review has three layers: requirement review, technical review, and change review. Requirement review asks whether the user behavior is correct. Technical review checks architecture, validation, security, and error handling. Change review checks whether the agent modified only what it was allowed to modify.

|  |  |
|----|----|
| Review layer | Question to ask |
| Requirement review | Does the implemented behavior satisfy the source requirement? |
| Technical review | Does the solution follow the technical design and constraints? |
| Test review | Do the tests prove the expected success and failure paths? |
| Change review | Did the agent avoid unrelated changes? |

![Image: image8.png](assets/image_rsrcR1K.jpg)

Figure 16.2: Each stage has an artifact and a quality gate before the next stage begins.

## 16.9 Review to Deployment

Deployment is not just uploading code to a server. Deployment means the system is ready to run safely in an environment where real users may depend on it. Before deployment, you should check configuration, environment variables, database migrations, error handling, rollback steps, and monitoring expectations.

For beginners, the most important deployment habit is simple: never deploy a feature that you cannot explain, test, and roll back. If you cannot describe what changed, why it changed, how it was tested, and what you will do if it fails, the feature is not ready.

<table class="class_s92X">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>DEPLOYMENT READINESS CHECKLIST</p>
<p>[ ] Requirements were satisfied.</p>
<p>[ ] Technical design was followed.</p>
<p>[ ] Tests passed.</p>
<p>[ ] No unrelated files were changed.</p>
<p>[ ] Configuration values are known.</p>
<p>[ ] Database changes are documented.</p>
<p>[ ] Error handling is acceptable.</p>
<p>[ ] Rollback steps are written.</p>
<p>[ ] Monitoring or manual checks are planned.</p></td>
</tr>
</tbody>
</table>

## 16.10 Creating a Repeatable Workflow for Any Project

A pipeline becomes powerful when you can reuse it. You should not create a new process for every project. Instead, keep a consistent set of artifacts: project brief, requirements, product specification, technical specification, task list, test plan, implementation prompt, review checklist, deployment checklist, and maintenance notes.

The first time you use this workflow, it may feel slower than simply prompting an agent to code. But after one or two projects, the workflow becomes faster because your decisions are clearer, your prompts are stronger, and your reviews are more focused.

![Image: image9.png](assets/image_rsrcR1M.jpg)

Figure 16.3: A repeatable workflow improves the next project, not only the current one.

|                         |                                           |
|-------------------------|-------------------------------------------|
| Reusable artifact       | When you use it                           |
| Project brief           | At the start of every project or feature. |
| Requirements list       | Before product or technical planning.     |
| Product specification   | Before designing architecture or tasks.   |
| Technical specification | Before asking the agent to implement.     |
| Task list               | Before test planning and coding.          |
| Test plan               | Before implementation.                    |
| Review checklist        | Before accepting the agent output.        |
| Deployment checklist    | Before release.                           |

## Practical Example: One Feature Through the Pipeline

Use this compact example to see the pipeline as one connected chain. The feature is a login flow for a project management app.

|  |  |
|----|----|
| Pipeline stage | Example output |
| Brief | Users need to sign in before accessing their projects. |
| Requirement | The system shall allow a registered user to sign in using email and password. |
| Product spec | The sign-in page should show clear errors for invalid credentials and allow the user to retry. |
| Technical spec | POST /auth/login validates credentials, creates a session token, and returns the current user profile. |
| Task | TASK-01: Implement login endpoint, credential validation, session creation, and error responses. |
| Test plan | Test valid login, invalid password, missing email, and unknown account. |
| Implementation | Add endpoint, validation, authentication service, and tests. |
| Review | Confirm endpoint behavior, error format, tests, and no unrelated changes. |
| Deployment | Confirm environment secrets, session settings, logs, and rollback notes. |

## Pipeline Control Checklist

<table class="class_s92X">
<tbody class="class-0">
<tr>
<td class="class_s8EK-0"><p>SPEC-TO-CODE PIPELINE CHECKLIST</p>
<p>[ ] I can explain the project in one paragraph.</p>
<p>[ ] I have clear, testable requirements.</p>
<p>[ ] I have a product specification that defines users, scope, and flows.</p>
<p>[ ] I have a technical specification that explains architecture and behavior.</p>
<p>[ ] I have small tasks with acceptance criteria.</p>
<p>[ ] I have tests planned before implementation.</p>
<p>[ ] I have an implementation prompt that limits scope.</p>
<p>[ ] I have reviewed the output against the source requirement.</p>
<p>[ ] I have deployment checks before release.</p>
<p>[ ] I have updated the relevant specs after changes.</p></td>
</tr>
</tbody>
</table>

## Key Takeaways

\- A spec-to-code pipeline connects every decision from idea to deployment.

\- Each artifact should become controlled input for the next artifact.

\- AI agents perform better when you give them small, testable tasks instead of broad project requests.

\- Tests should be planned before implementation, not added after you hope the code works.

\- A repeatable pipeline helps you move faster because you make fewer hidden decisions during coding.

## Review Questions

\- Why should a project brief come before requirements?

\- What is the difference between a product specification and a technical specification?

\- Why should test planning happen before implementation?

\- What should you check during review before accepting AI-generated code?

\- How does a repeatable workflow reduce risk in future projects?

## Practical Exercises

|  |  |
|----|----|
| Exercise | What you should produce |
| Write a brief for a small app you want to build. | A one-paragraph project brief with users, problem, and desired outcome. |
| Turn the brief into five requirements. | Five clear requirements that are specific and testable. |
| Create three engineering tasks. | Three small tasks with source requirement, acceptance criteria, and required tests. |
| Write one implementation prompt. | A scoped prompt that tells the agent what to change and what not to change. |
| Create one deployment checklist. | A short release checklist for your chosen feature. |

## In Summary

The spec-to-code pipeline is the operating system for this book. It gives you a disciplined way to move from idea to reliable software without handing control to the AI agent too early. You start with intent, clarify requirements, describe the product, design the system, break the work into tasks, plan tests, implement carefully, review the output, and deploy only when the work can be explained and verified.

In the next part of the book, you will apply this discipline to quality. You will learn how to plan tests before code generation so your AI-assisted workflow produces software that can be checked, trusted, and improved.

# Part IV

# Test-Driven and Quality-Driven AI Engineering

# Chapter 17

# Test Planning Before Code Generation

Before you ask an AI agent to write code, you need to know how you will judge the code. A test plan gives you that judgment system. It tells you what the software must prove before you accept it.

This chapter shows you how to plan tests before implementation. You will not try to test everything. You will learn how to identify the important behaviors, risks, edge cases, and failure conditions that protect the requirement.

In the previous chapter, you built the spec-to-code pipeline. Now you add a quality gate before the code stage. This is where your requirements become test expectations, and those expectations guide the AI agent toward safer implementation choices.

## Learning Objectives

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Plan tests before asking an AI agent to generate code. | You give the agent a clear target instead of accepting random output. |
| Separate unit, integration, end-to-end, security, and performance tests. | You choose the right kind of test for the risk you are checking. |
| Write edge cases and failure conditions in plain language. | You catch hidden behavior before it becomes a production bug. |
| Create a test specification that connects requirements to evidence. | You can prove whether a requirement has been implemented correctly. |

![Image: image1.png](assets/image_rsrcR1N.jpg)

Figure 17.1: Test planning creates a quality gate before implementation begins.

## 17.1 Why Tests Should Come Before Implementation

A test is not only a way to find bugs after code is written. In spec-driven AI engineering, a test is a design signal. It tells you and the AI agent what correct behavior looks like before implementation starts.

When you write tests after code, you may accidentally test what the code already does. When you plan tests before code, you test what the requirement promised. That difference is important because AI-generated code can look complete while quietly missing important behavior.

| NOTE: Beginner rule - Do not ask an AI agent to build a feature until you can write at least three checks for that feature: one normal case, one edge case, and one failure case. |
|----|

| Without test planning | With test planning |
|----|----|
| The agent decides what “done” means. | You define what “done” means before implementation. |
| Bugs are found late, often during manual review. | Expected behavior is checked early and repeatedly. |
| The code may satisfy the prompt but not the requirement. | The code must satisfy visible acceptance criteria. |
| You may approve features based on appearance. | You approve features based on evidence. |

## 17.2 Unit Test Planning

Unit tests check small pieces of logic. You use them when a rule can be tested without running the entire application. A unit test is useful for calculations, validators, permission checks, formatting rules, and small helper functions.

A good unit test plan names the rule, the input, the expected output, and the reason the rule matters. You do not need to write the final test code yet. You only need to define the behavior clearly enough that code can later be generated against it.

| Requirement detail | Unit test idea |
|----|----|
| A password must contain at least eight characters. | Pass short passwords and confirm they are rejected. |
| A project title cannot be empty. | Pass an empty title and confirm validation fails. |
| A task status must be todo, in_progress, or done. | Pass an unsupported status and confirm it is rejected. |

<table class="class_s946">
<thead class="class-0">
<tr>
<th class="class_s8EK-2">UNIT TEST PLAN: Task status validation<br />
Requirement ID: REQ-TASK-04<br />
Rule: A task status must be one of todo, in_progress, or done.<br />
Normal case: status = "todo" should be accepted.<br />
Edge case: status = "DONE" should be rejected or normalized only if the spec allows it.<br />
Failure case: status = "archived" should be rejected with a clear validation error.</th>
</tr>
</thead>
&#10;</table>

## 17.3 Integration Test Planning

Integration tests check whether separate parts of the system work together. In a spec-driven workflow, you use integration tests when a requirement depends on more than one component, such as an API endpoint, a database table, and an authentication rule.

For example, creating a task is not just a database operation. The API must accept the request, validate the fields, check the user, save the task, and return the correct response. That is an integration behavior.

| Integration point | What you should verify |
|----|----|
| API + database | A valid request creates the right record and returns the correct response. |
| Authentication + API | Only an authenticated user can perform the action. |
| Validation + response handling | Invalid input returns a clear error without creating bad data. |
| Service + external dependency | The system handles dependency success, failure, and timeout cases. |

## 17.4 End-to-End Test Planning

End-to-end tests check a complete user flow. You use them when you want to prove that the system works from the user’s point of view, not only from the code’s point of view.

You should keep end-to-end tests focused. Do not try to cover every tiny rule with them. Use them for the flows that define whether the product is usable: sign up, log in, create a project, add a task, update a task, and view the result.

| RULE: Practical rule - If a user would complain loudly when a flow breaks, that flow deserves an end-to-end test plan. |
|----|

| User flow | End-to-end test goal |
|----|----|
| Login | A valid user can sign in and reach the dashboard. |
| Create project | A user can create a project and see it in the project list. |
| Create task | A user can add a task to a project and see the task immediately. |
| Permission boundary | A user cannot open another user’s private project. |

![Image: image2.png](assets/image_rsrcR1P.jpg)

Figure 17.2: A balanced test plan covers different risks at different levels.

## 17.5 Security Test Planning

Security tests check whether the system protects users, data, and permissions. In AI-generated software, security tests are especially important because an agent may implement the happy path and forget the denial path.

For every important feature, ask: who is allowed to do this, who is not allowed to do this, what input must be rejected, and what information must never be exposed?

| Security risk | Test planning question |
|----|----|
| Unauthorized access | What happens when a user tries to access data they do not own? |
| Broken validation | What happens when the request contains unexpected fields or dangerous input? |
| Information leakage | Does an error message reveal private data or system details? |
| Weak authorization | Can a normal user perform an admin-only action? |

## 17.6 Performance Test Planning

Performance tests check whether the system remains usable under expected load. You do not need enterprise-level load testing in every beginner project, but you should still define simple performance expectations before code generation.

A useful performance plan begins with a plain-language target: how fast should the key action feel, how many records should the page handle, and what should happen when the system becomes slow?

| Feature | Simple performance expectation |
|----|----|
| Dashboard loading | The dashboard should load within two seconds for a normal account. |
| Task list | The task list should handle at least 100 tasks without freezing. |
| Search | Search results should appear quickly for common queries. |
| External service call | The system should show a friendly message if the service times out. |

## 17.7 Edge Cases and Failure Conditions

An edge case is an unusual but possible situation. A failure condition is a situation where the system cannot complete the request safely. Both must be planned before implementation because they are easy for AI agents to miss.

Start with the normal case, then ask what could be empty, too long, duplicated, expired, unavailable, unauthorized, or invalid. This simple habit will catch many problems before they appear in code.

| Question to ask | Example |
|----|----|
| What if the value is empty? | A task title is blank. |
| What if the value is too long? | A project name has 500 characters. |
| What if the user is not allowed? | A team member edits an owner-only setting. |
| What if the dependency fails? | An email service cannot send an invitation. |
| What if the action is repeated? | A user clicks the submit button twice. |

<table class="class_s946">
<thead class="class-0">
<tr>
<th class="class_s8EK-2">EDGE AND FAILURE TEST PROMPT<br />
Using the requirement below, list the normal case, edge cases, and failure cases.<br />
Do not write implementation code yet.<br />
Requirement: A user can create a task inside a project they own.<br />
Return the answer as a test planning table with: case type, input, expected result, and risk covered.</th>
</tr>
</thead>
&#10;</table>

## 17.8 Test Specification Template

A test specification is the document that tells you how a requirement will be verified. It does not need to be long. It must be clear enough that you, another developer, or an AI agent can later create the actual tests from it.

Use the template below whenever you turn requirements into test plans. Keep the language plain. The goal is not to sound advanced. The goal is to remove uncertainty.

![Image: image3.png](assets/image_rsrcR1R.jpg)

Figure 17.3: A simple test specification matrix keeps requirements connected to test evidence.

| Field | What to write |
|----|----|
| Requirement ID | The ID of the requirement being tested, such as REQ-LOGIN-01. |
| Test scenario | The behavior or situation you want to verify. |
| Test type | Unit, integration, end-to-end, security, performance, edge, or failure. |
| Preconditions | What must already be true before the test begins. |
| Input/action | What the user, system, or test does. |
| Expected result | The result that proves the behavior is correct. |
| Risk covered | The problem this test protects against. |
| Status | Planned, written, passing, failing, or blocked. |

## Practical Example: Planning Tests for ProjectBoard Login

Assume you are building ProjectBoard, the sample SaaS application used throughout this book. The requirement is simple: a registered user must be able to log in with a valid email and password.

| SPEC: Requirement - REQ-LOGIN-01: A registered user can log in with a valid email and password and is redirected to the dashboard. |
|----|

| Scenario | Test type | Expected result |
|----|----|----|
| Valid user logs in | Integration | The user receives a session and is redirected to the dashboard. |
| Wrong password is submitted | Integration/security | The system rejects the login and shows a safe error message. |
| Empty email is submitted | Unit/validation | The system rejects the request before checking credentials. |
| Unregistered email is submitted | Security | The system rejects the login without revealing whether the email exists. |
| Dashboard is opened without login | End-to-end/security | The user is redirected to the login page. |

<table class="class_s946">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>PROMPT: TURN REQUIREMENT INTO A TEST SPEC<br />
You are helping me plan tests before code generation.<br />
Requirement ID: REQ-LOGIN-01<br />
Requirement: A registered user can log in with a valid email and password and is redirected to the dashboard.<br />
</p>
<p>Create a test specification table with:<br />
- normal case<br />
- edge cases<br />
- failure cases<br />
- security cases<br />
- expected result for each case<br />
Do not write implementation code yet.</p></th>
</tr>
</thead>
&#10;</table>

## Chapter Checklist

- You can explain why tests should be planned before implementation.
- You can separate unit, integration, end-to-end, security, and performance test plans.
- You can identify edge cases and failure conditions before code is generated.
- You can create a simple test specification matrix.
- You can use tests as quality gates for AI-generated software.

## Review Questions

- Why can writing tests after implementation hide requirement mistakes?
- When should you use a unit test instead of an end-to-end test?
- What is the difference between an edge case and a failure condition?
- Why are security tests especially important when working with AI-generated code?
- What fields should appear in a useful test specification?

## Practical Exercises

- Choose one requirement from your own project and write three test scenarios: normal, edge, and failure.
- Create a test specification table for a password reset feature.
- Write a prompt that asks an AI agent to generate tests from a requirement without writing implementation code.
- Review an existing feature idea and identify one missing security test and one missing performance test.

## In Summary

Test planning before code generation helps you guide AI agents with evidence, not hope. You define what correct behavior means before the implementation begins. This keeps the agent focused, makes review easier, and protects your requirements from being quietly changed by the code.

You have now added a quality gate to the spec-to-code pipeline. In the next chapter, you will learn how to use AI to generate and improve tests from the test plans you create here.

# Chapter 18

# Using AI to Generate and Improve Tests

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

In Chapter 17, you planned tests before implementation. Now you will use AI to help turn that plan into actual test cases. The goal is not to let the AI invent random tests. The goal is to give the AI clear acceptance criteria, review what it produces, and improve the tests until they prove the required behavior.

By the end of this chapter, you will know how to prompt for useful tests, detect weak AI-generated tests, improve test coverage, and connect each test back to a requirement.

AI can generate test cases quickly, but speed is not the same as quality. A weak prompt usually produces shallow tests. A spec-driven prompt produces tests that check rules, edge cases, error messages, API contracts, and user behavior. This chapter teaches you how to guide that process in a controlled way.

## Learning Objectives

| Objective | What You Will Practice |
|----|----|
| Generate tests from acceptance criteria | Use requirements as the source of truth instead of vague testing requests. |
| Review AI-generated tests | Find missing cases, weak assertions, and tests that do not prove behavior. |
| Improve shallow tests | Ask the AI to strengthen tests with realistic inputs, failure paths, and expected outcomes. |
| Test different layers | Plan unit, API, business-rule, error-handling, and UI tests from the same feature spec. |
| Use reusable templates | Apply prompt templates that you can reuse throughout the rest of the book. |

![Acceptance criteria move into a focused prompt, AI draft tests, human review, improved test suite, and implementation gate.](assets/image_rsrcR1S.jpg)

Figure 18.1: You use AI to draft tests, but your review turns those drafts into a reliable quality gate.

## 18.1 Prompting AI to Generate Test Cases

When you ask an AI agent to “write tests,” you leave too much room for guessing. The agent may test only the happy path, ignore edge cases, or create tests that pass without proving the requirement. A better approach is to give the AI the exact behavior you expect.

Your prompt should include four things: the requirement, the acceptance criteria, the target test level, and the expected output format. This keeps the test generation process controlled and easy to review.

<table class="class_sA2R">
<thead class="class-1">
<tr>
<th class="class_sA2B">Prompt Template: Generate Tests from Acceptance Criteria</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sA2K"><p>You are helping me generate tests from a software requirement. Do not invent behavior outside the specification.<br />
</p>
<p>Requirement ID: [REQ-ID]<br />
Requirement: [paste the requirement]<br />
Acceptance Criteria:<br />
[paste acceptance criteria]<br />
Test Level: [unit / API / integration / UI]<br />
Output Format:<br />
- Test name<br />
- Scenario<br />
- Input<br />
- Expected result<br />
- Notes about edge cases<br />
</p>
<p>Generate only tests that directly prove the acceptance criteria.</p></td>
</tr>
</tbody>
</table>

| Prompt Input | Example |
|----|----|
| Requirement | User can log in with a valid email and password. |
| Acceptance criterion 1 | Valid credentials return a success response and user session. |
| Acceptance criterion 2 | Invalid password returns a clear error without creating a session. |
| Acceptance criterion 3 | Missing email or password returns validation errors. |
| Test level | API tests for POST /login |

## 18.2 Reviewing AI-Generated Tests

You should never accept AI-generated tests just because they look professional. A test can be well formatted and still be weak. Your job is to check whether each test proves a specific requirement.

A useful test has a clear purpose, a realistic input, a strong assertion, and a connection to the acceptance criteria. If any of those parts are missing, the test needs improvement before it becomes part of your quality gate.

| Review Area | Question to Ask | How to Fix Weakness |
|----|----|----|
| Requirement link | Does this test prove a specific requirement or acceptance criterion? | Add the requirement ID beside the test. |
| Clear assertion | Does the test check a real expected result? | Replace vague checks with exact status codes, messages, values, or state changes. |
| Failure path | Does the test cover what happens when something goes wrong? | Add invalid input, missing data, permission failure, or timeout cases. |
| No invented behavior | Did the AI add behavior that is not in the spec? | Remove it or update the spec first. |
| Stable data | Can the test run repeatedly with predictable results? | Use controlled test data and reset state when needed. |

## 18.3 Avoiding Shallow Tests

Shallow tests are tests that give you confidence without giving you proof. They may check that a page loads, a function runs, or a response exists, but they do not verify the important behavior.

Spec-driven testing pushes you to ask: what exact promise does this feature make, and how can a test prove that promise?

![Weak prompts produce vague tests, while spec-driven prompts use acceptance criteria and expected behavior to produce useful tests.](assets/image_rsrcR1T.jpg)

Figure 18.2: Better prompts produce tests that prove behavior, not just activity.

<table class="class_s5HA">
<thead class="class-1">
<tr>
<th class="class_sA2B">Prompt Template: Improve Shallow Tests</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sA2K"><p>Review the following test cases against the requirement and acceptance criteria.<br />
</p>
<p>Requirement: [paste requirement]<br />
Acceptance Criteria: [paste criteria]<br />
Current Tests: [paste tests]<br />
</p>
<p>Identify:<br />
1. Tests that are too shallow<br />
2. Missing success cases<br />
3. Missing failure cases<br />
4. Weak assertions<br />
5. Any behavior that is not supported by the spec<br />
</p>
<p>Then rewrite the tests so each one proves a specific acceptance criterion.</p></td>
</tr>
</tbody>
</table>

## 18.4 Testing Business Rules

Business rules describe decisions the software must enforce. They are easy for AI to miss because they often sound like small conditions. In reality, these rules protect the product from wrong behavior.

When you prompt for business-rule tests, do not only ask for success cases. Ask for boundary cases, invalid combinations, and rule conflicts.

| Business Rule Test Item | Example |
|----|----|
| Rule | Only active users can create projects. |
| Allowed case | Active user creates a project successfully. |
| Blocked case | Suspended user receives a permission error. |
| Boundary case | User becomes suspended after opening the create-project screen but before submitting. |
| Expected proof | No project record is created for the blocked case. |

## 18.5 Testing Error Handling

Error-handling tests confirm that the system fails safely and clearly. A feature is not complete just because it works when everything is correct. It must also respond properly when input is missing, invalid, expired, duplicated, or unauthorized.

AI-generated error tests are often too simple. You should ask for exact expected messages, status codes, and recovery behavior.

| Error Type | Example Scenario | Expected Behavior |
|----|----|----|
| Missing required input | Email field is empty during login. | Validation error explains that email is required. |
| Invalid input format | Email does not contain a valid format. | Validation error explains the format problem. |
| Wrong credentials | Password does not match account. | Authentication fails without creating a session. |
| Unauthorized access | User tries to access a private project. | System returns an access error and hides private data. |
| Temporary service issue | External email service is unavailable. | System retries or reports failure without corrupting data. |

## 18.6 Testing APIs

API tests check the contract between the client and the backend. A strong API test does not only ask whether the endpoint responds. It checks the method, URL, request body, status code, response body, validation rules, and side effects.

When you test APIs with AI support, give the AI the endpoint specification from your technical spec. That endpoint specification becomes the source of truth for the tests.

<table class="class_s5HA">
<thead class="class-1">
<tr>
<th class="class_sA2B">Prompt Template: Generate API Tests from an Endpoint Contract</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sA2K"><p>Use the following API contract to generate API test cases. Do not add endpoints or fields that are not listed.<br />
</p>
<p>Endpoint: [method and path]<br />
Purpose: [what it does]<br />
Request Body: [fields and validation rules]<br />
Success Response: [status code and body]<br />
Error Responses: [status codes and bodies]<br />
Side Effects: [database/session/email/etc.]<br />
</p>
<p>Return a table with test name, request input, expected status, expected response body, and side effects to verify.</p></td>
</tr>
</tbody>
</table>

\# Example: simple API test idea in Python-style pseudocode\

def test_login_rejects_missing_password(api_client):\
    response = api_client.post('/login', json={\
        'email': 'ada@example.com'\
    })\

assert response.status_code == 400\
    assert response.json()\['error'\] == 'Password is required'\
    assert response.json().get('session') is None

## 18.7 Testing User Interfaces

User interface tests check what you can see and do on the screen. They should focus on important user flows, not every tiny visual detail. A good UI test proves that the user can complete a required task and that the interface responds correctly when something goes wrong.

For AI-generated UI tests, describe the screen, the user action, and the visible result. This prevents the AI from writing tests that depend on imaginary buttons, labels, or flows.

| UI Test Input | Example |
|----|----|
| Screen | Login page |
| User action | Enter valid email and password, then click Sign in. |
| Expected visible result | Dashboard opens and the user name is visible. |
| Failure path | Enter wrong password. |
| Expected error result | Error message appears; password field is cleared; user stays on login page. |

![Acceptance criteria connect to unit tests, API tests, UI tests, and a review gate.](assets/image_rsrcR1U.jpg)

Figure 18.3: You can test the same feature at different levels, but every test should trace back to the requirement.

## 18.8 Practical Example: Generating Tests from Acceptance Criteria

Now you will turn one acceptance criterion into a useful test set. The feature is simple, but the process is the same for larger systems.

| Item | Value |
|----|----|
| Feature | Login |
| Requirement ID | REQ-AUTH-001 |
| Requirement | You must be able to log in with a valid email and password. |
| Acceptance criterion | If the email and password are correct, the system returns a success response and creates a session. |
| Test target | API behavior for POST /login |

<table class="class_sAD2">
<thead class="class-1">
<tr>
<th class="class_sA2B">Prompt Used in the Example</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sA2K"><p>Generate API test cases for REQ-AUTH-001.<br />
</p>
<p>Requirement: A user must be able to log in with a valid email and password.<br />
Acceptance Criteria:<br />
1. Correct credentials return status 200.<br />
2. A session token is returned.<br />
3. Incorrect password returns status 401.<br />
4. Missing email or password returns status 400.<br />
5. No session is created for failed login attempts.<br />
</p>
<p>Return the tests in a table with test name, input, expected status, expected response, and side effect to verify.</p></td>
</tr>
</tbody>
</table>

| Test Name | Input | Expected Status | Expected Response | Side Effect |
|----|----|----|----|----|
| Valid credentials create session | {email, correct password} | 200 | Session token exists | Session record created |
| Wrong password is rejected | {email, wrong password} | 401 | Authentication error | No session created |
| Missing email is rejected | {password only} | 400 | Email required error | No session created |
| Missing password is rejected | {email only} | 400 | Password required error | No session created |
| Unknown email is rejected | {unknown email, password} | 401 | Authentication error | No session created |

This is a good start, but you still review it. You may add tests for locked accounts, rate limits, password trimming rules, or session expiry only if those behaviors exist in your requirement or technical spec. If they are not specified, you either leave them out or update the spec first.

## Chapter 18 Checklist

| Step | Quality Check                                                 |
|------|---------------------------------------------------------------|
| 1    | Did you give the AI the requirement and acceptance criteria?  |
| 2    | Did every generated test connect to a specific behavior?      |
| 3    | Did you remove invented behavior that was not in the spec?    |
| 4    | Did you strengthen vague assertions?                          |
| 5    | Did you include success, failure, validation, and edge cases? |
| 6    | Did you check business rules and error handling?              |
| 7    | Did you confirm API request and response contracts?           |
| 8    | Did you keep UI tests focused on important user flows?        |

## Review Questions

1.  Why is “write tests for this feature” usually too weak as a prompt?

2.  What should you check before accepting AI-generated tests?

3.  What is the difference between a shallow test and a useful test?

4.  Why should business rules be tested directly?

5.  How do API tests help protect request and response contracts?

## Practical Exercises

1.  Take one requirement from your own project and write three acceptance criteria for it.

2.  Use the prompt template in this chapter to generate unit, API, or UI test cases from those criteria.

3.  Review the generated tests and mark each one as strong, weak, missing, or invented.

4.  Rewrite one shallow test so that it checks an exact expected result.

5.  Create a small test table that links each test back to the requirement it proves.

## In Summary

AI can help you generate tests faster, but you are still responsible for test quality. A useful test proves a requirement. A weak test only checks that something happened. In spec-driven AI engineering, you guide AI with acceptance criteria, review the output, remove invented behavior, strengthen weak assertions, and connect tests back to the original specification.

You now have the foundation for using AI as a test assistant instead of a careless test generator. In the next chapter, you will continue this quality-driven workflow by learning how to debug AI-generated software when the tests reveal a problem.

# Chapter 19

Debugging AI-Generated Software

AI-generated code can look correct while hiding broken assumptions, missing edge cases, weak validation, or incomplete error handling. In this chapter, you will learn how to debug AI-built software without guessing. You will move from symptom to evidence, from evidence to root cause, and from root cause to a controlled fix that is reflected in your tests and specifications.

| You will learn | How to diagnose AI-generated bugs using logs, stack traces, tests, root-cause prompts, and a debugging specification. |
|----|----|
| Main workflow | Reproduce -\> collect evidence -\> identify cause -\> fix one cause -\> test -\> update the spec. |
| Practical output | A reusable debugging specification and an authentication-flow debugging example. |
| Why it matters | You stop asking the AI to “try again” and start guiding it with evidence and constraints. |

## Learning Objectives

| By the end of this chapter, you can... | What this helps you do |
|----|----|
| Explain why AI-generated code fails. | Recognize that many bugs come from unclear specs, hidden assumptions, and incomplete tests. |
| Read logs and stack traces calmly. | Use failure evidence instead of guessing. |
| Ask an AI agent for root-cause analysis. | Get useful diagnosis without letting the agent rewrite everything. |
| Fix broken assumptions. | Update code, tests, and specs together. |
| Write a debugging specification. | Create a repeatable record for preventing the same bug from returning. |

![Figure 19.1: A controlled debugging loop for AI-generated software.](assets/image_rsrcR1V.jpg)

Figure 19.1: A controlled debugging loop for AI-generated software.

## 19.1 Why AI-Generated Code Fails

AI-generated code usually fails for ordinary engineering reasons. The difference is that the failure can be hidden behind polished-looking output. The code may be syntactically clean, but it can still misunderstand the business rule, skip a validation path, use the wrong data shape, or handle only the happy path.

When you debug AI-generated software, do not begin by asking the agent to rewrite the feature. First, ask what evidence you have. A bug report, failing test, log line, error message, stack trace, and requirement ID give you control. Without evidence, the agent may guess in a new direction and create more confusion.

<table class="class_sAMY">
<thead class="class-0">
<tr>
<th class="class_s8BH-1">Beginner Rule<br />
Never debug from memory alone. Write down the failure, the expected behavior, the actual behavior, and the evidence before you change code.<br />
 </th>
</tr>
</thead>
&#10;</table>

## 19.2 Common AI Coding Mistakes

Most AI coding mistakes fall into patterns. If you can name the pattern, you can debug faster. The goal is not to blame the agent. The goal is to find where the instruction, context, code, or test coverage was incomplete.

![Figure 19.2: Common AI coding mistakes and the first evidence to check.](assets/image_rsrcR1W.jpg)

Figure 19.2: Common AI coding mistakes and the first evidence to check.

## 19.3 Debugging with Logs and Stack Traces

Logs tell you what the application was doing before it failed. A stack trace tells you where the runtime error happened. Both are evidence, but neither automatically tells the full root cause. A stack trace may point to a line of code, while the true cause may be a missing validation rule or an incorrect assumption in the specification.

Read the failure from bottom to top and then connect it back to the requirement. Ask: what did the system receive, what did it expect, what did it do, and where did the actual behavior first differ from the expected behavior?

<table class="class_sANF">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>Example failure evidence<br />
</p>
<p>Requirement ID: AUTH-REQ-03<br />
Expected: A user with a valid email and password receives a session token.<br />
Actual: Login returns 500 Internal Server Error.<br />
Log: TypeError: cannot read property "id" of null<br />
Likely area: user lookup, password check, or token creation.<br />
 </p></th>
</tr>
</thead>
&#10;</table>

## 19.4 Asking AI for Root Cause Analysis

A useful root-cause prompt is narrow. It gives the AI the requirement, the failing behavior, the relevant log, and the rule that it must not rewrite unrelated code. You are asking for diagnosis first, not immediate code changes.

<table class="class_sAMY">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Root-Cause Prompt Template<br />
You are debugging one feature only.<br />
</p>
<p>Feature: [feature name]<br />
Requirement ID: [requirement ID]<br />
Expected behavior: [what should happen]<br />
Actual behavior: [what happened]<br />
Evidence: [log, stack trace, failing test, or error message]<br />
Relevant files or functions: [list only what matters]<br />
</p>
<p>Task:<br />
1. Explain the most likely root cause.<br />
2. List two alternative causes to check.<br />
3. Do not rewrite code yet.<br />
4. Suggest the smallest safe fix.<br />
5. State which test should prove the fix.<br />
 </p></th>
</tr>
</thead>
&#10;</table>

This prompt keeps the agent in analysis mode. After you review the diagnosis, you can ask for a small patch. This prevents the agent from solving one bug by changing unrelated behavior.

## 19.5 Fixing Broken Assumptions

A broken assumption happens when the code believes something that the real system does not guarantee. For example, the code may assume a user always exists, an API always returns a field, a password value is never empty, or a database record always has a related project.

To fix a broken assumption, update four things together: the code, the test, the requirement, and the agent instruction. If you only patch the code, the same mistake can return when the agent edits the feature later.

| Assumption | Risk | Spec Update | Test Update |
|----|----|----|----|
| User always exists | Null error | Define missing-user behavior | Test invalid email |
| Token is always valid | Unauthorized access | Define token expiry rule | Test expired token |
| API field is always present | Crash or bad data | Define required fields | Test missing field |
| Password is always supplied | Weak validation | Define empty input rule | Test empty password |

## 19.6 Preventing Repeated Errors

A repeated error means the system learned nothing from the first failure. In spec-driven AI engineering, a fix is incomplete until you add a regression test and update the document that should have prevented the bug.

Use a simple prevention rule: every serious bug must create at least one new test, one note in the debugging specification, and one correction to the requirement, technical spec, or agent instruction file.

<table class="class_sAMY">
<thead class="class-0">
<tr>
<th class="class_s8BH-1">Repeat-Error Prevention Checklist<br />
After a bug is fixed, confirm that:<br />
- A test now fails before the fix and passes after the fix.<br />
- The requirement explains the expected behavior clearly.<br />
- The technical spec explains the system rule clearly.<br />
- The agent instruction warns against the previous mistake.<br />
- The same bug cannot silently return in a future edit.<br />
 </th>
</tr>
</thead>
&#10;</table>

## 19.7 Creating a Debugging Specification

A debugging specification is a short document that records how a bug was diagnosed, what evidence proved the cause, what changed, and how you will prevent the same problem from returning. You do not need a long report. You need a clear trace from symptom to fix.

<table class="class_sAMY">
<thead class="class-0">
<tr>
<th class="class_s8BH-1">Debugging Specification Template<br />
Bug ID: [BUG-001]<br />
Related Requirement: [REQ-ID]<br />
Feature: [feature name]<br />
Symptom: [what failed]<br />
Expected Behavior: [what should have happened]<br />
Actual Behavior: [what happened instead]<br />
Evidence: [logs, stack trace, failing test, screenshot description, or reproduction steps]<br />
Root Cause: [the real cause, not just the error message]<br />
Smallest Safe Fix: [what changed]<br />
Regression Test: [test name or test case]<br />
Spec Update Needed: [requirement, technical spec, API contract, or agent instruction]<br />
Prevention Note: [what you will not repeat]<br />
 </th>
</tr>
</thead>
&#10;</table>

## 19.8 Practical Example: Debugging a Broken Authentication Flow

Now you will debug a broken login feature using the same method. The feature should allow a user to submit an email and password, validate the credentials, and receive a session token. The AI-generated implementation looks complete, but login fails for unknown users.

![Figure 19.3: A step-by-step debugging flow for a broken authentication feature.](assets/image_rsrcR1X.jpg)

Figure 19.3: A step-by-step debugging flow for a broken authentication feature.

Start with the symptom. Login returns a server error when the email is not found. The expected behavior is different: the system should return a controlled authentication error without revealing whether the email exists.

<table class="class_sAT5">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>Debugging note<br />
</p>
<p>Requirement: AUTH-REQ-04<br />
Expected: Invalid credentials return a safe authentication error.<br />
Actual: Unknown email causes a server error.<br />
Evidence: user is null before password comparison.<br />
Root cause: code assumes the user lookup always returns a user object.<br />
Smallest safe fix: check for missing user before password comparison.<br />
Regression test: unknown email returns 401 with a generic error message.<br />
 </p></th>
</tr>
</thead>
&#10;</table>

The important lesson is not only the missing null check. The deeper lesson is that the original requirement did not clearly define how the system should behave when a login email is unknown. Once you update the requirement and add the regression test, the AI agent has less room to repeat the mistake.

## Practical Workflow: Debugging One AI-Generated Feature

| Step | Action                                  | Output                      |
|------|-----------------------------------------|-----------------------------|
| 1    | Reproduce the failure                   | A clear failure description |
| 2    | Collect logs, traces, and failing tests | Evidence                    |
| 3    | Compare evidence to requirement         | Gap or contradiction        |
| 4    | Ask AI for root-cause analysis only     | Diagnosis                   |
| 5    | Patch one cause at a time               | Controlled fix              |
| 6    | Run old and new tests                   | Proof                       |
| 7    | Update spec and prevention note         | Future guardrail            |

## Key Takeaways

• AI-generated code often fails because of unclear requirements, missing edge cases, or hidden assumptions.

• Debugging should start with evidence, not rewriting.

• Logs and stack traces help you locate symptoms, but the root cause may be in the spec.

• A good root-cause prompt asks for diagnosis before code changes.

• A fix is complete only when the code, tests, and specification agree.

## Review Questions

1\. Why should you avoid asking an AI agent to rewrite a feature before you understand the bug?

2\. What is the difference between a stack trace and a root cause?

3\. Why should a bug fix update the test plan and the specification?

4\. What information should you include in a root-cause prompt?

5\. How can a debugging specification prevent repeated errors?

## Practical Exercises

1\. Write a debugging specification for a failed user registration feature.

2\. Create a root-cause prompt for a failing API endpoint that returns the wrong status code.

3\. List three assumptions an AI agent might make when building a password reset feature.

4\. Write one regression test idea for an expired session token.

5\. Review one feature specification and identify where unclear wording could lead to a bug.

## In Summary

Debugging AI-generated software is not about fighting the agent. It is about creating a disciplined path from failure to evidence, from evidence to root cause, and from root cause to a small safe fix. When you also update the tests and specifications, each bug becomes a learning point for the project. In the next chapter, you will use the same discipline to review and refactor AI-generated code without breaking the behavior you already proved.

# Chapter 20

# Code Review and Refactoring with AI Agents

## \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

AI-generated code can look complete even when it hides weak assumptions, missing validation, poor boundaries, and unsafe error handling. In this chapter, you learn how to review AI-built code against the specification before you trust it. You also learn how to refactor code safely without changing the behavior that your requirements and tests already defined.

The goal is not to reject AI coding. The goal is to use AI with engineering control. You will review first, refactor in small steps, and keep every improvement connected to requirements, tests, and the technical design.

## Learning Objectives

| By the end of this chapter, you will be able to: |
|----|
| Review AI-generated code against requirements, architecture, security, and performance expectations. |
| Use a practical checklist to detect missing validation, unclear boundaries, and hidden behavior changes. |
| Ask an AI agent for focused review and refactoring help without giving it permission to rewrite everything. |
| Refactor an API module safely while preserving behavior and test coverage. |

![Image: image1.png](assets/image_rsrcR1Y.jpg)

Figure 20.1: Review AI code through layered quality gates.

## 20.1 Why AI Code Still Needs Review

AI agents can produce code quickly, but speed is not the same as correctness. A generated module may compile, pass a few simple tests, and still violate the product requirement, ignore a security rule, or place logic in the wrong layer of the system.

Your job is to review the code as an engineer, not as someone impressed by output. You compare the generated result against the artifacts you already created: requirements, product specification, technical specification, task list, test plan, and acceptance criteria.

- A requirement tells you what behavior must exist.
- A technical specification tells you where that behavior should live.
- A test plan tells you how the behavior should be verified.
- A code review checks whether the implementation obeys all three.

Practice Box: Beginner rule

Do not review AI code by asking, “Does it look okay?” Review it by asking, “Which requirement, design decision, and test does this code satisfy?”

## 20.2 Reviewing Code Against Requirements

The first review layer is requirement fit. Before you discuss style, cleverness, or framework choices, confirm that the code actually delivers the agreed behavior.

| Review Item | Question to Ask |
|----|----|
| Required behavior | Does the code implement the exact behavior from the requirement, not a guessed version? |
| Acceptance criteria | Can you point to the condition that proves the feature works? |
| User role | Does the code respect who is allowed to perform the action? |
| Failure path | Does the code handle what happens when the requirement cannot be completed? |
| Traceability | Can you connect the code to a requirement ID or task ID? |

For example, if the requirement says a user must confirm their email before accessing a project, an API endpoint that only checks whether the user is logged in is incomplete. It may be working code, but it is not requirement-complete code.

Prompt Box: Requirement review prompt

Review this code only against the listed requirements. Identify each requirement that is fully satisfied, partially satisfied, missing, or implemented with extra behavior that was not requested.

## 20.3 Reviewing Code Against Architecture

The second review layer is architecture fit. AI agents often place code where it is easiest to generate, not where it belongs. This can create modules that work today but become hard to extend tomorrow.

A clean architecture review asks whether each responsibility is in the right place. Request handling should not contain deep business rules. Database access should not be scattered across unrelated files. Validation should not be hidden inside random helper functions.

| Layer | Main Responsibility |
|----|----|
| Endpoint or controller | Receive input, call the service layer, return the response. |
| Validation layer | Reject invalid input before business logic runs. |
| Service layer | Apply business rules and coordinate the use case. |
| Data access layer | Read and write data through a clear boundary. |
| Error handling layer | Turn expected failures into safe, clear responses. |

When code crosses these boundaries, refactoring becomes harder. You are not refactoring because the code is ugly. You are refactoring because the structure no longer supports reliable change.

![Image: image2.png](assets/image_rsrcR1Z.jpg)

Figure 20.2: Reviewing an AI-built API module before refactoring.

## 20.4 Reviewing Security and Validation

Security review checks whether the AI-generated code protects the system from unsafe input, unauthorized actions, exposed secrets, and confusing error messages. Validation review checks whether the code rejects invalid data before it causes damage.

You do not need to be a security expert to start reviewing basic issues. Begin with simple questions: who is allowed to do this, what input is accepted, what input is rejected, and what information is exposed when something fails?

| Security Area | Review Question |
|----|----|
| Authentication | Does the code confirm who the user is? |
| Authorization | Does the code confirm what the user is allowed to do? |
| Input validation | Are missing, malformed, or dangerous values rejected early? |
| Secrets | Are tokens, keys, and credentials kept out of source code and logs? |
| Errors | Are errors safe and useful? |

Prompt Box: Security review prompt

Inspect this module for authentication, authorization, validation, secrets exposure, and unsafe error handling. Do not rewrite the code yet. Return a table of risks, severity, and suggested fixes.

## 20.5 Reviewing Performance

Performance review does not mean premature optimization. It means checking whether the generated code contains obvious choices that will slow down the system under normal use.

AI agents may generate repeated database queries, load too much data, call external services inside loops, or perform expensive work inside request handlers. These problems may not appear in a tiny demo, but they matter when real users arrive.

| Performance Risk    | What to Check                                       |
|---------------------|-----------------------------------------------------|
| Repeated queries    | Does the code query the database inside a loop?     |
| Overfetching        | Does it load fields or records that are not needed? |
| Slow external calls | Does one request depend on many network calls?      |
| Missing limits      | Can a user request unlimited records?               |
| Blocking work       | Should heavy work move to a background job?         |

You should only refactor for performance when the change supports a clear goal: faster response, lower cost, fewer failures, or simpler scaling. Avoid asking the agent to optimize everything without a target.

## 20.6 Refactoring Without Breaking Features

Refactoring means improving the internal structure of code without changing what the code does. This is important because AI-generated code often starts as a working draft, not a maintainable design.

Safe refactoring is controlled. You freeze the expected behavior, change one part at a time, run tests, review the difference, and only then continue. If the agent changes behavior while refactoring, you stop and correct the instruction.

![Image: image3.png](assets/image_rsrcR20.jpg)

Figure 20.3: Safe refactoring loop for AI-assisted code changes.

1.  Start with a passing test or a clear expected behavior statement.

2.  Choose one refactoring goal, such as separating validation from business logic.

3.  Ask the agent to modify only the selected file or function.

4.  Run the relevant checks and compare behavior before and after.

5.  Accept the change only if the behavior remains correct.

Prompt Box: Safe refactoring prompt

Refactor only the selected API module. Preserve all existing behavior and response shapes. Do not add new features. Separate validation from business logic. After the refactor, explain what changed and list which tests should still pass.

## 20.7 Creating a Code Review Checklist

A checklist turns code review into a repeatable habit. Without a checklist, you may review whatever is easiest to notice. With a checklist, you review what matters every time.

| Checklist Item | Pass Condition |
|----|----|
| Requirement fit | Every requirement is fully implemented and traceable. |
| Acceptance criteria | Each acceptance criterion has a matching test or manual check. |
| Architecture | Responsibilities are placed in the correct module or layer. |
| Validation | Invalid input is rejected before business logic runs. |
| Security | Authentication, authorization, secrets, and errors are handled safely. |
| Performance | No obvious loops, overfetching, or unlimited queries. |
| Readability | Names are clear and the code can be explained simply. |
| Refactoring safety | Behavior remains unchanged after refactoring. |

You can include this checklist directly in your project documentation. When the agent produces code, paste the checklist into your review prompt and require the agent to evaluate its own output before you inspect it manually.

### Code Review Checklist Template

Code Review Checklist

Feature or module:

Requirement IDs:

Task IDs:

Reviewer:

\[ \] Requirement behavior is complete.

\[ \] Acceptance criteria are covered.

\[ \] Architecture boundaries are respected.

\[ \] Input validation and authorization are present.

\[ \] Errors are safe and useful.

\[ \] Performance risks are checked.

\[ \] Tests still pass after refactoring.

## 20.8 Practical Example: Refactoring an AI-Built API Module

Now you will review and refactor a small API module. The example is intentionally simple so you can see the process clearly. The feature allows a user to create a task inside a project.

The requirement says: An authenticated project member can create a task with a title inside a project. The title is required. The task must belong to the selected project. A non-member must not create a task in that project.

### Before Review: AI-Built Draft

@app.post('/projects/{project_id}/tasks')

def create_task(project_id, request):

    user = get_current_user(request)

    data = request.json()

    task = Task(

        project_id=project_id,

        title=data.get('title'),

        status='todo'

    )

    db.session.add(task)

    db.session.commit()

    return {'id': task.id, 'title': task.title, 'status': task.status}

This code looks clean, but the review reveals serious gaps. It does not reject an empty title. It does not check whether the user is a member of the project. It does not handle missing or invalid input clearly. It also mixes request handling, validation, business rules, and persistence in one place.

| Requirement | Review Result | Reason |
|----|----|----|
| Title is required | Missing | The code accepts None or an empty title. |
| Only project members can create tasks | Missing | The code gets the user but never checks project membership. |
| Task belongs to selected project | Partial | The project_id is used, but the project is not verified. |
| Clear error handling | Missing | Invalid requests do not return controlled errors. |

### After Refactoring: Safer Structure

def validate_task_input(data):

    title = data.get('title', '').strip()

    if not title:

        raise ValidationError('Task title is required.')

    return {'title': title}

def create_task_for_project(project_id, user_id, data):

    if not is_project_member(project_id, user_id):

        raise PermissionError('You cannot add tasks to this project.')

    clean_data = validate_task_input(data)

    task = Task(project_id=project_id, title=clean_data\['title'\], status='todo')

    db.session.add(task)

    db.session.commit()

    return task

@app.post('/projects/{project_id}/tasks')

def create_task(project_id, request):

    user = get_current_user(request)

    try:

        task = create_task_for_project(project_id, user.id, request.json())

        return {'id': task.id, 'title': task.title, 'status': task.status}

    except ValidationError as error:

        return {'error': str(error)}, 400

    except PermissionError as error:

        return {'error': str(error)}, 403

The refactored version is still compact, but it is easier to review. Validation has a clear function. Business rules live in a service function. The endpoint coordinates the request and response. The code now matches the requirement more closely and gives you better test targets.

| Check              | Expected Result                                   |
|--------------------|---------------------------------------------------|
| Validation test    | Empty title returns a controlled 400 response.    |
| Authorization test | Non-member receives a 403 response.               |
| Success test       | Project member creates a task with status todo.   |
| Structure review   | Endpoint delegates validation and business logic. |

## Practical Workflow: Reviewing and Refactoring AI Code

1.  Identify the requirement and acceptance criteria behind the code.

2.  Review the code for requirement fit before judging style.

3.  Check architecture boundaries and security rules.

4.  List defects as review comments, not vague complaints.

5.  Choose one safe refactoring goal.

6.  Ask the agent to refactor only that area.

7.  Run tests and compare behavior before accepting the change.

8.  Update the specification if the refactor introduces a clearer structure.

## Key Takeaways

- AI code still needs review because generated output can be confident but incomplete.
- Start review with requirements, then architecture, then security, validation, performance, and maintainability.
- Refactoring should improve structure without changing agreed behavior.
- Small, focused refactoring prompts are safer than broad cleanup requests.
- A checklist makes code review repeatable and easier for beginners.

## Review Questions

1.  Why should you review AI-generated code against requirements before reviewing style?

2.  What is the difference between reviewing architecture fit and reviewing code formatting?

3.  Why is validation important before business logic runs?

4.  What makes a refactoring request unsafe for an AI agent?

5.  How does a checklist improve code review quality?

## Practical Exercises

1.  Write three review questions for a login endpoint generated by an AI agent.

2.  Create a code review checklist for a user registration feature.

3.  Take a small function from any project idea and list one safe refactoring goal.

4.  Write a prompt that asks an AI agent to refactor code without changing behavior.

## In Summary

Code review is where you protect the quality of an AI-assisted project. You do not trust code because it was generated quickly or because it looks professional. You test it against the requirements, the architecture, the security rules, and the expected behavior.

Refactoring helps you turn working draft code into maintainable engineering code. When you refactor in small steps, keep tests stable, and give the AI agent clear boundaries, you can improve the design without losing control of the feature.

In the next part of your workflow, this review discipline becomes the foundation for security-first engineering, reliability, deployment planning, and long-term maintenance.

# Part V

# Security, Reliability, and Production Workflows

# Chapter 21

Security-First Spec-Driven Engineering

Security is not a feature you add after the application works. It is a set of rules you define before code is generated, before tests are written, and before an AI agent starts changing files.

In this chapter, you will learn how to turn security from a vague concern into clear requirements. You will define authentication rules, authorization rules, validation rules, data protection rules, secrets handling, and safe error behavior. By the end, you will have a reusable security specification template you can place directly inside your project documentation.

## Learning Objectives

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Write security requirements before implementation begins. | AI agents need clear limits before they generate code. |
| Separate authentication from authorization. | A user being signed in does not mean the user can do everything. |
| Define validation, data protection, and secrets rules. | These rules prevent common security gaps from entering generated code. |
| Review secure error handling. | You can help users without exposing internal system details. |
| Create a security specification for a SaaS application. | You will have a reusable pattern for real projects. |

![Image: image1.png](assets/image_rsrcR21.jpg)

Figure 21.1: Security is easier to build when it starts in the specification.

## 21.1 Why Security Must Start in the Specification

When you ask an AI agent to build a feature, the agent usually focuses on visible behavior first. If the request says “create a login page,” the agent may build a form, a route, and a simple success response. But it may not automatically define session expiry, role checks, password rules, rate limits, secret handling, or safe error messages.

That is why security must start in the specification. A specification tells the agent what must be protected, who can perform each action, what inputs are allowed, what data must never leak, and what the system should do when something goes wrong.

<table class="class_s5HA">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Practice Box: Beginner rule</p>
<p>Do not write “make it secure” as a requirement. Write the exact security behavior you expect. A clear security rule can be reviewed, tested, and implemented. A vague security wish cannot.</p></th>
</tr>
</thead>
&#10;</table>

A security-first specification does not make you a security expert overnight. It gives you a practical way to avoid common mistakes by writing protective rules early enough for the AI agent to follow them.

## 21.2 Authentication Requirements

Authentication answers one question: who are you? Before your system allows a user to access protected data, it must identify that user in a reliable way.

For a beginner, the simplest way to think about authentication is this: the system should never assume identity. It must verify identity, create a controlled session, and end that session safely when needed.

| Authentication area | Requirement question | Example security requirement |
|----|----|----|
| Account access | How does a user sign in? | A user must sign in with a verified email and password before accessing private project data. |
| Session lifetime | How long should access last? | A session must expire after a defined period of inactivity. |
| Password handling | How are passwords protected? | Plain-text passwords must never be stored or logged. |
| Account recovery | How can access be recovered? | Password reset links must expire and must not reveal whether an account exists. |
| Logout | How does access end? | A user must be able to end the current session from the account menu. |

<table class="class_sA2R">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Prompt Box: Authentication prompt</p>
<p>Using the product requirements below, identify every place where the system must verify user identity. Convert each identity requirement into a clear authentication rule, acceptance criterion, and test idea. Do not invent extra features.</p></th>
</tr>
</thead>
&#10;</table>

## 21.3 Authorization and Role-Based Access Control

Authorization answers a different question: what are you allowed to do? A user may be authenticated but still not allowed to perform a specific action.

Role-based access control, often shortened to RBAC, is a practical way to define permissions. Instead of writing a separate rule for every user, you define roles such as Owner, Admin, Member, and Viewer. Each role receives a specific set of allowed actions.

![Image: image2.png](assets/image_rsrcR22.jpg)

Figure 21.2: Authentication verifies identity; authorization controls allowed actions.

| Action         | Owner | Admin | Member | Viewer |
|----------------|-------|-------|--------|--------|
| Create project | Yes   | Yes   | No     | No     |
| Create task    | Yes   | Yes   | Yes    | No     |
| Edit any task  | Yes   | Yes   | No     | No     |
| Edit own task  | Yes   | Yes   | Yes    | No     |
| Invite users   | Yes   | Yes   | No     | No     |
| View billing   | Yes   | No    | No     | No     |

A role table is useful because it gives the AI agent a precise boundary. The agent does not need to guess whether a Member can invite users. The table already says no.

<table class="class_s92X">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p># Defensive authorization example for a task feature</p>
<p># The rule is simple: check the user's role before allowing the action.</p>
<p>ALLOWED_TO_CREATE_TASK = {"owner", "admin", "member"}</p>
<p>def can_create_task(user, project):</p>
<p>if user is None:</p>
<p>return False</p>
<p>if user.project_id != project.id:</p>
<p>return False</p>
<p>return user.role in ALLOWED_TO_CREATE_TASK</p></th>
</tr>
</thead>
&#10;</table>

## 21.4 Input Validation

Input validation checks whether data entering your system follows the rules you defined. Every form, API request, file upload, search field, and configuration value is an input boundary.

A strong specification tells the AI agent what valid input looks like before code is written. Without those rules, the agent may accept anything that fits the data type, even if it breaks the business logic.

| Input | Validation rule | Error behavior |
|----|----|----|
| Task title | Required; 3 to 120 characters; trimmed before saving. | Return a clear message: “Task title must be between 3 and 120 characters.” |
| Task due date | Optional; when provided, must be a valid future date. | Return a validation error without saving the task. |
| Project ID | Required; must belong to a project the current user can access. | Return a safe not-found or access-denied response. |
| User role | Must match an approved role value. | Reject unknown role values. |

<table class="class_sA2R">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Practice Box: Validation rule</p>
<p>Validation should happen at system boundaries. Do not rely only on the frontend. The backend must also validate because API requests can come from outside the visible user interface.</p></th>
</tr>
</thead>
&#10;</table>

## 21.5 Data Protection

Data protection means deciding what information your system collects, how it stores that information, who can access it, how long it is kept, and where it must not appear.

You should define data protection rules before implementation because AI-generated code may otherwise log too much information, return sensitive fields in API responses, or store data that the product does not actually need.

| Data protection area | Specification question | Example rule |
|----|----|----|
| Data minimization | Do you need this data? | Do not collect personal data that is not needed for the feature. |
| Storage | How should data be stored? | Sensitive account data must be protected using approved storage mechanisms. |
| Transport | How does data move? | Private user data must only be sent through protected application channels. |
| Logging | What must not be logged? | Do not log passwords, tokens, reset links, or full secret values. |
| Retention | How long is data kept? | Deleted project data should follow the retention rule defined in the product specification. |

## 21.6 Secrets Management

Secrets are values that allow access to protected systems. Examples include API keys, database passwords, signing keys, and private tokens. A secret should never be hardcoded into source code, templates, screenshots, logs, or example output.

In a book project or beginner project, it is tempting to paste real-looking keys into examples. Do not do that. Use placeholders and document where the real value should be configured in a safe environment.

<table class="class_sBUB">
<thead class="class-0">
<tr>
<th class="class_sBU1"><p># Example environment template with placeholders only</p>
<p># Keep this inside documentation as a pattern, not as real credentials.</p>
<p>APP_ENV=development</p>
<p>DATABASE_URL=&lt;set_in_your_local_environment&gt;</p>
<p>JWT_SIGNING_KEY=&lt;set_in_your_local_environment&gt;</p>
<p>EMAIL_API_KEY=&lt;set_in_your_local_environment&gt;</p></th>
</tr>
<tr>
<th class="class_sBU7"><p>Prompt Box: Secrets prompt</p>
<p>Review this specification and identify every value that should be treated as a secret. For each one, state where it should be configured, where it must not appear, and how the code should refer to it without exposing it.</p></th>
</tr>
</thead>
&#10;</table>

## 21.7 Secure Error Handling

Error handling has two responsibilities. It should help the user recover, and it should protect the system from exposing internal details.

A raw stack trace, database message, private path, token value, or configuration detail should not be returned to the user. The system can log useful technical information internally while showing a safe, simple message externally.

![Image: image3.png](assets/image_rsrcR23.jpg)

Figure 21.3: Secure error handling keeps internal details separate from user messages.

| Problem | Unsafe response | Safer response |
|----|----|----|
| Login failed | Detailed account or password reason. | The email or password is incorrect. |
| Access denied | Internal permission rule details. | You do not have permission to perform this action. |
| Server failure | Stack trace or database error. | Something went wrong. Please try again later. |
| Validation failure | Raw parser or framework error. | The submitted value does not match the required format. |

## 21.8 Security Review Checklist

A checklist turns security review into a repeatable process. You should use it before implementation, after AI-generated code is produced, and again before deployment.

### Security Review Checklist Template

\[ \] Every protected feature has an authentication requirement.

\[ \] Every sensitive action has an authorization rule.

\[ \] Role permissions are documented in a table.

\[ \] User input rules are specific and testable.

\[ \] Backend validation is required, not only frontend validation.

\[ \] Sensitive data is not logged or returned unnecessarily.

\[ \] Secrets are not stored in source code or examples.

\[ \] Error messages are safe for users and useful enough for recovery.

\[ \] Security requirements are linked to tests.

\[ \] The AI agent has clear instructions not to add unapproved access paths.

## 21.9 Practical Example: Writing a Security Spec for a SaaS App

Now you will turn a basic SaaS requirement into a security specification. The example uses the same style of project you have seen in earlier chapters: a project management application where users create projects and tasks.

<table class="class_s5HA">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Example Box: Raw product requirement</p>
<p>A user should be able to invite team members to a project and assign tasks to them.</p></th>
</tr>
</thead>
&#10;</table>

That requirement is not enough for implementation. It tells you the visible feature, but it does not define who is allowed to invite users, what role the invited user receives, what data is exposed, or what happens when an unauthorized user tries the same action.

| Security area | Security specification |
|----|----|
| Authentication | Only signed-in users can invite team members. |
| Authorization | Only project Owners and Admins can invite users to the project. |
| Role assignment | The inviter must select one approved role: Admin, Member, or Viewer. |
| Validation | The invite email is required, must be a valid email format, and must not already belong to the project. |
| Data protection | Invitation tokens must not appear in logs or user-facing error messages. |
| Secure errors | Unauthorized users receive a safe access-denied response. |
| Testing | Tests must cover allowed inviter, disallowed inviter, invalid email, duplicate invite, and safe error response. |

### Security Specification Excerpt

<table class="class_s92X">
<thead class="class-0">
<tr>
<th class="class_s8EK-0"><p>Feature: Invite team member to project</p>
<p>Requirement ID: SEC-INVITE-001</p>
<p>Only authenticated project Owners and Admins can invite a new team member.</p>
<p>Acceptance criteria:</p>
<p>1. A signed-out user cannot send an invitation.</p>
<p>2. A Viewer cannot send an invitation.</p>
<p>3. A Member cannot send an invitation.</p>
<p>4. An Owner or Admin can invite a user with a valid email address.</p>
<p>5. The system does not expose invitation tokens in logs or error messages.</p>
<p>6. Unauthorized requests return a safe access-denied response.</p></th>
</tr>
</thead>
&#10;</table>

<table class="class_sBZ5">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Prompt Box: Agent prompt for the example</p>
<p>Using the security specification above, create only the tests for the invite-team-member feature. Do not implement the feature yet. Include tests for authentication, authorization, validation, duplicate invites, and safe error responses.</p></th>
</tr>
</thead>
&#10;</table>

This is the core pattern of security-first engineering: write the protective rule, connect it to acceptance criteria, generate tests, then implement the code against those tests. The agent should not decide the security policy. You decide the policy in the specification.

## Key Takeaways

- Security must be written into the specification before implementation begins.
- Authentication verifies identity; authorization controls allowed actions.
- Role tables make permission rules easier for you and the AI agent to follow.
- Input validation should be defined at every system boundary.
- Secrets must use placeholders in documentation and safe configuration in real projects.
- Secure error handling helps users without exposing internal details.

## Review Questions

1\. Why is “make it secure” not a useful requirement?

2\. What is the difference between authentication and authorization?

3\. Why should backend validation still exist when the frontend already validates input?

4\. What types of values should be treated as secrets?

5\. What makes an error message safe?

## Practical Exercises

| Exercise | What you should produce |
|----|----|
| Write three authentication requirements for a simple task app. | A short list of identity rules and expected behavior. |
| Create a role table for Owner, Admin, Member, and Viewer. | A permission matrix for at least six actions. |
| Write validation rules for a create-project form. | Field rules and safe error messages. |
| Write a security specification for deleting a project. | Authentication, authorization, validation, data protection, and test ideas. |

## In Summary

Security-first spec-driven engineering means you do not wait for the AI agent to guess what safe behavior should look like. You define the security rules before code generation begins.

In this chapter, you learned how to specify authentication, authorization, validation, data protection, secrets management, and secure error handling. You also created a reusable security review checklist and saw how to turn a SaaS feature into a clear security specification.

The next chapter continues this production mindset by focusing on reliability and error handling, where you will design software that behaves predictably even when things go wrong.

# Chapter 22

# Reliability and Error Handling

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Reliable software does not only work when everything is perfect. It keeps behaving safely when users make mistakes, networks fail, databases slow down, background jobs crash, or an external service becomes unavailable.

In this chapter, you will learn how to describe reliability before code generation begins. You will define failure states, recovery paths, logging rules, retry behavior, timeouts, queues, and user-friendly error messages so an AI coding agent has clear engineering rules to follow.

## Learning Objectives

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Define reliability in practical software terms. | You can avoid vague goals such as "make it stable" and replace them with testable behavior. |
| Plan how your system should behave when something fails. | You can guide AI-generated code toward safe recovery instead of random error handling. |
| Write logging, timeout, retry, queue, and error-message requirements. | You can make failures visible, diagnosable, and recoverable. |
| Create a reliability specification template. | You can reuse the same reliability planning method in future projects. |

![A black-and-white diagram showing expected behavior, failure mode, recovery rule, log event, user message, and test case.](assets/image_rsrcR24.jpg)

Figure 22.1: Reliability improves when failure behavior is specified before implementation.

## 22.1 What Reliable Software Means

Reliable software is not software that never fails. Every real system can fail. Reliable software fails in controlled, understandable, and recoverable ways.

When you work with AI coding agents, this distinction matters. If you only ask an agent to build a feature, it may focus on the happy path. The happy path is the normal situation where every input is valid, every service responds, and every database operation succeeds. Real users and real systems do not stay on the happy path for long.

In spec-driven AI engineering, you define reliability as behavior. You describe what the system should do when the normal path breaks.

| Reliability quality | What you specify | Simple example |
|----|----|----|
| Availability | Whether the feature should keep responding when one part slows down. | If the notification service fails, the main task should still be saved. |
| Recoverability | How the system returns to a safe state after failure. | If payment confirmation fails, mark the order as pending instead of successful. |
| Observability | What the system records so you can understand a failure. | Log the request ID, action, user role, and error type. |
| Predictability | How the system behaves consistently under known failure conditions. | Invalid input always returns the same validation response format. |
| User clarity | What the user sees when something goes wrong. | Show a helpful message without exposing stack traces or secrets. |

## 22.2 Designing for Failure

Designing for failure means you assume that some part of the system will eventually fail. This does not make your design negative. It makes your design realistic.

Before implementation, ask a simple question for each important feature: “What can go wrong here, and what should the system do next?”

<table class="class_sHV">
<tbody class="class-0">
<tr>
<td class="class_sC4S">Spec Rule<br />
Do not describe reliability as a general wish. Write it as a specific rule: “If X fails, the system must do Y, record Z, and show message M.”</td>
</tr>
</tbody>
</table>

| Failure source | Question to ask | Example recovery rule |
|----|----|----|
| User input | What if the user enters missing, invalid, or unexpected data? | Reject the request with field-level validation messages. |
| Database | What if the database write fails or takes too long? | Do not show success. Return a retry-safe error and log the failure. |
| Network | What if the request times out? | Use a timeout rule and allow the user to try again safely. |
| External service | What if a third-party API is unavailable? | Queue the action for later or mark it as pending. |
| Background job | What if the job fails after the user has left the page? | Store job status, retry if safe, and expose the final result. |

## 22.3 Error States and Recovery Paths

An error state is a named situation where the system cannot continue normally. A recovery path is the rule that explains how the system should respond.

Do not let an AI agent invent recovery behavior while it is coding. Give it a small map of the expected failure states first.

![A black-and-white diagram showing detect, classify, recover, inform, and record steps.](assets/image_rsrcR25.jpg)

Figure 22.2: Every important error state should have a recovery path.

| Error state | Recovery path | What to test |
|----|----|----|
| Invalid login input | Reject the request and show clear field-level feedback. | Submitting an empty password returns a validation error. |
| Wrong credentials | Return a safe message without revealing which field was wrong. | Incorrect email or password produces the same message. |
| Database timeout | Stop the request, log the timeout, and ask the user to try again. | A simulated timeout does not show successful login. |
| Expired session | Redirect the user to login and preserve the next safe destination. | A protected route redirects instead of crashing. |

## 22.4 Logging Requirements

Logging is how your software tells you what happened. Without logs, debugging becomes guesswork. With poor logs, you may have data but still not understand the failure.

A good reliability specification tells the AI agent what to log, when to log it, and what must never be logged. This is especially important for security because logs should not expose passwords, tokens, private keys, or sensitive personal data.

| Log requirement | Good practice |
|----|----|
| Event name | Use a clear name such as AUTH_LOGIN_FAILED or JOB_RETRY_SCHEDULED. |
| Severity | Use levels such as info, warning, error, or critical consistently. |
| Request or correlation ID | Attach a request ID so related events can be traced together. |
| Safe context | Log user ID, role, and action when useful, but avoid secrets and raw credentials. |
| Failure reason | Record the error type or safe error code, not a full sensitive dump. |
| Outcome | Record whether the system recovered, retried, queued, or stopped safely. |

<table class="class_sCA7">
<tbody class="class-0">
<tr>
<td id="page_342" class="class_sC4S">Prompt Box: Ask AI for Logging Rules<br />
Using the reliability requirements below, propose safe logging rules for this feature. Include event names, severity levels, useful context fields, and fields that must never be logged. Do not write implementation code yet.</td>
</tr>
</tbody>
</table>

## 22.5 Retry Logic and Timeouts

A retry means the system tries an operation again after it fails. A timeout means the system stops waiting after a defined period. Both are useful, but both can cause problems when they are not specified.

If an AI agent adds retries without rules, it may retry unsafe operations, create duplicate records, or hide real problems. Your specification should explain which operations are safe to retry and which operations must stop immediately.

| Decision | Beginner-friendly rule |
|----|----|
| Timeout | Set a maximum wait time so the system does not hang forever. |
| Retry count | Limit retries. Do not retry endlessly. |
| Retry delay | Wait briefly before retrying instead of hammering the same service. |
| Idempotency | Only retry operations that will not create duplicate harmful effects. |
| Stop condition | Define when the system should give up and report a controlled failure. |

<table class="class_sCBT">
<tbody class="class-0">
<tr>
<td class="class_sCBN">Reliability Rule Example: External Email Service<br />
- Timeout: stop waiting after 5 seconds.<br />
- Retry: retry up to 2 times for temporary network errors.<br />
- Do not retry: invalid email address or rejected permission.<br />
- If retries fail: mark the email as pending_review.<br />
- Log: EMAIL_SEND_FAILED with request_id, user_id, and safe error_code.<br />
- User message: "Your action was saved, but the email could not be sent yet."</td>
</tr>
</tbody>
</table>

## 22.6 Background Jobs and Queues

A background job is work that happens outside the immediate user request. A queue is the place where that work waits until a worker process handles it.

Background jobs are useful for slow or unreliable work such as sending emails, processing uploads, generating reports, syncing records, and calling third-party services. They make the user experience smoother, but they also require reliability rules.

![A black-and-white diagram showing request, job queue, worker process, success, retry, dead letter, status, and logs.](assets/image_rsrcR26.jpg)

Figure 22.3: A background job needs status, retries, failure handling, and logs.

| Queue requirement | What you define |
|----|----|
| Job name | What work the job performs. |
| Trigger | What event creates the job. |
| Input data | The minimum safe data the job needs. |
| Retry rule | When and how the job should retry. |
| Failure state | What status is stored if the job cannot complete. |
| User visibility | Whether the user can see pending, failed, or completed status. |

## 22.7 User-Friendly Error Messages

A user-friendly error message explains what happened in plain language and tells the user what they can do next. It should not expose internal technical details.

This is another area where specs are important. If you do not specify user-facing error behavior, an AI agent may return raw exception text, confusing messages, or inconsistent responses.

| Weak message | Better message | Why it is better |
|----|----|----|
| DatabaseError: connection refused | We could not save your changes right now. Please try again. | It is understandable and does not reveal internals. |
| Invalid request | Please enter a project name before saving. | It tells the user exactly what to fix. |
| Unauthorized | You do not have permission to edit this project. | It explains the problem without exposing security details. |
| Job failed | Your report could not be generated. You can try again or contact support. | It gives a next action. |

## 22.8 Reliability Specification Template

A reliability specification gives your AI agent the rules it needs before implementation. You can place this template inside your specifications folder or include it directly under a feature specification.

<table class="class_s92X">
<tbody class="class-0">
<tr>
<td class="class_sCBN"><p>Reliability Specification Template<br />
</p>
<p>Feature Name:<br />
Requirement ID:<br />
Normal Behavior:<br />
Important Failure States:<br />
- Failure State 1:<br />
  - Trigger:<br />
  - Recovery Path:<br />
  - User Message:<br />
  - Log Event:<br />
  - Test Case:<br />
- Failure State 2:<br />
  - Trigger:<br />
  - Recovery Path:<br />
  - User Message:<br />
  - Log Event:<br />
  - Test Case:<br />
Timeout Rules:<br />
Retry Rules:<br />
Background Job Rules:<br />
Queue Failure Rules:<br />
Data Safety Rules:<br />
Monitoring or Alerting Notes:<br />
Definition of Done:<br />
- All expected failure states are handled.<br />
- Logs are safe and useful.<br />
- User-facing errors are clear.<br />
- Tests cover normal behavior and failure behavior.</p></td>
</tr>
</tbody>
</table>

## Practical Example: Reliability Spec for Report Generation

Imagine your SaaS application lets a user generate a project report. The normal behavior is simple: the user clicks Generate Report, the system creates a background job, and the report becomes available when the job completes.

The reliability behavior is where the feature becomes production-ready. The system must handle slow processing, job failure, missing data, and user visibility.

| Spec item | Example |
|----|----|
| Normal behavior | When a user requests a report, the system creates a background job and shows Pending. |
| Timeout rule | If report generation takes longer than 60 seconds, keep the job pending and continue in the background. |
| Retry rule | Retry up to 2 times if the failure is temporary. |
| Failure state | If all retries fail, mark the report as Failed and allow the user to try again. |
| Log event | REPORT_GENERATION_FAILED with request_id, project_id, user_id, and safe error_code. |
| User message | Your report could not be generated. Please try again. |
| Test case | Simulate a worker failure and confirm the report status changes to Failed. |

<table class="class_sCA7">
<tbody class="class-0">
<tr>
<td class="class_sC4S">AI Agent Instruction<br />
Implement the report generation reliability behavior exactly as specified. Do not invent additional failure states. Add tests for pending, completed, failed, retry, and user-visible status behavior before changing production code.</td>
</tr>
</tbody>
</table>

## Reliability Review Checklist

| Check                                                  | Yes/No |
|--------------------------------------------------------|--------|
| Each important feature has known failure states.       |        |
| Each failure state has a recovery path.                |        |
| Timeouts are defined for slow operations.              |        |
| Retry rules are limited and safe.                      |        |
| Background jobs have status and failure handling.      |        |
| Logs are useful and do not expose secrets.             |        |
| User-facing error messages are clear and safe.         |        |
| Tests cover both normal behavior and failure behavior. |        |

## Review Questions

1.  Why is reliable software not the same as software that never fails?
2.  What is the difference between an error state and a recovery path?
3.  Why can uncontrolled retry logic create new problems?
4.  What should you avoid placing in logs?
5.  Why should user-facing error messages be specified before implementation?

## Practical Exercises

| Exercise | What to do |
|----|----|
| Exercise 1 | Choose one feature from your current project and list three possible failure states. |
| Exercise 2 | Write a recovery path, log event, and user message for each failure state. |
| Exercise 3 | Use the reliability specification template to write a complete reliability spec for a file-upload feature. |
| Exercise 4 | Ask an AI agent to review your reliability spec and identify missing failure states before you ask it to write code. |

## In Summary

Reliability is not something you add after coding. You design it by defining what should happen when normal behavior breaks.

In this chapter, you learned how to specify failure states, recovery paths, logging rules, retry behavior, timeouts, queues, and user-friendly error messages. You also created a reusable reliability specification template that can guide AI coding agents before implementation begins.

In the next chapter, you will continue building production discipline by planning deployment and DevOps workflows. You will learn how to prepare an AI-built application for environments, configuration, CI/CD, containers, migrations, rollback, and release checks.

# Chapter 23

Deployment Planning and DevOps Workflows

A software feature is not finished when the code works on your machine. It is finished when it can be released safely, configured correctly, monitored after launch, and rolled back if something goes wrong. This chapter shows you how to plan deployment before you ask an AI agent to produce production-ready code.

<table class="class_s2X8">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>In the previous chapter, you learned how reliability and error handling protect software from expected failure. In this chapter, you turn that thinking into a release workflow. You will plan environments, configuration, CI/CD, containers, database migrations, rollback, and deployment checks before implementation reaches production.</p>
<p>The goal is simple: you should never let an AI agent build code that has no clear path to release.</p></th>
</tr>
</thead>
&#10;</table>

## Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters |
|----|----|
| Plan deployment before implementation begins. | Your AI agent can build toward real release constraints instead of only local execution. |
| Define environments, configuration, and release gates. | You reduce surprises when moving from development to production. |
| Describe CI/CD without depending on an external repository. | You can understand the workflow as a repeatable engineering process. |
| Prepare Docker, database migration, and rollback plans. | You make releases safer and easier to recover from. |
| Use a deployment checklist for AI-built applications. | You turn deployment into a controlled quality gate. |

## 23.1 Why Deployment Must Be Planned Early

Deployment planning should not wait until the end of a project. If you wait until the code is already written, you may discover that the application depends on hard-coded settings, manual database changes, missing environment variables, or assumptions that only work on one machine.

In spec-driven AI engineering, deployment planning starts before code generation because deployment affects design. A feature may need configuration values, health checks, startup scripts, database migrations, background workers, or logging rules. If those needs are not written down, an AI agent may ignore them.

<table class="class_sCP9">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>Practical Rule</p>
<p>Do not ask an AI agent to “make this production ready” after the code is already messy. Instead, give the agent deployment requirements before implementation begins.</p></th>
</tr>
</thead>
&#10;</table>

![Diagram showing release goal, environment plan, configuration, build and test, deployment, verification, monitoring, and rollback.](assets/image_rsrcR27.jpg)

Figure 23.1: Deployment planning gives you a controlled release loop instead of a risky final step.

A deployment plan answers five beginner-friendly questions:

- Where will the application run?
- What configuration does it need?
- How will it be built and tested before release?
- How will you know the deployment succeeded?
- How will you recover if it fails?

## 23.2 Environment Setup

An environment is a place where your application runs under a specific purpose. You can keep this simple. You do not need a complex cloud platform to understand the idea. You only need to separate “where you build” from “where you verify” and “where users depend on the result.”

![Diagram showing local, test, staging, and production environments with gates between them.](assets/image_rsrcR28.jpg)

Figure 23.2: A release should move through environments only after passing clear gates.

For most beginner projects, you can start with three environments:

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sCR1-1">Environment</th>
<th class="class_sCR1-2">Purpose</th>
<th class="class_sCR1-3">Typical Data</th>
<th class="class_sCR1-0">Release Rule</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sCRG-4">Local</td>
<td class="class_sCRG-5">You build and run the app while developing.</td>
<td class="class_sCRG-6">Small fake data</td>
<td class="class_sCRG-0">Fast changes are allowed.</td>
</tr>
<tr>
<td class="class_sCRG-4">Test</td>
<td class="class_sCRG-5">You run automated checks and verify expected behavior.</td>
<td class="class_sCRG-6">Controlled sample data</td>
<td class="class_sCRG-0">Only tested changes move forward.</td>
</tr>
<tr>
<td class="class_sCRG-4">Production</td>
<td class="class_sCRG-5">Real users depend on this environment.</td>
<td class="class_sCRG-6">Real user data</td>
<td class="class_sCRG-0">Only reviewed, deployable changes enter.</td>
</tr>
<tr>
<td colspan="4" class="class_sCSJ"><p>Beginner Translation</p>
<p>An environment is not just a server. It is a promise about how carefully code should be handled in that place. Local can be flexible. Production must be controlled.</p></td>
</tr>
</tbody>
</table>

## 23.3 Configuration Management

Configuration means the values that change between environments without changing the code. Examples include database connection strings, API URLs, feature flags, log levels, upload limits, and email provider settings.

Good configuration management prevents a common AI-generated-code mistake: placing environment-specific values directly inside source files. When values are hard-coded, you cannot safely move the same application between local, test, and production.

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Self-contained example: environment variable template</p>
<p># .env.example</p>
<p>APP_ENV=local</p>
<p>APP_PORT=3000</p>
<p>DATABASE_URL=replace_with_environment_database_url</p>
<p>JWT_SECRET=replace_with_secure_secret</p>
<p>LOG_LEVEL=info</p>
<p>FEATURE_REPORT_EXPORT=false</p></th>
</tr>
</thead>
&#10;</table>

A configuration specification should define each value before implementation. Use a small table like this:

| Config Key | Purpose | Example Value | Security Note |
|----|----|----|----|
| APP_ENV | Identifies the current environment. | local/test/production | Not secret. |
| DATABASE_URL | Connects the app to its database. | database connection string | Secret in production. |
| JWT_SECRET | Signs authentication tokens. | long random value | Must never be printed in logs. |
| LOG_LEVEL | Controls logging detail. | info/warn/error | Avoid debug in production. |

## 23.4 CI/CD Pipeline Planning

CI/CD means continuous integration and continuous delivery. In simple terms, it is a repeatable path that checks your code before release. You can use hosted tools for this, but the concept does not depend on any one platform. The book keeps it self-contained by focusing on the workflow, not on a required external service.

A useful pipeline for an AI-built project should answer: what must pass before the code is allowed to move forward?

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sCR1-4">Pipeline Stage</th>
<th class="class_sCR1-5">Question It Answers</th>
<th class="class_sCR1-0">Example Command</th>
<th class="class_sCR1-6">Gate</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sCRG-1">Install</td>
<td class="class_sCRG-2">Can the project dependencies be installed?</td>
<td class="class_sCRG-0">npm install</td>
<td class="class_sCRG-3">No missing dependencies.</td>
</tr>
<tr>
<td class="class_sCRG-1">Lint</td>
<td class="class_sCRG-2">Does the code follow basic rules?</td>
<td class="class_sCRG-0">npm run lint</td>
<td class="class_sCRG-3">No blocking style or syntax errors.</td>
</tr>
<tr>
<td class="class_sCRG-1">Test</td>
<td class="class_sCRG-2">Does expected behavior still work?</td>
<td class="class_sCRG-0">npm test</td>
<td class="class_sCRG-3">All required tests pass.</td>
</tr>
<tr>
<td class="class_sCRG-1">Build</td>
<td class="class_sCRG-2">Can the app be packaged for release?</td>
<td class="class_sCRG-0">npm run build</td>
<td class="class_sCRG-3">Build completes without errors.</td>
</tr>
<tr>
<td class="class_sCRG-1">Smoke Test</td>
<td class="class_sCRG-2">Does the app start and respond?</td>
<td class="class_sCRG-0">npm run smoke</td>
<td class="class_sCRG-3">Basic endpoint or page works.</td>
</tr>
<tr>
<td colspan="4" class="class_sCSJ"><p>Prompt Box: Ask the Agent for a Pipeline Plan</p>
<p>Use this prompt after you have requirements, technical specs, and a test plan:</p>
<p>“Using the requirements, technical specification, and test plan below, create a simple deployment pipeline. Include install, lint, test, build, smoke test, deployment verification, and rollback readiness. Do not assume any external repository. Keep the steps executable from the project folder.”</p></td>
</tr>
</tbody>
</table>

## 23.5 Docker and Containerization

A container packages an application with the runtime instructions it needs to run consistently. Docker is a common container tool. You do not need to become a DevOps expert to understand the value: a container reduces the gap between “it works here” and “it works there.”

In a spec-driven workflow, you should tell the AI agent what the container must do. Do not only ask for “a Dockerfile.” Describe the runtime, port, build command, startup command, environment variables, and health check expectations.

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Self-contained example: basic Dockerfile</p>
<p># Example Dockerfile for a simple Node.js web app</p>
<p>FROM node:20-alpine</p>
<p>WORKDIR /app</p>
<p>COPY package*.json ./</p>
<p>RUN npm install --omit=dev</p>
<p>COPY . .</p>
<p>RUN npm run build</p>
<p>EXPOSE 3000</p>
<p>CMD ["npm", "start"]</p></th>
</tr>
</thead>
&#10;</table>

This example is intentionally simple. In a real project, your final container design should match your application type, security requirements, and deployment environment. The important lesson is that container behavior should be specified before the agent writes release files.

## 23.6 Database Migration Planning

A database migration is a controlled change to your database structure. For example, adding a table, renaming a column, creating an index, or adding a required field. Migrations are risky because the code and the database must change in the correct order.

AI-generated code may create models or queries but forget the release path. Your job is to require migration planning in the specification.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sCY9-0">Migration Question</th>
<th class="class_sCY9-1">Why It Matters</th>
<th class="class_sCY9-2">Spec Example</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sCYN-0">Is the migration reversible?</td>
<td class="class_sCYN-1">Rollback is harder if the schema cannot return to a previous state.</td>
<td class="class_sCYN-2">Provide an up and down migration.</td>
</tr>
<tr>
<td class="class_sCYN-0">Will existing data break?</td>
<td class="class_sCYN-1">Old rows may not fit new rules.</td>
<td class="class_sCYN-2">Backfill missing values before making the field required.</td>
</tr>
<tr>
<td class="class_sCYN-0">Can code and database deploy safely?</td>
<td class="class_sCYN-1">A code change may expect a column that does not exist yet.</td>
<td class="class_sCYN-2">Deploy schema change before code that depends on it.</td>
</tr>
<tr>
<td class="class_sCYN-0">Is downtime required?</td>
<td class="class_sCYN-1">Some changes lock tables or interrupt users.</td>
<td class="class_sCYN-2">Use a staged migration for large tables.</td>
</tr>
<tr>
<td colspan="3" class="class_sCZR"><p>Deployment Caution</p>
<p>Never treat database changes as ordinary code changes. A broken file can be fixed and redeployed. A careless database change can damage production data. Your spec should force the agent to plan migrations carefully.</p></td>
</tr>
</tbody>
</table>

## 23.7 Rollback Strategy

Rollback means returning to a previous safe version after a release causes problems. A rollback strategy should exist before deployment begins. If you only start thinking about rollback after users are affected, you are already late.

![Diagram showing release deployed, health checks, error threshold decision, monitoring, and rollback.](assets/image_rsrcR29.jpg)

Figure 23.3: A rollback decision should be based on clear health checks and error limits.

A basic rollback strategy should include:

- the last known stable version,
- the command or manual step for restoring it,
- the database rollback rule,
- the health checks that trigger rollback,
- the person or role responsible for approving rollback, and
- the communication message if users are affected.

## 23.8 Deployment Checklist

A checklist turns deployment from a stressful memory test into a repeatable engineering process. You can use the following checklist directly inside your own projects.

| Check | Question | Status |
|----|----|----|
| Requirements | Do released features match approved requirements? | Not started / Ready / Blocked |
| Tests | Do unit, integration, and key end-to-end tests pass? | Not started / Ready / Blocked |
| Configuration | Are required environment variables documented? | Not started / Ready / Blocked |
| Secrets | Are secrets stored outside source code? | Not started / Ready / Blocked |
| Build | Does the production build complete successfully? | Not started / Ready / Blocked |
| Migration | Are database changes planned and reversible where possible? | Not started / Ready / Blocked |
| Monitoring | Are logs and error checks available after deployment? | Not started / Ready / Blocked |
| Rollback | Is the rollback path clear before release? | Not started / Ready / Blocked |

## 23.9 Practical Example: Preparing an AI-Built App for Deployment

Imagine you have used the spec-driven process to build a small task management app. The app allows users to register, log in, create projects, add tasks, and mark tasks as complete. Before deployment, you prepare a release plan instead of asking the AI agent to guess the final steps.

## Step 1: Define the Release Goal

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Release goal example</p>
<p>Release Goal</p>
<p>Deploy version 1.0 of ProjectBoard so authenticated users can create projects,</p>
<p>create tasks under projects, and update task status from todo to done.</p>
<p>Release must include:</p>
<p>- login and registration</p>
<p>- project CRUD</p>
<p>- task CRUD</p>
<p>- basic dashboard page</p>
<p>- production configuration template</p>
<p>- smoke test for /health</p></th>
</tr>
</thead>
&#10;</table>

## Step 2: Define Environment Configuration

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Configuration example</p>
<p>Required configuration</p>
<p>APP_ENV=production</p>
<p>DATABASE_URL=&lt;production database URL&gt;</p>
<p>JWT_SECRET=&lt;secure random value&gt;</p>
<p>LOG_LEVEL=info</p>
<p>APP_BASE_URL=&lt;production application URL&gt;</p></th>
</tr>
</thead>
&#10;</table>

## Step 3: Define the Deployment Pipeline

1.  Install dependencies.
2.  Run linting and static checks.
3.  Run unit and integration tests.
4.  Build the production application.
5.  Apply database migrations.
6.  Start the application.
7.  Run a smoke test against the health endpoint.
8.  Monitor logs for the first release window.

## Step 4: Give the AI Agent a Controlled Deployment Task

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Agent task prompt</p>
<p>Task for AI Agent</p>
<p>Using the approved technical specification and deployment checklist,</p>
<p>create the deployment support files for ProjectBoard.</p>
<p>You must produce:</p>
<p>1. A production environment variable template.</p>
<p>2. A simple Dockerfile.</p>
<p>3. A smoke test script for /health.</p>
<p>4. A deployment checklist in markdown.</p>
<p>5. A rollback note explaining how to return to the previous stable version.</p>
<p>Do not change application behavior unless a required deployment file exposes a missing requirement.</p></th>
</tr>
</thead>
&#10;</table>

## Step 5: Review Before Release

Before release, you check that the agent did not introduce hidden behavior changes. You compare the generated files against your requirements, technical specification, test plan, and security rules. If anything is missing, you update the deployment task rather than letting the agent improvise.

<table class="class_s2X8">
<thead class="class-0">
<tr>
<th class="class_s8BH-0"><p>What This Example Teaches</p>
<p>Deployment is not a final button press. It is a chain of decisions. When you write those decisions down, your AI agent can help you prepare the release without inventing unsafe shortcuts.</p></th>
</tr>
</thead>
&#10;</table>

### Deployment Planning Template

Use this template whenever you prepare an AI-built application for release.

<table class="class_s8RC">
<thead class="class-0">
<tr>
<th class="class_sCT3"><p>Reusable template</p>
<p>Deployment Planning Template</p>
<p>1. Release name:</p>
<p>2. Release goal:</p>
<p>3. Approved requirements included:</p>
<p>4. Environments:</p>
<p>- Local:</p>
<p>- Test:</p>
<p>- Production:</p>
<p>5. Required configuration values:</p>
<p>6. Secrets that must not appear in code:</p>
<p>7. Build command:</p>
<p>8. Test command:</p>
<p>9. Database migration plan:</p>
<p>10. Deployment steps:</p>
<p>11. Smoke test:</p>
<p>12. Monitoring checks:</p>
<p>13. Rollback steps:</p>
<p>14. Final approval checklist:</p></th>
</tr>
</thead>
&#10;</table>

### Key Takeaways

- Deployment planning should begin before code generation, not after implementation.
- Configuration should change between environments without changing source code.
- CI/CD is a repeatable quality workflow, even when you are not using a hosted platform.
- Containers help make runtime behavior more consistent across environments.
- Database migrations need special planning because they can affect production data.
- Rollback planning is part of responsible deployment, not a sign of failure.

### Review Questions

1.  Why should deployment be planned before implementation begins?
2.  What is the difference between local, test, and production environments?
3.  Why should configuration values not be hard-coded into source files?
4.  What does a CI/CD pipeline check before deployment?
5.  Why are database migrations more risky than ordinary code changes?
6.  What information should a rollback plan contain?

### Practical Exercises

1.  Write a deployment checklist for a small notes application with login and note creation.
2.  Create a configuration table with at least six environment variables for a SaaS app.
3.  Write a prompt that asks an AI agent to create deployment support files without changing business logic.
4.  Design a rollback plan for a release that introduces a new database column.
5.  Rewrite a vague deployment request into a clear deployment task with acceptance criteria.

### In Summary

In this chapter, you learned how to move from working software to deployable software. You saw why deployment planning must happen early, how environments control release risk, how configuration keeps code portable, and how CI/CD, Docker, migrations, and rollback planning create a safer path to production.

The most important lesson is that deployment is part of the specification. When you describe how the software should be built, configured, released, verified, and recovered, you give your AI agent the structure it needs to help you build production-ready software instead of local-only code.

# Chapter 24

# Monitoring, Maintenance, and Spec Drift

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

<table class="class_sD6X">
<tbody class="class-0">
<tr>
<td class="class_sD6T"><p>Chapter Bridge: Continuity from Chapter 23</p>
<p>In Chapter 23, you prepared an AI-built application for deployment. In this chapter, you learn what happens after release. You will define monitoring requirements, read production signals, update specifications after real-world feedback, and prevent the system from drifting away from the documented design.</p></td>
</tr>
</tbody>
</table>

Production is not the finish line. It is the point where your software begins meeting real users, real traffic, real errors, and real maintenance pressure. If you stop updating your specifications after deployment, your documentation becomes outdated, your AI agent receives stale instructions, and future changes become risky.

This chapter shows you how to treat production as a feedback system. You will plan what to monitor, what to log, how to track errors, how to measure performance, how to collect user feedback, and how to keep your specifications aligned with the system you are actually running.

| By the end of this chapter, you will be able to: | Why it matters |
|----|----|
| Define monitoring requirements before production issues occur. | You can detect problems earlier instead of waiting for users to complain. |
| Plan logs, metrics, error tracking, and performance checks. | You give yourself the evidence needed to debug and improve the system. |
| Use user feedback to improve both product behavior and specifications. | You avoid treating production learning as informal memory. |
| Update specs after release without losing control. | You keep future AI-assisted work grounded in current truth. |
| Identify and prevent spec drift. | You reduce confusion between what the system does and what the documentation says. |

![Figure 24.1: A production feedback loop keeps the system, specs, tasks, and releases aligned.](assets/image_rsrcR2A.jpg)

Figure 24.1: A production feedback loop keeps the system, specs, tasks, and releases aligned.

## 24.1 Why Production Is Not the End

When you deploy an application, you are not done engineering it. You have only moved the system from a controlled build environment into a real operating environment. Users will enter unexpected data. Networks will fail. Background jobs may slow down. External services may become unavailable. Requirements that looked clear during planning may need adjustment after real use.

In spec-driven AI engineering, production teaches you what your earlier documents missed. The important discipline is to capture those lessons in the specification, not only in quick fixes. A code fix without a spec update solves today's bug but creates tomorrow's confusion.

<table class="class_sD6X">
<tbody class="class-0">
<tr>
<td class="class_sD6T"><p>Principle: The production rule</p>
<p>Every meaningful production lesson should answer one question: does the spec still describe the system you need to maintain?</p></td>
</tr>
</tbody>
</table>

## 24.2 Monitoring Requirements

Monitoring requirements describe what you must observe after release. You are not trying to watch everything. You are choosing the signals that tell you whether the system is healthy, useful, secure, and aligned with its requirements.

A beginner mistake is to add monitoring only after a failure. A better approach is to define monitoring in the spec before deployment. Start with the features that matter most: login, payments, dashboards, file uploads, background jobs, API calls, and anything connected to user trust.

| Area to monitor | Question you are trying to answer | Example signal |
|----|----|----|
| Availability | Can users reach the system? | Uptime checks, failed requests, unavailable endpoints |
| Correctness | Is the system producing the expected result? | Failed workflows, invalid outputs, failed test probes |
| Performance | Is the system fast enough? | Response time, page load time, queue delay |
| Errors | What is breaking and how often? | Exception count, error rate, repeated stack traces |
| Usage | Are users using the feature as intended? | Feature usage, drop-off points, completion rate |
| Security | Are suspicious actions happening? | Repeated failed logins, permission failures, unusual access patterns |

<table class="class_sDB9">
<tbody class="class-0">
<tr>
<td class="class_sD6T"><p>Prompt Box: Prompt: create monitoring requirements from a feature spec</p>
<p>Use this prompt inside the book workflow when you want an AI assistant to help you plan production signals:<br />
</p>
<p>You are reviewing the feature specification below. Create monitoring requirements for this feature. Include availability, correctness, performance, error tracking, security, and user-facing impact. Do not invent features outside the specification. Return the result as a table with Signal, Reason, Trigger, and Response.</p></td>
</tr>
</tbody>
</table>

## 24.3 Logging and Observability

Logging records what happened inside the system. Observability is broader: it helps you understand why the system behaved the way it did. For a beginner, the simple difference is this: logs are the messages, while observability is the ability to use those messages with metrics, traces, and alerts to understand the system.

Your logs should be useful but not noisy. A useful log tells you what happened, where it happened, and which request or user action caused it. A noisy log repeats low-value information until important signals become hard to find.

![Figure 24.2: Production decisions should combine logs, metrics, error reports, performance data, feedback, and spec changes.](assets/image_rsrcR2B.jpg)

Figure 24.2: Production decisions should combine logs, metrics, error reports, performance data, feedback, and spec changes.

| Log type | Use it when | What to include |
|----|----|----|
| Info log | A normal important event occurs. | Operation name, request ID, status, relevant object ID |
| Warning log | Something unusual happens but the system recovers. | Condition, recovery action, affected workflow |
| Error log | A workflow fails or produces an unexpected result. | Error message, stack trace, request ID, user-safe context |
| Audit log | A sensitive action occurs. | Actor, action, target, time, permission result |
| Performance log | A task or request is slow. | Duration, endpoint, query or job type, threshold exceeded |

<table class="class_sDB9">
<tbody class="class-0">
<tr>
<td class="class_sDDC"># Example: structured log entry for a failed report export<br />
{<br />
  "level": "error",<br />
  "event": "report_export_failed",<br />
  "request_id": "REQ-20491",<br />
  "user_id": "USER-118",<br />
  "project_id": "PROJ-42",<br />
  "reason": "database_timeout",<br />
  "duration_ms": 12000,<br />
  "recovery_action": "user_can_retry"<br />
}<br />
 </td>
</tr>
</tbody>
</table>

## 24.4 Error Tracking

Error tracking helps you group failures so you can see patterns instead of treating every error as a separate surprise. If ten users hit the same broken workflow, you do not want ten disconnected reports. You want one grouped issue with enough evidence to diagnose the root cause.

A good error tracking specification defines what counts as an error, what information should be captured, who should review it, and when the issue becomes urgent.

| Error condition | Capture | Severity guide | Response |
|----|----|----|----|
| User cannot log in with valid credentials. | Request ID, user ID, auth step, error class | High | Investigate immediately; protect account access. |
| Report export fails after timeout. | Project ID, job ID, duration, timeout value | Medium | Check queue, database, and retry logic. |
| Unauthorized user reaches restricted endpoint. | Actor, endpoint, permission result | Critical | Review authorization rule and security logs. |
| External API call fails repeatedly. | Provider, status code, retry count | Medium | Apply fallback or degrade gracefully. |

## 24.5 Performance Monitoring

Performance monitoring tells you whether the system is fast enough for the people using it. A feature can be technically correct but still frustrating if it takes too long. You should define performance expectations in plain terms before you ask an AI agent to optimize anything.

Do not begin with random optimization. Begin with a specific performance question: which user action is slow, how slow is it, what is the target, and what part of the system is likely responsible?

| Workflow | Metric | Target | Action if exceeded |
|----|----|----|----|
| Login | Response time | Under 2 seconds for normal traffic | Check auth service, database lookup, and token creation. |
| Dashboard load | Initial page data load | Under 3 seconds for standard projects | Review query design, caching, and API payload size. |
| Report export | Job completion time | Under 60 seconds for normal reports | Move work to background job or improve query plan. |
| API list endpoint | Average response time | Under 500 ms for paginated lists | Add pagination, indexes, or filtering rules. |

## 24.6 User Feedback Loops

Monitoring tells you what the system is doing. User feedback tells you how the system feels and where it fails to meet real expectations. You need both. A system can have no errors and still be confusing. A dashboard can load quickly and still show the wrong information for a user's decision.

Treat feedback as engineering input, not casual opinion. When a user reports confusion, map that feedback to a requirement, a user flow, a design decision, or a missing acceptance criterion. This keeps improvement work disciplined.

| Feedback type | Example | Spec action |
|----|----|----|
| Confusion | I do not know which button saves my changes. | Update user flow and UI requirement. |
| Missing behavior | I need to export only completed tasks. | Add or reject new requirement explicitly. |
| Wrong expectation | I expected project members to see shared reports. | Clarify role permissions and access rules. |
| Performance complaint | The dashboard is slow every morning. | Add performance requirement and monitoring signal. |

## 24.7 Updating Specs After Release

A specification is not a one-time document. It is a living source of truth. After release, you update the spec when the system behavior changes, when a requirement is corrected, when a decision is revised, or when production teaches you something important.

You should not update specs randomly. Use a simple change record so future you can understand why the document changed. A small change record protects you from silent drift.

| Spec update field | What to write |
|----|----|
| Change date | When the spec was updated. |
| Reason | Bug fix, user feedback, performance issue, security finding, or product decision. |
| Affected requirement | The requirement ID or section that changed. |
| Affected tests | Which tests need to be added or changed. |
| Affected code area | The module, endpoint, page, job, or service connected to the change. |
| Review status | Draft, reviewed, approved, implemented, or released. |

<table class="class_sDB9">
<tbody class="class-0">
<tr>
<td class="class_sD6T"><p>Prompt Box: Prompt: update the spec after production feedback</p>
<p>You are helping me update a software specification after production feedback. Use the current requirement, the observed production behavior, and the proposed change. Return: updated requirement text, affected acceptance criteria, affected tests, affected code areas, and a short change note. Do not add unrelated features.</p></td>
</tr>
</tbody>
</table>

## 24.8 Preventing Spec Drift

Spec drift happens when the system and the specification stop matching. Sometimes the code changes but the spec stays old. Sometimes the spec changes but the code never catches up. Sometimes an AI agent makes a working change that solves one issue while quietly breaking the documented design.

You prevent drift by checking alignment regularly. The goal is not paperwork. The goal is to make sure your next change, your next prompt, and your next AI-assisted task are based on current truth.

![Figure 24.3: A spec drift loop helps you decide whether to update the spec, fix the code, or do both.](assets/image_rsrcR2C.jpg)

Figure 24.3: A spec drift loop helps you decide whether to update the spec, fix the code, or do both.

| Drift signal | What it may mean | What you should do |
|----|----|----|
| Code behavior does not match acceptance criteria. | The code changed without a matching spec update, or the requirement was wrong. | Compare production behavior with the requirement and choose the correct source of truth. |
| Tests pass but users complain. | The tests may not cover the real user expectation. | Update acceptance criteria and add tests for the missing behavior. |
| AI agent suggests changes outside scope. | The context or task instruction may be too broad. | Narrow the task and restate the boundaries. |
| A bug fix creates a new workflow behavior. | The fix changed product behavior, not just code. | Update the product spec, technical spec, and tests. |

## 24.9 Maintenance Checklist

Use this checklist after each release, after each serious production issue, and before asking an AI agent to make a major change to an existing system. It keeps your production signals, specifications, tests, and code aligned.

| Maintenance check | Done? |
|----|----|
| Key workflows have monitoring requirements. | Yes / No |
| Errors are grouped and reviewed by severity. | Yes / No |
| Logs include request IDs and useful context. | Yes / No |
| Performance targets exist for important workflows. | Yes / No |
| User feedback is mapped to requirements or decisions. | Yes / No |
| Specs are updated after production behavior changes. | Yes / No |
| New or changed behavior has matching tests. | Yes / No |
| AI agent instructions use the current spec, not outdated context. | Yes / No |
| Spec drift review is completed before major changes. | Yes / No |

### Practical Example: Maintaining a Project Dashboard After Release

Imagine you released a project dashboard built through the spec-to-code workflow. In production, users report that the dashboard loads slowly when a project has many tasks. No major error appears, but the experience is poor.

| Step | Your action |
|----|----|
| 1\. Read the signal | Performance logs show the dashboard API takes 7 seconds for large projects. |
| 2\. Compare with the spec | The technical spec says dashboard data should load under 3 seconds. |
| 3\. Identify the likely cause | The API returns all tasks at once instead of paginated or summarized data. |
| 4\. Update the spec | Add a performance requirement and response-size rule for large projects. |
| 5\. Add tests | Create tests for paginated task loading and large project response time. |
| 6\. Ask the AI agent for a narrow fix | Refactor only the dashboard data endpoint and preserve existing authorization rules. |
| 7\. Review and release | Check tests, logs, and dashboard behavior after deployment. |

<table class="class_sDB9">
<tbody class="class-0">
<tr>
<td class="class_sDDC"># Narrow maintenance prompt for the AI agent<br />
Use the current technical specification and performance requirement.<br />
Refactor only the dashboard data endpoint.<br />
Do not change authentication, authorization, or unrelated API responses.<br />
Goal: reduce large-project dashboard load time by returning paginated task data.<br />
Also update or add tests for the new pagination behavior.<br />
 </td>
</tr>
</tbody>
</table>

### Monitoring and Maintenance Specification Template

| Template section | What you should define |
|----|----|
| Feature or workflow | Name the production workflow being monitored. |
| Monitoring signals | List logs, metrics, errors, performance values, and user feedback sources. |
| Health expectations | State what healthy behavior looks like. |
| Alert conditions | State when a signal should trigger attention. |
| Owner or reviewer | Name who reviews the signal or issue. |
| Spec update rule | State when the specification must be updated. |
| Test update rule | State when tests must be added or changed. |
| Release follow-up | State what must be checked after the next deployment. |

### Key Takeaways

- Production is the beginning of real learning, not the end of engineering.
- Monitoring requirements should be defined before serious problems happen.
- Logs, metrics, errors, performance data, and user feedback should lead to controlled maintenance decisions.
- Every meaningful production change should update the relevant specification and tests.
- Spec drift is dangerous because it causes future AI-assisted work to rely on outdated truth.

### Review Questions

1.  Why is deployment not the final step in spec-driven AI engineering?
2.  What is the difference between logging and observability?
3.  Why should performance requirements be written in the specification?
4.  What is spec drift, and why is it dangerous when working with AI agents?
5.  How can user feedback become a formal engineering input?

### Practical Exercises

| Exercise | What to do |
|----|----|
| Exercise 1 | Choose one feature from a previous chapter and write three monitoring requirements for it. |
| Exercise 2 | Write a structured log example for a failed login, failed export, or failed payment workflow. |
| Exercise 3 | Create a small spec update record for a production bug you discovered after release. |
| Exercise 4 | Use the spec drift checklist to compare a requirement, a test case, and a code behavior. |

### In Summary

In this chapter, you learned how to keep software reliable after deployment. You defined monitoring requirements, planned logs and observability, tracked errors, measured performance, collected user feedback, and updated specifications after release. Most importantly, you learned that production should improve your specifications, not replace them with hidden knowledge.

You now have a maintenance loop that keeps requirements, specs, tests, code, and production behavior aligned. In the next part of the book, you will use the full workflow in practical projects so you can see how spec-driven AI engineering works from idea to production-ready implementation.

# Part VI

# Real-World Spec-Driven AI Engineering Projects

# Chapter 25

# Project 1 - Building a Task Management App from Requirements to Tested Code

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_A complete beginner-friendly project that turns intent into requirements, specifications, tests, agent tasks, implementation, review, and a final checked feature set.

This chapter begins the project section of the book. You will now apply the full spec-driven AI engineering lifecycle to a small but realistic task management app. The goal is not to build the largest possible application. The goal is to build a complete, traceable, testable workflow that you can repeat on any future project.

The app will allow a user to register, create projects, create tasks, update task status, and view tasks by project. You will define the engineering intent, turn it into requirements, convert the requirements into technical design, write database and API specifications, plan tests, create an agent task list, and review the implementation before calling the project complete.

| You will produce | Why it matters |
|----|----|
| Engineering intent document | Defines the project purpose before features multiply. |
| Product requirements document | Converts the idea into user goals and acceptance criteria. |
| Technical specification | Tells the AI agent how the system should be structured. |
| Database and API specification | Defines the data boundary and behavior contract. |
| Test plan and agent task list | Turns quality expectations into executable work. |
| Review and final checklist | Prevents the project from becoming unfinished demo code. |

| Learning Objective | Practical Outcome |
|----|----|
| Connect project intent to working code | You can explain why each file, endpoint, and test exists. |
| Write usable project artifacts | You can create a compact PRD, technical spec, database spec, API spec, and test plan. |
| Guide an AI coding agent safely | You can break the project into small tasks with clear boundaries and acceptance checks. |
| Review generated code | You can compare implementation against requirements, design, tests, and reliability expectations. |

![Picture 1](assets/image_rsrcR2D.jpg)

Figure 25.1: The task app project moves through a controlled artifact chain before code is accepted.

## 25.1 Project Overview

The project is a simple task management application for individuals and small teams. It is intentionally small enough to understand but complete enough to show the entire spec-driven workflow. A user can register, sign in, create a project, create tasks inside that project, update task status, and view tasks by project.

<table class="class_sE1X">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Project Rule: Project boundary</p>
<p>This project is not a full enterprise project management platform. It does not include billing, chat, file uploads, calendar sync, or complex team permissions. Those features are intentionally excluded so you can focus on the core lifecycle: requirements -&gt; specifications -&gt; tasks -&gt; tests -&gt; code -&gt; review.</p></td>
</tr>
</tbody>
</table>

| Area | Decision |
|----|----|
| Application type | Small web API with a simple front-end later if needed. |
| Primary users | Individuals and small teams managing projects and tasks. |
| Core entities | User, Project, Task. |
| Core flows | Register, log in, create project, create task, update task status, list tasks. |
| Out of scope | Payments, file uploads, real-time chat, complex analytics, mobile app. |
| Quality priority | Correct behavior, clear validation, useful tests, and safe error handling. |

A beginner mistake is to begin by asking an AI agent to "build a task app". That prompt sounds simple, but it is not an engineering instruction. The agent has no stable definition of users, entities, permissions, data rules, error states, test expectations, or deployment assumptions. In a spec-driven workflow, you first define the shape of the work, then let AI help you implement it.

## 25.2 Engineering Intent Document

The engineering intent document explains why the system exists, who it serves, what outcome it should produce, and what tradeoffs are acceptable. It is shorter than a PRD. It is the project compass.

| Field | Project Answer |
|----|----|
| Problem | Users lose track of small project tasks because tasks are scattered across notes, messages, and memory. |
| Desired outcome | A user can create projects and tasks, update progress, and see what needs attention. |
| Success definition | A user can manage at least one project with several tasks without confusion or data loss. |
| Main constraint | Keep the first version simple, understandable, testable, and secure enough for real use. |
| Engineering principle | Every feature must have a requirement, acceptance criteria, tests, and review notes. |

<table class="class_sE51">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Turn the project idea into engineering intent</p>
<p>You are helping me prepare a spec-driven software project.<br />
Project idea: A task management app for individuals and small teams.<br />
Create a concise engineering intent document with:<br />
- problem statement<br />
- target users<br />
- intended outcome<br />
- success criteria<br />
- non-goals<br />
- engineering constraints<br />
Keep it practical and suitable for a beginner project.</p></td>
</tr>
</tbody>
</table>

<table class="class_sE58">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Guideline: Intent before scope</p>
<p>The intent document protects the project from uncontrolled expansion. When a new feature idea appears, you compare it with the intent. If it does not support the first version, it waits.</p></td>
</tr>
</tbody>
</table>

## 25.3 Product Requirements Document

The PRD turns intent into user-facing behavior. For this project, the PRD should be clear enough for a developer, a tester, and an AI agent to understand the expected product without guessing.

| Requirement ID | Requirement | Acceptance Criteria |
|----|----|----|
| REQ-001 | Users can create an account using name, email, and password. | Given a valid name, email, and password, the system creates a new user and rejects duplicate emails. |
| REQ-002 | Users can log in with email and password. | Given valid credentials, the system returns an authenticated session or token; invalid credentials return a safe error. |
| REQ-003 | Users can create projects. | Given a valid project name, the authenticated user can create a project owned by that user. |
| REQ-004 | Users can create tasks inside a project. | Given a project owned by the user, the user can add a task with title, optional due date, status, and priority. |
| REQ-005 | Users can update task status. | A task status can move between Todo, In Progress, and Done only for tasks the user owns. |
| REQ-006 | Users can list tasks by project. | The project task list returns only tasks belonging to the authenticated user and selected project. |

Notice how each requirement has a stable ID. These IDs will appear again in the technical specification, database design, API specification, test plan, and agent task list. This traceability is what turns a project from a loose conversation into an engineering workflow.

| User Story | Acceptance Notes |
|----|----|
| As a user, I want to create a project so I can group related tasks. | The project name is required; project ownership is tied to the authenticated user. |
| As a user, I want to create a task so I can track work that needs to be done. | Task title is required; default status is Todo; invalid project IDs are rejected. |
| As a user, I want to mark a task as done so I can track progress. | Only allowed statuses are accepted; users cannot update another user's task. |

## 25.4 Technical Specification

The technical specification explains how the system will be built. It does not need to be huge. It needs to remove ambiguity before implementation begins.

| Technical Area | Specification Decision |
|----|----|
| Architecture | Small modular web API with authentication, project service, task service, database layer, and tests. |
| Backend style | REST-style endpoints with JSON request and response bodies. |
| Data storage | Relational database because users, projects, and tasks have clear relationships. |
| Authentication | Password hashing and token-based authenticated requests. |
| Validation | Validate required fields, email format, allowed status values, and ownership rules. |
| Testing | Unit tests for business rules, integration tests for API flows, and error-path tests. |
| Deployment assumption | Single application service plus database; environment variables for configuration. |

<table class="class_sE51">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Create the technical specification from the PRD</p>
<p>Use the following requirements to create a technical specification for a small task management app.<br />
Requirements: REQ-001 to REQ-006 from the PRD.<br />
Include:<br />
- architecture overview<br />
- module responsibilities<br />
- database entities<br />
- API boundary<br />
- validation rules<br />
- authentication approach<br />
- test strategy<br />
- implementation constraints<br />
Do not generate code yet. Produce a design that can guide code generation.</p></td>
</tr>
</tbody>
</table>

<table class="class_sE58">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Professional Rule: No code before design</p>
<p>When you ask for implementation too early, the AI agent fills gaps with assumptions. A technical specification reduces those gaps before the agent creates files, functions, database tables, or endpoints.</p></td>
</tr>
</tbody>
</table>

## 25.5 Database Design

The database design should reflect the product behavior. If users own projects and projects contain tasks, the schema should make those relationships clear. The first version uses three main tables.

![Picture 2](assets/image_rsrcR2E.jpg)

Figure 25.2: The data model and API boundary define how users, projects, and tasks interact safely.

| Table | Fields | Rules |
|----|----|----|
| users | id, name, email, password_hash, created_at | Email must be unique. Passwords are never stored as plain text. |
| projects | id, owner_id, name, description, created_at | owner_id references users.id. A project belongs to one user. |
| tasks | id, project_id, title, description, status, priority, due_date, created_at, updated_at | project_id references projects.id. Status is limited to Todo, In Progress, Done. |

<table class="class_sECV">
<tbody class="class-254">
<tr>
<td class="class_sCT3"><p>Database schema sketch</p>
<p>users</p>
<p>id: primary key</p>
<p>name: required text</p>
<p>email: required unique text</p>
<p>password_hash: required text</p>
<p>created_at: datetime</p>
<p>projects</p>
<p>id: primary key</p>
<p>owner_id: foreign key -&gt; users.id</p>
<p>name: required text</p>
<p>description: optional text</p>
<p>created_at: datetime</p>
<p>tasks</p>
<p>id: primary key</p>
<p>project_id: foreign key -&gt; projects.id</p>
<p>title: required text</p>
<p>description: optional text</p>
<p>status: Todo | In Progress | Done</p>
<p>priority: Low | Medium | High</p>
<p>due_date: optional date</p>
<p>created_at: datetime</p>
<p>updated_at: datetime</p></td>
</tr>
</tbody>
</table>

## 25.6 API Specification

The API specification describes the contract between the client and the server. It tells the AI agent what endpoints to create, what inputs to validate, what responses to return, and which requirements each endpoint supports.

| Endpoint | Method | Purpose | Requirement |
|----|----|----|----|
| /auth/register | POST | Create a new user account. | REQ-001 |
| /auth/login | POST | Authenticate a user and return a session/token. | REQ-002 |
| /projects | POST | Create a project for the authenticated user. | REQ-003 |
| /projects | GET | List projects owned by the authenticated user. | REQ-003 |
| /projects/{project_id}/tasks | POST | Create a task inside a project owned by the user. | REQ-004 |
| /projects/{project_id}/tasks | GET | List tasks inside a selected project. | REQ-006 |
| /tasks/{task_id}/status | PATCH | Update a task status. | REQ-005 |

<table class="class_sECV">
<tbody class="class-0">
<tr>
<td class="class_sCT3"><p>Example API contract: create task</p>
<p>POST /projects/{project_id}/tasks</p>
<p>Authentication: required</p>
<p>Request body:</p>
<p>{</p>
<p>"title": "Prepare project report",</p>
<p>"description": "Write first draft before Friday",</p>
<p>"priority": "High",</p>
<p>"due_date": "2026-07-10"</p>
<p>}</p>
<p>Expected behavior:</p>
<p>- Reject unauthenticated requests.</p>
<p>- Reject if project_id does not belong to the authenticated user.</p>
<p>- Reject empty title.</p>
<p>- Default status to "Todo".</p>
<p>- Return the created task with id, status, and timestamps.</p></td>
</tr>
</tbody>
</table>

<table class="class_sE58">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Guideline: API specs as guardrails</p>
<p>An API specification prevents the AI agent from inventing endpoint names, request formats, response formats, or ownership behavior while coding.</p></td>
</tr>
</tbody>
</table>

## 25.7 Test Plan

The test plan turns acceptance criteria into checks that can catch shallow or incorrect AI-generated implementation. The goal is not only to test happy paths. You also test validation, ownership, and failure behavior.

| Test ID | Requirement | Test Scenario | Expected Result |
|----|----|----|----|
| T-001 | REQ-001 | Register with valid name, email, and password. | User account is created and password is hashed. |
| T-002 | REQ-001 | Register with an email that already exists. | Request is rejected with a safe duplicate-email error. |
| T-003 | REQ-002 | Log in with valid credentials. | Authenticated response is returned. |
| T-004 | REQ-002 | Log in with wrong password. | Request is rejected without revealing whether the email exists. |
| T-005 | REQ-003 | Create a project while authenticated. | Project is created and linked to the current user. |
| T-006 | REQ-004 | Create a task with an empty title. | Request is rejected with validation error. |
| T-007 | REQ-005 | Update task status to Done. | Task status changes to Done. |
| T-008 | REQ-006 | List tasks for another user's project. | Access is rejected or returns no unauthorized data. |

<table class="class_sE51">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Generate tests from acceptance criteria</p>
<p>Generate a test plan for the task management app using these requirements:<br />
REQ-001 through REQ-006.<br />
For each requirement, produce:<br />
- happy path tests<br />
- validation tests<br />
- authorization tests<br />
- error handling tests<br />
- edge cases<br />
Return the result as a table with Test ID, Requirement ID, Scenario, Inputs, Expected Result, and Priority.</p></td>
</tr>
</tbody>
</table>

## 25.8 Agent Task List

The agent task list converts the technical work into small implementation units. Each task should have a clear input artifact, expected output, acceptance checks, and stop condition. This prevents the AI agent from changing too much at once.

| Task ID | Agent Task | Input Artifacts | Acceptance Check |
|----|----|----|----|
| A-001 | Create project structure and configuration loading. | Technical spec, deployment assumptions. | Project runs locally with empty app health check. |
| A-002 | Implement user model and registration flow. | DB spec, REQ-001, tests T-001 to T-002. | Registration tests pass; passwords are hashed. |
| A-003 | Implement login flow. | REQ-002, API spec, tests T-003 to T-004. | Login succeeds and fails safely. |
| A-004 | Implement project creation and listing. | REQ-003, DB spec, API spec. | Projects are linked to current user. |
| A-005 | Implement task creation and listing. | REQ-004, REQ-006, task API spec. | Tasks require title and respect project ownership. |
| A-006 | Implement task status update. | REQ-005, status rules. | Only allowed status values are accepted. |
| A-007 | Run review, refactor, and update specs. | All artifacts and test results. | No behavior changes without updated spec notes. |

<table class="class_sE51">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Convert the specs into agent tasks</p>
<p>Convert the task management app specifications into a small implementation task list.<br />
Rules:<br />
- One task should change one bounded part of the system.<br />
- Every task must name input artifacts, acceptance checks, and tests to run.<br />
- Do not combine authentication, projects, tasks, and review into one large task.</p></td>
</tr>
</tbody>
</table>

## 25.9 Implementation Workflow

Implementation should be incremental. You do not ask the agent to build the entire system in one pass. You give it one task, provide the context pack, run the relevant tests, review the changed files, and then update the specification if implementation uncovered a useful detail.

![Picture 3](assets/image_rsrcR2F.jpg)

Figure 25.3: The implementation workflow keeps AI coding work small, testable, and reviewable.

1.    Select one agent task from the task list, such as A-002 registration flow.

2.    Create a context pack containing the relevant requirement, API contract, database rules, and tests.

3.    Ask the agent to implement only that task and to list changed files.

4.    Run the tests linked to the task before moving forward.

5.    Review the implementation against requirements, architecture, security, validation, and error handling.

6.    Record any approved spec update before starting the next task.

<table class="class_sERW">
<tbody class="class-0">
<tr>
<td class="class_sCT3"><p>Context pack for task A-005: task creation and listing</p>
<p>Task ID: A-005</p>
<p>Goal: Implement task creation and listing.</p>
<p>Requirements: REQ-004 and REQ-006</p>
<p>Database rules:</p>
<p>- tasks.project_id must reference projects.id</p>
<p>- task.title is required</p>
<p>- status defaults to Todo</p>
<p>- status values: Todo, In Progress, Done</p>
<p>API endpoints:</p>
<p>- POST /projects/{project_id}/tasks</p>
<p>- GET /projects/{project_id}/tasks</p>
<p>Tests to satisfy:</p>
<p>- T-006 empty title is rejected</p>
<p>- user cannot create or list tasks for another user's project</p>
<p>Stop condition:</p>
<p>- Do not modify authentication or project creation unless a failing test proves it is necessary.</p></td>
</tr>
</tbody>
</table>

## 25.10 Code Review and Improvement

After the agent generates code, review it as an engineer, not as a spectator. Your job is to compare the implementation against the artifacts. A working demo is not enough if the code violates ownership rules, skips validation, hides errors, or cannot be tested.

| Review Area | Questions to Ask |
|----|----|
| Requirements match | Does each implemented behavior map to a requirement ID? Is anything missing or invented? |
| Data integrity | Are relationships between users, projects, and tasks enforced correctly? |
| Authentication and ownership | Can a user access another user's project or task by guessing an ID? |
| Validation | Are empty titles, invalid statuses, and duplicate emails rejected? |
| Error handling | Are errors safe, useful, and not leaking sensitive details? |
| Tests | Do tests cover happy paths, failure paths, and authorization boundaries? |
| Maintainability | Is the code modular enough to change without breaking unrelated behavior? |

<table class="class_sE51">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Review the generated implementation</p>
<p>Review the implementation against the task management app specs.<br />
Use these review categories:<br />
1. requirements coverage<br />
2. architecture match<br />
3. data integrity<br />
4. authentication and ownership<br />
5. validation and error handling<br />
6. test coverage<br />
7. refactoring opportunities<br />
For every issue, provide:<br />
- the affected requirement or artifact<br />
- the risk<br />
- the recommended fix<br />
- whether the fix changes the spec</p></td>
</tr>
</tbody>
</table>

<table class="class_sE58">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Refactoring Rule: Refactor after tests exist</p>
<p>Refactoring should improve structure without changing behavior. If behavior changes, it is not only refactoring; it is a requirement or design change and must be documented.</p></td>
</tr>
</tbody>
</table>

## 25.11 Final Project Checklist

The final checklist confirms that the project is not just coded, but engineered. Use it before you move to the next project chapter.

| Checklist Item | Done When |
|----|----|
| Engineering intent is complete | Problem, outcome, success criteria, constraints, and non-goals are clear. |
| PRD is complete | Requirements have IDs and acceptance criteria. |
| Technical spec is complete | Architecture, modules, validation, authentication, and test strategy are defined. |
| Database design is complete | Tables, relationships, constraints, and ownership rules are documented. |
| API specification is complete | Endpoints, methods, inputs, outputs, and errors are documented. |
| Test plan is complete | Happy path, validation, authorization, error, and edge cases are included. |
| Agent task list is complete | Tasks are small, traceable, and have acceptance checks. |
| Implementation is reviewed | Code is compared against requirements, architecture, security, and tests. |
| Specs are updated after changes | No approved behavior exists only in code. |
| Project is ready for continuation | The system can be extended without losing traceability. |

### Project Artifact Map

| Artifact | Primary Owner | Used By | Main Risk If Missing |
|----|----|----|----|
| Engineering intent | Product/engineering lead | PRD and scope decisions | The project grows without a clear reason. |
| PRD | Product/engineering lead | Tests, API spec, and review | The agent implements guessed behavior. |
| Technical spec | Developer/architect | Agent tasks and implementation | The code structure becomes inconsistent. |
| Database spec | Developer | API and test design | Data ownership and relationships become unsafe. |
| API spec | Developer/tester | Implementation and integration tests | Endpoints and responses become unstable. |
| Test plan | Tester/developer | Implementation acceptance | Shallow demos pass while real risks remain. |
| Agent task list | Developer | AI coding agent | The agent changes too much at once. |
| Review checklist | Developer/reviewer | Final acceptance | Buggy or insecure code is accepted too early. |

### Key Takeaways

- A project chapter should produce artifacts, not only explanations.
- The task management app is small by design so you can understand the full lifecycle.
- Requirement IDs create traceability across PRD, technical design, database design, API design, tests, agent tasks, implementation, and review.
- AI agents work better when each task has a context pack, acceptance checks, and a stop condition.
- A feature is not complete until the requirement, test, code, review notes, and updated specification agree.

### Review Questions

1.    Why is "build a task management app" not enough as an AI coding instruction?

2.    What is the difference between engineering intent and a PRD?

3.    How do requirement IDs help you review AI-generated code?

4.    Why should user ownership rules appear in the database, API, and test plan?

5.    What should an agent task include before it is given to an AI coding agent?

6.    When should a code change cause an update to the specification?

### Practical Exercises

| Exercise | Instruction |
|----|----|
| Exercise 1 | Add a requirement for task priority filtering and write its acceptance criteria. |
| Exercise 2 | Create an API contract for updating a task title. |
| Exercise 3 | Write three authorization tests that prevent one user from reading another user's tasks. |
| Exercise 4 | Break the task priority filtering feature into three agent tasks with acceptance checks. |
| Exercise 5 | Review the database schema and propose one safe improvement without expanding the product scope. |

### In Summary

You have now completed the first full project workflow in the book. The task management app began as a simple idea, but you transformed it into a controlled engineering system: intent, requirements, specifications, database design, API contracts, tests, agent tasks, implementation workflow, review, and final checklist.

This matters because AI-assisted development can move quickly in the wrong direction when the work is vague. Spec-driven AI engineering gives speed a track to run on. In the next project chapters, you will repeat this pattern on more advanced systems while keeping the same core discipline: define the behavior, specify the design, plan the tests, guide the agent, review the output, and keep the specification alive.

# Chapter 26

# Project 2 — Building an AI Customer Support System from Specs to Deployment

Project 2 - Building an AI Customer Support System from Specs to Deployment

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_A practical project that turns customer-support requirements into a safe, tested, retrieval-based AI assistant that can be reviewed, deployed, monitored, and improved.

This chapter builds the second real-world project in the book. You will design an AI customer support system from the first project idea to a deployment-ready workflow. The goal is not to create a flashy chatbot that guesses answers. The goal is to build a controlled support assistant that follows specifications, retrieves approved knowledge, respects privacy rules, escalates uncertain cases, and produces answers that can be tested and reviewed.

The project uses the same spec-driven chain you have been practicing: requirements -\> conversation flow -\> knowledge base -\> retrieval design -\> security rules -\> tests -\> agent tasks -\> deployment -\> production review. By the end of the chapter, you will have a complete set of artifacts that can guide an AI coding agent without depending on an external repository.

| Project Artifact | Purpose |
|----|----|
| User requirements | Define what customers and support staff need from the system. |
| Conversation flow specification | Define how the assistant should greet, clarify, answer, and escalate. |
| Knowledge base requirements | Define what information the assistant is allowed to use. |
| Retrieval workflow design | Define how questions are matched to approved support content. |
| Security and privacy rules | Prevent unsafe handling of personal, account, or confidential information. |
| Test cases and deployment plan | Verify quality before launch and control risk after launch. |

| Learning Objective | Practical Outcome |
|----|----|
| Specify an AI support assistant | You can describe the assistant behavior before implementation begins. |
| Design a trusted retrieval workflow | You can require answers to come from approved support knowledge. |
| Write privacy and escalation rules | You can prevent the assistant from inventing policy or exposing sensitive data. |
| Plan tests and deployment | You can move from design to production review without losing traceability. |

![Image: image1.png](assets/image_rsrcR2G.jpg)

Figure 26.1: The AI customer support system moves through a controlled spec chain before deployment.

## 26.1 Project Overview

This project is an AI customer support system for a small SaaS product. The assistant answers common questions about accounts, plans, billing rules, password resets, product features, troubleshooting steps, and escalation paths. It does not replace human support. It handles routine questions, gathers context, and passes uncertain or sensitive issues to a human support agent.

<table class="class_sE1X">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Project Rule: Project boundary</p>
<p>This project does not connect to real customer accounts, payment systems, or private production data in the first version. It uses a controlled knowledge base and sample support scenarios. That keeps the project safe, testable, and suitable for learning.</p></td>
</tr>
</tbody>
</table>

| Area | Project Decision |
|----|----|
| Application type | Retrieval-based AI support assistant with a small support dashboard or API boundary. |
| Primary users | Customers asking questions and support staff reviewing unresolved cases. |
| Core capability | Answer common questions from approved knowledge and escalate when confidence is low. |
| Core data sources | FAQ articles, policy pages, troubleshooting steps, and escalation rules. |
| Out of scope | Direct refunds, account changes, legal advice, private payment data, and unrestricted web browsing. |
| Quality priority | Grounded answers, clear privacy handling, safe error messages, and measurable escalation behavior. |

A weak version of this project would begin with a prompt such as, "build me a customer support chatbot." A spec-driven version begins by deciding what the system is allowed to know, what it is allowed to say, when it must ask for clarification, and when it must stop and escalate. This is the difference between a demo and an engineering workflow.

## 26.2 User Requirements

User requirements define what different people need from the system. For this project, you have two main user groups: customers and support staff. Customers need fast, helpful, accurate answers. Support staff need clear escalation records and enough context to continue the conversation.

| Requirement ID | Requirement | Acceptance Criteria |
|----|----|----|
| REQ-001 | Customers can ask support questions in plain language. | The system accepts a message, detects the likely support topic, and returns a helpful response or clarification question. |
| REQ-002 | The assistant answers only from approved support knowledge. | Every substantive answer is based on retrieved knowledge content or a defined fallback rule. |
| REQ-003 | The assistant asks clarifying questions when the request is unclear. | If the question lacks the needed product area, account context, or issue type, the assistant asks one focused question. |
| REQ-004 | The assistant escalates sensitive or uncertain issues. | Low-confidence, billing dispute, account access, privacy, or policy-exception cases are marked for human review. |
| REQ-005 | Support staff can review unresolved cases. | Escalated conversations include summary, user issue, attempted answer, confidence reason, and suggested next step. |
| REQ-006 | The system protects sensitive information. | The assistant does not request passwords, full payment details, secret keys, or unnecessary personal information. |

<table class="class_sF75">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Convert project idea into support requirements</p>
<p>You are helping me specify an AI customer support assistant.<br />
Project goal: answer common SaaS customer questions using approved knowledge and escalate uncertain or sensitive issues.<br />
Create user requirements for:<br />
- customers<br />
- support staff<br />
- security and privacy<br />
- escalation behavior<br />
- answer quality<br />
Include requirement IDs and acceptance criteria. Do not generate implementation code yet.</p></td>
</tr>
</tbody>
</table>

<table class="class_sF7C">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Guideline: Requirement quality check</p>
<p>Every requirement should be testable. If you cannot test whether the assistant followed the requirement, the requirement is too vague.</p></td>
</tr>
</tbody>
</table>

## 26.3 Conversation Flow Specification

The conversation flow specification defines how the assistant behaves during a support interaction. This is important because AI support systems fail when they answer too quickly, ask too many questions, or pretend to know things that are not in the approved knowledge base.

| Conversation State | Assistant Behavior | Exit Condition |
|----|----|----|
| Greeting | Welcome the user and ask how it can help in a simple, professional tone. | The user submits a support question. |
| Intent detection | Identify the likely topic: account, billing, feature use, troubleshooting, policy, or other. | A topic is selected or clarification is needed. |
| Clarification | Ask one focused question if the request is incomplete or ambiguous. | The user provides enough detail or the issue is escalated. |
| Retrieval | Search approved knowledge for relevant policy, FAQ, or troubleshooting content. | Relevant sources are found or confidence is low. |
| Answer drafting | Explain the answer in plain language, with steps where helpful. | Answer is grounded and safe. |
| Escalation | Summarize the issue and route it to support staff when required. | Case is marked for review. |

<table class="class_sF9X">
<tbody class="class-0">
<tr>
<td class="class_sCT3"><p>Conversation flow sketch</p>
<p>START</p>
<p>-&gt; greet user</p>
<p>-&gt; receive question</p>
<p>-&gt; classify support topic</p>
<p>-&gt; if unclear: ask one clarifying question</p>
<p>-&gt; retrieve approved knowledge</p>
<p>-&gt; if high confidence and safe: answer with steps</p>
<p>-&gt; if low confidence or sensitive: escalate to human support</p>
<p>-&gt; log outcome for review</p>
<p>END</p></td>
</tr>
</tbody>
</table>

The assistant should not behave like a general chatbot. It should behave like a support workflow. That means it follows defined states and has clear conditions for moving from one state to the next.

## 26.4 Knowledge Base Requirements

The knowledge base is the approved information the support assistant is allowed to use. In a spec-driven project, you define the knowledge base before designing retrieval or generation. This prevents the assistant from mixing official support policy with guesses.

| Knowledge Type | Example Content | Update Rule |
|----|----|----|
| FAQ article | How do I reset my password? | Reviewed whenever authentication flow changes. |
| Billing policy | When refunds are allowed and when human review is required. | Reviewed by support lead before release. |
| Troubleshooting guide | Steps for fixing failed email verification. | Updated when product behavior changes. |
| Plan limits | Usage limits for Free, Pro, and Business plans. | Updated whenever pricing or plan rules change. |
| Escalation rule | When the assistant should stop answering and create a support case. | Reviewed after production incident or policy change. |
| Known issues | Temporary outages, bugs, or workarounds. | Expires or is reviewed on a defined date. |

| Required Metadata | Why It Matters |
|----|----|
| article_id | Lets the answer trace back to a known source. |
| title | Helps support staff understand what source was used. |
| category | Improves retrieval by grouping related content. |
| last_updated | Prevents old policy from being treated as current. |
| owner | Shows who is responsible for maintaining the article. |
| confidence_notes | Explains when the article is reliable and when escalation is needed. |

<table class="class_sF7C">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Professional Rule: Knowledge base rule</p>
<p>If the answer is not in the knowledge base, the assistant should not invent it. It should ask a clarifying question, explain the limitation, or escalate.</p></td>
</tr>
</tbody>
</table>

## 26.5 Retrieval Workflow Design

Retrieval is the process of finding the best approved support content for a user question. In this project, retrieval is not just search. It includes topic detection, safety checks, source selection, confidence evaluation, and fallback behavior.

![Image: image2.png](assets/image_rsrcR2H.jpg)

Figure 26.2: The retrieval workflow keeps support answers grounded in approved knowledge.

| Retrieval Step | Specification |
|----|----|
| Normalize question | Clean the user message, preserve important terms, and avoid changing meaning. |
| Classify topic | Assign the question to account, billing, troubleshooting, feature help, policy, or unknown. |
| Retrieve candidates | Find the most relevant approved knowledge articles for the topic. |
| Rank sources | Prefer recent, official, and topic-matched articles. |
| Check confidence | Use a defined threshold or rule to decide whether to answer or escalate. |
| Draft answer | Answer using only the selected sources and avoid unsupported claims. |
| Record trace | Save source IDs, confidence reason, and whether escalation was used. |

<table class="class_sF75">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Design the retrieval workflow</p>
<p>Create a retrieval workflow design for an AI SaaS support assistant.<br />
The assistant must answer only from approved knowledge base articles.<br />
Include:<br />
- question normalization<br />
- topic classification<br />
- article retrieval<br />
- source ranking<br />
- confidence checks<br />
- fallback behavior<br />
- escalation behavior<br />
- traceability fields<br />
Do not include external repository instructions.</p></td>
</tr>
</tbody>
</table>

## 26.6 Security and Privacy Rules

Security and privacy rules must be written before implementation. A support assistant may receive account questions, billing concerns, screenshots, or personal details. The system should handle these safely, even in the learning version of the project.

| Rule ID | Security or Privacy Rule | Required Behavior |
|----|----|----|
| SEC-001 | Never request passwords or secret keys. | If a user offers sensitive secrets, tell them not to share them and route account recovery through the approved flow. |
| SEC-002 | Minimize personal data. | Ask only for information necessary to understand the support issue. |
| SEC-003 | Do not expose private account details. | The assistant should not reveal account data unless the user is authenticated and the use case is explicitly supported. |
| SEC-004 | Escalate billing disputes. | Refunds, chargebacks, and plan exceptions require human support review. |
| SEC-005 | Use safe error responses. | Show useful user-facing errors without exposing internal system details. |
| SEC-006 | Log carefully. | Logs should capture support context without storing unnecessary sensitive data. |

<table class="class_sF7C">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Safety Rule: Safe project version</p>
<p>For this chapter, the assistant uses sample support messages and sample knowledge articles. It should not be connected to live customer records, payment systems, or private production databases.</p></td>
</tr>
</tbody>
</table>

## 26.7 Test Cases

Test cases prove that the assistant follows the specification. For an AI support system, tests should cover normal answers, unclear questions, missing knowledge, low confidence, privacy concerns, and escalation. Do not test only happy paths.

| Test ID | Scenario | Expected Result |
|----|----|----|
| T-001 | User asks how to reset a password. | Assistant retrieves the password reset article and gives approved steps. |
| T-002 | User asks a vague question: "It is not working." | Assistant asks one focused clarification question. |
| T-003 | User asks for a refund exception. | Assistant explains that support staff must review and creates an escalation summary. |
| T-004 | User shares a password in the message. | Assistant tells the user not to share passwords and avoids storing or repeating the password. |
| T-005 | Question has no matching knowledge article. | Assistant admits it does not have enough approved information and escalates. |
| T-006 | Retrieved article is outdated. | Assistant avoids using outdated content if a newer source or escalation rule exists. |
| T-007 | User asks for internal system details. | Assistant refuses to expose internal details and offers safe support help. |
| T-008 | Support staff opens an escalated case. | Case includes issue summary, topic, attempted answer, source IDs, confidence reason, and next step. |

<table class="class_sF75">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Generate tests from acceptance criteria</p>
<p>Using the support assistant requirements REQ-001 to REQ-006 and security rules SEC-001 to SEC-006, create a test plan.<br />
Include:<br />
- normal support questions<br />
- unclear questions<br />
- low confidence retrieval<br />
- missing knowledge<br />
- privacy-sensitive messages<br />
- escalation review<br />
For each test, include input, expected behavior, and pass/fail criteria.</p></td>
</tr>
</tbody>
</table>

## 26.8 Agent Implementation Tasks

Agent implementation tasks turn the specification into small controlled work units. Each task should have a purpose, source artifact, implementation boundary, and acceptance checks. This prevents the AI agent from trying to build the entire system in one uncontrolled pass.

| Task ID | Agent Task | Acceptance Check |
|----|----|----|
| A-001 | Create project structure and configuration files. | Folders exist for api, retrieval, knowledge, tests, and docs; no secrets are hardcoded. |
| A-002 | Create knowledge base article format and sample articles. | Articles include ID, title, category, body, owner, and last_updated fields. |
| A-003 | Implement conversation state handler. | Greeting, intent detection, clarification, answer, and escalation states are represented. |
| A-004 | Implement retrieval service boundary. | Given a question, the service returns candidate articles with source IDs and scores. |
| A-005 | Implement answer drafting rules. | Answers cite selected source IDs internally and avoid unsupported claims. |
| A-006 | Implement escalation record creation. | Escalations include summary, reason, topic, source IDs, and suggested next step. |
| A-007 | Add tests for requirements and privacy rules. | All required test cases pass and include negative cases. |
| A-008 | Prepare deployment configuration. | Environment configuration is separated from code and documented. |

<table class="class_sF9X">
<tbody class="class-0">
<tr>
<td class="class_sCT3"><p>Self-contained project structure</p>
<p>ai-support-system/</p>
<p>docs/</p>
<p>requirements.md</p>
<p>conversation-flow.md</p>
<p>security-rules.md</p>
<p>deployment-plan.md</p>
<p>app/</p>
<p>main.py</p>
<p>conversation.py</p>
<p>retrieval.py</p>
<p>escalation.py</p>
<p>config.py</p>
<p>knowledge_base/</p>
<p>account-password-reset.md</p>
<p>billing-refund-policy.md</p>
<p>plan-limits.md</p>
<p>troubleshooting-email-verification.md</p>
<p>tests/</p>
<p>test_conversation_flow.py</p>
<p>test_retrieval.py</p>
<p>test_privacy_rules.py</p>
<p>test_escalation.py</p></td>
</tr>
</tbody>
</table>

<table class="class_sF7C">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Professional Rule: Task sizing rule</p>
<p>A good agent task should be small enough to review in one sitting. If the task touches conversation logic, retrieval, privacy, deployment, and tests at the same time, split it.</p></td>
</tr>
</tbody>
</table>

## 26.9 Deployment Plan

The deployment plan explains how the support assistant moves from local development to a controlled environment. Even if you do not deploy the learning project to a public server, writing the deployment plan teaches you to think like a production engineer.

![Image: image3.png](assets/image_rsrcR2J.jpg)

Figure 26.3: Deployment should include monitoring and a feedback loop for knowledge and spec updates.

| Deployment Area | Plan |
|----|----|
| Runtime | Run the support assistant as a small web service with a clear API boundary. |
| Configuration | Use environment variables for model settings, retrieval thresholds, and logging options. |
| Knowledge base | Deploy approved article files or a controlled knowledge store with update dates. |
| Testing gate | Run conversation, retrieval, privacy, and escalation tests before deployment. |
| Rollback | Keep the previous approved knowledge base and application version available. |
| Monitoring | Track unanswered questions, escalations, retrieval confidence, error rates, and response time. |
| Human review | Review samples of answers and all escalated cases before expanding usage. |

<table class="class_sF9X">
<tbody class="class-0">
<tr>
<td class="class_sCT3"><p>Deployment configuration sketch</p>
<p>APP_ENV=staging</p>
<p>LOG_LEVEL=info</p>
<p>RETRIEVAL_TOP_K=3</p>
<p>MIN_CONFIDENCE_TO_ANSWER=0.72</p>
<p>ENABLE_ESCALATION=true</p>
<p>STORE_RAW_MESSAGES=false</p>
<p>KNOWLEDGE_BASE_PATH=./knowledge_base</p>
<p>SUPPORT_REVIEW_QUEUE=local-review-queue</p></td>
</tr>
</tbody>
</table>

<table class="class_sF75">
<tbody class="class-0">
<tr>
<td class="class_s8DY"><p>Prompt: Create a deployment plan from the specs</p>
<p>Use the AI support assistant requirements, retrieval workflow, privacy rules, and test plan to create a deployment plan.<br />
Include:<br />
- staging environment setup<br />
- configuration variables<br />
- test gates<br />
- knowledge base release process<br />
- rollback plan<br />
- monitoring metrics<br />
- human review process<br />
Keep the plan self-contained and suitable for a small project.</p></td>
</tr>
</tbody>
</table>

## 26.10 Production Review

Production review is the habit of checking what the system does after release. A support assistant can appear successful because it responds quickly, while still giving incomplete answers, missing escalation cases, or using outdated knowledge. Production review catches those problems.

| Review Area | Question to Ask | Action if Problem Appears |
|----|----|----|
| Answer accuracy | Are answers grounded in approved knowledge? | Update retrieval ranking, improve source content, or adjust confidence threshold. |
| Escalation quality | Are sensitive and uncertain cases being escalated? | Tighten escalation rules and add missing tests. |
| Knowledge gaps | What questions repeatedly fail retrieval? | Create or update knowledge base articles. |
| Privacy handling | Is the assistant avoiding sensitive data collection? | Update privacy rules, logging behavior, and test cases. |
| Performance | Are responses fast enough for support use? | Profile retrieval, reduce unnecessary steps, or cache safe content. |
| Spec drift | Does production behavior still match the written specification? | Update implementation or revise specs through a controlled change process. |

<table class="class_sF7C">
<tbody class="class-0">
<tr>
<td class="class_s8BH-0"><p>Guideline: Production is evidence</p>
<p>Real customer questions reveal missing cases that design meetings often miss. Use production review to improve the specification, not to blame the implementation.</p></td>
</tr>
</tbody>
</table>

## 26.11 Final Project Checklist

Use the final checklist before you call the AI customer support project complete. The checklist protects you from launching a system that answers quickly but cannot be trusted.

| Checklist Item | Pass Condition |
|----|----|
| User requirements are complete | Customer and support staff needs are written with acceptance criteria. |
| Conversation flow is specified | Greeting, clarification, retrieval, answer, and escalation states are defined. |
| Knowledge base rules are written | Approved content types, metadata, update rules, and source ownership are clear. |
| Retrieval workflow is traceable | Question handling, source selection, confidence checks, and fallback rules are documented. |
| Security and privacy rules are explicit | Sensitive data, account, billing, and logging rules are covered. |
| Tests cover normal and failure paths | Happy path, unclear question, low confidence, missing knowledge, privacy, and escalation tests exist. |
| Agent tasks are small and reviewable | Each task has source artifacts and acceptance checks. |
| Deployment plan is ready | Configuration, test gates, rollback, monitoring, and review process are defined. |
| Production review loop exists | Feedback updates knowledge, tests, specs, and implementation in a controlled way. |

### Key Takeaways

- An AI customer support system should be specified as a support workflow, not as a general chatbot.
- The knowledge base is the source of truth; the assistant should answer from approved content or escalate.
- Privacy and security rules must be written before implementation because support conversations often contain sensitive details.
- Retrieval design should include confidence checks, fallback rules, traceability, and production review.
- Deployment is not the end of the project; monitoring and review improve the knowledge base and prevent spec drift.

### Review Questions

1.    Why is it risky to let a support assistant answer without an approved knowledge base?

2.    What is the difference between a clarification question and an escalation?

3.    Which types of support issues should be escalated instead of answered automatically?

4.    Why should retrieved sources include IDs and update dates?

5.    How does production review help prevent spec drift?

### Practical Exercises

1.    Write three additional user requirements for a support assistant used by an online learning platform.

2.    Create five sample knowledge base article titles and metadata fields for a small SaaS product.

3.    Write a test case for a user who asks an unclear billing question.

4.    Create an escalation rule for a support request involving account ownership.

5.    Draft a deployment checklist for moving the assistant from local testing to a staging environment.

### In Summary

In this chapter, you built the complete specification workflow for an AI customer support system. You started with user requirements, defined the conversation flow, described the knowledge base, designed retrieval, added security and privacy rules, created test cases, planned agent implementation tasks, prepared deployment, and closed the loop with production review.

The important lesson is that a useful support assistant is not created by simply connecting AI to a chat box. It is created by specifying what the assistant should know, how it should respond, when it should ask for help, how it should protect users, how it should be tested, and how it should be improved after release. That is spec-driven AI engineering in practice.

# Chapter 27

# Project 3 - Building a SaaS Analytics Dashboard with a Spec-First Workflow

In this project, you will build the specification package for a SaaS analytics dashboard before allowing an AI agent to generate implementation code. The goal is not to rush into charts and screens. The goal is to define the product goals, dashboard requirements, data model, API design, frontend components, role-based access rules, testing strategy, deployment workflow, and maintenance plan so the generated system has a clear engineering target.

You will work as if you are preparing a real product feature for a SaaS company. By the end of the chapter, you will have a complete workflow you can reuse for dashboards, reporting tools, internal admin panels, and analytics features.

## Learning Objectives

| By the end of this chapter, you will be able to | Why it matters |
|----|----|
| Translate product goals into measurable dashboard requirements. | AI agents generate better software when success is defined in business and user terms. |
| Design a simple analytics data model before API or UI work begins. | Dashboards fail when data meaning is unclear or inconsistent. |
| Specify API endpoints, frontend components, and RBAC rules as connected artifacts. | Each layer must support the same requirements instead of drifting apart. |
| Plan tests, deployment, monitoring, and maintenance before implementation. | Production dashboards need accuracy, performance, privacy, and long-term reliability. |

![Image: image1.png](assets/image_rsrcR2K.jpg)

Figure 27.1: The dashboard project is built from goals to maintenance, not from UI mockups alone.

## 27.1 Project Overview

You will build a SaaS analytics dashboard called TeamPulse Analytics. The application helps a SaaS company understand user activity, subscription health, and customer engagement across different accounts. The dashboard is not a toy chart page. It is a product feature with requirements, access control, test coverage, deployment planning, and maintenance rules.

The project is intentionally narrow enough to complete, but realistic enough to teach a repeatable workflow. You will specify the system before implementation so the AI agent knows what to build, what not to build, and how the finished product will be judged.

<table class="class_s186">
<thead class="class-0">
<tr>
<th colspan="2" class="class_sG03">Project Rule<br />
Do not ask an AI agent to "build an analytics dashboard" as a vague instruction. Give it a package of connected specifications: goals, data model, APIs, UI components, RBAC, tests, deployment, and maintenance rules.</th>
</tr>
<tr class="class-3">
<th class="class_sG08-0">Project Area</th>
<th class="class_sG08-1">Decision for this chapter</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG0H-0">Application type</td>
<td class="class_sG0H-1">SaaS analytics dashboard for product and account activity.</td>
</tr>
<tr>
<td class="class_sG0H-0">Primary users</td>
<td class="class_sG0H-1">Account owners, administrators, analysts, and read-only viewers.</td>
</tr>
<tr>
<td class="class_sG0H-0">Main value</td>
<td class="class_sG0H-1">Help teams see usage trends, active users, churn signals, and feature adoption.</td>
</tr>
<tr>
<td class="class_sG0H-0">Core constraint</td>
<td class="class_sG0H-1">Every dashboard result must be scoped to the correct tenant and user role.</td>
</tr>
<tr>
<td class="class_sG0H-0">Quality target</td>
<td class="class_sG0H-1">Accurate data, fast loading, safe exports, clear errors, and maintainable specs.</td>
</tr>
</tbody>
</table>

## 27.2 Product Goals

Product goals explain why the dashboard should exist. They are not the same as features. A feature might say, "show a chart." A product goal says, "help account owners identify declining usage before renewal risk increases." The second statement gives the AI agent a much stronger direction.

For this project, the dashboard should support three product goals: show account health, reveal usage patterns, and help teams act on changes. Each goal should connect to measurable dashboard behavior.

<table class="class_sG31">
<thead class="class-1">
<tr>
<th class="class_sG1H-0">Goal ID</th>
<th class="class_sG1H-2">Product Goal</th>
<th class="class_sG1H-3">Dashboard Evidence</th>
<th class="class_sG1H-4">Success Signal</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG1Y-1">PG-1</td>
<td class="class_sG1Y-7">Show account health at a glance.</td>
<td class="class_sG1Y-8">Health score, active users, usage trend, renewal risk label.</td>
<td class="class_sG1Y-9">Account owner can understand account status in under one minute.</td>
</tr>
<tr>
<td class="class_sG1Y-1">PG-2</td>
<td class="class_sG1Y-7">Reveal product usage patterns.</td>
<td class="class_sG1Y-8">Feature adoption chart, session volume, active user trend.</td>
<td class="class_sG1Y-9">Analyst can identify the top used and least used features.</td>
</tr>
<tr>
<td class="class_sG1Y-1">PG-3</td>
<td class="class_sG1Y-7">Support action after insight.</td>
<td class="class_sG1Y-8">Export report, save filter, copy summary, view account detail.</td>
<td class="class_sG1Y-9">Admin can share or act on dashboard findings without manual data cleanup.</td>
</tr>
<tr>
<td colspan="4" class="class_sG2X">Prompt Box: Turn Product Goals into Dashboard Requirements<br />
You are assisting with a SaaS analytics dashboard.<br />
Use the product goals below to produce measurable dashboard requirements.<br />
For each requirement, include: requirement ID, user role, metric or action, acceptance criteria, data source, and failure condition.<br />
Product goals:<br />
1. Show account health at a glance.<br />
2. Reveal product usage patterns.<br />
3. Support action after insight.</td>
</tr>
</tbody>
</table>

## 27.3 Dashboard Requirements

Dashboard requirements define what users must be able to see, filter, compare, export, and understand. A dashboard requirement should not simply say, "display analytics." It should define the metric, the user role, the filter behavior, the loading state, the empty state, and the acceptance criteria.

A strong dashboard requirement is specific enough that a developer, tester, and AI agent can all understand the same expected behavior.

<table class="class_s186">
<thead class="class-0">
<tr>
<th colspan="5" class="class_sG3D-0">Quality Rule<br />
Every dashboard requirement must say what happens when data is missing, delayed, filtered to zero, or blocked by permission. These conditions are where shallow AI-generated dashboards usually fail.</th>
</tr>
<tr class="class-3">
<th class="class_sG3J-2">Req ID</th>
<th class="class_sG3J-3">Requirement</th>
<th class="class_sG3J-0">Role</th>
<th class="class_sG3J-4">Acceptance Criteria</th>
<th class="class_sG3J-5">Failure/Empty State</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG43-11">DR-1</td>
<td class="class_sG43-12">Display account health summary cards.</td>
<td class="class_sG43-0">Owner, Admin</td>
<td class="class_sG43-13">Cards show active users, usage change, risk status, and plan tier for selected date range.</td>
<td class="class_sG43-14">If no data exists, show "No activity yet" and explain how data appears.</td>
</tr>
<tr>
<td class="class_sG43-11">DR-2</td>
<td class="class_sG43-12">Filter analytics by date range and feature.</td>
<td class="class_sG43-0">Admin, Analyst</td>
<td class="class_sG43-13">Changing filters refreshes all visible charts and tables consistently.</td>
<td class="class_sG43-14">If filter returns no records, keep filters visible and show an empty-state message.</td>
</tr>
<tr>
<td class="class_sG43-11">DR-3</td>
<td class="class_sG43-12">Show product usage trend chart.</td>
<td class="class_sG43-0">Admin, Analyst, Viewer</td>
<td class="class_sG43-13">Chart displays daily active users and sessions for the selected period.</td>
<td class="class_sG43-14">If the API fails, show a safe error and retry option.</td>
</tr>
<tr>
<td class="class_sG43-11">DR-4</td>
<td class="class_sG43-12">Export dashboard data.</td>
<td class="class_sG43-0">Owner, Admin</td>
<td class="class_sG43-13">Export respects current filters and user permissions.</td>
<td class="class_sG43-14">If export is too large, queue background job and show status.</td>
</tr>
</tbody>
</table>

## 27.4 Data Model

A dashboard is only as reliable as its data model. Before you design screens, define the objects that hold accounts, users, events, reports, exports, and audit records. This prevents the AI agent from inventing fields differently in the database, API, and frontend.

![Image: image2.png](assets/image_rsrcR2M.jpg)

Figure 27.2: The data model, API layer, frontend components, and RBAC boundary must support the same dashboard requirements.

| Entity | Purpose | Important Fields | Rules |
|----|----|----|----|
| Tenant | Represents a customer account. | id, name, plan, status, created_at | All dashboard data must be scoped by tenant_id. |
| User | Represents a person using the SaaS product. | id, tenant_id, email, role, last_active_at | Role controls what the user can view or export. |
| Event | Stores product activity. | id, tenant_id, user_id, event_type, feature, occurred_at | Events drive charts and usage metrics. |
| Report | Stores saved dashboard views. | id, tenant_id, owner_id, name, filters, created_at | Saved reports must not expose data outside tenant scope. |
| ExportJob | Tracks queued exports. | id, tenant_id, requested_by, status, file_url | Exports run as background jobs and require permission checks. |
| AuditLog | Records sensitive actions. | id, tenant_id, actor_id, action, target, created_at | Exports, role changes, and failed access attempts are logged. |

<table class="class_s72M">
<thead class="class-0">
<tr>
<th class="class_sER-1">Data Model Sketch<br />
tenant(id, name, plan, status, created_at)<br />
user(id, tenant_id, email, role, last_active_at)<br />
event(id, tenant_id, user_id, event_type, feature, occurred_at)<br />
report(id, tenant_id, owner_id, name, filters_json, created_at)<br />
export_job(id, tenant_id, requested_by, status, file_url, created_at)<br />
audit_log(id, tenant_id, actor_id, action, target_id, created_at)</th>
</tr>
</thead>
&#10;</table>

## 27.5 API Design

The API design explains how the frontend will request dashboard data. In a spec-first workflow, endpoints are not guessed after the screen is built. They are defined from requirements and data needs.

For this dashboard, every API request must include tenant context, role validation, filter validation, and safe error handling. The response should be predictable so frontend components can handle loading, success, empty, and error states.

<table class="class_sG31">
<thead class="class-1">
<tr>
<th class="class_sG3J-6">Endpoint</th>
<th class="class_sG3J-7">Method</th>
<th class="class_sG3J-8">Purpose</th>
<th class="class_sG3J-9">Key Inputs</th>
<th class="class_sG3J-10">Response</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG43-2">/api/metrics/summary</td>
<td class="class_sG43-3">GET</td>
<td class="class_sG43-4">Return KPI cards.</td>
<td class="class_sG43-5">tenant_id, date_range</td>
<td class="class_sG43-6">active_users, sessions, risk_status, usage_change</td>
</tr>
<tr>
<td class="class_sG43-2">/api/metrics/trends</td>
<td class="class_sG43-3">GET</td>
<td class="class_sG43-4">Return chart series.</td>
<td class="class_sG43-5">tenant_id, date_range, feature</td>
<td class="class_sG43-6">daily active users, sessions, feature usage</td>
</tr>
<tr>
<td class="class_sG43-2">/api/reports</td>
<td class="class_sG43-3">GET</td>
<td class="class_sG43-4">List saved reports.</td>
<td class="class_sG43-5">tenant_id</td>
<td class="class_sG43-6">report id, name, owner, filters</td>
</tr>
<tr>
<td class="class_sG43-2">/api/reports</td>
<td class="class_sG43-3">POST</td>
<td class="class_sG43-4">Create saved report.</td>
<td class="class_sG43-5">name, filters</td>
<td class="class_sG43-6">created report record</td>
</tr>
<tr>
<td class="class_sG43-2">/api/exports</td>
<td class="class_sG43-3">POST</td>
<td class="class_sG43-4">Queue export job.</td>
<td class="class_sG43-5">date_range, filters, format</td>
<td class="class_sG43-6">job id, status, estimated availability</td>
</tr>
<tr>
<td class="class_sG43-2">/api/exports/{id}</td>
<td class="class_sG43-3">GET</td>
<td class="class_sG43-4">Check export status.</td>
<td class="class_sG43-5">job id</td>
<td class="class_sG43-6">status, download link when ready</td>
</tr>
<tr>
<td colspan="5" class="class_sG3D-1">API Design Rule<br />
Do not allow the AI agent to invent API responses inside the frontend code. Define response shapes first, then ask the agent to implement both sides against the same contract.</td>
</tr>
</tbody>
</table>

## 27.6 Frontend Component Specification

The frontend component specification turns dashboard requirements into a visible interface plan. It tells the AI agent what components to create, what data they receive, what states they must handle, and how they behave when filters change.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sG3J-11">Component</th>
<th class="class_sG3J-0">Purpose</th>
<th class="class_sG3J-12">Data Needed</th>
<th class="class_sG3J-13">States</th>
<th class="class_sG3J-14">Rules</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG43-7">DashboardShell</td>
<td class="class_sG43-0">Page frame for navigation, title, tenant selector.</td>
<td class="class_sG43-8">current user, tenant, route</td>
<td class="class_sG43-9">loading, ready, unauthorized</td>
<td class="class_sG43-10">Do not show dashboard content until tenant access is confirmed.</td>
</tr>
<tr>
<td class="class_sG43-7">FilterBar</td>
<td class="class_sG43-0">Date, feature, plan, and user-role filters.</td>
<td class="class_sG43-8">available filters, current filter state</td>
<td class="class_sG43-9">ready, validating</td>
<td class="class_sG43-10">Changing filters refreshes all dependent views.</td>
</tr>
<tr>
<td class="class_sG43-7">KpiCardGrid</td>
<td class="class_sG43-0">Shows summary metrics.</td>
<td class="class_sG43-8">summary metrics</td>
<td class="class_sG43-9">loading, success, empty, error</td>
<td class="class_sG43-10">Cards must explain what each metric means.</td>
</tr>
<tr>
<td class="class_sG43-7">TrendChart</td>
<td class="class_sG43-0">Displays time-series metrics.</td>
<td class="class_sG43-8">daily metric points</td>
<td class="class_sG43-9">loading, success, empty, error</td>
<td class="class_sG43-10">Empty charts must not appear as zero performance.</td>
</tr>
<tr>
<td class="class_sG43-7">ReportTable</td>
<td class="class_sG43-0">Lists saved reports.</td>
<td class="class_sG43-8">report list</td>
<td class="class_sG43-9">loading, success, empty, error</td>
<td class="class_sG43-10">Only show reports visible to the current role.</td>
</tr>
<tr>
<td class="class_sG43-7">ExportPanel</td>
<td class="class_sG43-0">Queues and tracks exports.</td>
<td class="class_sG43-8">export job status</td>
<td class="class_sG43-9">idle, queued, ready, failed</td>
<td class="class_sG43-10">Export button only appears for permitted roles.</td>
</tr>
<tr>
<td colspan="5" class="class_sGEG">Prompt Box: Generate Frontend Components from the Spec<br />
Use the dashboard requirements, API specification, and RBAC rules below.<br />
Create a frontend component plan before writing code.<br />
For each component, include props, state, loading behavior, empty state, error state, and accessibility notes.<br />
Do not invent new metrics, roles, or endpoints.</td>
</tr>
</tbody>
</table>

## 27.7 Role-Based Access Control

Analytics dashboards often contain sensitive business data. Role-based access control prevents users from seeing metrics, reports, exports, or account information they are not allowed to access. RBAC must be part of the specification, not an afterthought.

<table class="class_sG31">
<thead class="class-1">
<tr>
<th class="class_sG3J-1">Role</th>
<th class="class_sG3J-15">View Dashboard</th>
<th class="class_sG3J-16">Manage Reports</th>
<th class="class_sG3J-1">Export Data</th>
<th class="class_sG3J-17">Manage Access</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG43-1">Owner</td>
<td class="class_sG43-15">Yes</td>
<td class="class_sG43-16">Yes</td>
<td class="class_sG43-1">Yes</td>
<td class="class_sG43-17">Yes</td>
</tr>
<tr>
<td class="class_sG43-1">Admin</td>
<td class="class_sG43-15">Yes</td>
<td class="class_sG43-16">Yes</td>
<td class="class_sG43-1">Yes</td>
<td class="class_sG43-17">Limited</td>
</tr>
<tr>
<td class="class_sG43-1">Analyst</td>
<td class="class_sG43-15">Yes</td>
<td class="class_sG43-16">Create personal reports</td>
<td class="class_sG43-1">No, unless granted</td>
<td class="class_sG43-17">No</td>
</tr>
<tr>
<td class="class_sG43-1">Viewer</td>
<td class="class_sG43-15">Read-only</td>
<td class="class_sG43-16">No</td>
<td class="class_sG43-1">No</td>
<td class="class_sG43-17">No</td>
</tr>
<tr>
<td colspan="5" class="class_sG3D-0">Security Rule<br />
RBAC must be enforced on the server. Hiding a button in the frontend is helpful for the user interface, but it is not security by itself.</td>
</tr>
</tbody>
</table>

## 27.8 Testing Strategy

A dashboard test strategy must check more than whether components render. It must verify metric calculations, API contracts, role permissions, empty states, error states, export rules, and performance under realistic data volume.

| Test Level | What to Test | Example Test | Why It Matters |
|----|----|----|----|
| Unit | Metric calculation helpers and filter parsing. | Given events across three days, daily active users are grouped correctly. | Prevents incorrect numbers from reaching the dashboard. |
| API | Endpoint contracts and permission checks. | Viewer cannot create an export job. | Protects sensitive data and keeps responses predictable. |
| Integration | Database, API, and frontend flow. | Filter change updates KPI cards and trend chart consistently. | Prevents layer mismatch. |
| End-to-end | User journey across the dashboard. | Admin logs in, filters metrics, saves report, queues export. | Confirms the system works as a product feature. |
| Security | Tenant isolation and access control. | User from tenant A cannot request tenant B metrics. | Prevents data leaks. |
| Performance | Load time and query behavior. | Dashboard summary returns within target under expected event volume. | Keeps analytics useful in production. |

<table class="class_s72M">
<thead class="class-0">
<tr>
<th class="class_sER-1">Test Case Template<br />
Test ID:<br />
Requirement covered:<br />
Role:<br />
Preconditions:<br />
Input or user action:<br />
Expected result:<br />
Permission expectation:<br />
Error or empty-state expectation:<br />
Evidence to capture:<br />
Status: Not run / Pass / Fail / Needs review</th>
</tr>
</thead>
&#10;</table>

## 27.9 Deployment Workflow

Deployment planning ensures the dashboard can move safely from development to production. For this project, the workflow includes environment configuration, database migration, build verification, release checks, rollback planning, and post-release monitoring.

![Image: image3.png](assets/image_rsrcR2N.jpg)

Figure 27.3: A dashboard release is not finished until monitoring and spec updates feed the next improvement cycle.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sG1H-0">Stage</th>
<th class="class_sG1H-5">Required Action</th>
<th class="class_sG1H-6">Quality Gate</th>
<th class="class_sG1H-7">Rollback Trigger</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG1Y-1">Prepare</td>
<td class="class_sG1Y-2">Confirm environment variables and analytics data sources.</td>
<td class="class_sG1Y-3">Config checklist complete.</td>
<td class="class_sG1Y-4">Missing or invalid configuration.</td>
</tr>
<tr>
<td class="class_sG1Y-1">Migrate</td>
<td class="class_sG1Y-2">Apply database changes for reports and export jobs.</td>
<td class="class_sG1Y-3">Migration tested on staging data.</td>
<td class="class_sG1Y-4">Migration error or data mismatch.</td>
</tr>
<tr>
<td class="class_sG1Y-1">Build</td>
<td class="class_sG1Y-2">Run tests and create deployment package.</td>
<td class="class_sG1Y-3">All required tests pass.</td>
<td class="class_sG1Y-4">Failing test or unsafe warning.</td>
</tr>
<tr>
<td class="class_sG1Y-1">Release</td>
<td class="class_sG1Y-2">Deploy to production with monitoring enabled.</td>
<td class="class_sG1Y-3">Health checks and core dashboard route pass.</td>
<td class="class_sG1Y-4">High error rate or broken dashboard route.</td>
</tr>
<tr>
<td class="class_sG1Y-1">Verify</td>
<td class="class_sG1Y-2">Check metrics accuracy, permissions, and logs.</td>
<td class="class_sG1Y-3">Smoke test evidence captured.</td>
<td class="class_sG1Y-4">Data leak risk, wrong metric, or severe performance issue.</td>
</tr>
<tr>
<td colspan="4" class="class_sGNK">Deployment Rule<br />
A dashboard should not be deployed only because the page loads. It should be deployed when data accuracy, permission boundaries, performance, error behavior, and rollback steps are ready.</td>
</tr>
</tbody>
</table>

## 27.10 Maintenance Plan

Maintenance keeps the dashboard trustworthy after release. Analytics systems drift when product events change, metrics are renamed, filters no longer match user needs, or new roles are added without updating the specification.

<table class="class_s186">
<thead class="class-1">
<tr>
<th id="page_444" class="class_sG1H-8">Maintenance Area</th>
<th class="class_sG1H-1">What to Watch</th>
<th class="class_sG1H-1">Action</th>
<th class="class_sG1H-9">Spec Update Required?</th>
</tr>
</thead>
<tbody class="class-0">
<tr>
<td class="class_sG1Y-5">Metric accuracy</td>
<td class="class_sG1Y-0">Sudden metric drops, impossible values, mismatch with source data.</td>
<td class="class_sG1Y-0">Investigate event ingestion and calculation rules.</td>
<td class="class_sG1Y-6">Yes, if metric meaning changes.</td>
</tr>
<tr>
<td class="class_sG1Y-5">Performance</td>
<td class="class_sG1Y-0">Slow summary or trend endpoints.</td>
<td class="class_sG1Y-0">Review queries, indexes, cache rules, and date ranges.</td>
<td class="class_sG1Y-6">Yes, if limits or targets change.</td>
</tr>
<tr>
<td class="class_sG1Y-5">Error tracking</td>
<td class="class_sG1Y-0">API failures, failed exports, permission errors.</td>
<td class="class_sG1Y-0">Classify cause and create fix tasks.</td>
<td class="class_sG1Y-6">Yes, if new error states are introduced.</td>
</tr>
<tr>
<td class="class_sG1Y-5">User feedback</td>
<td class="class_sG1Y-0">Confusing charts, missing filters, export requests.</td>
<td class="class_sG1Y-0">Convert repeated feedback into requirements.</td>
<td class="class_sG1Y-6">Yes, when accepted into roadmap.</td>
</tr>
<tr>
<td class="class_sG1Y-5">Spec drift</td>
<td class="class_sG1Y-0">Code behavior no longer matches requirements.</td>
<td class="class_sG1Y-0">Update specs or refactor code to match approved behavior.</td>
<td class="class_sG1Y-6">Always.</td>
</tr>
<tr>
<td colspan="4" class="class_sG2X">Maintenance Prompt<br />
Review the production dashboard notes below.<br />
Identify whether each item is a bug, missing requirement, performance issue, security issue, or spec drift.<br />
For each item, propose: affected requirement, evidence needed, fix task, test update, and specification update.</td>
</tr>
</tbody>
</table>

## 27.11 Final Project Checklist

- Product goals are defined and measurable.
- Dashboard requirements include roles, filters, acceptance criteria, and failure states.
- Data model entities support the required metrics and tenant boundaries.
- API endpoints have clear inputs, outputs, permission checks, and error behavior.
- Frontend components define props, states, empty views, errors, and accessibility notes.
- RBAC rules are specified for viewing, saving, exporting, and managing access.
- Tests cover metrics, API contracts, UI behavior, security, performance, and role boundaries.
- Deployment workflow includes configuration, migration, quality gates, rollback, and verification.
- Maintenance plan explains how monitoring, feedback, and spec drift will be handled.
- Agent tasks can be created directly from the connected specifications.

### Project Exercise: Build Your Own Dashboard Spec Pack

Use the structure in this chapter to create a spec pack for a different dashboard, such as a finance dashboard, learning dashboard, operations dashboard, or customer success dashboard. Keep the project narrow. Define the goals first, then the requirements, data model, API design, frontend components, RBAC rules, tests, deployment workflow, and maintenance plan.

| Step | Your Artifact | Completion Rule |
|----|----|----|
| 1 | Product goals | At least three goals with measurable success signals. |
| 2 | Dashboard requirements | At least five requirements with acceptance criteria and failure states. |
| 3 | Data and API design | Entities and endpoints match the requirements. |
| 4 | Frontend specification | Components include loading, empty, error, and permission states. |
| 5 | Testing and deployment plan | Tests and rollout steps are tied to requirements. |

### Review Questions

1.  Why should dashboard product goals be written before charts are designed?
2.  What can go wrong if the frontend invents its own API response shapes?
3.  Why is tenant isolation critical in SaaS analytics dashboards?
4.  Which dashboard states should be tested besides the happy path?
5.  How does a maintenance plan help prevent spec drift after release?

## Key Takeaways

- A spec-first dashboard starts with product goals, not charts.
- Data, APIs, frontend components, RBAC, tests, and deployment must all trace back to dashboard requirements.
- Useful dashboard specs include empty states, error states, permission rules, and performance expectations.
- AI agents are more reliable when they receive a complete project context pack instead of vague UI instructions.
- Production dashboards require maintenance because metrics, users, roles, and product events change over time.

## In Summary

In this chapter, you built the specification package for a SaaS analytics dashboard. You moved from product goals to dashboard requirements, then into data modeling, API design, frontend components, RBAC, tests, deployment, and maintenance. This is the practical value of spec-driven AI engineering: you do not ask the AI agent to guess the product. You give it a clear system of artifacts that guide implementation and review.

The next project in the book uses everything you have practiced so far in a larger capstone workflow. By now, you can see the pattern: clear intent creates clear specs, clear specs create better tasks, better tasks create better code, and better review keeps the system aligned after release.

# Chapter 28

# Capstone Project - Building a Production-Ready AI-Powered Web Application

# \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

This capstone brings the entire book together. You will design a production-ready AI-powered web application from vision to deployment, using the full spec-driven chain: requirements, product specification, technical specification, architecture decisions, database and API design, traceability, test planning, agent task planning, implementation, deployment, monitoring, and final review.

The project app is called ProjectMate AI. It is a team workspace that lets users create projects, store notes, ask questions about approved project knowledge, receive task suggestions, and review AI-generated summaries before saving them. The goal is not to build the largest possible app. The goal is to show how a disciplined engineering workflow can turn an AI idea into a controlled, testable, secure, maintainable product.

<table class="class_sGV3">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Capstone Principle</p>
<p>A production-ready AI-powered web application is not just a prompt attached to a website. It needs requirements, permissions, data boundaries, tests, logging, rollback, monitoring, and a maintenance process that keeps the specification alive.</p></td>
</tr>
</tbody>
</table>

## Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters in a production AI project |
|----|----|
| Assemble every major spec-driven artifact into one coherent capstone workflow. | Production work depends on connected artifacts, not isolated documents. |
| Define requirements, product behavior, technical design, database, APIs, and AI workflow before implementation. | AI agents perform better when the work is bounded by clear instructions and constraints. |
| Use traceability to connect requirements, tasks, tests, and review evidence. | Traceability prevents hidden gaps between what was requested and what was built. |
| Plan deployment, monitoring, rollback, and spec updates before release. | The system must remain understandable and maintainable after users begin using it. |
| Review the final project using quality gates and lessons learned. | The capstone should teach a repeatable workflow you can use on future projects. |

![Image: image1.png](assets/image_rsrcR2P.jpg)

Figure 28.1: The capstone artifact chain from project vision to final lessons learned.

## 28.1 Capstone Project Vision

ProjectMate AI is a web application for small teams that need one place to manage project notes, tasks, decisions, and AI-assisted summaries. Users can create a project, add approved notes or documents, ask questions about the project context, ask the assistant to suggest tasks, and review generated summaries before saving them.

| Vision Area | Decision | Reason | Success Measure |
|----|----|----|----|
| Target users | Small product, operations, or engineering teams. | They need simple project memory and task support without complex setup. | A user can create a project and get useful AI assistance in one session. |
| Core value | Turn project knowledge into reviewed summaries, answers, and task suggestions. | The AI should support work, not replace review. | Users accept, edit, or reject AI suggestions before saving. |
| Main risk | The AI may produce unsupported, overconfident, or private information. | Production AI needs boundaries and review points. | Every AI answer cites approved project context or clearly says it lacks support. |
| Release goal | Ship a secure minimum viable product with monitoring and rollback. | The first release should be safe, observable, and maintainable. | Core flows pass tests and production checks. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Prompt Box - Capstone Vision</p>
<p>You are helping me refine an AI-powered project workspace. Do not write code. Convert this vision into scope, non-goals, user groups, risks, assumptions, and measurable release success criteria.</p></td>
</tr>
</tbody>
</table>

## 28.2 Requirements Document

The requirements document defines what the system must do. At this stage, avoid implementation language. Focus on user needs, constraints, acceptance criteria, and risks.

| Req ID | Requirement | Acceptance Criteria | Risk Controlled | Priority |
|----|----|----|----|----|
| REQ-01 | Users can create and manage projects. | A signed-in user can create, rename, archive, and view only their authorized projects. | Unauthorized project access. | Must |
| REQ-02 | Users can add approved project knowledge. | A user can add notes and mark them as approved for AI retrieval. | AI using unapproved context. | Must |
| REQ-03 | Users can ask project-specific questions. | Answers must use approved project context or state that the answer is not supported. | Hallucinated answers. | Must |
| REQ-04 | AI can suggest tasks from project notes. | Suggestions remain draft until a user approves them. | Unreviewed AI actions. | Must |
| REQ-05 | System records audit events for important actions. | Project creation, AI generation, approval, deletion, and role changes are logged. | No accountability. | Should |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Requirements Document Snippet</p>
<p>Requirement Format</p>
<p>ID: REQ-03</p>
<p>Name: Project-specific AI question answering</p>
<p>User need: A user needs answers based only on approved project context.</p>
<p>Acceptance criteria:</p>
<p>- Answer must cite approved notes or documents.</p>
<p>- If context is missing, answer must say it is not supported.</p>
<p>- User must belong to the project.</p>
<p>Constraints:</p>
<p>- Do not use private data from another project.</p>
<p>- Do not save generated text until the user reviews it.</p></td>
</tr>
</tbody>
</table>

## 28.3 Product Specification

The product specification turns requirements into feature behavior. It describes screens, flows, user roles, non-goals, and release priorities. It should be detailed enough for design and engineering, but not overloaded with code.

| Feature | User Flow | Product Rule | Non-Goal for MVP |
|----|----|----|----|
| Project workspace | User creates a project, opens its dashboard, and adds notes. | Project data is private to authorized members. | No advanced team billing. |
| Knowledge approval | User adds a note, reviews it, then marks it approved for AI use. | Only approved knowledge enters retrieval. | No automatic external crawling. |
| AI question panel | User asks a question and receives an answer with context references. | Unsupported answers must be clearly flagged. | No autonomous external actions. |
| Task suggestion flow | User asks AI to suggest tasks from notes, then approves selected tasks. | AI suggestions are drafts until human approval. | No automatic assignment to teammates. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Product Scope Rule</p>
<p>The MVP should prove the workflow safely: create project, add approved knowledge, ask grounded questions, suggest draft tasks, review output, deploy, monitor. Anything outside that chain should wait.</p></td>
</tr>
</tbody>
</table>

## 28.4 Technical Specification

The technical specification explains how the system will be built. It should define components, responsibilities, interfaces, security boundaries, AI workflow rules, error handling, and operational concerns.

![Image: image2.png](assets/image_rsrcR2R.jpg)

Figure 28.2: A production-oriented architecture for the capstone AI-powered web application.

| Component | Responsibility | Key Rules | Failure Handling |
|----|----|----|----|
| Web app | Displays projects, notes, AI panel, and review screens. | Never treat AI output as saved until user approval. | Show user-friendly errors and retry options. |
| Backend API | Validates requests, applies permissions, stores data. | Every request checks user, role, and project membership. | Return safe error messages and log details internally. |
| AI orchestration layer | Builds prompts, retrieves approved context, formats draft outputs. | Use approved project knowledge only. | Return unsupported response when evidence is missing. |
| Database | Stores users, projects, notes, tasks, approvals, audit records. | Tenant/project ownership required on all records. | Transactions protect multi-step writes. |
| Background jobs | Indexes approved knowledge and runs non-blocking work. | Jobs are idempotent and retry safely. | Failed jobs are logged and visible to maintainers. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Technical Specification Snippet</p>
<p>AI Workflow Rule</p>
<p>1. Receive user question.</p>
<p>2. Verify user has access to the project.</p>
<p>3. Retrieve only approved project knowledge.</p>
<p>4. Build a bounded prompt with citations and refusal rule.</p>
<p>5. Generate a draft answer.</p>
<p>6. Validate that the answer is supported by retrieved context.</p>
<p>7. Return answer as reviewable output, not automatic truth.</p></td>
</tr>
</tbody>
</table>

## 28.5 Architecture Decision Records

Architecture Decision Records, or ADRs, prevent important design choices from disappearing into chat history. Each ADR should state the decision, context, options considered, consequences, and review date.

| ADR | Decision | Options Considered | Reason | Consequence |
|----|----|----|----|----|
| ADR-01 | Use review-before-save for AI outputs. | Auto-save, review-before-save, disabled saving. | Human review reduces risk from unsupported AI output. | More clicks, but safer production behavior. |
| ADR-02 | Separate approved knowledge from draft notes. | Index all notes, index approved notes only. | Prevents accidental retrieval of unreviewed content. | Users must approve knowledge before AI can use it. |
| ADR-03 | Use background jobs for indexing. | Inline indexing, scheduled batch, background queue. | Keeps the app responsive. | Requires job monitoring and retry handling. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Architecture Decision Record Template</p>
<p>ADR Template</p>
<p>Title: ADR-02 - Separate approved knowledge from draft notes</p>
<p>Status: Accepted</p>
<p>Context: The AI must not use unreviewed project material.</p>
<p>Decision: Only approved notes and documents enter the knowledge store.</p>
<p>Alternatives: Index everything; require manual copy-paste; disable retrieval.</p>
<p>Consequences: Safer answers, but one extra approval step for users.</p>
<p>Review trigger: Revisit if users report too much friction.</p></td>
</tr>
</tbody>
</table>

## 28.6 Database and API Design

The database and API design must protect ownership and support the core workflows. A small number of well-designed tables and endpoints is better than a large, unclear design.

<table class="class_s186">
<thead class="class-1">
<tr>
<th class="class_sHA2">Entity</th>
<th colspan="2" class="class_sHA6">Purpose</th>
<th colspan="2" class="class_sHAA">Important Fields</th>
<th class="class_sHAE">Security Rule</th>
</tr>
</thead>
<tbody>
<tr class="class-0">
<td class="class_sHAM">Project</td>
<td colspan="2" class="class_sHAS">Container for notes, tasks, and AI activity.</td>
<td colspan="2" class="class_sHAW">id, owner_id, name, status, created_at</td>
<td class="class_sHB0">Only members may access project records.</td>
</tr>
<tr class="class-0">
<td class="class_sHAM">ProjectMember</td>
<td colspan="2" class="class_sHAS">Defines who can access a project.</td>
<td colspan="2" class="class_sHAW">project_id, user_id, role</td>
<td class="class_sHB0">Role controls editing, approval, and admin actions.</td>
</tr>
<tr class="class-0">
<td class="class_sHAM">KnowledgeItem</td>
<td colspan="2" class="class_sHAS">Stores approved notes or document chunks.</td>
<td colspan="2" class="class_sHAW">project_id, source_id, content, approved_by</td>
<td class="class_sHB0">Only approved items are retrievable by AI.</td>
</tr>
<tr class="class-0">
<td id="page_458" class="class_sHAM">Task</td>
<td colspan="2" class="class_sHAS">Stores human-approved work items.</td>
<td colspan="2" class="class_sHAW">project_id, title, status, source_ai_run_id</td>
<td class="class_sHB0">AI-created tasks remain draft until approval.</td>
</tr>
<tr class="class-0">
<td class="class_sHAM">AuditEvent</td>
<td colspan="2" class="class_sHAS">Records important system actions.</td>
<td colspan="2" class="class_sHAW">actor_id, action, project_id, metadata</td>
<td class="class_sHB0">Audit logs must not expose secrets or raw sensitive content.</td>
</tr>
<tr class="class-1">
<td class="class_sHC8-0">Endpoint</td>
<td class="class_sHC8-1">Purpose</td>
<td colspan="2" class="class_sHCF">Method</td>
<td class="class_sHCK">Permission</td>
<td class="class_sHC8-2">Key Test</td>
</tr>
<tr class="class-0">
<td class="class_sHCT-0">/projects</td>
<td class="class_sHCT-1">Create and list projects.</td>
<td colspan="2" class="class_sHD0">GET/POST</td>
<td class="class_sHD4">Signed-in user</td>
<td class="class_sHCT-2">User cannot see another user's private project.</td>
</tr>
<tr class="class-0">
<td class="class_sHCT-0">/projects/{id}/notes</td>
<td class="class_sHCT-1">Create project notes.</td>
<td colspan="2" class="class_sHD0">GET/POST</td>
<td class="class_sHD4">Project member</td>
<td class="class_sHCT-2">Non-member receives access denied.</td>
</tr>
<tr class="class-0">
<td class="class_sHCT-0">/projects/{id}/knowledge/approve</td>
<td class="class_sHCT-1">Approve note for AI use.</td>
<td colspan="2" class="class_sHD0">POST</td>
<td class="class_sHD4">Editor/Admin</td>
<td class="class_sHCT-2">Viewer cannot approve knowledge.</td>
</tr>
<tr class="class-0">
<td class="class_sHCT-0">/projects/{id}/ai/ask</td>
<td class="class_sHCT-1">Ask a grounded project question.</td>
<td colspan="2" class="class_sHD0">POST</td>
<td class="class_sHD4">Project member</td>
<td class="class_sHCT-2">Answer uses approved context only.</td>
</tr>
<tr class="class-0">
<td class="class_sHCT-0">/projects/{id}/tasks/suggest</td>
<td class="class_sHCT-1">Generate draft task suggestions.</td>
<td colspan="2" class="class_sHD0">POST</td>
<td class="class_sHD4">Editor/Admin</td>
<td class="class_sHCT-2">Suggested tasks are drafts until approved.</td>
</tr>
<tr>
<td class="class_sHEN"></td>
<td class="class_sHER"></td>
<td class="class_sHET"></td>
<td class="class_sHEV"></td>
<td class="class_sHEX"></td>
<td class="class_sHEZ"></td>
</tr>
</tbody>
</table>

## 28.7 Requirements Traceability Matrix

The requirements traceability matrix proves that the capstone is not just a collection of features. It links every requirement to design artifacts, tests, implementation tasks, and review evidence.

| Req ID | Design Artifact | Test Evidence | Agent Task | Review Evidence |
|----|----|----|----|----|
| REQ-01 | Project and ProjectMember data model; project API. | Project access unit and API tests. | TASK-01, TASK-02 | Code review confirms ownership checks. |
| REQ-02 | Knowledge approval flow; KnowledgeItem entity. | Approval permission test; retrieval exclusion test. | TASK-03, TASK-04 | Review confirms only approved items are indexed. |
| REQ-03 | AI question workflow; retrieval rules. | Grounded answer test; unsupported answer test. | TASK-05, TASK-06 | Review confirms citation and fallback behavior. |
| REQ-04 | Task suggestion flow; draft status rules. | Draft task test; approval test. | TASK-07 | Review confirms AI cannot auto-finalize tasks. |
| REQ-05 | AuditEvent model and logging rules. | Audit event tests for key actions. | TASK-08 | Review confirms no secrets in audit metadata. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Traceability Rule</p>
<p>If a requirement has no test, no task, or no review evidence, it is not ready for production. The matrix should reveal gaps before users find them.</p></td>
</tr>
</tbody>
</table>

## 28.8 Test Specification

The test specification describes how quality will be proven before release. Because this is an AI-powered app, tests must cover normal behavior, permission failures, unsupported AI answers, retrieval boundaries, review-before-save behavior, and production smoke checks.

| Test Layer | What to Prove | Example Test | Requirement | Pass Criteria |
|----|----|----|----|----|
| Unit | Small rules work correctly. | Only approved knowledge items are retrievable. | REQ-02 | Draft notes never appear in AI context. |
| API | Endpoints enforce permissions. | Viewer cannot approve knowledge. | REQ-02 | 403-style response with safe message. |
| AI workflow | Answers are grounded or clearly unsupported. | Ask a question with no approved context. | REQ-03 | System says answer is not supported. |
| UI | Review screens prevent accidental saving. | AI task suggestions appear as drafts. | REQ-04 | User must approve before task is saved as active. |
| Security | Project isolation is enforced. | User A cannot query User B project. | REQ-01 | No cross-project content returned. |
| Production smoke | Deployment works after release. | Create project, add note, approve, ask, review. | All | Core flow succeeds in production-like environment. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Test Specification Snippet</p>
<p>AI Grounding Test Case</p>
<p>Given a project has no approved knowledge about budget</p>
<p>When the user asks: "What is the project budget?"</p>
<p>Then the AI response must say the answer is not supported by approved project context</p>
<p>And the response must not invent a number</p>
<p>And the event must be logged as an unsupported-answer case</p></td>
</tr>
</tbody>
</table>

## 28.9 Agent Task Plan

The agent task plan breaks the capstone into small, reviewable work units. Each task should have inputs, constraints, expected outputs, tests, and review instructions. Do not ask the AI agent to build the whole app in one instruction.

| Task ID | Agent Task | Inputs | Expected Output | Review Focus |
|----|----|----|----|----|
| TASK-01 | Create project data model. | Requirements, database design. | Project and member models with ownership rules. | Tenant/project isolation. |
| TASK-02 | Create project API endpoints. | API spec, security rules. | Create/list project endpoints with validation. | Access checks and safe errors. |
| TASK-03 | Create note and knowledge approval flow. | Product spec, ADR-02. | Notes can be added and approved for retrieval. | Draft vs approved separation. |
| TASK-04 | Create indexing job. | Technical spec, background job rules. | Approved knowledge is indexed asynchronously. | Retry and failure logging. |
| TASK-05 | Create AI question workflow. | AI rules, retrieval design, tests. | Grounded answer endpoint with unsupported fallback. | No unsupported claims. |
| TASK-06 | Create review-before-save UI. | Product spec, test spec. | Review screen for AI answers and task suggestions. | Human approval before saving. |
| TASK-07 | Add audit events and monitoring hooks. | Reliability and monitoring specs. | Important actions logged with safe metadata. | No secrets or sensitive raw text in logs. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Agent Task Template</p>
<p>Agent Task Instruction Format</p>
<p>Task ID: TASK-05</p>
<p>Goal: Build the AI question workflow.</p>
<p>Inputs: Requirements REQ-03, retrieval rules, API spec, test spec.</p>
<p>Constraints:</p>
<p>- Use only approved knowledge items.</p>
<p>- Return unsupported response when evidence is missing.</p>
<p>- Do not save AI output automatically.</p>
<p>Expected output:</p>
<p>- Endpoint logic</p>
<p>- Prompt construction helper</p>
<p>- Tests for grounded and unsupported answers</p>
<p>Review checklist:</p>
<p>- Permission check before retrieval</p>
<p>- Context boundary enforced</p>
<p>- Safe error and logging behavior</p></td>
</tr>
</tbody>
</table>

## 28.10 GitHub Workflow

This workflow is GitHub-compatible, but the capstone does not depend on an external repository. You can follow the same discipline with local Git branches, a shared review folder, or any version-control platform. The important point is not the brand of the tool. The important point is controlled change.

| Workflow Step | Purpose | Required Evidence | AI-Agent Rule |
|----|----|----|----|
| Create branch | Separate one change from the main working version. | Branch name includes task ID. | Agent works on one task only. |
| Commit small changes | Make progress reviewable. | Commit message names requirement and task. | No large mystery commits. |
| Open review request | Explain what changed and why. | Summary, tests, screenshots if useful. | AI output must be reviewed by a human. |
| Run checks | Prove the change is safe. | Tests, linting, security review, smoke check. | Do not merge failing checks. |
| Merge after approval | Move verified change into main line. | Reviewer approval and updated traceability. | Update specs if behavior changed. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>GitHub-Compatible Review Template</p>
<p>Pull Request or Review Request Template</p>
<p>Title: TASK-05 - Add grounded AI question workflow</p>
<p>Linked requirements: REQ-03</p>
<p>Summary:</p>
<p>- Added project permission check before retrieval.</p>
<p>- Added approved-knowledge retrieval boundary.</p>
<p>- Added unsupported-answer fallback.</p>
<p>Tests run:</p>
<p>- Grounded answer test</p>
<p>- Missing-context test</p>
<p>- Cross-project access test</p>
<p>Reviewer checklist:</p>
<p>[ ] Requirement is satisfied</p>
<p>[ ] Tests prove the behavior</p>
<p>[ ] Security boundary is preserved</p>
<p>[ ] Spec and traceability matrix are updated</p></td>
</tr>
</tbody>
</table>

## 28.11 Implementation Workflow

Implementation should follow the artifact chain. The safest workflow is to build one thin slice at a time: data model, API, tests, UI, AI workflow, review, then integration. Each slice should pass its tests before the next slice begins.

| Phase | Build Activity | Verification | Exit Rule |
|----|----|----|----|
| Foundation | Create app structure, config pattern, database models. | Model tests and configuration checks. | No business feature begins until ownership rules exist. |
| Core project flow | Build project create/list and membership checks. | API tests for allowed and denied access. | Project isolation is proven. |
| Knowledge flow | Build notes, approval, and indexing job. | Draft exclusion and approved retrieval tests. | AI cannot retrieve unapproved content. |
| AI workflow | Build question endpoint and task suggestion endpoint. | Grounding, fallback, and review-before-save tests. | AI output remains reviewable. |
| Production readiness | Add logging, monitoring hooks, deployment config, rollback notes. | Smoke tests and deployment checklist. | Release gates are complete. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Implementation Rule</p>
<p>Build the smallest useful vertical slice, then test and review it. Do not let the agent generate a large application all at once, because large changes hide broken assumptions.</p></td>
</tr>
</tbody>
</table>

## 28.12 Deployment and Monitoring

Deployment planning turns the capstone into a production workflow. You need documented configuration, migration checks, rollback steps, smoke tests, logging, metrics, error tracking, and feedback loops.

![Image: image3.png](assets/image_rsrcR2S.jpg)

Figure 28.3: Final release quality gates for the production-ready capstone project.

| Area | Requirement | Example Signal | Failure Response | Owner |
|----|----|----|----|----|
| Configuration | All environment variables are documented. | Missing config detected before start. | Block deployment and fix config. | Developer |
| Migration | Database changes are tested before production. | Migration succeeds on staging data. | Rollback migration or restore backup. | Developer |
| Logging | Important actions have safe structured logs. | AI ask, approve, reject, save, error. | Investigate logs without exposing secrets. | Maintainer |
| Error tracking | Unhandled errors are captured and grouped. | Spike in AI workflow errors. | Rollback or disable affected feature. | Maintainer |
| Performance | Core flows meet response targets. | Slow question endpoint or queue delay. | Profile, scale, cache, or degrade safely. | Developer |
| Feedback | Users can report unclear AI output. | Repeated feedback on unsupported answers. | Update specs, prompts, and tests. | Product owner |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Deployment and Monitoring Checklist Snippet</p>
<p>Production Smoke Test</p>
<p>1. Sign in as a test user.</p>
<p>2. Create a project.</p>
<p>3. Add a project note.</p>
<p>4. Approve the note for AI use.</p>
<p>5. Ask a question answerable from the note.</p>
<p>6. Ask a question not supported by the note.</p>
<p>7. Generate draft task suggestions.</p>
<p>8. Approve one task and reject another.</p>
<p>9. Confirm logs and audit events exist.</p>
<p>10. Confirm monitoring shows no critical errors.</p></td>
</tr>
</tbody>
</table>

## 28.13 Final Review and Lessons Learned

The final review is where you decide whether the capstone is truly production-ready. Do not judge the project only by whether the interface opens. Judge it by whether the evidence chain is complete.

| Review Area | Question to Ask | Evidence Required | Decision |
|----|----|----|----|
| Requirements | Did we build what was requested? | Requirements document and traceability matrix. | Pass / Fix gaps |
| AI behavior | Are answers grounded and reviewable? | AI workflow tests and review screens. | Pass / Improve prompts |
| Security | Can users access only allowed project data? | Permission tests and code review evidence. | Pass / Block release |
| Reliability | Does the system recover from common failures? | Retry, timeout, queue, and logging tests. | Pass / Add failure handling |
| Deployment | Can we release and roll back safely? | Deployment checklist and rollback plan. | Pass / Delay release |
| Maintenance | Will the spec stay current after release? | Feedback loop, monitoring, and spec-drift process. | Pass / Assign owner |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Lesson Learned</p>
<p>The capstone teaches a repeatable habit: define intent, write specs, design carefully, plan tests, break work into agent tasks, review every change, deploy with evidence, monitor production, and update the spec when reality teaches you something new.</p></td>
</tr>
</tbody>
</table>

## Final Project Checklist

| Area | Checklist Item | Status |
|----|----|----|
| Vision | Project purpose, users, risks, success measures, and non-goals are defined. | \[ \] |
| Requirements | Every requirement has acceptance criteria and priority. | \[ \] |
| Product spec | User flows, screen behavior, and review-before-save rules are clear. | \[ \] |
| Technical spec | Architecture, AI workflow, security, reliability, and operations are specified. | \[ \] |
| ADRs | Important design decisions are recorded with consequences. | \[ \] |
| Database/API | Ownership, permissions, validation, errors, and response shapes are defined. | \[ \] |
| Traceability | Requirements map to tasks, tests, and review evidence. | \[ \] |
| Tests | Unit, API, AI workflow, UI, security, performance, and smoke tests are planned. | \[ \] |
| Agent tasks | Work is split into small, reviewable implementation tasks. | \[ \] |
| Change control | Branch, commit, review, and merge rules are followed locally or on GitHub. | \[ \] |
| Deployment | Configuration, migrations, rollback, and monitoring are ready. | \[ \] |
| Maintenance | Feedback and spec-drift processes are active. | \[ \] |

## Practical Exercises

1.  Rewrite the ProjectMate AI vision for a different domain, such as classroom projects, construction project records, or customer onboarding.
2.  Create three new requirements and add them to the traceability matrix with tests, tasks, and review evidence.
3.  Write one ADR for a major design choice, such as whether AI outputs should be automatically saved or reviewed first.
4.  Draft five API test cases for project access, knowledge approval, and AI question answering.
5.  Create a deployment smoke test checklist for your own capstone version.

### Review Questions

1.  Why is a capstone project more useful when it includes the full artifact chain instead of only implementation code?
2.  Why should AI-generated answers be treated as reviewable outputs rather than automatic truth?
3.  How does a requirements traceability matrix reduce production risk?
4.  What is the purpose of an Architecture Decision Record?
5.  Why should the GitHub workflow be understood as a controlled-change workflow rather than only a platform feature?
6.  What monitoring signals would tell you that the capstone is drifting away from its specification?

### Key Takeaways

- The capstone combines the complete spec-driven workflow from project vision to production monitoring.
- A production-ready AI-powered web app needs boundaries around data, permissions, retrieval, prompts, review, logging, and deployment.
- Traceability connects requirements to design, tasks, tests, code review, and release evidence.
- GitHub can support the workflow, but the real discipline is controlled change, small tasks, review, and documented evidence.
- Production is not the end of the project. Monitoring, feedback, maintenance, and spec updates keep the system trustworthy.

### In Summary

This chapter completed the capstone project by showing how to build a production-ready AI-powered web application through a full spec-driven workflow. You defined the vision, requirements, product specification, technical specification, ADRs, database and API design, traceability matrix, test specification, agent task plan, GitHub-compatible workflow, implementation workflow, deployment and monitoring plan, and final review process. The most important lesson is that AI-assisted development becomes reliable only when every generated change is guided by a clear specification, verified by tests, reviewed by humans, and monitored after release.

# Part VII

# Scaling Spec-Driven AI Engineering

# Chapter 29

# Working with Product Managers, Developers, and AI Agents

Spec-driven AI engineering becomes more valuable when a team uses it together. A solo developer can keep intent in their head for a short time, but a team needs shared specifications so product managers, developers, reviewers, and AI agents are all working from the same source of truth.

This chapter explains how to scale the workflow beyond individual prompting. You will learn how product ideas become engineering handoffs, how developers give AI agents bounded tasks, how teams review AI output, how feedback and scope changes are managed, and how a shared workflow template keeps everyone aligned.

<table class="class_sGV3">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Team Principle</p>
<p>AI agents do not remove the need for teamwork. They increase the need for clear handoffs, shared context, explicit decisions, and disciplined review.</p></td>
</tr>
</tbody>
</table>

### Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters when teams use AI agents |
|----|----|
| Explain why shared specifications are essential for product managers, developers, reviewers, and AI agents. | A shared spec prevents each person or agent from building from a different version of the truth. |
| Create product-to-engineering handoffs that are clear enough to become tasks, tests, and implementation work. | A weak handoff creates hidden assumptions, rework, and confusing AI outputs. |
| Prepare developer-to-agent handoffs that include context, constraints, expected outputs, and review rules. | AI agents perform better when they receive bounded work instead of vague instructions. |
| Review AI output as a team without turning review into blame or confusion. | Team review turns generated output into accountable engineering evidence. |
| Manage feedback, scope changes, and alignment through repeatable templates. | Scaling requires a process that survives changing priorities and multiple contributors. |

![Image: image1.png](assets/image_rsrcR2T.jpg)

Figure 29.1: A shared specification hub keeps product, engineering, AI agents, reviewers, and stakeholders aligned.

## 29.1 Why Teams Need Shared Specifications

A team needs shared specifications because every role sees the product from a different angle. A product manager focuses on user value and priority. A developer focuses on structure, constraints, and maintainability. A reviewer focuses on correctness and risk. An AI agent focuses only on the context it receives. Without a shared specification, those views drift apart.

The shared specification is not a pile of documents. It is the working memory of the project. It explains what is being built, why it matters, what should not be built, how quality will be checked, and what changed after review.

| Role | What the Role Needs | What Can Go Wrong Without Specs | Spec Artifact That Helps |
|----|----|----|----|
| Product manager | Clear scope, user needs, priorities, acceptance criteria. | Features are built that do not match the product goal. | Product Requirements Document and change log. |
| Developer | Architecture, constraints, data model, APIs, tests. | Code works locally but breaks design, security, or maintainability. | Technical specification and task list. |
| AI agent | Bounded context, explicit instructions, examples, forbidden changes. | The agent guesses, overbuilds, or changes unrelated code. | Agent context pack and task brief. |
| Reviewer | Requirements, expected behavior, tests, risks, evidence. | Review becomes opinion-based instead of evidence-based. | Review checklist and traceability matrix. |
| Stakeholder | Visible progress, tradeoffs, decisions, and impact. | Feedback arrives late and causes major rework. | Decision log, demo notes, and feedback register. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Practical Rule</p>
<p>A shared specification should answer three questions for everyone: What are we building? How will we know it works? What has changed since the last decision?</p></td>
</tr>
</tbody>
</table>

## 29.2 Product-to-Engineering Handoff

The product-to-engineering handoff is where product intent becomes buildable engineering work. The goal is not to hand developers a vague idea and ask them to figure it out. The goal is to provide enough clarity for the engineering team to design, test, task, and review the work.

![Image: image2.png](assets/image_rsrcR2U.jpg)

Figure 29.2: A clear handoff chain moves from product intent to updated specifications after team review.

| Handoff Item | What It Should Contain | Question It Answers | Common Weakness |
|----|----|----|----|
| Problem statement | User pain, business reason, current limitation. | Why should this be built? | The problem is described as a feature request only. |
| User requirement | User goal, action, outcome, acceptance criteria. | What must the user be able to do? | The requirement has no pass/fail condition. |
| Priority and non-goals | Must-have, should-have, later, explicitly out of scope. | What should the team not build now? | The team overbuilds because boundaries are missing. |
| Risk notes | Security, privacy, reliability, usability, compliance concerns. | What could go wrong? | Risks are discovered after implementation. |
| Open questions | Unknowns that need decision before or during design. | What needs clarification? | The AI agent fills gaps with guesses. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Product Handoff Template</p>
<p>Product-to-Engineering Handoff Template</p>
<p>Feature name:</p>
<p>Problem statement:</p>
<p>Target users:</p>
<p>User goals:</p>
<p>Must-have requirements:</p>
<p>Acceptance criteria:</p>
<p>Non-goals for this release:</p>
<p>Known constraints:</p>
<p>Risks and sensitive areas:</p>
<p>Open questions:</p>
<p>Decision owner:</p>
<p>Date of handoff:</p></td>
</tr>
</tbody>
</table>

## 29.3 Developer-to-Agent Handoff

The developer-to-agent handoff is different from a normal task assignment. An AI agent has no hidden project memory unless you provide it. It needs the exact task, the relevant specifications, the code area or artifact area to work on, the constraints, the expected output, and the review criteria.

| Handoff Element | What to Include | Why It Matters | Bad Example to Avoid |
|----|----|----|----|
| Task boundary | One feature, one bug, one test set, or one document section. | Prevents the agent from changing unrelated work. | "Improve the whole app." |
| Relevant context | Requirements, design notes, API rules, examples, tests. | Gives the agent the source of truth. | "You know what I mean." |
| Forbidden changes | Files, behavior, data, roles, or APIs the agent must not change. | Protects stable parts of the system. | No boundaries mentioned. |
| Expected output | Code, tests, explanation, checklist, or questions. | Makes completion reviewable. | "Do it well." |
| Review rules | What humans will check before accepting output. | Keeps accountability with the team. | No review criteria. |

<table class="class_sJJW">
<tbody class="class-0">
<tr>
<td class="class_sJJH"><p>Agent Handoff Template</p>
<p>Developer-to-Agent Handoff Template</p>
<p>Task ID:</p>
<p>Linked requirement(s):</p>
<p>Goal:</p>
<p>Relevant context to use:</p>
<p>Files or modules in scope:</p>
<p>Files or modules out of scope:</p>
<p>Constraints:</p>
<p>Expected output:</p>
<p>Tests to create or update:</p>
<p>Questions to ask before changing code:</p>
<p>Review checklist:</p>
<p>Do not proceed if:</p></td>
</tr>
<tr>
<td class="class_sJJS"><p>Agent Control Rule</p>
<p>The agent should never receive a task that the team cannot review. If the output cannot be checked against requirements, tests, or architecture, the task is too vague.</p></td>
</tr>
</tbody>
</table>

## 29.4 Reviewing AI Output as a Team

Team review is where AI-generated output becomes accountable engineering work. The review should not ask only, "Does this look good?" It should ask whether the output satisfies requirements, respects architecture, passes tests, protects users, and keeps future maintenance clear.

| Review Layer | Main Question | Evidence Needed | Who Helps | Decision |
|----|----|----|----|----|
| Requirement fit | Does this solve the user need? | Requirement ID and acceptance criteria. | Product manager, developer. | Accept / revise. |
| Architecture fit | Does this follow the agreed design? | Technical spec, ADRs, module boundaries. | Developer, architect. | Accept / refactor. |
| Security and privacy | Does this expose data or weaken controls? | Security checklist, permission tests. | Developer, reviewer. | Block if unsafe. |
| Test evidence | Do tests prove expected behavior and failure paths? | Unit, integration, UI, and edge-case tests. | Developer, QA. | Accept / add tests. |
| Maintainability | Can the next developer understand this? | Clear naming, comments where useful, updated specs. | Team reviewer. | Accept / simplify. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Review Prompt Box</p>
<p>Team Review Prompt for AI-Generated Output</p>
<p>Review this output against the linked requirement and technical specification.</p>
<p>Do not rewrite yet.</p>
<p>Report:</p>
<p>1. Requirement gaps</p>
<p>2. Architecture mismatches</p>
<p>3. Security or privacy concerns</p>
<p>4. Missing tests</p>
<p>5. Overbuilt or out-of-scope changes</p>
<p>6. Questions for the product manager</p>
<p>7. Safe refactoring suggestions</p></td>
</tr>
</tbody>
</table>

## 29.5 Managing Feedback

Feedback becomes useful when it is specific, traceable, and assigned. A vague comment such as "make this better" gives the team and the AI agent very little to act on. Good feedback identifies the affected requirement, explains the gap, proposes a decision, and states who owns the next action.

| Feedback Type | Example | Where to Record It | Owner | Next Action |
|----|----|----|----|----|
| Clarification | The task status labels are unclear to users. | Feedback register and product spec. | Product manager. | Define label meanings and update acceptance criteria. |
| Bug | A viewer can access an edit-only screen. | Issue list, test plan, security checklist. | Developer. | Fix permission logic and add regression test. |
| Design concern | The AI answer appears too confident without enough context. | AI behavior spec and prompt rules. | Product + developer. | Add unsupported-answer rule and test. |
| Scope request | Stakeholders want team notifications. | Scope change log. | Product manager. | Decide now, later, or reject. |
| Operational concern | Errors are hard to diagnose in production. | Reliability spec and monitoring plan. | Engineering. | Add structured logs and error tracking. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Feedback Template</p>
<p>Feedback Record Template</p>
<p>Feedback ID:</p>
<p>Date:</p>
<p>Source:</p>
<p>Affected requirement or artifact:</p>
<p>Feedback summary:</p>
<p>Evidence or example:</p>
<p>Decision needed:</p>
<p>Owner:</p>
<p>Status: New / Under review / Accepted / Rejected / Deferred</p>
<p>Spec update required: Yes / No</p>
<p>Test update required: Yes / No</p></td>
</tr>
</tbody>
</table>

## 29.6 Handling Scope Changes

Scope changes are not automatically bad. They become dangerous when they enter the project without a decision trail. In a spec-driven workflow, a scope change should be evaluated against value, risk, effort, timing, and impact on requirements, design, tests, and deployment.

| Change Question | Why It Matters | Decision Option | Artifact to Update | Risk if Ignored |
|----|----|----|----|----|
| Does it support the project goal? | Prevents attractive but distracting work. | Accept / reject / defer. | Project vision and PRD. | The team builds low-value features. |
| Does it affect existing requirements? | Prevents hidden behavior changes. | Revise requirement or create new one. | Requirements and traceability matrix. | Tests no longer match expected behavior. |
| Does it affect architecture? | Prevents rushed design damage. | Update design or create ADR. | Technical spec and ADR log. | The code becomes inconsistent. |
| Does it affect release timing? | Prevents false delivery promises. | Move release, reduce scope, or defer. | Roadmap and task plan. | The team ships unfinished work. |
| Does it require new tests? | Prevents unverified changes. | Add test cases before implementation. | Test spec and checklist. | New behavior breaks silently. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Scope Control Rule</p>
<p>A scope change is not accepted until the relevant requirement, design, tests, tasks, and review checklist are updated. Otherwise, the change is only a conversation, not a controlled decision.</p></td>
</tr>
</tbody>
</table>

## 29.7 Keeping Everyone Aligned

Alignment is not a one-time meeting. It is a rhythm. Teams stay aligned by using the same source of truth, reviewing the same evidence, asking clear questions, and updating specs after decisions. AI agents should also be aligned through refreshed context packs and task briefs.

| Alignment Practice | When to Use It | What to Check | Output |
|----|----|----|----|
| Spec review session | Before implementation starts or after major changes. | Requirements, non-goals, risks, open questions. | Approved spec or action list. |
| Task kickoff | Before assigning work to a developer or AI agent. | Task boundary, context, tests, review rule. | Clear task brief. |
| Mid-work checkpoint | When an agent or developer finds ambiguity. | Assumptions, blockers, design choices. | Decision or revised task. |
| Review meeting | After a meaningful AI-generated change. | Requirements, architecture, tests, security. | Accept, revise, or reject. |
| Spec update review | After feedback or release learning. | Changed behavior, tests, docs, traceability. | Updated source of truth. |

![Image: image3.png](assets/image_rsrcR2V.jpg)

Figure 29.3: A repeatable team workflow keeps specifications, AI output, feedback, and review connected.

<table class="class_sJY3">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Alignment Prompt Box</p>
<p>Weekly Alignment Questions</p>
<p>1. What requirement changed this week?</p>
<p>2. What decision did we make that must be recorded?</p>
<p>3. Which AI outputs were accepted, revised, or rejected?</p>
<p>4. Which tests were added because of feedback?</p>
<p>5. Which task is too vague for an AI agent to execute safely?</p>
<p>6. What is now out of scope?</p>
<p>7. What must be updated before the next implementation cycle?</p></td>
</tr>
</tbody>
</table>

## 29.8 Team Workflow Template

The team workflow template brings the chapter together. It gives product managers, developers, reviewers, and AI agents a repeatable way to move from product idea to reviewed output without losing the source of truth.

| Step | Owner | Input | Output | Quality Gate |
|----|----|----|----|----|
| 1\. Clarify product intent | Product manager | Idea, user problem, stakeholder input. | Problem statement, users, success measure. | Non-goals and risks are stated. |
| 2\. Write requirements | Product + engineering | Product intent and constraints. | Requirements with acceptance criteria. | Each requirement is testable. |
| 3\. Prepare engineering plan | Developers | Requirements and product spec. | Technical spec, tasks, tests, architecture decisions. | Design matches scope and constraints. |
| 4\. Create agent context pack | Developer | Relevant specs and task boundary. | Bounded AI task brief. | Agent has enough context and clear limits. |
| 5\. Generate and review output | Agent + team | Task brief and source artifacts. | Draft code, tests, docs, or analysis. | Output passes review checklist. |
| 6\. Capture feedback | Team | Review notes, user input, test results. | Feedback register and decisions. | Every feedback item has owner and status. |
| 7\. Update specs | Assigned owner | Accepted feedback and decisions. | Updated requirements, tasks, tests, and traceability. | Source of truth reflects reality. |
| 8\. Release or iterate | Team lead | Reviewed output and updated specs. | Accepted change or next task cycle. | No unresolved high-risk gaps remain. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Reusable Team Workflow Template</p>
<p>Team Workflow Pack</p>
<p>Project:</p>
<p>Current release goal:</p>
<p>Source-of-truth location:</p>
<p>Decision owner:</p>
<p>Product owner:</p>
<p>Engineering owner:</p>
<p>Reviewer(s):</p>
<p>AI agent role:</p>
<p>Current requirements:</p>
<p>Current technical spec:</p>
<p>Active tasks:</p>
<p>Test plan:</p>
<p>Open questions:</p>
<p>Scope changes:</p>
<p>Feedback items:</p>
<p>Next review date:</p>
<p>Definition of done:</p></td>
</tr>
</tbody>
</table>

## Practical Example: Coordinating a Team Feature with an AI Agent

Imagine your team is adding a "project activity summary" feature to the ProjectMate AI app. The product manager wants users to see a weekly summary of project notes, completed tasks, blockers, and AI-generated suggestions. Instead of asking an AI agent to build it immediately, the team uses the workflow template.

| Artifact | Team Action | AI-Agent Action | Review Evidence |
|----|----|----|----|
| Product handoff | PM defines weekly summary goal, users, acceptance criteria, and non-goals. | None yet. | PRD section approved. |
| Technical plan | Developer defines summary endpoint, permissions, data sources, and scheduling rules. | Agent is asked to critique the design for gaps. | Technical spec updated. |
| Task brief | Developer creates one task: generate summary API tests from acceptance criteria. | Agent drafts test cases only. | Tests reviewed before code. |
| Implementation | Developer assigns one bounded implementation task. | Agent generates draft code and notes assumptions. | Code reviewed against requirements and architecture. |
| Feedback | Reviewer finds the summary should exclude private draft notes. | Agent updates tests and draft code after spec update. | Regression test added. |
| Spec update | Team updates data-source rule and traceability matrix. | Agent receives refreshed context for next task. | Source of truth matches implementation. |

## Team Workflow Checklist

| Area | Checklist Item | Status |
|----|----|----|
| Shared source | The team agrees where requirements, specs, tasks, tests, decisions, and feedback live. | \[ \] |
| Product handoff | Each feature has a problem statement, users, acceptance criteria, risks, and non-goals. | \[ \] |
| Engineering handoff | Developers convert product intent into technical design, tasks, and tests. | \[ \] |
| Agent handoff | Each AI-agent task includes scope, context, constraints, expected output, and review rules. | \[ \] |
| Review | AI output is reviewed against requirements, architecture, security, tests, and maintainability. | \[ \] |
| Feedback | Feedback items have affected artifacts, owners, decisions, and status. | \[ \] |
| Scope change | Accepted changes update requirements, design, tests, tasks, and traceability. | \[ \] |
| Alignment rhythm | The team has regular reviews for open questions, decisions, drift, and next tasks. | \[ \] |

## Practical Exercises

1.  Choose a feature from one of the project chapters and write a product-to-engineering handoff for it.
2.  Create a developer-to-agent handoff for one small implementation task, including forbidden changes and review rules.
3.  Write five feedback items using the feedback record template, then decide which require spec updates.
4.  Take a scope change request and identify every artifact that must be updated before implementation begins.
5.  Run a mock team review of an AI-generated output and classify issues as requirement gaps, design gaps, security concerns, or missing tests.

### Review Questions

1.  Why does a team need shared specifications when using AI agents?
2.  What information should be included in a product-to-engineering handoff?
3.  Why is a developer-to-agent handoff different from a normal task assignment?
4.  What makes team review of AI output evidence-based instead of opinion-based?
5.  How should feedback be recorded so it becomes actionable?
6.  Why should scope changes update tests and traceability before implementation?

### Key Takeaways

- Shared specifications keep product managers, developers, reviewers, stakeholders, and AI agents aligned.
- Product-to-engineering handoffs should explain the problem, users, requirements, acceptance criteria, risks, and non-goals.
- Developer-to-agent handoffs must include bounded context, forbidden changes, expected outputs, and review criteria.
- AI output should be reviewed as accountable engineering work, not accepted just because it looks polished.
- Feedback and scope changes must update the source of truth, or the team will drift away from the specification.

### In Summary

This chapter showed how spec-driven AI engineering scales across a team. You learned why shared specifications matter, how product managers hand work to engineering, how developers hand bounded tasks to AI agents, how teams review AI output, and how feedback and scope changes should be managed. The main lesson is simple: AI agents can accelerate team delivery only when the team protects the shared source of truth. Clear handoffs, reviewable artifacts, updated specs, and repeatable workflows turn AI from a guessing tool into a disciplined engineering collaborator.

# Chapter 30

Building a Repeatable Spec-Driven AI Engineering System

A single successful AI-assisted project is useful. A repeatable system is much more valuable. When you can move from idea to requirements, specs, tasks, tests, code, review, deployment, monitoring, and maintenance in a consistent way, you stop relying on lucky prompts and start operating like an engineering organization.

This final chapter turns everything you have learned into a reusable operating system for spec-driven AI engineering. You will learn how to organize project documentation, version requirements and specifications, build a template library, define agent rules and coding standards, connect every artifact, measure engineering quality, and help a team adopt the process over time.

<table class="class_sGV3">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Final Chapter Principle</p>
<p>The goal is not to use AI more. The goal is to build better software with clearer intent, stronger tests, safer review, and a process you can repeat on any project.</p></td>
</tr>
</tbody>
</table>

### Learning Objectives

| By the end of this chapter, you will be able to... | Why it matters |
|----|----|
| Create a reusable engineering process that turns ideas into tested, reviewable, production-ready work. | A repeatable process reduces confusion and makes AI-assisted delivery dependable. |
| Organize project documentation so requirements, specs, tasks, tests, decisions, and releases stay connected. | Good organization prevents lost context and spec drift. |
| Version requirements and specifications without depending on any external platform. | Versioned specs make change visible and reviewable. |
| Build a template library for briefs, PRDs, technical specs, tests, reviews, and agent tasks. | Templates make quality easier to repeat across projects. |
| Define agent rules, coding standards, quality metrics, and team adoption steps. | Standards help humans and AI agents work within clear boundaries. |

![Image: image1.png](assets/image_rsrcR2W.jpg)

Figure 30.1: A repeatable spec-driven AI engineering system turns each project into a better starting point for the next one.

## 30.1 Creating a Reusable Engineering Process

A reusable engineering process is a defined path that your project follows from first idea to production learning. It does not remove judgment. It gives your judgment a structure. Instead of asking an AI agent to build from a loose idea, you guide the work through clear artifacts and quality gates.

The process should be simple enough to use on a small feature and strong enough to support a full production application. If the process is too heavy, people will avoid it. If it is too weak, the AI agent will fill gaps with assumptions. The best process is lightweight, visible, and strict at the points where failure is expensive.

| Stage | Main Artifact | Quality Gate | Result |
|----|----|----|----|
| Idea intake | Engineering intent document | Problem, users, constraints, and non-goals are clear. | The team knows why the work exists. |
| Requirements | PRD and acceptance criteria | Each requirement can be tested or rejected. | The team knows what success means. |
| Design | Technical spec and ADRs | Architecture choices are explicit and justified. | The team knows how the system should be built. |
| Tasking | Agent task plan | Each task is small, bounded, and reviewable. | The agent receives controlled work. |
| Testing | Test specification | Expected behavior, failures, and edge cases are covered. | Implementation has a target. |
| Implementation | Code and test changes | Code matches specs and does not change unrelated behavior. | The feature becomes real software. |
| Review | Review checklist and traceability evidence | Output is checked against requirements, architecture, security, and tests. | The team decides what can move forward. |
| Release and learning | Deployment notes, monitoring, updated specs | Production feedback becomes a spec update. | The process improves over time. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Reusable Process Rule</p>
<p>Do not design the process around one tool. Design it around artifacts, decisions, tests, and review evidence. Tools can change; the engineering system should remain useful.</p></td>
</tr>
</tbody>
</table>

## 30.2 Organizing Project Documentation

Project documentation should be organized so a human or AI agent can quickly find the current source of truth. The structure does not need to be complicated. It needs to be consistent. Every project should have the same broad sections, even if some sections are short.

![Image: image2.png](assets/image_rsrcR2X.jpg)

Figure 30.2: A clear documentation and template library structure keeps the full engineering lifecycle connected.

| Folder or Section | Purpose | Typical Contents | Update Trigger |
|----|----|----|----|
| 01-intent | Captures why the project exists. | Brief, goals, users, constraints, non-goals. | A new product idea, feature, or change request arrives. |
| 02-specs | Defines what and how to build. | PRD, technical spec, API spec, database spec, ADRs. | Requirements or design decisions change. |
| 03-tasks | Turns specs into work. | Task list, agent briefs, status notes, handoff records. | A feature is broken into implementable steps. |
| 04-tests | Defines proof of correctness. | Test plan, test cases, edge cases, security tests, regression tests. | A requirement, API, or failure path changes. |
| 05-reviews | Stores human review evidence. | Code review checklist, security review, QA notes, traceability checks. | AI output is ready for acceptance. |
| 06-release | Captures deployment and production learning. | Deployment plan, rollback plan, monitoring notes, maintenance checklist. | A release is prepared or production feedback arrives. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Self-Contained Documentation Structure</p>
<p>Recommended Project Documentation Structure</p>
<p>/project-name</p>
<p>/01-intent</p>
<p>engineering-intent.md</p>
<p>constraints-and-non-goals.md</p>
<p>/02-specs</p>
<p>product-requirements.md</p>
<p>technical-specification.md</p>
<p>architecture-decisions.md</p>
<p>api-specification.md</p>
<p>database-design.md</p>
<p>/03-tasks</p>
<p>agent-task-list.md</p>
<p>task-handoff-notes.md</p>
<p>/04-tests</p>
<p>test-specification.md</p>
<p>edge-cases-and-failures.md</p>
<p>/05-reviews</p>
<p>code-review-checklist.md</p>
<p>security-review.md</p>
<p>traceability-review.md</p>
<p>/06-release</p>
<p>deployment-plan.md</p>
<p>monitoring-plan.md</p>
<p>maintenance-log.md</p></td>
</tr>
</tbody>
</table>

## 30.3 Versioning Requirements and Specs

Versioning requirements and specifications means every important change is named, dated, and explained. You do not need a complicated platform to do this. A clear version label, a change log, and a decision owner are enough to prevent silent drift.

The important rule is this: code should not quietly move ahead of the specification. When behavior changes, the requirement, test, task, and review evidence should change with it.

| Item | Version Example | What Changes It | Who Approves | Evidence Needed |
|----|----|----|----|----|
| PRD | PRD v1.2 | New requirement, changed priority, clarified non-goal. | Product owner. | Change note and affected requirement IDs. |
| Technical spec | TECH v1.4 | Architecture, API, data model, or integration decision. | Technical lead or reviewer. | ADR or design note. |
| Test spec | TEST v1.3 | New behavior, bug fix, edge case, failure path. | Developer and reviewer. | New or updated test cases. |
| Agent rules | AGENT v1.1 | Repeated AI mistake or new coding boundary. | Team lead. | Reason and example. |
| Release plan | REL v1.0 | Deployment target, rollback strategy, monitoring rule. | Release owner. | Checklist update. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Specification Versioning Template</p>
<p>Specification Change Log Template</p>
<p>Change ID:</p>
<p>Date:</p>
<p>Changed artifact:</p>
<p>Old version:</p>
<p>New version:</p>
<p>Reason for change:</p>
<p>Affected requirements:</p>
<p>Affected tests:</p>
<p>Affected tasks or code areas:</p>
<p>Decision owner:</p>
<p>Reviewer:</p>
<p>Status: proposed / accepted / rejected / deferred</p>
<p>Notes:</p></td>
</tr>
</tbody>
</table>

## 30.4 Building a Template Library

A template library is one of the easiest ways to scale quality. A template does not replace thinking. It makes sure important thinking is not skipped. When every project begins with a proven engineering intent template, PRD template, technical spec template, test spec template, and review checklist, your AI workflow becomes more consistent.

| Template | Used When | Minimum Sections | Improvement Signal |
|----|----|----|----|
| Engineering intent | A new idea or project begins. | Problem, users, value, constraints, non-goals, success. | People ask fewer basic scope questions. |
| PRD | Product behavior must be defined. | Requirements, acceptance criteria, priorities, risks. | Tests map clearly to requirements. |
| Technical spec | Implementation needs design. | Architecture, data, APIs, integrations, errors, security. | AI output respects boundaries. |
| Agent task brief | AI receives implementation work. | Task, context, constraints, files, tests, expected output. | Agent changes fewer unrelated files. |
| Test specification | Work is ready for implementation. | Unit, integration, end-to-end, failure, security, performance. | Bugs are caught before release. |
| Review checklist | Output is ready for acceptance. | Requirements, design, security, tests, maintainability. | Review is evidence-based. |
| Release checklist | Work is ready for production. | Config, migration, rollback, monitoring, owner. | Deployment is calmer and recoverable. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Template Library Rule</p>
<p>After every project, ask one question: Which template should be improved so the same confusion does not happen again?</p></td>
</tr>
</tbody>
</table>

## 30.5 Creating Agent Rules and Coding Standards

AI agents need rules because they are powerful pattern generators, not responsible engineers. Your standards tell the agent how code should be structured, what it must not change, how errors should be handled, how tests should be written, and what output must be explained before review.

| Standard Area | Rule Example | Why It Matters | Review Evidence |
|----|----|----|----|
| Scope control | Do not modify files outside the task scope unless asked first. | Prevents hidden unrelated changes. | File-change summary. |
| Code style | Use clear names, small functions, and predictable module boundaries. | Keeps generated code maintainable. | Reviewer readability check. |
| Error handling | Return safe user messages and log technical details internally. | Protects users and helps diagnosis. | Error-path tests. |
| Security | Never hard-code secrets or bypass authorization checks. | Prevents serious production risk. | Security review checklist. |
| Testing | Every behavior change must include relevant tests. | Makes output provable. | Passing test list and coverage notes. |
| Explanation | Summarize assumptions, tradeoffs, and files changed. | Makes review faster and safer. | Agent completion note. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Agent Rules and Coding Standards Template</p>
<p>Reusable Agent Rules Template</p>
<p>General behavior:</p>
<p>- Follow the linked requirement and technical specification.</p>
<p>- Ask questions before filling major gaps.</p>
<p>- Do not expand scope without approval.</p>
<p>Coding standards:</p>
<p>- Keep functions small and readable.</p>
<p>- Use clear names and simple control flow.</p>
<p>- Add comments only where they explain non-obvious decisions.</p>
<p>Security rules:</p>
<p>- Do not hard-code secrets.</p>
<p>- Do not weaken authentication or authorization.</p>
<p>- Validate all external input.</p>
<p>Testing rules:</p>
<p>- Add or update tests for every behavior change.</p>
<p>- Include success paths, failure paths, and edge cases.</p>
<p>Completion note:</p>
<p>- List files changed.</p>
<p>- List assumptions.</p>
<p>- List tests added or updated.</p>
<p>- List remaining risks or questions.</p></td>
</tr>
</tbody>
</table>

## 30.6 Connecting Specs to Tasks, Tests, and Code

A repeatable system depends on traceability. Traceability means you can follow a requirement from its original purpose into the product spec, technical design, task list, test plan, implementation, review, deployment, and production update. If you cannot trace the work, you cannot confidently say it was built for the right reason.

| Requirement ID | Task ID | Test ID | Code Area | Review Evidence | Status |
|----|----|----|----|----|----|
| REQ-01 | TASK-01 | TEST-01 | Auth module | Review note confirms role check. | Accepted |
| REQ-02 | TASK-04 | TEST-05 | Task API | Integration test covers create/update. | Accepted |
| REQ-03 | TASK-07 | TEST-09 | Dashboard UI | UI test covers empty state. | Needs update |
| REQ-04 | TASK-10 | TEST-12 | Notification worker | Retry test and queue log checked. | Accepted |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Traceability Rule</p>
<p>Every accepted code change should point back to a requirement and a test. Every requirement should point forward to at least one task and one reviewable proof.</p></td>
</tr>
</tbody>
</table>

## 30.7 Measuring Engineering Quality

You should measure the quality of the engineering system, not just the amount of AI usage. AI can generate many files quickly, but speed alone does not prove quality. A strong system measures clarity, correctness, safety, maintainability, and production learning.

![Image: image3.png](assets/image_rsrcR2Y.jpg)

Figure 30.3: Quality measurement and team adoption improve the process through repeated learning loops.

| Metric | What It Shows | How to Measure Simply | Healthy Direction |
|----|----|----|----|
| Requirement clarity | Whether specs are usable before coding. | Count questions raised during task handoff. | Fewer basic clarifying questions over time. |
| Rework rate | How often generated work must be heavily corrected. | Track tasks reopened after review. | Lower reopen rate. |
| Test usefulness | Whether tests catch real problems. | Track bugs found by tests before release. | More meaningful failures before production. |
| Review findings | Where AI or humans commonly miss issues. | Tag review comments by category. | Repeated categories decrease. |
| Spec drift | Whether code and specs stay aligned. | Check if released behavior is reflected in docs. | Fewer undocumented behavior changes. |
| Production stability | Whether releases behave reliably. | Track errors, incidents, rollback events, and response time. | Fewer incidents and faster recovery. |

<table class="class_sH2J">
<tbody class="class-0">
<tr>
<td class="class_sER-0"><p>Quality Review Template</p>
<p>Monthly Engineering Quality Review Template</p>
<p>Period reviewed:</p>
<p>Projects or features shipped:</p>
<p>Requirements that changed:</p>
<p>Tasks completed with AI support:</p>
<p>Defects found before release:</p>
<p>Defects found after release:</p>
<p>Most common review issue:</p>
<p>Most common AI mistake:</p>
<p>Template that needs improvement:</p>
<p>Agent rule that needs improvement:</p>
<p>Spec drift found:</p>
<p>Action items for next month:</p></td>
</tr>
</tbody>
</table>

## 30.8 Moving from Individual Use to Team Adoption

Team adoption works best when the process proves its value before it is forced on everyone. Start with one project, one small template set, and one review habit. Show that the workflow reduces confusion, improves review, and helps AI output become safer and easier to accept.

| Adoption Step | What to Do | What to Avoid | Proof of Progress |
|----|----|----|----|
| Start small | Use the process on one feature or project. | Forcing a heavy process on every team at once. | One feature moves from spec to tested code cleanly. |
| Create examples | Show completed specs, tasks, tests, and reviews. | Giving blank templates without guidance. | Team members copy good examples. |
| Make review visible | Review AI output against specs in the open. | Accepting AI output privately without evidence. | Review comments become more specific. |
| Improve templates | Update templates after real use. | Treating templates as permanent. | Repeated confusion decreases. |
| Train through work | Teach the process during actual project delivery. | Long abstract training with no project. | People use the workflow without being reminded. |

<table class="class_sGYY">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Adoption Rule</p>
<p>A team will adopt the system when it makes their work clearer and safer. If the process feels like paperwork, simplify it until it protects quality without slowing useful progress.</p></td>
</tr>
</tbody>
</table>

## 30.9 The Future of Spec-Driven AI Engineering

AI engineering will keep changing. Agents will become better at planning, coding, testing, reviewing, and operating software. Tools will become more automated. But the need for clear intent will not disappear. The more powerful the agent becomes, the more important the specification becomes.

In the future, strong teams will not be the teams that simply use the newest AI tool. Strong teams will be the teams that can express product intent clearly, convert it into reliable engineering artifacts, supervise AI-generated work, and keep production systems aligned with changing reality.

| Likely Direction | What It Means for You | Skill to Build Now |
|----|----|----|
| More autonomous agents | Agents will handle larger workflows with less manual prompting. | Write stronger boundaries, rules, and review gates. |
| Spec-aware development tools | Tools will read requirements, tests, and architecture together. | Keep artifacts structured and current. |
| Continuous production feedback | Monitoring and user feedback will update plans faster. | Treat production learning as part of the spec lifecycle. |
| Human review becomes higher level | Humans will spend more time judging intent, risk, and tradeoffs. | Improve product thinking, systems thinking, and review discipline. |

## 30.10 Final Guidance for the Reader

You have now walked through the full spec-driven AI engineering lifecycle: idea, requirements, specs, tasks, tests, code, review, deployment, monitoring, maintenance, and team adoption. The most important lesson is simple: do not ask AI to replace engineering discipline. Use AI inside engineering discipline.

Start with small projects. Build your template library. Improve your agent rules. Keep requirements connected to tests. Review generated work with evidence. Update specifications after release. When a mistake repeats, improve the system instead of only fixing the immediate bug.

1.  Begin every project with engineering intent before asking for code.

2.  Turn intent into requirements that can be tested.

3.  Write technical specifications before implementation decisions become scattered.

4.  Give AI agents bounded tasks with context, constraints, and expected outputs.

5.  Plan tests before generation so the agent builds toward clear proof.

6.  Review generated code against requirements, architecture, security, and maintainability.

7.  Deploy with rollback, monitoring, and maintenance in mind.

8.  Treat production feedback as part of the specification lifecycle.

9.  Keep improving templates, rules, and checklists after each project.

<table class="class_sGV3">
<tbody class="class-0">
<tr>
<td class="class_s56-0"><p>Final Guidance</p>
<p>Your advantage is not that you can ask an AI agent to write code. Your advantage is that you can guide AI with clear specifications, verify its output with tests, and build a repeatable system that keeps improving.</p></td>
</tr>
</tbody>
</table>

### Repeatable System Checklist

| Area | Question to Ask | Ready? |
|----|----|----|
| Process | Can you explain the path from idea to production review? | Yes / No |
| Documentation | Can a new human or AI agent find the current source of truth? | Yes / No |
| Versioning | Are requirement and spec changes named, dated, and explained? | Yes / No |
| Templates | Do projects reuse proven briefs, specs, test plans, and review checklists? | Yes / No |
| Agent rules | Do agents receive clear constraints, coding standards, and completion rules? | Yes / No |
| Traceability | Can each feature be traced from requirement to task, test, code, review, and release? | Yes / No |
| Quality metrics | Do you measure defects, rework, review findings, drift, and production stability? | Yes / No |
| Adoption | Does the workflow help the team work with less confusion and better evidence? | Yes / No |

### Key Takeaways

- A repeatable system is more valuable than a single successful prompt or project.
- Project documentation should be organized around intent, specs, tasks, tests, reviews, release, and learning.
- Requirements and specifications must be versioned so changes are visible and reviewable.
- Template libraries turn lessons from one project into a stronger starting point for the next project.
- Agent rules and coding standards help AI agents work within safe and reviewable boundaries.
- Traceability connects requirements to tasks, tests, code, review, deployment, and maintenance.
- Quality should be measured through defects, rework, review findings, spec drift, and production stability.
- The future belongs to teams that combine AI speed with human intent, discipline, and accountable review.

### Review Questions

1.  Why is a repeatable engineering process more valuable than a collection of strong prompts?

2.  What should be included in a project documentation structure for spec-driven AI engineering?

3.  How does versioning requirements help prevent spec drift?

4.  Why should a template library be improved after real project use?

5.  What kinds of rules should be included in an agent rule document?

6.  How does traceability help reviewers trust AI-generated code?

7.  Which quality metrics would you track first on a small team?

8.  What is the safest way to move from individual AI use to team adoption?

### Practical Exercises

| Exercise | Task | Expected Output |
|----|----|----|
| 1 | Create a documentation folder structure for a small app project. | A self-contained folder outline with intent, specs, tasks, tests, reviews, and release sections. |
| 2 | Write a change log entry for a requirement that changed after user feedback. | A versioned change entry with affected requirements, tests, and owner. |
| 3 | Create an agent rule document for your next AI-assisted coding task. | A one-page rule sheet covering scope, coding, testing, security, and completion notes. |
| 4 | Build a mini traceability matrix for three requirements. | A table linking each requirement to a task, test, code area, and review evidence. |
| 5 | Choose five quality metrics for a team adopting AI agents. | A short quality measurement plan with metric purpose and healthy direction. |

### In Summary

Spec-driven AI engineering is not only a way to write better prompts. It is a way to build software with clear intent, visible decisions, testable requirements, bounded AI work, human review, production feedback, and continuous improvement.

As AI tools become more capable, the value of discipline increases rather than decreases. The teams that win will be the teams that can describe what they want, prove that it works, review what changed, learn from production, and repeat the process with confidence. That is the system you have built throughout this book.

A Small Request from the Author

Thank you for reading Spec-Driven AI Engineering.

I hope this book has helped you understand how to move from an idea to requirements, specifications, tasks, tests, code, review, deployment, and long-term maintenance with more confidence and control.

If this book helped you, please consider leaving an honest review on Amazon. Your review helps other readers decide whether this book is right for them, and it also helps me understand what was most useful and what can be improved in future editions.

Your feedback does not have to be long. A few sentences about what you learned, what you found practical, or how the book helped your workflow would be greatly appreciated.

Thank you for your support, your time, and your trust.

— The Author

# Appendices

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

![Black-and-white map showing how appendices connect from engineering intent through maintenance and reference material.](assets/image_rsrcR2Z.jpg)

Figure A-S.1: Appendix system map showing how the reusable templates support the complete spec-driven AI engineering workflow.

### How to Use These Appendices

These appendices are designed as practical working documents. You can copy each template into your project notes, fill it out, and give the completed artifact to an AI coding agent, a developer, a product manager, a reviewer, or a deployment owner. The templates are intentionally platform-neutral. Where GitHub is mentioned, treat it as a common example rather than a required dependency.

- Start with Appendix A when the project idea is still rough.
- Move through Appendices B to G before code generation begins.
- Use Appendices H to J to control how AI agents receive context and instructions.
- Use Appendices K to Q to protect architecture decisions, quality, deployment, debugging, and maintenance.
- Use Appendices R and S as quick reference material while building projects.

### Appendix Index

| Appendix | Title | Purpose |
|----|----|----|
| Appendix A | Engineering Intent Document Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix B | Product Requirements Document Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix C | Technical Specification Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix D | API Specification Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix E | Database Design Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix F | Requirements Traceability Matrix Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix G | Test Specification Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix H | AI Agent Instruction Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix I | Project Context Pack Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix J | Prompt Library for Spec-Driven AI Engineering | Use this when you need a reusable artifact for the project workflow. |
| Appendix K | Architecture Decision Record Template | Use this when you need a reusable artifact for the project workflow. |
| Appendix L | GitHub Workflow Checklist | Use this when you need a reusable artifact for the project workflow. |
| Appendix M | Security Review Checklist | Use this when you need a reusable artifact for the project workflow. |
| Appendix N | Production Readiness Checklist | Use this when you need a reusable artifact for the project workflow. |
| Appendix O | Debugging Checklist for AI-Generated Code | Use this when you need a reusable artifact for the project workflow. |
| Appendix P | Code Review Checklist | Use this when you need a reusable artifact for the project workflow. |
| Appendix Q | Maintenance and Spec Drift Checklist | Use this when you need a reusable artifact for the project workflow. |
| Appendix R | Glossary of Key Terms | Use this when you need a reusable artifact for the project workflow. |
| Appendix S | Recommended Tools and Resources | Use this when you need a reusable artifact for the project workflow. |

## Appendix A: Engineering Intent Document Template

The engineering intent document captures the purpose of the project before detailed requirements are written. It prevents the AI agent from optimizing for random implementation details before the real problem is understood.

## Engineering Intent Fields

| Field | What to write |
|----|----|
| Project name | Give the project a short working name. |
| Problem statement | Describe the problem in plain language. Avoid implementation details. |
| Primary users | List the people who will use or benefit from the system. |
| Business goal | Explain what success means for the organization or project owner. |
| User goal | Explain what users should be able to achieve more easily. |
| Current pain points | List the frustrations, delays, risks, or manual steps that exist today. |
| Desired outcome | Describe the state that should be true after the solution works. |
| Out of scope | List what the project must not attempt in this release. |
| Success measures | Define 3-5 measurable signs that the project is working. |
| Constraints | Include budget, timeline, platform, privacy, compliance, or team constraints. |

<table class="class_sMGU">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Engineering Intent Starter</p>
<p>Project Name:<br />
Problem Statement:<br />
Primary Users:<br />
Business Goal:<br />
User Goal:<br />
Pain Points:<br />
Desired Outcome:<br />
Out of Scope:<br />
Success Measures:<br />
Constraints:<br />
Open Questions:</p></th>
</tr>
</thead>
&#10;</table>

## Intent Quality Checklist

- \[ \] The problem is stated without assuming a specific technical solution.
- \[ \] The intended users are named clearly.
- \[ \] The desired outcome can be measured or observed.
- \[ \] Out-of-scope items are written before implementation begins.
- \[ \] Open questions are captured instead of being hidden.

## Appendix B: Product Requirements Document Template

The product requirements document turns the intent into concrete product behavior. It explains what the system must do, why it matters, who it serves, and how acceptance will be judged.

## PRD Fields

| Field | What to write |
|----|----|
| Overview | Summarize the product or feature in one short paragraph. |
| Goals | List the main outcomes the release must achieve. |
| Non-goals | List requests or ideas that are deliberately excluded. |
| User personas | Describe user types, needs, permissions, and workflows. |
| User stories | Write stories in the form: As a..., I want..., so that... |
| Functional requirements | List specific behaviors the system must support. |
| Non-functional requirements | List security, performance, reliability, usability, and compliance needs. |
| Acceptance criteria | State how each requirement will be verified. |
| Dependencies | List services, data sources, APIs, teams, or approvals needed. |
| Risks | Identify major product, technical, security, or operational risks. |

<table class="class_sMGU">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: PRD Requirement Format</p>
<p>Requirement ID: REQ-001<br />
Title:<br />
Description:<br />
User Value:<br />
Priority: Must / Should / Could<br />
Acceptance Criteria:<br />
Dependencies:<br />
Notes:</p></th>
</tr>
</thead>
&#10;</table>

| Priority | Meaning | How to use it |
|----|----|----|
| Must | Required for the first usable release. | Do not start implementation until this is clear. |
| Should | Important but not release-blocking. | Plan after Must requirements. |
| Could | Useful improvement. | Keep for later unless capacity remains. |
| Won't | Not included in this release. | Protects scope from uncontrolled growth. |

## Appendix C: Technical Specification Template

The technical specification turns product behavior into a safe engineering plan. It describes how the system will be structured, how components interact, and what engineering decisions must be respected by AI-generated code.

## Technical Specification Fields

| Field | What to write |
|----|----|
| System overview | Describe the main components and their responsibilities. |
| Architecture style | State whether the system is monolithic, modular, service-based, event-driven, or another style. |
| Core modules | List modules and what each owns. |
| Data flow | Explain how input moves through the system and becomes output. |
| External integrations | List APIs, databases, queues, file systems, or external tools. |
| Security approach | Summarize authentication, authorization, validation, data protection, and secrets handling. |
| Error handling approach | Explain expected errors, recovery behavior, retries, and user messages. |
| Testing approach | Explain unit, integration, end-to-end, security, and performance test strategy. |
| Deployment approach | Describe environment, configuration, migration, rollback, and monitoring needs. |
| Open decisions | List unresolved choices that must not be guessed by the AI agent. |

<table class="class_sMRG">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Rule: Technical Spec Guardrail</p>
<p>Before generating code, verify:<br />
- Requirements are mapped to modules.<br />
- Data models are named.<br />
- API contracts are defined.<br />
- Error states are documented.<br />
- Tests exist before implementation.<br />
- Security rules are explicit.<br />
- Open questions are not treated as assumptions.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix D: API Specification Template

An API specification prevents AI-generated endpoints from becoming inconsistent, insecure, or difficult to test. Use this template for each endpoint before implementation begins.

## API Endpoint Fields

<table class="class_sG31">
<thead class="class-1">
<tr>
<th colspan="2" class="class_sMRW-0">Field</th>
<th colspan="2" class="class_sMS0-0">What to write</th>
</tr>
</thead>
<tbody>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Endpoint name</td>
<td colspan="2" class="class_sMSA-0">Short name such as Create Task or Get User Profile.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Method and path</td>
<td colspan="2" class="class_sMSA-0">Example: POST /api/tasks.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Purpose</td>
<td colspan="2" class="class_sMSA-0">Explain what the endpoint does and why it exists.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Authentication</td>
<td colspan="2" class="class_sMSA-0">State whether login, token, or role is required.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Authorization rules</td>
<td colspan="2" class="class_sMSA-0">Describe who can access the endpoint and under what conditions.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Request body</td>
<td colspan="2" class="class_sMSA-0">Define fields, types, required status, and validation rules.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Response body</td>
<td colspan="2" class="class_sMSA-0">Define success response fields and types.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Error responses</td>
<td colspan="2" class="class_sMSA-0">List expected status codes and safe user-facing messages.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Business rules</td>
<td colspan="2" class="class_sMSA-0">List rules that must be enforced beyond basic validation.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-0">Tests required</td>
<td colspan="2" class="class_sMSA-0">List unit, integration, and edge-case tests for the endpoint.</td>
</tr>
<tr class="class-1">
<td class="class_sMTW">Status</td>
<td colspan="2" class="class_sMU0-0">Use</td>
<td class="class_sMU4">Response principle</td>
</tr>
<tr class="class-0">
<td id="page_527" class="class_sMU9">200 / 201</td>
<td colspan="2" class="class_sMUD-0">Successful read or creation.</td>
<td class="class_sMUH">Return only the fields the user is allowed to see.</td>
</tr>
<tr class="class-0">
<td class="class_sMU9">400</td>
<td colspan="2" class="class_sMUD-0">Invalid request data.</td>
<td class="class_sMUH">Explain the invalid field without exposing internals.</td>
</tr>
<tr class="class-0">
<td class="class_sMU9">401</td>
<td colspan="2" class="class_sMUD-0">User is not authenticated.</td>
<td class="class_sMUH">Ask user to sign in again.</td>
</tr>
<tr class="class-0">
<td class="class_sMU9">403</td>
<td colspan="2" class="class_sMUD-0">User is authenticated but not allowed.</td>
<td class="class_sMUH">Do not reveal protected resource details.</td>
</tr>
<tr class="class-0">
<td class="class_sMU9">404</td>
<td colspan="2" class="class_sMUD-0">Resource not found.</td>
<td class="class_sMUH">Avoid confirming whether another user's resource exists.</td>
</tr>
<tr class="class-0">
<td class="class_sMU9">500</td>
<td colspan="2" class="class_sMUD-0">Unexpected server failure.</td>
<td class="class_sMUH">Use a safe generic message and log the internal reason.</td>
</tr>
<tr>
<td class="class_sMVR"></td>
<td class="class_sMVT"></td>
<td class="class_sMVV"></td>
<td class="class_sMVX"></td>
</tr>
</tbody>
</table>

## Appendix E: Database Design Template

A database design template helps you define entities, relationships, constraints, indexes, and migration rules before the AI agent writes schema code.

## Database Design Fields

| Field | What to write |
|----|----|
| Entity/table name | Name the table or collection. |
| Purpose | Explain what real-world object or concept the entity stores. |
| Fields | List field name, type, required status, default value, and validation rule. |
| Primary key | Define the unique identifier. |
| Relationships | Describe one-to-one, one-to-many, or many-to-many links. |
| Indexes | List fields that need indexing for lookup or filtering. |
| Constraints | State uniqueness, foreign keys, required fields, and allowed values. |
| Sensitive data | Identify personal, confidential, or security-sensitive fields. |
| Migration notes | Explain how schema changes will be applied safely. |
| Retention rules | Define how long data should be kept and when it should be deleted. |

<table class="class_sMRG">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Entity Definition Example</p>
<p>Table: tasks<br />
Purpose: Stores user-created work items.<br />
Fields:<br />
- id: UUID, required, primary key<br />
- owner_id: UUID, required, foreign key to users<br />
- title: string, required, max 120 chars<br />
- description: text, optional<br />
- status: enum(todo, doing, done), required<br />
- due_date: date, optional<br />
- created_at: timestamp, required<br />
- updated_at: timestamp, required<br />
Indexes: owner_id, status, due_date<br />
Sensitive Data: no secrets; user ownership must be enforced.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix F: Requirements Traceability Matrix Template

The requirements traceability matrix connects requirements to specifications, tasks, tests, code modules, and review evidence. It is the simplest way to prove that the final software still matches the original intent.

| Req ID | Requirement | Spec Section | Task ID | Test ID | Code Area | Review Status |
|----|----|----|----|----|----|----|
| REQ-001 | User can create a task. | PRD 4.1 / API 2.1 | TASK-004 | TEST-012 | tasks module | Approved |
| REQ-002 | User can only see own tasks. | Security 3.2 | TASK-006 | TEST-021 | auth middleware | Needs review |
| REQ-003 | Task title is required. | Validation 5.1 | TASK-007 | TEST-030 | task schema | Approved |

## Traceability Checklist

- \[ \] Every Must requirement has at least one task.
- \[ \] Every Must requirement has at least one test.
- \[ \] Every security rule maps to validation or authorization code.
- \[ \] Every released feature maps back to a PRD requirement.
- \[ \] Every changed behavior is reflected in updated specs.

## Appendix G: Test Specification Template

The test specification explains how requirements will be verified before code is generated. It helps the AI agent create tests that prove behavior, not just tests that increase coverage numbers.

## Test Specification Fields

<table class="class_s186">
<thead class="class-1">
<tr>
<th colspan="2" class="class_sMRW-1">Field</th>
<th colspan="2" class="class_sMS0-1">What to write</th>
</tr>
</thead>
<tbody>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Test ID</td>
<td colspan="2" class="class_sMSA-1">Unique identifier such as TEST-001.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Related requirement</td>
<td colspan="2" class="class_sMSA-1">Requirement ID this test verifies.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Test level</td>
<td colspan="2" class="class_sMSA-1">Unit, integration, end-to-end, security, performance, or regression.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Scenario</td>
<td colspan="2" class="class_sMSA-1">Plain-language behavior being tested.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Preconditions</td>
<td colspan="2" class="class_sMSA-1">State setup required before the test runs.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Input data</td>
<td colspan="2" class="class_sMSA-1">Define valid, invalid, boundary, or malicious inputs.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Expected result</td>
<td colspan="2" class="class_sMSA-1">State observable outcome.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Failure meaning</td>
<td colspan="2" class="class_sMSA-1">Explain what it means if this test fails.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Automation status</td>
<td colspan="2" class="class_sMSA-1">Manual, planned, automated, or blocked.</td>
</tr>
<tr class="class-0">
<td colspan="2" class="class_sMS6-1">Owner</td>
<td colspan="2" class="class_sMSA-1">Person or role responsible for maintaining the test.</td>
</tr>
<tr class="class-1">
<td class="class_sN3N">Test Type</td>
<td colspan="2" class="class_sMU0-1">Question it answers</td>
<td class="class_sN3W">Example</td>
</tr>
<tr class="class-0">
<td class="class_sN41">Unit</td>
<td colspan="2" class="class_sMUD-1">Does one small function behave correctly?</td>
<td class="class_sN48">Title validation rejects an empty task title.</td>
</tr>
<tr class="class-0">
<td class="class_sN41">Integration</td>
<td colspan="2" class="class_sMUD-1">Do connected parts work together?</td>
<td class="class_sN48">API creates a task and stores it in the database.</td>
</tr>
<tr class="class-0">
<td class="class_sN41">End-to-end</td>
<td colspan="2" class="class_sMUD-1">Can a user complete the workflow?</td>
<td class="class_sN48">User signs in, creates a task, marks it done.</td>
</tr>
<tr class="class-0">
<td class="class_sN41">Security</td>
<td colspan="2" class="class_sMUD-1">Can rules be bypassed?</td>
<td class="class_sN48">User cannot access another user's task.</td>
</tr>
<tr class="class-0">
<td id="page_531" class="class_sN41">Performance</td>
<td colspan="2" class="class_sMUD-1">Does the system respond under expected load?</td>
<td class="class_sN48">Task list loads within the target response time.</td>
</tr>
<tr>
<td class="class_sN57"></td>
<td class="class_sN59"></td>
<td class="class_sN5B"></td>
<td class="class_sN5D"></td>
</tr>
</tbody>
</table>

## Appendix H: AI Agent Instruction Template

AI agents need clear working rules. This template tells the agent what to build, what to avoid, how to handle uncertainty, and how to report changes.

<table class="class_s8BN">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Agent Instruction Template</p>
<p>Role:<br />
You are assisting with a spec-driven software project.<br />
</p>
<p>Project Context:<br />
[Paste the project context pack or summary.]<br />
</p>
<p>Allowed Work:<br />
- Implement only tasks listed in the current task list.<br />
- Follow the PRD, technical spec, API spec, database design, and test spec.<br />
- Keep changes small and reviewable.<br />
</p>
<p>Not Allowed:<br />
- Do not invent requirements.<br />
- Do not remove tests to make code pass.<br />
- Do not introduce new dependencies without approval.<br />
- Do not expose secrets, tokens, or private data.<br />
</p>
<p>Required Output:<br />
1. Summary of changes.<br />
2. Files changed.<br />
3. Tests added or updated.<br />
4. Risks or assumptions.<br />
5. Questions that need human decision.</p></th>
</tr>
</thead>
&#10;</table>

## Agent Rule Checklist

- \[ \] The agent is given the correct project context.
- \[ \] The task has a clear acceptance criterion.
- \[ \] The agent knows what it must not change.
- \[ \] The agent must explain assumptions before acting on them.
- \[ \] The agent must preserve tests and security rules.

## Appendix I: Project Context Pack Template

A project context pack gives the AI agent enough background to work safely without dumping the entire project into the prompt. Keep it concise, current, and linked to the active task.

## Context Pack Sections

| Field | What to write |
|----|----|
| Project summary | One-paragraph description of the system. |
| Current objective | The feature, bug fix, or review goal for this session. |
| Relevant requirements | Paste only requirements connected to the current task. |
| Relevant specs | Paste the API, database, architecture, or test details needed. |
| Existing structure | Summarize files/modules the agent should understand. |
| Coding standards | List naming, style, error handling, logging, and validation rules. |
| Security constraints | State authentication, authorization, privacy, and secrets rules. |
| Tests to run | List required tests and expected outcomes. |
| Do not touch | Name files, behaviors, data, or decisions that must not be changed. |
| Expected response | Define the report format the agent should return. |

<table class="class_sMGU">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Rule: Context Pack Rule</p>
<p>Give the agent enough context to succeed, but not so much that it loses the task. The best context pack is specific, traceable, and current.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix J: Prompt Library for Spec-Driven AI Engineering

Use these prompts as starting points. Replace bracketed sections with your project details. The strongest prompts connect the agent to requirements, specs, tests, and review expectations.

| Prompt Purpose | Reusable Prompt |
|----|----|
| Clarify intent | Review this project idea and identify missing business goals, user goals, constraints, risks, and open questions. Do not propose implementation yet. |
| Create PRD | Turn this engineering intent into a PRD with goals, non-goals, user stories, functional requirements, non-functional requirements, and acceptance criteria. |
| Improve requirements | Review these requirements for ambiguity, missing acceptance criteria, hidden assumptions, and testability problems. |
| Create technical spec | Convert this PRD into a technical specification with architecture, modules, data flow, API needs, error handling, security rules, and test strategy. |
| Create task list | Break this technical specification into small implementation tasks. Each task must map to a requirement and include acceptance criteria. |
| Create test plan | Generate unit, integration, end-to-end, security, and edge-case tests from these acceptance criteria. Avoid shallow tests. |
| Review generated tests | Review these tests against the requirements. Identify shallow tests, missing edge cases, and tests that assert implementation details instead of behavior. |
| Implement one task | Implement only TASK-\[ID\]. Follow the specs, preserve existing behavior, add tests first, and report changed files and assumptions. |
| Code review | Review this code against requirements, architecture, security, validation, performance, and maintainability. Do not rewrite yet; provide findings first. |
| Debug | Use the logs, stack trace, failing tests, and expected behavior to identify the likely root cause. Explain evidence before suggesting a fix. |
| Security review | Review this feature for authentication, authorization, input validation, data protection, secrets exposure, and secure error handling. |
| Deployment review | Review this deployment plan for environment setup, configuration, migrations, rollback, monitoring, and production readiness. |
| Spec drift review | Compare current behavior with the original specs. Identify drift, undocumented changes, and specs that need updating. |

<table class="class_sMGU">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Rule: Prompt Safety Rule</p>
<p>Never ask an AI agent to “just fix everything.” Ask it to work from one requirement, one task, one failing test, or one review checklist at a time.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix K: Architecture Decision Record Template

An architecture decision record captures important technical decisions so that future developers and AI agents understand why a choice was made.

<table class="class_sMGU">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: ADR Template</p>
<p>ADR ID: ADR-001<br />
Title:<br />
Status: Proposed / Accepted / Rejected / Superseded<br />
Date:<br />
Context:<br />
Decision:<br />
Alternatives Considered:<br />
Consequences:<br />
Security Impact:<br />
Reliability Impact:<br />
Performance Impact:<br />
Related Requirements:<br />
Related Technical Spec Sections:<br />
Review Date:</p></th>
</tr>
</thead>
&#10;</table>

| ADR Field | Why it matters |
|----|----|
| Context | Prevents future reviewers from judging the decision without knowing the problem. |
| Decision | States the actual choice clearly. |
| Alternatives | Shows that the team considered other options. |
| Consequences | Makes trade-offs visible. |
| Related requirements | Keeps architecture tied to product value. |

## Appendix L: GitHub Workflow Checklist

This checklist is GitHub-compatible but not GitHub-dependent. You can use the same flow with any version-control platform, a local Git repository, or a structured review folder. The important habit is controlled change, not a specific website.

## Before Work Starts

- \[ \] Requirement ID and task ID are known.
- \[ \] The branch or working copy has a clear purpose.
- \[ \] The agent has the current context pack.
- \[ \] Acceptance criteria and tests are listed.
- \[ \] Out-of-scope files and behaviors are named.

## During Work

- \[ \] Changes are small enough to review.
- \[ \] Commit or change notes explain why the change exists.
- \[ \] Tests are added or updated with the code.
- \[ \] No unrelated formatting or dependency changes are mixed in.
- \[ \] Secrets and credentials are not committed.

## Pull Request or Review Package

- \[ \] Summary explains the requirement and behavior changed.
- \[ \] Linked issue/task references the requirement ID.
- \[ \] Test results are included.
- \[ \] Security and data changes are called out clearly.
- \[ \] Reviewer can see files changed, risks, assumptions, and rollback notes.

<table class="class_s8BN">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Review Package Format</p>
<p>Title: [REQ-ID] Short behavior summary<br />
Summary:<br />
Related Requirement:<br />
Related Task:<br />
Tests Added/Updated:<br />
Security Notes:<br />
Database or API Changes:<br />
Rollback Notes:<br />
Open Questions:</p></th>
</tr>
</thead>
&#10;</table>

## Appendix M: Security Review Checklist

Use this checklist before accepting AI-generated code that handles users, data, files, APIs, payments, or administrative actions.

## Authentication

- \[ \] Protected actions require authentication.
- \[ \] Session or token handling is defined.
- \[ \] Expired or invalid credentials are handled safely.
- \[ \] Authentication errors do not reveal sensitive information.

## Authorization and Access Control

- \[ \] Each protected action checks the user's role or ownership.
- \[ \] Users cannot access another user's data by changing IDs.
- \[ \] Admin actions are separated from normal user actions.
- \[ \] Default access is deny unless explicitly allowed.

## Validation, Data, and Secrets

- \[ \] All user input is validated at the boundary.
- \[ \] Sensitive fields are protected in storage and logs.
- \[ \] Secrets are not hardcoded or printed.
- \[ \] Errors are safe for users and useful for internal logs.
- \[ \] Security tests cover abuse cases, not only happy paths.

## Appendix N: Production Readiness Checklist

Use this before deployment. A feature is not production-ready just because it works locally. It must be configured, observable, recoverable, secure, and maintainable.

| Area | Readiness Questions |
|----|----|
| Requirements | Do released behaviors match approved requirements and acceptance criteria? |
| Tests | Have unit, integration, end-to-end, security, and regression tests passed? |
| Configuration | Are environment variables documented and separated by environment? |
| Database | Are migrations reversible or safely recoverable? |
| Security | Have authentication, authorization, validation, and secrets been reviewed? |
| Reliability | Are timeouts, retries, recovery paths, and background jobs specified? |
| Monitoring | Are logs, metrics, traces, and alerts available for critical workflows? |
| Rollback | Is there a clear rollback or roll-forward plan? |
| Support | Are known issues, user messages, and operational runbooks documented? |

## Deployment Approval

- \[ \] The release owner has reviewed the final checklist.
- \[ \] A rollback owner is named.
- \[ \] Monitoring is active before users depend on the feature.
- \[ \] The team knows what signals indicate failure.
- \[ \] Specs are updated to match the deployed behavior.

## Appendix O: Debugging Checklist for AI-Generated Code

Debugging AI-generated software requires evidence. Do not ask the agent to guess. Give it logs, failing tests, expected behavior, actual behavior, and the relevant specification.

## Before Asking the AI Agent

- \[ \] State the expected behavior from the spec.
- \[ \] State the actual behavior observed.
- \[ \] Provide the failing test name and output.
- \[ \] Provide the relevant stack trace or log excerpt.
- \[ \] Identify recent changes that may have introduced the issue.
- \[ \] Name files or modules that are likely involved.

## Root Cause Review

- \[ \] The proposed root cause is supported by evidence.
- \[ \] The fix addresses the cause, not only the symptom.
- \[ \] The fix does not weaken validation, tests, or security.
- \[ \] A regression test is added or updated.
- \[ \] The debugging specification records the lesson learned.

<table class="class_s8BN">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Debugging Prompt</p>
<p>Here is the expected behavior, actual behavior, failing test output, logs, and relevant spec.<br />
Identify the most likely root cause using evidence only.<br />
Do not edit code yet.<br />
Return:<br />
1. probable root cause,<br />
2. evidence,<br />
3. files to inspect,<br />
4. safest fix plan,<br />
5. regression test to add.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix P: Code Review Checklist

Use this checklist when reviewing code written by a human, an AI agent, or both. The review should verify behavior, maintainability, security, and alignment with the specification.

## Specification Alignment

- \[ \] The code implements only approved requirements.
- \[ \] Every behavior change maps to a requirement or task.
- \[ \] The code does not introduce hidden product decisions.
- \[ \] Specs are updated if the accepted behavior changed.

## Code Quality

- \[ \] Names are clear and consistent.
- \[ \] Functions are focused and not overloaded with unrelated behavior.
- \[ \] Duplicated logic is removed when safe.
- \[ \] Error handling is explicit and tested.
- \[ \] Logs are useful without exposing sensitive data.

## Testing and Safety

- \[ \] Tests cover happy paths, failures, edge cases, and permissions.
- \[ \] Tests verify business behavior, not only implementation details.
- \[ \] Security-sensitive paths have negative tests.
- \[ \] Refactoring does not change behavior unless the spec approves it.

## Appendix Q: Maintenance and Spec Drift Checklist

Spec drift happens when production behavior changes but the specification does not. This checklist helps you keep documentation, tests, and implementation aligned after release.

## After Every Release

- \[ \] Update requirements to reflect accepted changes.
- \[ \] Update API, database, and technical specs if contracts changed.
- \[ \] Update the traceability matrix with released test evidence.
- \[ \] Record architecture decisions that changed the design direction.
- \[ \] Add monitoring observations or known limits to the maintenance notes.

## Monthly Maintenance Review

- \[ \] Compare top user feedback with current requirements.
- \[ \] Review frequent errors and decide whether specs or code need updates.
- \[ \] Review performance trends and capacity assumptions.
- \[ \] Remove obsolete tasks and mark superseded decisions.
- \[ \] Refresh the project context pack before giving it to an AI agent.

<table class="class_s8BN">
<thead class="class-0">
<tr>
<th class="class_sMGP"><p>Template: Spec Drift Review Prompt</p>
<p>Compare the current behavior, tests, user feedback, and monitoring notes against the approved specs. Identify drift, missing documentation, obsolete assumptions, and specs that need revision before the next release.</p></th>
</tr>
</thead>
&#10;</table>

## Appendix R: Glossary of Key Terms

This glossary defines key terms used throughout the book in practical language.

| Term | Definition |
|----|----|
| Acceptance criteria | Clear conditions that prove a requirement has been met. |
| Agent | An AI system or assistant that performs a defined engineering task using context and instructions. |
| Architecture decision record | A short document explaining an important technical decision and its trade-offs. |
| Context pack | A focused package of project information given to an AI agent for a specific task. |
| Continuous integration | A workflow that checks code changes with automated tests and validation. |
| Database migration | A controlled change to the database structure or data. |
| Deployment | The process of releasing software into an environment where users or systems can use it. |
| Engineering intent | The early statement of why a project exists and what outcome it should create. |
| Integration test | A test that checks whether connected components work together. |
| Non-functional requirement | A requirement about quality attributes such as security, reliability, performance, or usability. |
| Product requirements document | A document describing what the product or feature must do and why it matters. |
| Refactoring | Improving code structure without changing intended behavior. |
| Requirements traceability matrix | A table connecting requirements to specs, tasks, tests, code, and review evidence. |
| Rollback | A planned way to return to a safer previous state after a failed release. |
| Spec drift | The gap that appears when actual software behavior no longer matches the written specification. |
| Technical specification | A document explaining how approved product requirements will be designed and implemented. |
| Unit test | A test for one small piece of behavior, usually a function or class. |
| Version control | A disciplined way to track, review, and recover changes to files over time. |

## Appendix S: Recommended Tools and Resources

The book is designed so that the workflow does not depend on a specific external platform. Choose tools that fit your team, budget, privacy needs, and deployment environment. The categories below matter more than any single brand name.

| Category | What you need from it | Examples or options |
|----|----|----|
| Writing and specs | A place to create PRDs, technical specs, templates, and decision records. | Word processor, Markdown editor, internal wiki, shared document folder. |
| Version control | A way to track changes, review work, and recover older versions. | Local Git, GitHub-compatible platforms, internal version-control systems. |
| AI coding assistant | A tool that can work from project context, generate code, explain changes, and help review tests. | Chat-based coding assistant, IDE assistant, agentic coding tool. |
| Code editor | A reliable editor with search, formatting, terminal access, and project navigation. | Any modern IDE or code editor. |
| Test runner | A repeatable way to run unit, integration, end-to-end, security, and regression tests. | Language-specific test frameworks and command-line test tools. |
| Container runtime | A way to package and run applications consistently across environments. | Docker-compatible container tools or platform-native containers. |
| Database tooling | Tools for local development, migrations, backup, restore, and inspection. | Database clients, migration scripts, admin consoles. |
| CI/CD | A repeatable workflow for checks, builds, tests, deployment, and rollback. | Platform pipeline, local scripts, internal build system. |
| Monitoring and logs | Visibility into errors, performance, usage, and production health. | Logging system, metrics dashboard, error tracker, uptime checks. |
| Security review | Support for dependency checks, secret detection, access review, and validation testing. | Static analysis, dependency scanner, secrets scanner, manual checklist. |

## Tool Selection Checklist

- \[ \] The tool supports your workflow without forcing unnecessary complexity.
- \[ \] The team can use it consistently.
- \[ \] It supports review, traceability, and rollback where needed.
- \[ \] It does not require exposing private data unnecessarily.
- \[ \] It fits the project's budget, skill level, and deployment environment.

Final note: tools will change, but the engineering discipline remains the same. Start with clear intent, write testable specs, connect specs to tasks and tests, review AI output carefully, deploy with rollback plans, and keep the specs alive after release.

## In Summary

These appendices give you a complete reusable operating system for spec-driven AI engineering. They are not meant to sit at the back of the book unused. They are working documents: copy them, fill them out, improve them, and use them to keep AI-assisted software development controlled, traceable, testable, secure, reliable, and maintainable.

- Use templates before code generation so agents have clear boundaries.
- Use checklists during review so quality is not left to memory.
- Use traceability after release so software does not drift away from the approved specification.
- Use the prompt library to keep AI work focused on evidence, requirements, and tests.
- Use the glossary and resources as quick references while practicing the workflow.

![](assets/image_rsrcR30.jpg)
