![](assets/cover.png)

![The cover of this book](assets/cover.png)

# Praise for *AI Agents with MCP*

> The guidance on evaluations and tool-list design is worth the price of admission. This is the book for anyone who wants to build MCP servers that hold up outside a demo.
>
> Austin Parker, director of AI Strategy, Honeycomb

> Kyle Stratis has written the definitive guide to MCP that’s also very readable. *AI Agents with MCP* is a great resource for any developer looking to shift from crappy, fragile integrations to a robust, scalable agentic architecture. Kyle provides the blueprint needed to build production-grade agents that actually function in the real world.
>
> Joe Reis, coauthor of *Fundamentals of Data Engineering*

> This book makes MCP approachable without oversimplifying it, giving developers the architectural context and hands-on guidance needed to build practical agentic AI systems.
>
> Neelam Gupta, data and AI leader;\
> cloud, analytics, and agentic AI

> No prior AI experience required. The code snippets carry you from first concept to near working agent, making this the most accessible entry point into MCP programming available.
>
> Anant Wairagade, senior cybersecurity engineer at Fortune 100 company, independent researcher, IEEE senior member

# AI Agents with MCP

by Kyle Stratis

Copyright © 2026 Stratis Data Labs, LLC. All rights reserved.

<!--PUBLISHER-->

Published by O’Reilly Media, Inc., 141 Stony Circle, Suite 195, Santa Rosa, CA 95401.

O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles (<http://oreilly.com>). For more information, contact our corporate/institutional sales department: 800-998-9938 or *corporate@oreilly.com*.

- Acquisitions Editor: Nicole Butterfield
- Development Editor: Michele Cronin
- Production Editor: Katherine Tozer
- Copyeditor: Sharon Wilkey
- Proofreader: Carol McGillivray
- Indexer: Sue Klefstad
- Interior Designer: David Futato
- Cover Illustrator: José Marzan Jr.
- Cover Designer: Susan Brown
- Interior Illustrator: Kate Dullea

<!-- -->

- September 2026: First Edition

<!--Add additional revdate spans below as needed.-->

# Revision History for the First Edition

- 2026-09-16: First Release

See <http://oreilly.com/catalog/errata.csp?isbn=9798341639553> for release details.

The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. *AI Agents with MCP*, the cover image, and related trade dress are trademarks of O’Reilly Media, Inc.

The views expressed in this work are those of the author and do not represent the publisher’s views. While the publisher and the author have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the author disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights. <!--PROD: Uncomment the following sentence if appropriate and add it to the 
        above para:--> <!--This book is not intended as [legal/medical/financial; use the appropriate
        reference] advice. Please consult a qualified professional if you 
        require [legal/medical/financial] advice.-->

979-8-341-63955-3

\[LSI\]

# Preface

This book aims to go deep into the Model Context Protocol (MCP), taking you beyond the available documentation and giving you a deep understanding of the MCP architecture, the features provided by the protocol and its software development kits (SDKs), and most importantly, how to use that understanding to build your own MCP servers and clients and augment your own generative AI workflows with them. By doing this, you can transform standard generative AI chatbots into fully fledged agents, which can act, plan, and use tools on their own, and even work together to accomplish complex tasks.

This book was written amid a sea change in the way MCP protocol and all its official SDKs work. The 2026-07-28 protocol version upended many models of how the protocol worked, completely revamped how the Streamable HTTP transport worked, and made the protocol easier to use and more mature. Naturally, this posed a problem for your humble writer, who had nearly finished the book when the new protocol crystallized. When big changes happen like this, they’re often slow to socialize, and even though nothing is slow in the world of AI, I did my best to cover the current version of the protocol in depth while also calling back to previous versions so that you can master the protocol no matter which era you are working with.

In the opening chapter, you will learn more about AI agents, what they are, how they are used, and how MCP fits into the agentic AI landscape. Chapter 2 covers MCP itself: its history, the problems it solves, its architecture, and real-world examples of MCP in action. Then, Chapters 3 and 4 cover the first of the three major components of MCP: clients. Chapters 5 through 7 cover MCP servers: building basic servers, supporting their advanced features, and then securing and testing them. Chapter 8 then covers the final piece of MCP: transports. Chapter 9 covers the wider MCP ecosystem: the MCP Registry, tools for development and deployment, MCP extensions, and how you can get involved with building the next generation of MCP itself.

This book does require some previous knowledge. You don’t need to be an AI researcher, agent expert, or even a professional programmer to use this book. However, we do assume fluency in Python and general programming knowledge, which will be a great aid in getting all that you can from the time you spend with this book. This book is written against both the 2026-07-28 MCP specification and v2 of the Python MCP SDK.

The goal of this book is twofold. The primary purpose is to get you comfortable with every feature and component of the MCP, enabling you to build agent applications, clients, and servers, and even contribute to the protocol and its various SDKs. As you read through this book, you will slowly build up a client and then a server that supports every aspect of the latest MCP specification. The accompanying explanations will give you fundamental knowledge of how to build with the protocol, while the applications built through the chapters will give you the practical experience needed to master it. Chapter 8 takes a different tack: the code you will see comes straight from the implementation of the standard transports, giving you a deep understanding of how transports work and enough of a foundation to build your own should the need ever arise.

The secondary purpose of this book is to serve as a reference guide. The sections of the chapters that follow dealing with the architecture and Python implementation of the MCP include links to code, the protocol specification, and articles and projects that address or otherwise use the protocol. These will serve as starting points whenever you need to learn more about a concept addressed in the book or where that concept fits into the current (and fast-moving) state of the protocol. In addition, I hope that the mini-projects that you build throughout the book will be a gold-standard set of examples for you to apply to your own projects.

# Conventions Used in This Book

The following typographical conventions are used in this book:

*Italic*  
Indicates new terms, URLs, email addresses, filenames, and file extensions.

`Constant width`  
Used for program listings, as well as within paragraphs to refer to program elements such as variable or function names, databases, data types, environment variables, statements, and keywords.

**`Constant width bold`**  
Shows commands or other text that should be typed literally by the user.

*`Constant width italic`*  
Shows text that should be replaced with user-supplied values or by values determined by context.

###### Tip

This element signifies a tip or suggestion.

###### Note

This element signifies a general note.

###### Warning

This element indicates a warning or caution.

# Using Code Examples

<!--PROD: Please reach out to author to find out if they will be uploading code examples to oreilly.com or their own site (e.g., GitHub). If there is no code download, delete this whole section. If there is, when you email digidist with the link, let them know what you filled in for title_title (should be as close to book title as possible, i.e., learning_python_2e). This info will determine where digidist loads the files.-->

Supplemental material (code examples, exercises, etc.) is available for download at [*https://oreil.ly/ai_agents_mcp*](https://oreil.ly/ai_agents_mcp).

If you have a technical question or a problem using the code examples, please send email to [*support@oreilly.com*](mailto:support@oreilly.com).

This book is here to help you get your job done. In general, if example code is offered with this book, you may use it in your programs and documentation. You do not need to contact us for permission unless you’re reproducing a significant portion of the code. For example, writing a program that uses several chunks of code from this book does not require permission. Selling or distributing examples from O’Reilly books does require permission. Answering a question by citing this book and quoting example code does not require permission. Incorporating a significant amount of example code from this book into your product’s documentation does require permission.

We appreciate, but generally do not require, attribution. An attribution usually includes the title, author, publisher, and ISBN. For example: “*AI Agents with MCP* by Kyle Stratis (O’Reilly). Copyright 2026 Stratis Data Labs, LLC, 979-8-341-63955-3.”

If you feel your use of code examples falls outside fair use or the permission given above, feel free to contact us at [*permissions@oreilly.com*](mailto:permissions@oreilly.com).

# O’Reilly Online Learning

###### Note

For more than 40 years, [O’Reilly Media](https://oreilly.com) has provided technology and business training, knowledge, and insight to help companies succeed.

Our unique network of experts and innovators share their knowledge and expertise through books, articles, and our online learning platform. O’Reilly’s online learning platform gives you on-demand access to live training courses, in-depth learning paths, interactive coding environments, and a vast collection of text and video from O’Reilly and 200+ other publishers. For more information, visit [*https://oreilly.com*](https://oreilly.com).

# How to Contact Us

Please address comments and questions concerning this book to the publisher:

- O’Reilly Media, Inc.
- 141 Stony Circle, Suite 195
- Santa Rosa, CA 95401
- 800-889-8969 (in the United States or Canada)
- 707-827-7019 (international or local)
- 707-829-0104 (fax)
- [*support@oreilly.com*](mailto:support@oreilly.com)
- [*https://oreilly.com/about/contact.html*](https://oreilly.com/about/contact.html)

We have a web page for this book, where we list errata and any additional information. You can access this page at *[*https://oreil.ly/ai-agents-mcp*](https://oreil.ly/ai-agents-mcp)*.

<!--Don't forget to update the link above.-->

For news and information about our books and courses, visit *[*https://oreilly.com*](https://oreilly.com)*.

Find us on LinkedIn: *[*https://linkedin.com/company/oreilly*](https://linkedin.com/company/oreilly)*.

Watch us on YouTube: *[*https://youtube.com/oreillymedia*](https://youtube.com/oreillymedia)*.

# Acknowledgments

Writing a book might be one of the hardest things I’ve undertaken in my life, so much so that I think I’m going to take a vow of silence for a while after this.

Before anything, I want to thank my ever-patient wife, Andrea, and daughter, Persephone. You two are the reason and inspiration for all that I do. This has been a huge sacrifice on your part, and not only did you manage it and make space for all the work it required, but you did so while encouraging and supporting me all the times I wanted to give up and toss my laptop into the ocean.

To my parents and my grandparents, both with us and not, your love, your example, and your sacrifice taught me over and over again the resilience I would need to write one of the most exciting and comprehensible books to ever be published. I truly would never have even approached this without having you to look up to.

To Chip Huyen, Joe Reis, Susan Shu Chang, and my great uncle Nicholas Gage: your writing advice and guidance over the years has been indispensable to me as I navigated writing this book. Every nugget, bit of encouragement, and suggestion was like manna from the heavens during this journey.

Huge thanks to my editors Michele, Jill, and Nicole for their input and, again, patience, during this process, as well as our technical reviewers for helping sharpen this book into something great, and Max Isbey at Anthropic for his input and advice on the ever-changing MCP landscape and especially the Python SDK.

And a quick shoutout to Joe’s Practical Data Discord and the ed3d.net Discord. All the free therapy sessions and, more seriously, the wonderful friends I’ve met goofing off in those chats have been pivotal to me surviving this process.

And, most of all, to you, the reader, without whom this book wouldn’t exist. Thanks for investing your time with me; I hope you know what you’re getting into.

# Chapter 1. Agentic AI and MCP

Toward the end of 2024, Anthropic released the Model Context Protocol (MCP) to great fanfare. Not only did Anthropic standardize a way to transform chatbots from simple talkers into agents that could act, but it released MCP concurrently with support from popular AI-powered IDEs as well as Anthropic’s Claude Desktop, driving speedy adoption. One of the major pieces of the MCP architecture, the MCP server, was made to be incredibly simple to spin up, but powerfully complex when advanced workflows were needed. This led to a rapid flood of user-created MCP servers, augmenting generative AI workflows and cementing the adoption of MCP as *the* standard for building AI agents.

But what brought us from large language models (LLMs) to agents? To be glib: a whole lot of experimentation. When LLMs first entered the public consciousness, the primary way to interact with them was via a chat dialog on a website. They were simple conversational chatbots, prone to errors, and restricted to the information in their training data. *Retrieval-augmented generation* (RAG) came along to solve that, initially by software intercepting an LLM query, searching a vector database for related data, and enriching the LLM prompt with related data that it retrieved. Around the same time, [ReAct (*REasoning + ACTing*)](https://arxiv.org/abs/2210.03629) was introduced, a technique that gave LLMs the capability to alternate between reasoning and task-specific actions. Still, these actions were largely confined to the prompt.

In 2023, OpenAI introduced ChatGPT plug-ins: third-party tools that could be directly exposed to ChatGPT. This lead to security risks, so later that year the company introduced *function calling*. [Function calling](https://oreil.ly/hwxK4) became a first-class member of the OpenAI API, which worked by accepting structured tool definitions (including their inputs) and getting a structured response from the LLM with instructions to call the function with whichever parameters the model determined the function required. This brought us closer to the idea of the *augmented LLM*: an LLM that can query outside data for additional information (*retrieval*), commit actions (*tools*), and, not explicitly mentioned here, decide what information to remember in its local context.<sup>1</sup>

Figure 1-1 shows the different evolutions on the path to the base-augmented LLM that has retrieval, tooling, and memory capabilities that it can reach out to. The first interaction mode with LLMs (labeled A) was via a web viewer without any additional visible systems between the model and the user. The second (B) shows retrieval with RAG: a user queries an LLM, but some middleware captures the prompt, uses it to query a vector database (this allows us to use vector similarity measures to find semantically similar information), and enriches the user prompt before passing it along to the LLM. This gives the LLM additional information it may not already have access to, guiding its responses. The third (C) shows traditional function calling: the user queries the LLM with tool definitions, the LLM decides to call one of the tools and emits some structured output with the function name, parameters, and parameter values. The compute environment executes the tool, and the result is sent back to the LLM to present it to the user in natural language.

![Diagram illustrating the evolution of interaction modes with language models: A) basic user-LLM interaction via web interface, B) RAG-enhanced LLM using vector databases for enriched input, and C) function calling with tool definitions and executable code environment.](assets/aiam_0101.png)

###### Figure 1-1. The original state of commercial LLMs (A), an early RAG system (B), and function calling (C)

This augmented LLM has become the standard conceptualization of an LLM since then, as these capabilities have gone beyond just a standard to becoming table stakes for every LLM provider in existence. This LLM allows us to build more complex workflows, and also has led us to development of the agent.

# What Is an Agent, Anyway?

But what exactly *is* an agent? If you search this on Google, you will find more definitions than you will find links. If you ask Claude or ChatGPT a few times in a row, you might even get different answers as well. Everyone seems to have an opinion on what is or isn’t an agent, but it is difficult to talk about agents without settling on a common definition.

For the purposes of this book, we will use the definition used by Anthropic in “Building Effective Agents”: *agents* are “systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks.” Agents are usually implemented as LLMs that receive a task and then use tools to execute an action and gather feedback before proceeding. A *tool* is any code that isn’t a part of an LLM but that the LLM can choose to call to accomplish a task.

The action and feedback gathering occurs in a loop. The LLM decides a course of action, does the first step of it, feedback (typically, the result of a tool call) is gathered and sent back to the LLM, and then the LLM decides whether to present the result as a final result to the user, use the feedback it gathered to do another action, or gather more information from the user. Let’s take a look at a common use for agents and what this loop would look like for each outcome. For this example, let’s imagine a coding task: you are in an AI-powered code editor like Cursor or Devin Desktop (formerly Windsurf) and you ask the chatbot to write unit tests for your code. The action-feedback loops may look something like Figure 1-2.

![Diagram illustrating an action-feedback loop for a coding agent, showing interactions between a user, an LLM, and environments for tasks like reading code, writing tests, and receiving test results.](assets/aiam_0102.png)

###### Figure 1-2. A hypothetical action-feedback loop for a coding agent

This diagram shows an example *action-feedback loop* (*AF loop*) for a coding agent. This loop comes from the *ReAct loop*, which is typically thought of as having three distinct steps, instead of the two implied by *action-feedback*:

1. Reason  
The model reasons about the goal and its current state to decide on the next action.

2. Act  
The model uses its environment (the tools available to it, any fields fed to it, the user’s prompt, previous conversation history, and more).

3. Observe  
The action results are fed back to the LLM for it to observe the result. It then loops back to reasoning to decide the next step in the problem-solving process, which can include declaring the task complete and returning the results to the user.

In this example, the user initiates a task by asking the agent (nicely) to write unit tests for their code housed in *feature.py*. The first loop is initiated: the LLM breaks the user request into steps, then it decides to read *feature.py* by using what is available to it in its environment: a file reader tool, the file itself, the user prompt, etc. The feedback, then, would be the read code itself, its structure only, or some other representation of the file. This feedback is returned to the LLM, which observes it and uses that to decide its next step. The next AF loop that the agent performs could be to write all the tests that are implied by the contents of *feature.py*. Writing the tests, then, is the action; the environment could include test writing standards, a file writing tool, etc., while the feedback is the written code.

The agent could then enter the third AF loop, where it runs the tests as its action. The environment for this loop is the test environment and tools to run the tests, and the feedback to the LLM would be the test results, test coverage, or anything else that would be helpful to the model to determine any further steps. After this loop, if the results are satisfactory, the loops can end. If not, the agent would probably choose to rerun AF loop 2 or perhaps take a different, more precise action, like fixing the failing tests, then run AF loop 3 again and continue until the results are satisfactory.

###### Tip

It’s not enough to say that an LLM with a tool is an agent. An agent should use an augmented LLM with access to retrieval, tools, and memory, and should be able to call tools, provide feedback to the LLM, and run self-directed loops instead of immediately returning tool results to the user.

The AI loop is distinct from an *agentic workflow*, a system in which code, rather than the LLM, determines the path the logic will take, but still calls an LLM to do some part of the work. This is a common pattern in agentic systems, and can be very useful for complex tasks that require some level of deterministic logic as enforced by the code. For example, imagine an application that takes code as an input and turns it into its equivalent in another language. A workflow approach to this takes the input code, calls an LLM to detect the language the code is in, and if it doesn’t detect a language, returns a failure message to the user.

If the LLM does detect a language and it is one that you have a deterministic parser for, then the code gets fed to the deterministic parser, and the translated output is returned to the user. If a language is detected that you don’t have a parser for, you would call an LLM again and prompt it to do the translation for you, returning the output to the user. This is *prompt chaining*, a common agentic workflow pattern for tasks that require one or more calls to an LLM and a code path for deciding which next steps to take to complete that task.

Figure 1-3 shows this prompt-chaining workflow in detail. The user asks the software to translate a file into TypeScript. The workflow begins with the first chained prompt that determines the user’s task and breaks it into steps. This is sent as structured output to the LLM with the next prompt, which detects the language of the text.

![Diagram illustrating a prompt-chaining workflow for language detection and translation, showing sequential steps from user request to translation validation using LLM prompts.](assets/aiam_0103.png)

###### Figure 1-3. A hypothetical prompt-chaining workflow for a language detection and translation agent

The LLM then returns structured output that includes the detected language and the model’s confidence in its prediction. This structured output is sent again to the LLM, this time with the translation prompt. The translated code is sent a fourth time to the LLM with a validation prompt. The validated output is then returned to the user.

In this workflow, a series of LLM calls with prompts that build on the results of the previous calls are made, with the workflow’s direction driven primarily by the code rather than the LLM.

Other common workflow patterns include *parallelization*, where several LLM calls are made at once and the results are combined. Extending the language translation example a bit, a parallelization workflow would fan out a translation request into separate, independent LLM calls (perhaps doing several translations at once), and results would be combined by an aggregator function before being delivered to the user.

In *routing*, an LLM classifies an input and then makes one of several possible LLM calls with the classified input. For example, the router LLM classifies a user request as a translation request and sends it to the translator LLM, while it classifies another request as a grammar-checking request, and so routes that request to another LLM better suited for that task.

The *orchestrator-worker* workflow uses one LLM to break down a task, calls worker LLMs to work on the smaller tasks, and finally calls an aggregator LLM to put the results together. Perhaps in a language translation task, the orchestrator calls small LLMs to translate individual words or phrases, with the final one being tasked with reassembling the translation (this would go horribly, of course).

Finally, the *evaluator-optimizer* workflow uses an LLM to generate a response to the user prompt and a second LLM call to evaluate that response and either present it to the user if it’s acceptable or return it with feedback to the first LLM conversation for refinement.

By contrast, an agentic approach would provide language detection and translation tools to the LLM, and simply ask it to detect the language of the input and use that to pick the correct tool to do the translation. Figure 1-4 shows this process: the user provides code input, and the LLM is called.

The LLM does a reasoning step, understanding what the user is requesting, and then planning out the next step. The next step is typically an AF loop, where for a given step in the problem-solving process, an action is taken given the agent’s *environment* (the tools, user context, conversation history, files, and any other data made available to it), and then the result is observed and added to the agent’s scratchpad to inform its next steps.

If the feedback doesn’t determine that the task is complete, the AF loop may repeat after another round of planning by the LLM. This will continue until the entire process is completed.

![Diagram showing the process of a language detection and translation agent with user input, action-feedback loops for language detection and translation, and a decision-making stage for the LLM.](assets/aiam_0104.png)

###### Figure 1-4. A language detection and translation agent

Using the same file translation task we’ve been discussing, the user sends the same prompt to the LLM, but the actions taken by the LLM couldn’t be more different: from the LLM’s perspective and from the agent developer’s perspective. From the LLM’s perspective, instead of working through a series of prewritten prompts, it uses the prompt to reason about the individual steps it needs to take before doing anything.

Then, it takes the first step, or action, using its environment, which includes the user prompt, the system prompt, the tools and files available to it, and anything else. The result of that action is the feedback, which is sent back to the LLM, which then uses that to reason about what to do next: continue on the previously built course of action, change the course of action, or return to the user. This is primarily driven by the LLM itself; it has agency.

Contrast this with the prompt-chaining workflow, in which the LLM makes no decisions but is just given a set of prompts in a specified order. In this workflow, the developer has to develop the steps, prompts, and flow control up front, while giving the model agency allows the developer to offload nearly all this work to the LLM. The chief difference to remember is that agents are able to decide which tools to use and actions to take over one or more AF loops, while workflows use code paths to determine which tools to use and actions to take, and how to take those actions.

# How Are Agents Used in Generative AI?

As you saw in the preceding section, agents are deployed for complex tasks requiring planning, decision making, and tool use. Typically, a user won’t notice any obvious difference between interacting with an agent and interacting with non-agentic LLMs: there’s a chat box with a chatbot at the “other end” of it, the user asks it questions, and it answers. One key difference with agents, though, is that users can ask them to *do* something, and agents can take action and interact with their environment via tools. A user might experience this as nothing more than a more powerful chatbot, but agents can provide customized experiences to the user via their usage of tools, specialized prompts, data resources, memory, and the ability to coordinate and collaborate with other agents.

Because agents are autonomous modifications of existing LLMs, using agents looks just like using an LLM: you give it text (a prompt), and you get a response back. But as agents, LLMs now can choose how they solve problems, interact with the outside world in order to do so (whether that’s in the form of files on the LLM’s machine or external services like Slack), retain memory of interactions with multiple users, and autonomously do research on the web, parallelizing research tasks that would be mostly sequential in a non-agentic or human system.

# What Do Agents Enable in Generative AI?

Agents and the design patterns that are being invented and explored for them are enabling some of the most exciting new advances in generative AI. A single agent transforms an LLM with a static source of information (from its training data) into something that can access new information, take action on its environment via tools, act semiautonomously, and communicate with other agents. All this behavior comes from both the architecture of the agent (specifically, the AF loop discussed earlier in this chapter), and the abilities that are added on to an LLM in an agentic system: data retrieval, tools, and memory.

Before agents were widespread, it was most common to interact directly with an LLM via a chat interface. The only information that the LLM had available came from its training data, so the models were frozen in time, and a model couldn’t remember anything about the user’s chat history or use tools. RAG was one of the early techniques used to give LLMs more information to work with, and gave rise to chatbots that could answer questions with information in an organization’s knowledge base, support documents, or other data sources. This remains one of the most important context-modifying techniques in use today. Other techniques, like fine-tuning, have been used to do tasks like expanding the foundation model’s *knowledge* or giving the chatbot a different *personality.*

Agents, however, allowed for something potentially even more powerful: the ability to act autonomously, call deterministic code using its own *judgment* and environmental feedback, coordinate with other agents, store short-term *memory* of the user’s chat history and other information, and, perhaps most importantly, communicate with the outside world via the web and specialized tools that use publicly available APIs. While most of these actions aren’t themselves requirements for a system to be considered an agent, the power of LLMs combined with an autonomous agent loop and these bolted-on model augmentations has led to some of the most exciting advances in generative AI yet, potentially reshaping the web itself.<sup>2</sup>

# Examples and Use Cases for Agents

To really explore how agents are used, what they allow us to do, and what kinds of tasks they excel at, it will be helpful to look at some use cases of agents, real-life examples of those use cases, and, where possible, their architectures. Agentic systems are being deployed seemingly everywhere, but a few use cases have really shined recently:

Coding agents  
These might be the most common and popular agents, and you’ve likely worked with one or more. Unsupervised applications like Anthropic’s [Claude Code](https://anthropic.com/claude-code) and OpenAI’s [Codex](https://openai.com/codex) provide a command-line interface (CLI) for instructing the agent(s), but code changes are done in the background, freeing you up to do other tasks while it works. Supervised applications include [Cursor](https://cursor.com), [Devin Desktop](https://devin.ai), and the [GitHub Copilot](https://github.com/features/copilot) extension for Visual Studio (VS) Code and provide a UI within a familiar code editor, allowing you to view and approve the changes made by the agent.

Research agents  
These agents are used to do deep research on a topic, using memory, tools like web search, and in some cases, additional autonomous agents to pursue various avenues of research. Anthropic’s [Research agent](https://oreil.ly/Tpme5) is a good example that uses a combination of built-in and user-provided tools to conduct its research, a memory store to provide context and a scratchpad of current research directions, and subagents orchestrated by the main agent to pursue individual research directions. You can learn more about Claude Research’s architecture and how it works on the [Anthropic website](https://oreil.ly/5nVEn).

Customer service agents  
These agents are becoming ubiquitous. While most in the wild are simple decision trees or LLM-powered chatbots with RAG, more and more customer service agents are becoming true agents, adding tool use and memory to better service customers’ questions, guide them through fixing their issue (or attempting to fix it directly), and, when needed, more accurately escalate issues.

Software-specific copilots/assistants  
Many software applications and platforms, especially those that service enterprise customers, are adding copilots that help their customers use and manage the software. These agents will often have tools that are specific to the software; one may be able to build charts with user data, another may generate branded reports, and yet another may help users query their software’s data with natural language.

These are just a few of the most popular use cases for agents, but agents’ inherent flexibility and autonomy make the possibilities for their use nearly endless. Interactive [art projects](https://oreil.ly/I8cRY), AI “personalities” built up over many interactions with people and other agents (like [Void](https://cameron.stream/void) on Bluesky), 3D modeling agents, agents “embodied” in physical objects, and agents that act as an all-in-one personal assistant are just a few less common but perhaps more interesting uses for agents.

# The Model Context Protocol’s Role in Agentic AI

Before MCP, even though agentic AI was still fairly new, organizations that were building internal generative AI platforms and public frameworks like LangChain had to come up with different ways for users to implement tools and then give them to an LLM, with different LLMs requiring their own connector. This led to the *M × N problem*: for each of $`M`$ LLMs that needs to be supported, you need $`N`$ connectors for each tool, data source, etc. that you want to connect. If you support 3 models and 4 tools, you have to write 12 connectors that largely repeat themselves, increasing the opportunities for hard-to-diagnose bugs to pop up (Figure 1-5).

![Diagram illustrating the "MxN problem," showing how three models require twelve connectors to interface with four tools.](assets/aiam_0105.png)

###### Figure 1-5. In this design, 3 models need access to 4 tools, resulting in 12 (4 × 3) connectors being needed, demonstrating the *M* × *N* problem

The Model Context Protocol, inspired by the Language Server Protocol (LSP), provides a common interface for connecting tools, prompts, and data resources to LLMs. In this way, for any number *M* of LLMs, you write *N* connectors, transforming the *M* × *N* problem into *M* + *N*. In our example with 3 models and 4 tools, this would mean we need only 7 connectors instead of 12, as depicted in Figure 1-6.

Each model or AI application simply needs its own connector to the MCP server, and MCP provides a common interface for all of them to use the available tools.

By creating a simple, standard interface for models to use tools, MCP servers reduce the *M* × *N* problem to an *M* + *N* problem: any model that supports tool use can be connected to an MCP server via an MCP client, so only one connector (for MCP, this is the client) is needed for all the tools provided by a single MCP server. Every server that supports tools exposes `ListTools` and `CallTool` endpoints, which the host application calls via its client to get the tools available from the server and call them, respectively.

![The M+N solution](assets/aiam_0106.png)

###### Figure 1-6. With MCP sitting between models and the tools they connect to, each model and each tool needs only one connector to either an MCP client (models) or an MCP server (tools)

###### Note

The main components of MCP are the MCP server, the MCP client, and the MCP transport. The *server* provides tools, prompts, data resources, and more via a common interface. The *client* is the *connector* that interfaces between a host application and an MCP server. The *transport* is the underlying communication protocol that allows communication between the client and server. The next chapter covers the MCP architecture as a whole in greater detail.

# Other Protocols in Agentic AI

With the success of MCP, other groups have announced their own agentic protocols. While MCP focuses on standardizing how LLMs access and use tools, prompts, and data resources, other protocols focus on how agents communicate with each other. The most notable of these is Google’s [Agent2Agent protocol (A2A)](https://oreil.ly/KZnvk). When A2A was released, its creators made clear that it wasn’t a competitor to MCP but rather a complement to it, and agents that use MCP to access tools and data can still use A2A to communicate with other agents.

[Agent Communication Protocol (ACP)](https://oreil.ly/aRHO-), like A2A, focuses on the way agents communicate with each other, providing a RESTful API for this communication that allows agents built with different tech stacks and models to work together. [Agent Network Protocol](https://agent-network-protocol.com), a Chinese-developed protocol, again focuses on making interagent communication easier and less brittle. This protocol has identity and authentication built in, and supports encrypted communication between agents.

MCP, by contrast, connects agents to the traditional web via tools. Individual agents are now part of the structure of the web just like users, documents, and programs exposed to the web via an API. A2A and ACP, on the other hand, promise to create a new web of agents that communicate with one another in order to access information, complete user tasks, and potentially much more.

These protocols are interesting and likely to become a part of an overall agentic protocol tech stack (much like the Internet Protocol tech stack) that includes MCP and, if we follow the path of the internet, several other purpose-built protocols. But these other protocols are not the focus of this book. You should explore them, however, and I challenge you to figure out how to incorporate them with MCP.

# Summary

AI agents are a type of AI software that can autonomously direct its actions, using tools that are available to it to affect its environment (a software project, a database system, whatever the agent is active inside of). Agents are used throughout generative AI, both to write code using generative AI and to improve generative AI models themselves. Agents can take many forms, including coding agents and customer service agents, and traditionally their tools were built into the agent software. This means that to support *M* models and *N* tools, agent developers had to write *M* × *N* connectors.

MCP decouples tools from agents, providing a single target for all connectors. This reduces the problem from *M* × *N* to *M* + *N*, which makes scaling up model and tool support much more tractable. MCP isn’t the only protocol available, with A2A and ACP vying for users as well. However, the goals of the other protocols are complementary to that of MCP, which seems to have the largest community using it by far.

In Chapter 2, we will dig into the protocol itself: its history, the problems it solves, and its overall architecture.

<sup>1</sup> This is described in Anthropic’s [“Building Effective Agents”](https://oreil.ly/JFAi3).

<sup>2</sup> Yingxuan Yang et al., “Agentic Web: Weaving the Next Web with AI Agents,” arXiv preprint (2025), [*https://arxiv.org/abs/2507.21206v1*](https://arxiv.org/abs/2507.21206v1).

# Chapter 2. An Introduction to the Model Context Protocol

To best understand MCP, it’s important to understand its history, what inspired its creation, what problems it solves for developers, and how it is designed. The growth of the protocol’s usage has been nothing short of explosive, and with the rapid development of the protocol itself, the official and unofficial SDKs, and the wider ecosystem, it’s easy to lose sight of why MCP was created in the first place and what problems it was designed to solve. Having a deep understanding of these details will help you better understand the design choices made in the protocol and how to best leverage the components that MCP provides.

First, we will get into a time machine and travel all the way back to 2024, when an Anthropic engineer was getting annoyed at having to constantly switch between Claude Desktop and his code editor. You will learn about this surprising origin story of MCP, including the diverse tools and frustrations that inspired its creation. Then, we will take a look at some of the problems MCP was built to solve through the lens of its creation. We will also look at some real-world usages of MCP, such as MCP servers (both local and remote) and applications that host MCP clients, enabling the use of MCP servers. You will see how they solve not only their specific problems, but the broader ones that the protocol was designed to handle. Finally, with all this context, we will dig into the architecture of MCP itself: its components, how they work together, and how you can customize and build with them.

<aside class="pagebreak-before less_space" data-type="sidebar" epub:type="sidebar">

# What’s in a Name?

By now, it’s probably easy to take MCP’s name for granted: Model Context Protocol. We know what MCP as a whole is, we know that *model* refers to LLMs and that *protocol* is what MCP is, but what about *context*? MCP is a protocol for providing context to an LLM.

Context for LLMs, broadly, is any information given to the model for a user query, including the query or prompt itself. We often talk about a model’s *context window*, which is the amount of context, typically in tokens, that a model can take. This can be thought of as the model’s working memory, all the information that it can directly draw on when working on a user query. So MCP is a protocol for providing context to the model. For MCP, this can be tool names and definitions, prompts, data URIs, and more.

This brings us to the practice of *context engineering*, which is concerned with how the entire context provided to a model is defined and designed to accurately guide the agent to the correct outcome, or, in the words of [Andrej Karpathy](https://oreil.ly/eLZvd): “context engineering is the delicate art and science of filling the context window with just the right information for the next step.” This is precisely what MCP enables.

</aside>

# The Genesis of MCP

MCP was born out of an internal project at Anthropic. David Soria Parra, a software engineer at Anthropic, was using Claude Desktop to assist him with his day-to-day work: writing developer tools. But he was frustrated by having to constantly copy and paste code between Claude Desktop and his code editor. If you were doing AI-assisted coding before the current wave of LLM-powered coding tools, you’ve probably experienced the same sort of frustration. He had also been working on an LSP project, which inspired him to take a similar approach to this problem.

###### Note

The [home page for the LSP specification](https://oreil.ly/TCboh) includes a list of programming language servers and SDKs.

The LSP is an open protocol that uses JSON-RPC to enable communication between a client and a server in order to provide advanced language knowledge to an IDE. If you’ve ever used a non-LLM autocomplete, hovered over a variable or a function call to get its definition, or renamed all instances of a variable from your IDE, you’ve likely used LSP and one or more language servers. The protocol was developed by Microsoft for VS Code and standardized in 2016, rapidly becoming the de facto standard for providing advanced language-specific capabilities to IDEs.

While stewing on his problem, Soria Parra was thinking more broadly about how to make it easier for developers to create integrations with Claude Desktop specifically and LLMs in general. He noticed that writing integrations for LLMs, especially for more than one, created the *M* × *N* problem you learned about in the preceding chapter: for each of *M* LLMs that you want to write *N* integrations for, you need to write *M* × *N* connectors. You saw this in Figure 1-5. With the LSP project still in the back of his mind, it dawned on Soria Parra that an LSP-like protocol could be the perfect solution to the *M* × *N* problem.

This would reduce the *M* × *N* problem to an *M* + *N* problem (shown in Figure 1-6); now the integrations don’t need unique connectors for each LLM, but just need to be able to communicate over a shared protocol, allowing a common interface for integrations and LLMs to implement their own connectors. These connectors need to interface with only MCP servers, rather than every combination of LLM and integration, and so the *M* × *N* problem is reduced to an *M* + *N* problem.

Soria Parra brought his idea to Justin Spahr-Summers, an engineer at Anthropic, and the two began setting the foundations for what would become MCP. Later that year, before MCP’s initial release, Anthropic had an internal hackathon. Several teams adopted MCP right away and begin using MCP to build all kinds of tools and other integrations to Claude Desktop. This rapid, organic adoption of MCP was, in hindsight, a sign of things to come only a month later, when MCP was first released to the public.

###### Note

Much of this story comes from an interview with Soria Parra and Spahr-Summers on *The Latent Space Podcast*, which you can find at [Latent Space](https://latent.space/p/mcp).

Before MCP was released, some vendors got early access and were able to build clients and servers for their applications with the help of Anthropic. This immediate integration of MCP into several major IDEs and other tools used daily by developers was a major contributor to MCP’s runaway success. The other, arguably bigger contributor, was how easy MCP made it to build and distribute new tools as MCP servers.

This ease of creation led to a near-immediate proliferation of MCP servers and tutorials on how to build servers. The ecosystem was born. This ease of use did lead to some issues, though, as some servers were built with little to no authentication or authorizations, others leaked sensitive information, and some just didn’t work as expected. This hasn’t stopped the community, though. As more developers gained more experience, they began forming communities like [r/mcp](https://reddit.com/r/mcp/) and [r/modelcontextprotocol](https://reddit.com/r/modelcontextprotocol) on Reddit, as well as a [community-run MCP Discord server](https://discord.gg/v5FsE4Baqq) to share their experiences and help each other out. They developed best practices and standards for development, and contributed to MCP documentation, protocol specifications, the SDKs, and more (like this book!).

###### Note

Given all these resources that have become available, what’s the point of this book? When I began building with MCP, there were plenty of tutorials of varying quality on building MCP servers. Most people were just integrating servers into applications that already had clients built in, like Cursor or Claude Desktop, but I wanted to build client support for MCP into an agent platform and framework I was working on. There were, surprisingly, very few resources (if any) on building clients. This inspired me to write this book, to help others understand both the MCP itself, deeply understand each of its components, and be able to wield the protocol via the Python SDK and fully participate and improve the larger MCP ecosystem and community.

The story of MCP’s beginnings is a bit entertaining, but it also provides important context for truly understanding MCP’s place in the larger generative AI tooling ecosystem. It’s [not REST API](https://oreil.ly/-jBJ6); it’s more akin to LSP that happens to also allow remote servers to exist. It’s a protocol and not tied to any specific SDK or implementation.

MCP exists to be open, and to allow agents to discover tools, prompts, and data, and to decide when and how to use them. Specifically, MCP was designed to make it easier to write integrations for LLMs, allow for two-way communication between agents and servers, and allow teams to easily distribute their tools, prompts, and data sources to other teams and the public. In service of this spirit of openness, Anthropic [donated](https://oreil.ly/6J0Vz) MCP to the Linux Foundation’s Agentic AI Foundation to ensure that it remains a vendor- and service-neutral protocol that serves the entire agentic AI ecosystem.

# The Problems MCP Addresses

MCP wasn’t created just to prevent users from having to copy and paste code between Claude Desktop and their favorite code editor. Sure, that was the immediate problem that led to the creation of MCP, but MCP was built to solve other, more general problems. The copy-and-paste problem that Soria Parra faced and that inspired MCP’s creation was a part of a larger problem that MCP could solve: the need for integrations between Claude Desktop (and LLMs more generally) and other applications like IDEs.

MCP addresses this problem by not only providing a common interface for discovering and using integrations, but also by making it extremely simple to build and distribute new integrations, largely because of the ability to separate integrations from application code. MCP servers don’t just send integrations to the LLM; they have to be able to receive information from LLMs to do things like executing the tool that the LLM chooses or providing lists of integrations to the host application and LLM.

## Integrations

One of the most exciting developments of agents and generative AI has been how they give other applications superpowers. You can ask your notes questions, you can ask your IDE to write a function for you, you can use an agent to organize your calendar or prune your files. However, these uses all require integrations between the application and the LLM that powers the agent. Historically, these integrations were built by the application’s developers and tightly coupled to the application’s codebase. This causes several downstream issues that this section explores in more detail, but one of the most important is that if an application wants to support multiple models, developers will have to write a connector for each integration for each model.

This is the *M* × *N* problem that we discussed in Chapter 1, and that at some point makes building integrations untenable. MCP addresses this problem with the MCP server. The server provides a common interface for both discovering and using integrations such as tools, prompts, and data sources. Application developers using MCP no longer have to write custom connectors for each model and for each integration that they want to support. Instead, they can just connect to the server, get the lists of integrations the server provides, and then call the same function to use the integration (e.g., for tools in Python: `use_tool()` with the tool name and arguments passed as parameters to the function). This “universal connector” architecture is often described as a “USB-C” architecture for integrations, because the connector is the same for all integrations.

###### Note

In this chapter, we’ve talked about integrations and tools somewhat interchangeably. *Tools*, a type of LLM integration, are units of deterministic code (typically functions) that are called and executed by the LLM. *Integrations* are a more general term that includes tools but also anything else, such as data sources as prompt context, that can be integrated into an LLM request.

## Distribution

Previously, teams working with agents had to build their own tools and connectors. Because these were often bespoke and environment specific, they were not reusable and thus difficult to distribute among teams, let alone the public. With MCP, we can share tools, prompts, data resources, and more either indirectly via a code-sharing platform like GitHub or as a running server that models can connect to directly. Because MCP unifies the interface for discovering and using integrations, the integrations themselves can be decoupled from application code, and any agent consuming the integrations just needs to discover what is available and then use the appropriate integration.

This unlocks a force-multiplier effect for teams and individuals. Anyone can make their datasets or tools AI ready by writing an MCP server and sharing it with the world. Teams within a large organization can either dedicate themselves to writing MCP servers and distributing them for use to other teams within the organization, or teams can collaborate on MCP servers and share them throughout the organization, standardizing tools, prompts, and data for the entire business.

## Two-Way Communication

Like many communication protocols, MCP is designed for two-way communication. MCP servers not only can send information to the host application and LLM, but also can receive information from them. This is necessary for autonomous communications protocols, because both parties often need to send each other data to do basic tasks like establishing a connection or requesting a list of available tools from a connected MCP server.

Because MCP is a protocol, MCP itself just requires that communication between the client and server is bidirectional. The implementation is handled by transports, which are responsible for handling the underlying details of client/server communication, such as maintaining connections and passing messages over the established communication channel. MCP comes with two default transports: *Streamable HTTP*, which allows for connections to remote MCP servers; and standard input/output (*stdio*), which is used for local MCP servers. Users are able to implement their own transports as well, which can be plugged right into the existing MCP SDKs. You’ll learn more about transports and how to build them in Chapter 8.

# Real-World Examples of MCP

When deciding whether to use MCP (or any other open technology), it’s important to evaluate the community and ecosystem around the technology. For open source technologies, this can help you decide whether the technology is worth the time and effort to learn and use, has a strong community that can rapidly respond to bugs and build new features, and is stable enough to include in your production applications. Typically, you can get a feel for this by looking at the number of users, who is using it, how many people are contributing to development, and how the technology is being used in the wild.

MCP is a very new protocol, but it already has a strong community and ecosystem. The community-run Discord server mentioned in “The Genesis of MCP” has more than 1,250 members as of this writing, the two subreddits have about 46,000 weekly visitors, and the official [MCP specification GitHub repository](https://oreil.ly/xR17u) has over 8,900 stars. It also has over 78 active issues, where proposals to change the protocol are discussed. More importantly, MCP has more than 20,000 official MCP servers listed on its [official MCP server registry](https://oreil.ly/Q_ztL). But what led to this rapid adoption?

While the generative AI field is as hot as it has ever been, the vibrant MCP ecosystem isn’t just a product of the hype. Upon launch, MCP became supported by major applications from Anthropic and other vendors, like Claude Desktop, Cursor, and Zed. Having working implementations of MCP in applications favored by developers who were already widely using Anthropic’s Claude family of models because of its coding abilities was crucial in encouraging rapid early adoption of the protocol. In addition, the protocol made it incredibly easy to build and share tools, prompts, and data resources via the server, which was released with ample documentation for building and incorporating via several SDKs. From that, a wealth of resources for getting started with building MCP servers followed, and then frameworks like [FastMCP](https://github.com/jlowin/fastmcp) came along (with v1 incorporated into the official Python SDK) to further simplify MCP server development.

<aside data-type="sidebar" epub:type="sidebar">

# MCP or CLI or Skills?

If you’re reading this book, you’ve likely decided that MCP is worth learning. But since it’s been released, there have been reports of MCP’s death. These reports, thankfully for you and me, have been greatly exaggerated.

These originated with some people noticing that already popular and well-documented CLI applications, like GitHub’s `gh`, work more efficiently and consume fewer tokens than equivalent MCP servers. This is sometimes true for the individual developer extending their IDE use case, but as you’ll see in the following chapters, is woefully inadequate for other use cases, such as when a widely documented CLI application doesn’t already exist (and thus isn’t represented in training data), a service provider doesn’t have the resources or expertise to build a whole new CLI application, or agents don’t have access to the CLI, such as those deployed to production. This debate led to one of the prominent announcers of MCP’s death to [reconsider his position](https://oreil.ly/p5Q8E) after using well-designed MCP servers.

A similar observation is sometimes made for agent skills, Markdown files that act as specialized prompts that agents can choose to use on their own on the fly. Progressive disclosure is the major feature of agent skills, which allows an agent to choose how much of the prompt to read and load into its context. Like CLI applications, these work well for the individual developer use case, but they’re much more difficult to distribute, do not encode actual tools, and don’t work well for remote services that need authentication or data pre- or postprocessing, since they don’t contain any code. Where skills do shine, however, is in providing additional, more targeted information on the contents of an MCP server. This helps with context management: instead of loading all tool definitions into the agent’s context at the start, the definitions can be included in a prompt and loaded only when the agent decides that it needs it.

As always, the takeaway is to use the right tool for the job. Do you have access to a CLI, an environment to install executables, and an application that’s well represented in the training data? Are you using the agent primarily locally and don’t want to do wider tool distribution? Then a CLI application could be the best choice for you. If you don’t care about distribution and primarily want to show an agent *how* to do something, an agent skill is a good choice. If you want to help more savvy users better manage their context while using your MCP server, you could distribute an agent skill alongside your MCP server.

</aside>

These are the seeds, planted by Anthropic and nourished by the community, that grew like weeds into the vibrant, thriving ecosystem we see today. Many servers and client integrations are focused on developers, like the [Amazon Web Services (AWS)](https://oreil.ly/QmsC-) wealth of MCP servers supporting AWS developers, the [official GitHub MCP server](https://github.com/github/github-mcp-server) for intelligently managing GitHub repositories, and [Linear’s official MCP server](https://linear.app/docs/mcp) for interacting with Linear projects and tickets. But it’s not just developers who are benefiting from MCP: Canva released an [MCP server](https://oreil.ly/uhw2i) to allow agentic software to help designers with their process; [Blender’s MCP server](https://oreil.ly/PoteK) augments agents to assist in building 3D models; and [Granola’s MCP server](https://oreil.ly/_W_Sn) brings agents tools for recording, analyzing, and summarizing meetings and conversation.

It’s not just servers that show real-world uses of MCP. Client integrations bring MCP tools to specific host applications that have already implemented agentic workflows. This allows those agents to become even more powerful, giving them the gift of tool use. Many of these, like Cline, Cursor, GitHub Copilot, and Devin Desktop are IDEs or IDE plug-ins that allow augmenting the code assistant workflows used in these applications. Beyond editors, chat applications like Slack and BoltAI, the popular API testing client Postman, and desktop assistants like Witsy and 5ire all have MCP clients, allowing users to enhance their experiences with these applications by adding the capabilities provided by MCP servers.

## A Developer’s MCP Use Case

Because MCP is geared toward the developers building with it, it probably makes sense that the most well-established tools and use cases serve developers. When MCP was released publicly, the popular AI-powered IDEs all added support for adding MCP servers to their respective agents. This has been a boon for developers, who can now add even more knowledge and abilities to the code assistants as long as their model of choice supports features like tool calling.

Let’s consider a Python developer who uses AWS heavily, especially the AWS CLI and its Cloud Development Kit (CDK) infrastructure-as-code (IaC) library, and is using the Cursor IDE. Cursor has built-in support for MCP servers and has since MCP was first released in November 2024, and so our developer can add any servers they want to their IDE. Since this developer uses AWS, they can pick from over a dozen official AWS MCP servers that provide access to documentation, tooling (like [cdk-nag](https://github.com/cdklabs/cdk-nag)), and more. From those, they might choose the [AWS IaC MCP Server](https://oreil.ly/p2fwj) that can, among other things, provide an interface to the expansive CDK documentation; give advice on CDK best practices, given existing code; and assist with using Powertools for AWS Lambda within a CDK application.

They could also include the [AWS documentation MCP server](https://oreil.ly/1x60J) to get more accurate answers to questions about AWS and the [AWS API MCP server](https://oreil.ly/TNd8O) to allow their agent to run AWS commands, given natural language prompts. Then, they could decide to add one of several LSP MCP servers to give their agent access to all the LSP features that their IDE also has access to, like code completions, and maybe even a memory MCP server to create a personality for their agent.

###### Warning

Because of tool name collisions, overlapping definitions and use cases, and other factors, tool-choice accuracy (how often an agent picks the correct tool, given a prompt) can be negatively affected when there are a large number of tools. Before you add a dozen servers to your agent of choice, make sure you note or otherwise evaluate (using a tool like [Promptfoo](https://promptfoo.dev)) the tool-choice accuracy of your agent before and after adding servers.

It’s also worthwhile to develop an intuition for when tool calling begins to fail. You can expect failure modes from the obvious, like choosing the wrong tool or hallucinating a tool’s arguments, to less obvious extended tool-use loops, repetitive tool use, or repetitive cycling between two tools.

The possibilities are pretty close to endless: if none of the hundreds of available MCP servers fit your specific need, this book will give you the tools to build your own and share it with the world. One of those tools is an understanding of the architecture of MCP, which at the highest level consists of three major components: the client, the server, and the transport. All three are introduced in the next section.

## A Service Provider’s MCP Use Case

Consider a major software-as-a-service (SaaS) provider, like Stripe or Slack. They provide traditional APIs so that software can access and interact with their software, but now agents are becoming widespread. How do they support their users on the bleeding edge? A service provider would want to build an MCP server or a collection of servers to make their software accessible to agents in the form of tools, prompts, and resources.

The tools provided by the MCP server would be analogous to the provider’s API, and would in fact be best distributed as a remote MCP server endpoint. This would allow the provider to use authorization schemes to ensure that users are accessing only the data and systems that they’re allowed to, throttle requests, scale their server, and more, while providing anyone with an MCP-compatible agent a new set of tools for their agent to use.

###### Warning

Never directly wrap your traditional REST API with agent tools in an MCP server! REST API endpoints are designed to be small, composable, and sensible for humans to use. This is good design for traditional software development, but it is one of the most common antipatterns in agent development today. This is because the LLM at the heart of any agent gets the name and description of each tool loaded into its context window for every call. Too many tools can both confuse the model and blow through your token budget on every call to the model, so the ideal server provides fewer tools than a REST API does endpoints, but each tool encodes the full action you want the agent to be able to do.<sup>1,2</sup>

## A Team Lead’s MCP Use Case

Now let’s imagine an engineering team lead. Their small team is relatively autonomous and doesn’t have a dedicated product manager to help manage its tickets. Management wants visibility into what the team is working on, but the engineers are so focused on their work with coding agents that they keep forgetting to write and update their tickets.

The team lead has a great idea: the team’s ticketing system provider publishes a remote MCP server, allowing team members to distribute agentic access to their ticketing system to all their users via their existing logins. They helped their team members connect their coding agents to the remote MCP server, and now their agents update the appropriate tickets as work is being done on them.

# The Architecture of MCP

MCP follows a client/server architecture, in which a client application like an IDE or chat agent can connect to a local or remote server and exchange messages with it. While most are familiar with a simplified form of this architecture used by browsers to interact with websites, a look at the design of the LSP can provide a good introduction to the MCP architecture.

We will start with a short discussion of the overall LSP and MCP architectures, comparing and contrasting the two. Then we will discuss the major components of MCP, what they do individually, and how they work together. These components are the MCP client (along with the host application it is a part of), the MCP server, and MCP transports. We will also talk about some development tools that have popped up to help with MCP development.

## From LSP to MCP

As noted at the beginning of the chapter, MCP was inspired by the LSP, which is ubiquitous in modern IDEs and code editors today. Before LSP, it was common to have language-specific IDEs partially because language support had to be built separately for each language an IDE was to support—another classic example of the *M* × *N* problem (described in Figure 1-5).

LSP solved this by enabling host applications to communicate with language servers running in separate processes via a standard JSON-RPC communication interface. This is done with client code included with the host application and manages connections to language servers, and servers that are launched and run as separate processes. Language servers provide any of a number of additional capabilities to the host application for the language that the server supports, using a universal messaging language and format. Figure 2-1 shows the interactions between a host application and several language servers using LSP.

![Diagram illustrating the LSP architecture, showing interactions between an IDE, an LSP client, and a language server via requests, responses, and notifications.](assets/aiam_0201.png)

###### Figure 2-1. The LSP architecture consists of a host application (the IDE) with a client and one or more language servers

If you are coming into this book with some existing knowledge of MCP, this architecture will look very familiar. Like LSP, MCP involves host applications, client software that manages connections to servers, servers that provide additional capabilities to the host application, and a JSON-RPC communication layer. The architectural influence of LSP is clear, but MCP does have significant differences. While LSP focuses on extending the capabilities of IDEs, MCP is more agnostic to the kind of host application that uses it.

The only requirement to using MCP is a soft one: the host application *should* be agentic in some way, but nothing technical is stopping you from using it in a non-agentic host system. With LSP, servers are typically run as processes local to the host application. When you start your IDE, your language servers are also started up on your machine. MCP, on the other hand, supports both local and remote servers.

When a user adds a local server to a host application like Claude Desktop, they add a server definition that includes the command for starting the server as well as any start-time parameters the server may require. Messages are sent over a local transport layer, typically stdio. Remote servers, on the other hand, are defined by a URL and often support some form of authentication, like API keys or OAuth tokens, using remote transport layers like Streamable HTTP to pass JSON-RPC messages.

###### Note

The Streamable HTTP transport is the default transport layer for remote MCP servers and is supported out of the box by the official MCP SDKs. This allows MCP servers to run on their own process while accepting multiple outside connections. Communication is done with familiar HTTP methods (specifically, `POST`s and, prior to the 2026-07-28 specification, `GET`s), with an optional flag in the header that enables server-sent-events-style (SSE) streaming communication between the client and remote server. You can learn more about the transport [in the official documentation](https://oreil.ly/ykbNy) and transports in general in Chapter 8.

These remote servers can be hosted by a third party on their own web servers or within an organization on their own private network. This really unlocks the power of agentic AI, because now tools can be distributed as easily as REST APIs are for traditional web applications. Figure 2-2 shows how host applications, clients, and servers interact in MCP. If it looks like a copy of Figure 2-1, that’s because it essentially is, and it underscores the deep inspiration LSP had on MCP’s design.

![Diagram illustrating the MCP architecture, showing interactions and data flow between the Host Application, MCP Client, and MCP Server through requests, responses, and notifications.](assets/aiam_0202.png)

###### Figure 2-2. The MCP architecture consists of a host application with a client and one or more MCP servers (only one client instance may connect to a single server)

Here, the MCP client is attached to the host application, and it acts as a nexus point between the host application (along with its LLM) and the MCP server. The host application can call the client, which can then send a request to the server and receive a response from it. Clients and servers can also send notifications to each other, which don’t require a response from the other party.

In this book, we will go deep into each of the main pieces of the MCP architecture: the client in Chapters 3 and 4, the server in Chapters 5 through 7, and then finally, transports in Chapter 8. Throughout, we will build our own clients and servers so that you have experience in building and supporting every feature that MCP has to offer.

## The Host Application and MCP Client

We will start with host applications and the MCP client. Of course, host applications aren’t technically part of the MCP architecture, but they are necessary to use MCP. Host applications are any applications that host an MCP client and use it to extend their capabilities by interacting with MCP servers. No restrictions limit what host applications can be; some common application types are IDEs, chatbot applications like Claude Desktop, frameworks for building agents, and AI-powered terminals like Warp AI.

Clients are a part of the host application and are responsible for managing connections to MCP servers as well as routing requests from the LLM to the appropriate server and back to the LLM. A client instance maintains a one-to-one connection with a single server, relaying messages between the host application and server. Clients can determine which server features make it to the host application and LLM. Some might allow only a server’s tools to be used regardless of which of the MCP building blocks (tools, prompts, and resources) are available, while others may allow all of a server’s building blocks to be used.

###### Note

Some sources may refer to any applications that consume the context provided by MCP clients as *clients*, and in certain contexts, this is a valid usage. However, because this book is focused heavily on the code, we separate the client into two distinct concepts: the host application and the MCP client. The *host application* hosts the MCP client code and interacts with an LLM to provide functionality to its users. Outside of the interaction point with the LLM, the rest of the application code may be completely agnostic to the presence of an MCP client. The *MCP client*, then, is the specific code within the host application that connects to MCP servers and communicates with them.

Clients also provide a few features to servers, augmenting their functionality. These features are sampling, roots, and elicitation. *Sampling* allows a server to make calls to the host application’s language model. This allows servers to provide complex, AI-enabled workflows within their tools while enabling the user to decide what information the tool consumes. As an example, consider report generation. Let’s assume you have an MCP server that has access to your organization’s database of sales data. You could prompt your application to build a report of the last six months of sales. The application would call the sales reporting tool, which would retrieve your raw data from the database, then send it along with templates stored in the server back to the client along with another prompt that tells the host LLM to generate the report, given the prompt, raw data, and report template.

*Roots* allow clients to mark specific parts of the filesystem that a connected server has access to. These can be useful across many workflows, such as automatically restricting a server’s access to a specific project directory or allowing users to select specific files and directories to make available to the application and thus any connected servers. It’s a powerful way to provide filesystem context to servers that need it, but it is *not* a secure way to limit the blast radius of a malicious server. This is because the MCP specification says only that servers *should* respect any roots provided by the client, but does not require it. This probably serves as a compatibility feature for servers that don’t access the filesystem, but roots being ignorable make them a poor substitute for a proper access control system.

*Elicitations* are a relative newcomer to the MCP client feature set. Elicitations are similar in purpose to sampling: whereas sampling allows the server to make calls to the host application’s language model, elicitations allow the server to reach back into the host application via the client and request input from the user. This means that servers, when connected to clients that support the feature, can construct not only complex LLM-powered workflows, but also workflows that include human feedback, providing even more flexibility and out-of-the-box functionality to host applications as long as the application’s client and host application both support it. Why also the host application? Elicitations need some kind of UI to communicate requests for information to the user and retrieve that information from the user, which can’t be done by the MCP client alone.

###### Tip

Both sampling and roots are in the process of being deprecated as of this writing. They will be supported through at least July 2027. However, no additional work will be done on them at either the specification level or the SDK level.

The client exists to provide a connection between the host application and the MCP server. The client manages the connection itself, relays messages between the host’s language model and the server, and provides features that enable more complex workflows to be run by the server itself. The server is the other major component that you will encounter as an MCP developer. In fact, you will typically spend the most time working with servers, whether you are installing them for personal use, connecting them to your own agentic applications, or building them for others to use.

## The MCP Server

Servers are the most visible part of the MCP architecture. Like their predecessors in LSP, MCP servers are responsible for providing a wide range of capabilities to the host application that is connected to it. In LSP, these capabilities are typically language specific and include code completion, documentation tool tips, and other things along those lines. In MCP, however, servers don’t need to run local to the host application, and servers have a much broader range of capabilities they can augment the host application with. These capabilities typically fall into three categories: actions, data, and language model prompts. These represent tasks the host application can do, what it can do them with, and how to interact with the language model, respectively, and fit into the three major MCP server building blocks: tools, resources, and prompts. Table 2-1 shows which capability category each MCP building block fits into.

| Building block | Capability category    |
|----------------|------------------------|
| Tools          | Actions                |
| Resources      | Data                   |
| Prompts        | Language model prompts |

Table 2-1. The MCP server building blocks, or primitives, and the capability categories they correspond to {#primitives_and_capabilities}

*Tools* represent actions. These are self-contained functions that can be called by the host application’s language model via remote procedure call. Their names and descriptions are provided to the LLM via the client, and based on the user prompt, the LLM can choose to call the tool or not. If the tool is called, it’ll run wherever the MCP server is running, with the results being sent back to the client and application. Tools are the most common building block in MCP servers, as the most versatile and common way to augment an application’s capabilities is by expanding the actions it can take.

*Resources* represent data. They can come in the form of text files, blob files (like PDFs), database schemas, code documentation, and more. If tools are the verbs of the MCP server’s grammar, resources are the nouns. Resources can be used directly to provide more context to the LLM, or used by tools to operate on the data, or even [as a cache for reducing the size and cost of your LLM calls](https://oreil.ly/wbK-h).

And, finally, *prompts* are the language model prompts that can be used by the host application to interact with its own LLM. While this may seem really similar to sampling on the client side, they serve very different purposes. Sampling allows the server to directly call the LLM being used by the host application, while server-provided prompts are controlled by the application or user: it can decide when and how to use the prompts provided by the server. These are useful when you have a server built for a specific service or application and the builders know it well enough to have tested and built optimized prompts for interacting with said service.

While not quite a building block in the same way that tools, resources, and prompts are, MCP servers also provide utilities that help with server development and debugging. In a strong nod to MCP’s inspiration in LSP, MCP servers can provide a *completions* capability, which provides autocompletion suggestions to users for prompts and resources. MCP servers may also implement logging capabilities, which allow clients to receive and filter structured logs from the server they’re connected to. The final server utility is pagination. If you’ve worked with web APIs (especially REST) or directly with databases before, you’ve most likely encountered pagination already. Pagination allows servers to return a subset of a response to the requesting client along with a token that represents the current position in the overall response data. This utility can help improve performance when dealing with large datasets both locally and remotely.

###### Tip

Like sampling and roots, logging is also in the process of being deprecated as of this writing, but will also be supported through at least July 2027.

Servers will be covered in greater detail beginning in Chapter 5, and you can expect to see more about the major building blocks and utilities, and how to build support for them there. The next major component of the MCP is the transport layer.

## The MCP Transport

Transports in MCP implement the protocol’s communication layer. At the most basic level, they are responsible for sending and receiving messages between the client and server. As mentioned earlier, MCP SDKs come with two default transports: stdio for local connections and Streamable HTTP for remote connections. While these are the most commonly used transports, the protocol allows for the implementation of custom transports as well. These can support use cases for which the default transports are less well suited, as long as the underlying communication channel being used allows for bidirectional message passing.

###### Note

When you are building a client or a server, you are not limited to using a single transport. By supporting multiple transports, you are giving your users the flexibility to choose the best transport for their use case. Anthropic strongly recommends that the stdio transport should always be supported, and you can add support for the Streamable HTTP transport if you plan to deploy a remote server or have your application support adding remote servers.

The main functionality of transports, however, is to manage connections and handle messages. No matter which transport is used, the messages sent between the client and server are always JSON-RPC messages. This means that the transport is responsible for loading the messages into the correct format for the client and server to understand, something the built-in transports handle on their own. MCP has three main types of messages: requests, responses, and notifications. *Requests* can be sent from either a client or a server prior to the 2026-07-28 specification, and only from a client starting from that specification version. Requests are used to initiate an action from the connected entity. *Responses* are replies to requests, and these hold either the result of an operation or error information if that operation has failed. *Notifications* are one-way messages and can be sent by either the client or the server, typically notifying the receiver of a change in state.

As with any part of the protocol, you are able to build your own transports and can use them just as you would use the built-in ones. This is less common, but can be worth doing if you have unique needs, especially around performance and security. Transports should be thought of as a security boundary, and if you have security needs beyond what is provided by the built-in transports, building your own is a good option. You could also build your own if you are integrating MCP with an existing system that already is using a communication protocol or messaging system. You will learn more about the structure of transports and messages in Chapter 8.

## The MCP Connection Lifecycle

Before moving on to the next chapters, let’s briefly cover the MCP connection lifecycle. Prior to the 2026-07-28 specification, this lifecycle governed how each of the MCP components handled creating, using, and closing a connection (which is underscored by the names of the major phases of the connection lifecycle):

Initialization  
The client and server exchange messages to establish which protocol versions they’re compatible with, to share and negotiate supported capabilities, and to share any implementation details that may be relevant to the connection.

Operation  
This is the main “loop” where everything happens. Based on the negotiated capabilities from the initialization phase, the client sends a request to the server, and the server replies with a response, which could include the results of the requested operation or an error if there was a failure.

Shutdown  
The client terminates the protocol connection, with the transport layer being responsible for communicating this termination to the server.

Since the 2026-07-28 specification’s transition to a fully stateless connection model, this lifecycle has changed completely while retaining many of the same features in each phase. The initialization phase is gone. Instead, protocol version compatibility is sent in each request by the client and server, and capabilities are sent by the client with each request to the server, while the server must implement a `server/discover` endpoint that the client can call to check for compatibility up front. This isn’t strictly necessary because the server can just reject requests for capabilities it does not have. Shutdown still exists, but for Streamable HTTP servers, there is no durable connection to close anymore; the client just stops sending `POST` messages to it.

If you’re using the built-in transports for your client or server, the connection lifecycle is almost entirely managed for you, and this becomes less important. Instead, you can focus on connecting and disconnecting from the appropriate built-in session manager provided by the SDK in your language of choice. The protocol also enables authorization at the transport layer, and transport developers who want to include authorization are required to implement [OAuth 2.1](https://oauth.net/2.1) authorization support. We will cover implementing authorization for clients in Chapter 4 and for servers in Chapter 7.

## Protocol Utilities and Other Developer Tools

> Developers, developers, developers, developers!
>
> Steve Ballmer<sup>3</sup>

Part of MCP’s rapid ascent is due to the tooling around it, built by Anthropic and by outside developers in the MCP ecosystem. In the protocol itself is support for special utility messages that can be used by both clients and servers, while outside of it are SDKs, testing and debugging tools, frameworks, and more. These tools, especially the frameworks early on, made interacting with the protocol very simple, very early, contributing to the protocol’s rapid uptake.

More recent tools focus on improving the developer experience, allowing for major overhauls on the official SDKs, directly testing MCP servers, visualizing logs, and similar developer-focused tasks. This will be crucial to MCP’s continued adoption beyond the already stunning explosion in popularity, since developers will be working on and/or near the protocol.

While servers have their own specialized utilities, the base protocol also supports some common utilities that both clients and servers can use, typically to get feedback about or change the state of the connection. The first utility is cancellation. This takes the form of a notification message from either the client or the server that holds a request ID and reason for cancellation, and is used to cancel requests that are still being worked on.

Before the 2026-07-28 specification release, ping was available as a parameterless JSON-RPC message sent either by the client or the server to check whether the connection was still alive. With the move to fully stateless connections, this is no longer supported, although legacy servers and clients may still support it. And finally, progress reporting is also available at the protocol level and allows clients or servers to display an accurate progress bar back to the user that communicates the progress of any operation. You will learn more about all of these in Chapter 6.

###### Note

If you want to use task cancellation, pings, and progress reports, you’ll have to ensure that the client and server both support them. For legacy clients and servers, this is established automatically during the connection process, while for modern ones that support only stateless connections, mutual compatibility can be established by the client sending a `server/discover` message to the server and comparing against its own list.

For those of you building with MCP (hopefully, everyone reading this book!), several developer tools have already been designed to make your life easier. The primary way you will interact with MCP as a developer is through the official SDKs, although some third-party frameworks built on top of the SDKs also exist (they are covered in Chapter 9). These “implement the protocol,” using the language they’re in to manage, handle, and route the messages that are at the core of MCP, and are available in Python, TypeScript, Go, Rust, C#, and more. All of these handle the core functionality of clients, servers, and transports. Another popular tool is [MCP Inspector](https://oreil.ly/_75ql). This gives you a web UI client and proxy that you can use to connect to your servers via any built-in transport and visually test them, which you can see in Figure 2-3. MCP Inspector also provides TUI and CLI interfaces.

![The MCP Inspector UI](assets/aiam_0203.png)

###### Figure 2-3. The MCP Inspector UI connected to an MCP server called secure-filesystem-server

The MCP Inspector UI can give you deep visibility into the workings of an individual MCP server. Being able to inspect resources, prompts, tools, and roots, being able to run tools, send ping messages, and even run sampling and elicitation workflows allows you to manually test every possible aspect of an MCP server. You will learn more about MCP Inspector in Chapter 7.

# Summary

In this chapter, you were introduced (or maybe reintroduced!) to MCP. You learned about how frustrations with working on code with Claude via a chat interface along with a spark of inspiration from LSP led to the creation of MCP within Anthropic and then to its donation to the Linux Foundation’s Agentic AI Foundation. Then, you saw a sampling of the problems that MCP addresses: tool integration, distribution, and communication.

To understand how MCP solves those problems practically, you learned about some real-world MCP use cases, from the common use case of a developer extending their agentic IDE, to a service provider wishing to integrate their service into agents, to a team lead wishing to make the task of writing and updating tickets easier for their team. The final piece of the puzzle was the architecture of MCP. You traced the architectural origins from LSP to MCP and learned about the three major pieces of MCP: clients, servers, and transports, mirroring the structure of the rest of this book.

In the following chapters, you will get an inside look at how the major MCP components work, what their code can look like with the Python SDK, and how to implement your own client and servers. This background—​what inspired MCP, the problems it solves, how it’s being used today, and how it was designed—​should give you more context and a deeper understanding of the components you are going to learn about next.

<sup>1</sup> Jeremiah Lowin, “Stop Converting Your REST APIs to MCP,” *Mostly Harmless*, July 10, 2025, [*https://oreil.ly/lEmbT*](https://oreil.ly/lEmbT).

<sup>2</sup> Kyle Stratis, “Stop Generating MCP Servers from REST APIs!,” *The Edge Cases*, September 7, 2025, [*https://oreil.ly/r2oZX*](https://oreil.ly/r2oZX).

<sup>3</sup> See the [entire chant](https://oreil.ly/wmYoM) from former Microsoft CEO Steve Ballmer at a Microsoft developer conference in 2000.

# Chapter 3. Making an Intelligent Application Agentic with MCP Clients

When working with MCP, you will typically be working with (or building!) clients or servers. On some projects, you may be able to build both. To really understand the protocol and use it to its full potential on your projects, you will need to be conversant with all components of the MCP architecture.

Besides understanding the protocol better, why build clients at all? Even now, as MCP has matured, there is still a lack of software out there that fully supports the MCP specification. If you’re building a coding agent harness, an IDE, a chatbot, an agent framework, or any other LLM-powered application that you want users (or other developers) to extend the capabilities of, you need to build a client into your application. This chapter will help you do just that.

First, we will dig in to host applications: what they are, what they do, and what kinds of applications can benefit from incorporating MCP. Then, we will examine the client itself. This is what makes the host application a host: it hosts the client(s), which in turn enable the host application to communicate with MCP servers.

There is one catch, though: a single client instance can talk to only a single server. If you want to access multiple servers, you will have to launch multiple client instances within the host application, all living on the async exit stack. Chapter 4 delves deeper into connecting to multiple servers.

Then, you will see a very simple host application and the client that it hosts. We will go line by line to help you understand the structure of a client and how it provides functionality to the host application. Finally, you will learn about best practices when it comes to building a client into a host application, ensuring that your application remains secure, reliable, and responsive.

# Introducing the Host Application

Your application can be anything that hosts the client(s) that will manage connections to MCP servers, from a simple chatbot script that takes user input and sends it to an LLM for a response to a fully featured IDE like [Cursor](https://cursor.com) or [Devin Desktop](https://devin.ai/desktop). Thanks to the modularity of MCP, there are very few restrictions on what your host application does in order to support MCP. It needs only to communicate with an LLM and host one or more MCP clients. If you plan to use tools, the LLM your host application uses should also support tool calling.

###### Note

While we use the Claude family of models for our examples, one of the benefits of MCP is that you can connect to any model you want, as long as it supports tool calling. You may need to write additional code to handle any differences in the model’s API or how it returns results.

In Example 3-1, you will see a bare-bones host application. All it does in its current state is take user input in a constant loop and pass it on to an LLM. You can find this script and all other code for this chapter in *ch3* of [the book’s GitHub repo](https://oreil.ly/ai_agents_mcp).

Here we have the beginnings of an MCP host: a very simple script that takes some user input and sends it to an LLM (in this case, Anthropic’s Claude Sonnet 5) and prints a response. Let’s go through it line by line.

##### Example 3-1. A simple host application that takes user input and passes it to an LLM

```
import os

from anthropic import Anthropic
from dotenv import load_dotenv 

load_dotenv()

LLM_API_KEY = os.environ["LLM_API_KEY"]
anthropic_client = Anthropic(api_key=LLM_API_KEY) 

print("Welcome to your AI Assistant. Type 'goodbye' to quit.") 

def main():
    while True: 
        prompt = input("You: ")
        if prompt.lower() == "goodbye": 
            print("AI Assistant: Goodbye!")
            break
        message = anthropic_client.messages.create(
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="claude-sonnet-5",
        ) 
        for response in message.content:
            print(f"Assistant: {response.text}") 

if __name__ == "__main__":
    main()
```

![1](assets/1.png)  
Import a few packages: `os` for loading environment variables, `anthropic` for the `Anthropic` client class, and `dotenv` for temporarily loading key-value pairs from a file into environment variables. This allows you to store sensitive information like API keys outside of the code in a file conventionally called *.env* in a `KEY=VALUE` format.

![2](assets/2.png)  
Call `load_dotenv()` which does the work of loading your keys into environment variables, then gets the loaded key by accessing the `os.environ` dictionary. That key is then used to instantiate the Anthropic client.

![3](assets/3.png)  
Display a welcome message to the user, only once when the script starts.

![4](assets/4.png)  
Enter an infinite loop for the conversation.

![5](assets/5.png)  
Check each prompt for the exit phrase. If it’s found, print a goodbye message to the user and exit.

![6](assets/6.png)  
Handle communication with the model. This is a pattern you’ll see over and over again when making LLM calls from code. From the Anthropic client, you access the `.messages.create()` function and provide it with parameters. For example, `max_tokens` controls the upper limit of tokens to generate in response to the user’s query; `system` sets the system prompt, shaping how the model responds to your user; `messages` is a list of dictionaries of prompts with a specified role (notice that we set `role` to `"user"`, and `content` to the prompt from the user); and, finally, `model` specifies which model should be used. This function is powerful, and not all the available parameters are used here; you can learn more about them in the [official Anthropic documentation](https://oreil.ly/DoXnd).

![7](assets/7.png)  
Loop through the responses generated by the model, printing the text content of any messages received by the Anthropic client.

###### Warning

Do not commit your *.env* files to version control, as this can expose your API keys to the public, leading to consequences like unauthorized use and high costs for pay-as-you-go API access. If you accidentally do this, immediately log in to your key provider and de-authorize the compromised key or keys.

Next, let’s shift from the Anthropic model client to the MCP client that our application will host.

# Designing Your First Client

When you’re building support for MCP into your applications, the client is one of the most important components that you will be building and working with. Clients handle communication between MCP servers and your application, providing the interface between the server, your application, and the LLM you’re using.

Because clients act as the interface between your application and MCP servers, it is up to them to decide which server features they will support. As of this writing, MCP servers can provide the following to a host application:

- Resources, which represent data such as text files, logfiles, and more

- Prompts

- Tools, which are executable code that an agent or model can run

- Sampling, a way for a server to request chat completions from the host application’s model

- Images and audio

- Context, which provides built-in MCP capabilities to tools

You can learn more about each of these in Chapter 5.

In addition, clients can also support *roots* (recall from Chapter 2 that roots are in the process of being deprecated), which define boundaries (such as a specific filesystem location) within which connecting servers should operate. Roots are not strictly enforced, so it is up to the server to respect them and up to the client user to review potential servers before using them.

###### Warning

Sampling and roots are deprecated as of the 2026-07-28 specification release. They will be available for a period of 12 months from that date and then will become candidates for deletion.

As of this writing, two included transport mechanisms are supported by MCP: stdio and Streamable HTTP. This chapter covers how to support each official mechanism, and Chapter 8 delves into the transport layer itself, how official transport implementations work, and how to implement your own transport.

###### Note

Anthropic recently released a beta version of [MCP connector](https://oreil.ly/d7R0s), which promises to allow users to access remote MCP servers directly via the Anthropic SDK’s Messages API. While it seems like this could reduce the need for custom clients, as of this writing it supports only tools and remote MCP servers, which, as you will see in Chapter 7, could represent a security risk. It also ties the user to Anthropic models like Claude, which may not fit your particular use case.

In MCP, a client handles all communication and connections to a server. Because client/server connections are one-to-one, it is typically best to build a client class. A client needs to at least do the following:

- Connect to a server

- Discover the server’s capabilities

- Make those capabilities available to an LLM

Beyond these basic operations, implementing the following features is often helpful:

- Authentication

- Capability filtering

- Model agnosticism

###### Note

In this book, our design uses our own class to wrap the SDK’s `Client` class. You can directly use an instance of the `Client` class in your host application as a context manager, which allows your application to automatically clean up the `Client` instance and any resources it’s using when control exits the context manager’s block. Building a wrapper class as we do in this book, however, gives you additional flexibility in the way you use your client. You can process inputs to and outputs from the server before they touch your application, for example, and more easily maintain long-lived connections to stdio servers by manually controlling when your client connects to and disconnects from a server.

Figure 3-1 shows the layer hierarchy of our design, from the host application down through the client wrapper, all the way to the transport.

![Diagram illustrating the architecture of a host application with a wrapped client, showing layers from the host application to MCP Server interaction.](assets/aiam_0301.png)

###### Figure 3-1. The structure of a host application with a wrapped client

For the rest of this chapter, you will learn how to build each of these features and what they enable for your applications. Let’s start by sketching out an interface for a client class. If you are following along in the [GitHub repository](https://oreil.ly/ai_agents_mcp), the code for this section is in *client.py*, with all host application code in *agent.py*. We will continue with this structure throughout the rest of the chapter.

Now, let’s build out the skeleton of the client that will be used by the host application to interact with MCP servers (Example 3-2). We will start with functions for connecting to and disconnecting from a server, as well as wrappers to help us get a list of tools that a given server makes available and to call those tools.

##### Example 3-2. A code skeleton for an MCP client class

```
...
class MCPClient:
    def __init__(self) -> None:
        pass

    async def connect(self) -> None:
        """
        Connect to the server set in the constructor.
        """
        pass

    async def get_available_tools(self) -> list[Any]:
        """
        Retrieve tools that the server has made available.
        """
        pass

    async def use_tool(
        self, tool_name: str, arguments: dict[str, Any] | None = None
    ):
        """
        Given a tool name and optionally a dictionary of arguments, execute
        the tool
        """
        pass

    async def disconnect(self) -> None:
        """
        Clean up any resources
        """
        pass
```

In this class, you created the signatures for three methods, excluding the constructor:

`connect()`  
This will initialize your connection to the server. The implementation will look different based on what you choose for your transport layer.

`get_available_tools()`  
This will use the client’s server connection to retrieve the tools that the server makes available.

`use_tool()`  
This function will call a tool, given its name with any arguments provided by the caller.

Another good name for your client could be `MCPServer`, as is done in the [official Python examples](https://oreil.ly/6zwD_), since from the perspective of the host application, the instantiated object would represent an MCP server. This can be confusing, so for this example I decided to call it `MCPClient`. In your projects, choose what makes the most sense for you and your users.

Notice that this skeleton started with support for tools. Tools are one of the major MCP primitives and arguably the most popular use case for MCP. Tools can help give agents their agency, augment the knowledge of LLMs, and much more, so we’re starting with implementing tool support and will move on to show how to support all the resources an MCP server can provide.

###### Note

The three MCP primitives are *tools*, *prompts*, and *resources*.

# Initializing the Client and Connecting to a Server

Before writing any code, let’s think about *how* we want to connect to a server. This means thinking about which transport we want to use. In MCP, a *transport* is an implementation of the protocol’s transport layer and manages the way messages are sent between the client and server.

As of this writing, MCP has two major built-in transport implementations: stdio and Streamable HTTP. The stdio transport is suitable when you expect servers will be run alongside the host application, because it uses standard input and output streams to carry communication between the client and server. This is the most common transport, because it is simple to write for and because many commercially available applications that host MCP clients (like IDEs) expect the user to install and run servers themselves.

The built-in Streamable HTTP transport, on the other hand, is best suited for applications using MCP servers that can’t be expected to be run alongside their host applications. This is most apparent in platform development and in hosted tools.

When developing a platform or framework for building and deploying downstream products, it’s not necessarily desirable to also build an MCP server that requires your users to install and run it locally. When you host a remote server, you can control who can access it and any data and tools it provides, set up auth, and control its execution environment. Most enterprises that are experimenting with MCP (especially those already experienced with serving REST APIs to end users and developers), are doing so by providing remote servers over Streamable HTTP. If you wish to use those, you’ll want to build Streamable HTTP support into your client.

###### Warning

Any transports, including Streamable HTTP, need to be properly secured to prevent security problems. This includes authenticating the connection and validating origin headers in order to prevent DNS rebinding attacks. Server-based security measures are covered in Chapter 7.

First, let’s look at the simplest case: connecting via stdio. In this section, you will build out the constructor and `connect()` methods for the `MCPClient` class. After that, you will do the same to build a Streamable HTTP client, which can support connecting to remote MCP servers.

After that, we will look at an example of a client supporting both methods and how to choose the appropriate one.

## Connecting with stdio

When you connect to an MCP server with stdio, the client will launch the server as a subprocess and then read messages from its standard input and send messages via its standard output. Luckily for us, the MCP [Python SDK](https://oreil.ly/0TlTA) includes all the structures we will need to construct our client and connect via stdio.

First, let’s set up the MCPClient constructor in Example 3-3.

##### Example 3-3. The constructor for the stdio client

```
# client.py
from contextlib import AsyncExitStack

from mcp.client import Client

class MCPClient:
    def __init__(self,
                name: str,
                command: str,
                server_args: list[str],
                env_vars: dict[str, str] | None = None
                ) -> None:
        self.name = name
        self.command = command
        self.server_args = server_args
        self.env_vars = env_vars
        self._client: Client | None = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()
        self._connected: bool = False
    ...
```

In this constructor, you set up several important properties that will enable you to connect to and interact with an MCP server. The first, `name`, gives a human-readable name to the instantiated client. This is useful for logging, especially if you are maintaining connections to multiple servers, because it allows you to easily identify the specific origin of any emitted logs. This isn’t a requirement of the MCP spec or the SDK, but a better practice to follow.

###### Tip

While this book uses the technique of wrapping the `Client` class in another class in order to provide us with more flexibility, you can also directly connect to a server within your application code when you use `Client` as a context manager, which will handle setup and teardown for you: `async with Client(url) as mcp_client:`.

The next three parameters are used for setting up the server. The `command` parameter identifies the executable to be run to initiate the server. Most commonly, servers will run with either `python` or `node` (or `npx` depending on your local installation). The `server_args` option is a list of all the command-line arguments that are to be passed to the `command` executable. This will include, at the very least, the path to the server file. If the file takes command-line arguments (let’s say, `--port 8000 --verbose`), your `server_args` list will look like `["server.py", "--port", "8080"]`. Next is a dictionary of environment variables in `env_vars`, which work like typical environment variables.

We also include some “private” connection management properties. For example `_client` will hold the client instance, `_exit_stack` will manage the asynchronous connection contexts (more on that later), and `_connected` will prevent us from connecting to a server when we’re already connected.

The next step is to implement the `connect()` method. Here, you’ll use the Python MCP SDK’s built-in connection management objects to make and hold the server connection (Example 3-4).

##### Example 3-4. Implementing the `connect()` and `disconnect()` methods for the stdio client

```
# client.py
from mcp.client import Client
from mcp.client.stdio import StdioServerParameters, stdio_client

class MCPClient:
    ...
    async def connect(self) -> None:
        """
        Connect to the server set in the constructor.
        """
        if self._connected:
            raise RuntimeError("Client is already connected")

        server_parameters = StdioServerParameters( 
            command=self.command,
            args=self.server_args,
            env=self.env_vars if self.env_vars else None
        )

        transport = stdio_client(server_parameters) 

        self._client = Client(transport) 

        await self._exit_stack.enter_async_context(self._client) 
        self._connected = True
```

![1](assets/1.png)  
Create the `StdioServerParameters` object with your server parameters: `command`, `arg`, and `env`.

![2](assets/2.png)  
Instantiate the stdio transport object.

![3](assets/3.png)  
Construct a `Client` object with the transport. A new instance is needed for each connected server.

![4](assets/4.png)  
Add the client to the exit stack and start the session.

This may look complex, especially if you don’t have any experience with writing asynchronous Python. Let’s break down what the `connect()` method is doing here. The very first thing this method does is check the `_connected` property. This will prevent the user from trying to open an already-open connection. Then, we instantiate an `StdioServerParameters` object, passing in the properties we set in the constructor. The rest of the code creates the necessary processes and connections to run and use the MCP server. We do this via `_exit_stack`, which allows us to control when the teardown happens (in a regular context manager, this happens when the block is exited).

###### Note

`AsyncExitStack` allows you to manually nest asynchronous context managers without using the more common `async with` context manager syntax. This is an ideal choice because you can dynamically add more asynchronous context managers to the stack and can safely release all the resources on the stack in order with just one call. The latter feature is extremely useful because we can determine when to unwind the stack, rather than having to rely on the code leaving the scope of each context manager. This is done by calling the `enter_async_context()` function. Internally, the `Client` class uses the same mechanism.

After setting up the server parameters, we open a connection to the stdio server, which starts the subprocess on which the MCP session will run. We do this by passing our `server_parameters` into the `stdio_client()` function and passing all that into the `Client()` constructor. The next step is to start the MCP client session by calling `enter_async_context()` with an instance of `Client`. This will start the server subprocess and negotiate the latest shared protocol version to use by sending a `server/discover` message, which triggers the server to respond with its protocol compatibility and the capabilities it supports. Finally, we set `self._connected` to `True`.

In sum, when writing the connection code for an stdio server, you do the following:

1.  Create an instance of `StdioServerParameters` to build server parameters.

2.  Wrap the `stdio_client` transport with the server parameters in a `Client` object.

3.  Add the `Client` to the exit stack, triggering connection and negotiation.

Next, let’s implement our disconnection logic (Example 3-5).

##### Example 3-5. Implementing the disconnection logic, cleaning up resources

```
# client.py
class MCPClient:
    ... # connect()
    async def disconnect(self) -> None:
        """
        Clean up any resources
        """
        if self._exit_stack:
            await self._exit_stack.aclose()
            self._connected = False
            self._client = None
```

Here, we create the `disconnect()` method, which calls `self._exit_stack.aclose()` to close all server connections in order, then sets `self._connected` to `False` and `self._client` to `None`. With this, you can cleanly connect and disconnect to MCP servers via the stdio transport at will. While you can’t do anything with the servers just yet, you’ve completed the most complex part. Give yourself a pat on the back. Now we will do the same thing, but in support of the Streamable HTTP transport.

## Connecting with Streamable HTTP

Streamable HTTP is the main transport designed for use with remote MCP servers. Originally, HTTP SSE was the standard for connecting to remote servers, but production issues made its continued support untenable. Those issues, and the architecture of both transports, are covered in Chapter 8.

When you connect to a remote server with Streamable HTTP, you will not actually create a persistent connection. Because this transport is *stateless*, it doesn’t hold an open connection or any sort of information about the state of the connection. Instead, your MCP client will discover the server’s capabilities and use that to inform its communication with the server. So when you “connect” to a server with Streamable HTTP, the transport doesn’t open a channel as it does in stdio. Instead, it configures a client that is ready to start sending requests.

Likewise, disconnecting doesn’t sever a line of communication or even send any information to the server, but it cancels any running tasks and closes the MCP client’s HTTP client.

To support Streamable HTTP, we will again focus on building the `MCPClient`’s constructor, `connect()`, and `disconnect()` methods. Let’s start with the constructor in Example 3-6.

##### Example 3-6. The constructor for a Streamable HTTP client

```
# client.py
from contextlib import AsyncExitStack

from mcp.client import Client

class MCPClient:
    def __init__(self, name: str, server_url: str) -> None:
        self.name = name
        self.server_url = server_url
        self._client: Client | None = None
        self._exit_stack = AsyncExitStack()
        self._connected: bool = False
```

This is eerily similar to the constructor for the stdio client. Because we’re not starting a process locally, we don’t need `command` or `server_args`, but we do need a location for the server, which `server_url` provides. The rest of the properties are the same in the stdio client.

Connecting and disconnecting from the server is also pretty similar to the process for the stdio client, as shown in Example 3-7.

##### Example 3-7. Implementing the `connect()` and `disconnect()` methods for the Streamable HTTP client

```
# client.py
import httpx2

from mcp.client import Client
from mcp.client.streamable_http import streamable_http_client

class MCPClient:
    ...
    async def connect(self, headers: dict[str, str] | None = None) -> None:
        if self._connected:
            raise RuntimeError("Client is already connected")

        try:
            if headers:
                http_client = await self._exit_stack.enter_async_context( 
                    httpx2.AsyncClient(
                        headers=headers,
                        timeout=httpx2.Timeout(30.0, read=300.0),
                        follow_redirects=True,
                    )
                )
                transport = streamable_http_client( 
                    url=self.server_url, http_client=http_client
                )
                self._client = Client(transport) 
            else:
                self._client = Client(self.server_url) 

            await self._exit_stack.enter_async_context(self._client) 
        except Exception:
            await self._exit_stack.aclose() 
            raise
        self._connected = True

    async def disconnect(self) -> None:
        """
        Clean up any resources
        """
        if self._exit_stack:
            await self._exit_stack.aclose()
            self._connected = False
            self._client = None
```

![1](assets/1.png)  
Custom headers like `auth` ride on a preconfigured HTTP client.

![2](assets/2.png)  
Instantiate the Streamable HTTP transport.

![3](assets/3.png)  
Pass the transport as a parameter into the `Client` constructor to initiate the connection.

![4](assets/4.png)  
If you don’t need custom headers, the MCP server endpoint is all the `Client` needs: it will build the transport itself.

![5](assets/5.png)  
This is where the client will *connect* to the service, readying itself to make calls after negotiating the protocol version.

![6](assets/6.png)  
Any exception should close the items on the exit stack, since `__aexit__()` is not called when there’s an exception. Otherwise, we could have a dangling connected client that doesn’t get garbage collected.

Hopefully, this code looks very familiar. It uses the same overall process as the `connect()` and `disconnect()` code for the stdio client: these `connect()` and `disconnect()` functions use either their parameters object or HTTP client to instantiate a transport, then they use the transport object as input to the `Client` class, and the resulting object is started by being added to the exit stack. Some of the details, of course, are different.

The most obvious one is that we create an HTTP client instead of an object designed just to hold parameters. This can hold request headers and even an `auth` object for authenticating to an MCP server, which you will put to work in Chapter 4. The other difference is that we have the option of instantiating the `Client` with *just* a server URL.

If you don’t have incoming headers, you can skip building the `httpx2` client entirely. Instead, you can pass the `Client` constructor a URL, and it will construct a default transport for you. We also don’t instantiate an `StdioServerParameters` object because the `streamable_http_client()` function doesn’t take a special parameters object. Instead, it has regular parameters: a required `url`, an optional `http_client`, and an optional `terminate_on_close`.

Even though you can directly use `Client` as a context manager, you can also use `MCPClient` as an async context manager (Example 3-8). All you need to do is implement `__aenter__()` and `__aexit__()`. The `__aenter__()` function needs to call `connect()` and return `self`, and `__aexit__()` just needs to call disconnect. This gives you the best of both worlds: the automatic setup and teardown from entering and exiting the client’s context *and* the ability to intercept data between the host application and MCP server.

##### Example 3-8. Making `MCPClient` usable as an async context manager

```
# client.py
class MCPClient:
    ...
    async def __aenter__(self) -> "MCPClient":
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb) -> None:
        await self.disconnect()
```

Here, you see how to implement the two async context manager dunder methods: call the methods you already built so both the context manager use case and the long-lived object use case share the same code path.

While you are building out your client class, let’s take a look at one strategy for integrating it into a host chatbot application. We are going to use the stripped-down chatbot introduced at the beginning of this chapter to demonstrate how the MCP client fits in with a wider LLM-powered application. The only additions here will be to instantiate an stdio MCP client and open a connection to a made-up MCP server that provides calculator tools like `add_two_numbers`, `subtract_two_numbers`, `multiply_two_numbers`, and `divide_two_numbers`. See Example 3-9.

##### Example 3-9. Instantiating an MCP client and connecting to an stdio server

```
# agent.py
import asyncio
from pathlib import Path
...
mcp_client = MCPClient(
    name="calculator_server_connection",
    command="uv",
    server_args=[
        "--directory",
        str(Path(__file__).parent.resolve()),
        "run",
        "calculator_server.py",
    ],
)

print("Welcome to your AI Assistant. Type 'goodbye' to quit.")

async def main():
    await mcp_client.connect()
    while True:
        prompt = input("You: ")
        if prompt.lower() == "goodbye":
            print("AI Assistant: Goodbye!")
            break
        message = anthropic_client.messages.create(
            max_tokens=4096,
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="claude-sonnet-5",
        )
        for response in message.content:
            print(f"Assistant: {response.text}")
    await mcp_client.disconnect()

if __name__ == "__main__":
    asyncio.run(main())
```

All that we did here was instantiate the client and then call `connect()` to open a connection to the server. Then, after the chat loop is exited, we call `disconnect()` to close the connection. How would you change this for a Streamable HTTP server?

###### Note

When instantiating the client, our command is `uv` instead of `python`. The `uv` command is useful here because it can be run from anywhere and makes managing virtual environments and dependencies simple. While you can change the command to `python` or `python3`, be sure to [check out `uv`](https://oreil.ly/IDuck).

Now let’s look at how to make use of everything an MCP server can provide to the host application via the MCP client.

# Interacting with MCP Server Capabilities

MCP servers can provide a wide variety of capabilities, including the MCP primitives *tools*, *resources*, and *prompts*. As a client developer, you will interact with them via the instantiated `Client` object, and you’ll generally use the same two-step workflow for each of these: discovery and use. For each of these capabilities, discovery happens via a *`primitive`*`/list` request, which in the Python SDK is wrapped by the `list_`*`primitive`*`s()` methods. These calls will return a list of the available tools, resources, or prompts. Using the resulting capabilities requires a *`primitive`*`/`*`verb`* call, where the verb depends on the primitive being called. In the Python SDK, these calls are wrapped with methods of the form *`verb`*`_`*`primitive`*`()` such as `call_tool()` for `tool/call`.

###### Note

The protocol also allows notification messages to be sent by the server to the client, and then it is up to the receiver to handle the notifications as it wishes. For Streamable HTTP connections, these notifications will be sent like any other message as defined by the transport, but will be sent as a `JSONRPCNotification`, and implementation of the `JSONRPCMessage` class. The `Client` class in the Python SDK has a `listen()` function that allows MCP clients to consume those notifications.

The Python MCP SDK wraps the various request JSON-RPC messages in methods that your client can call directly. However, calling them from your own client object methods is often a good idea so that you can add logging, retries, method parameters, and any other customizations to your calls to the server, or can process the data returned by a tool call before it reaches your application.

## Error Handling and Disconnects

Failed calls to a server will raise an `MCPError`, which includes both the error code property `code` and the error message property `message` to help you understand the error. Some, like `-32000` (`CONNECTION_CLOSED`) and `-32001` (`REQUEST_TIMEOUT`), can be transient, so you can configure your own preferred retry strategy based on those.

An unexpected disconnect from a local stdio server usually means the subprocess has crashed. You can set retries to handle this and create a new session. For a Streamable HTTP server, the process is a little different. And while Streamable HTTP is stateless and you could theoretically just send a new message (the `Client` caches negotiated versions), you could maintain a single code path for the two transports and just `disconnect()` then call `connect()`. The added benefit on the Streamable HTTP side is that the negotiated protocol version gets refreshed, preventing the rare case of a server upgrading while you are using it and then getting a protocol mismatch.

## Tools

Tools are the most common resource MCP servers provide, and with good reason: agentic workflows often require tools to augment the abilities of a base LLM. Tools are simply a deterministic function that an LLM can decide to call if needed. Naturally, the function can do anything you can think of doing in code, from calculating numbers to building a Spotify playlist. MCP servers allow clients to discover and use these tools.

To discover tools using the Python SDK, your client would call `self._​cli⁠ent​.list_​tools()` within the client, which returns a `ListToolsResult` object with a `tools` property. This holds a list of any tools made available by the server connected to the client, where tools have the properties `name`, `description`, `input_schema`, and `annotations`. You can see the current structure of the `Tool` class in [the MCP Python SDK’s types module](https://oreil.ly/vp6mX). The `Client` class caches this by default with a time to live (TTL). Once either the TTL has passed or the client receives a list changed notification, the cache is emptied. This TTL is set optionally by the server: the server controls cacheability, and the client just uses it.

With our wrapper class design, we can call functions like `list_tools()` and store the results in a variable in the `Agent`’s chat loop. Then we can control when to refresh the data by implementing a simple `_refresh()` function, which you’ll see first in Example 3-18 as `_refresh_resources()` and then in a more general form in Example 3-24.

Calling `list_tools()` directly can be fine for basic use cases, but if you’re building a client that will be used for different servers with different capabilities and possibly in different applications, it can be advantageous to write your own function that has some guardrails, logging, and anything else your users might need abstracted away. For example, you could implement the function in Example 3-10.

##### Example 3-10. Wrapping the `list_tools()` method to add guardrails and logging

```
# client.py
import logging
...
logger = logging.getLogger(__name__)

class MCPClient:
    ...
    async def get_available_tools(self) -> list[dict[str, Any]]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        tools_result = await self._client.list_tools()
        if not tools_result.tools:
            logger.warning("No tools found on server")
        available_tools = [
            {
                "name": tool.name,
                "description": tool.description,
                "input_schema": tool.input_schema,
            }
            for tool in tools_result.tools
        ]
        return available_tools
...
# agent.py
async def main():
    await mcp_client.connect()
    available_tools = await mcp_client.get_available_tools()
    tool_names = ', '.join(tool['name'] for tool in available_tools)
    print(f"Available tools: {tool_names}")
    while True:
        ...
```

This method is a simple wrapper around the `Client` object’s `list_tools()` method, which itself wraps the `tools/list` request. While simple, the example shows how you can implement basic guardrails like the server connection status check, as well as more detailed logging like the empty tool result check. The method also converts the MCP-native tool object list into a list of dictionaries with the keys `name`, `description`, and `input_schema`. This ensures compatibility with the Anthropic Messages API. You can extend this pattern to add retries, translate MCP’s tool format to another format compatible with another LLM, and more. Another helpful pattern that you will see later in this chapter is converting MCP’s `Tool` objects into your own objects where you can customize their structure, implement translation functions to support other LLMs, and more. In the `main()` function, we added a list comprehension to build a list of the available tool names and printed them to ensure that our code is working.

Now that your client has tools, what do you do with them? Use them, of course! As in the `get_available_tools()` example, we will wrap the `Client` object’s `call_tool()` function and add just a bit of logging to it and handle the different available response types. The `call_tool()` function returns a `CallToolResult`, which holds a list of any of the SDK’s content types in its `content` field:

`TextContent`  
The result of the tool is any kind of text that you would return to the user, and it’s stored in the `text` property.

`ImageContent`  
If the result of the tool is an image, it will be returned as an `ImageContent` object, with the image data itself stored as a Base64-encoded string in the `data` property.

`AudioContent`  
Some tools return audio content. Like `ImageContent`, the data is Base64 encoded and lives in the `data` property.

`EmbeddedResource`  
Tools can return embedded resources as part of their response, typically for extra context or data caching. The resource data lives in the `resource` property, which can be either `TextResourceContents` (representing the text content of, say, a configuration file resource) or `BlobResourceContents` (representing the binary data of the resource as a Base64-encoded string).

One key point to keep in mind is that tool-use requests return lists of content, and in some cases, such as with an `EmbeddedResource` response being used as additional context, that should be expected and handled as such. In Example 3-11, you will wrap `call_tool()` and return string representations of each of the valid tool content response types.

###### Warning

For some use cases, handling the response types in the client itself may not be desirable. When building a client, consider your user: will they want or need control over how to handle the various content types?

##### Example 3-11. Implementing the `use_tool()` method and wrapping MCP’s `call_tool()` method

```
# client.py
from typing import Any

from mcp_types import TextResourceContents

class MCPClient:
    ...
    async def use_tool(
        self, tool_name: str, arguments: dict[str, Any] | None = None
    ) -> list[str]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server") 

        tool_call_result = await self._client.call_tool(
            name=tool_name, arguments=arguments
        ) 
        logger.debug(f"Calling tool {tool_name} with arguments {arguments}")

        results = []
        if tool_call_result.content:
            for content in tool_call_result.content: 
                match content.type: 
                    case "text":
                        results.append(content.text)
                    case "image" | "audio":
                        results.append(content.data)
                    case "resource":
                        if isinstance(content.resource, TextResourceContents):
                            results.append(content.resource.text)
                        else:
                            results.append(content.resource.blob)
        else:
            logger.warning(f"No content in tool call result for tool {tool_name}")
        return results
```

![1](assets/1.png)  
Ensure that the client is connected.

![2](assets/2.png)  
Use the MCP client’s `call_tool()` method to run the server’s tool.

![3](assets/3.png)  
The tool call result may have more than one content object, so iterate just in case.

![4](assets/4.png)  
Handle the content object based on its type.

Here, we build a `use_tool()` wrapper method that, like the `list_tools()` method, first checks that the client is connected to a server session and raises an exception if it isn’t. Then we make the `call_tool()` call, passing in the tool’s name and arguments. On the next line, we add a debug statement so we know what tool is being called. If you want the user to decide how to handle the various content types, you could return the results immediately at this point. For this example, though, we check that the `content` list is not empty, then iterate through each item in it. There, we check the item’s type and add the proper string representation to our results list. If `content` is empty, we show the user a warning, and then finally return the results list. Just as with `list_tools()`, wrapping `call_tool()` gives us much more control over what happens during the tool call.

The `Client` class’s `call_tool()` method takes two additional arguments: `progress_​callback` and `read_timeout_seconds`. The first allows you to provide a function that gets called anytime the client receives a progress notification for that specific tool call, as long as it is `async` and accepts a float `progress`, an optional float `total`, and an optional string `message` as parameters. This gives you the opportunity to do things like display a progress bar to the user for a long-running tool call. Since the handler logic is application code, you can update your `use_tool()` wrapper to accept the function as a parameter and pass it through to `call_tool()`, as in Example 3-12. The second allows you to set a timeout threshold, so that the client can terminate potentially hanging tool calls.

##### Example 3-12. Passing a progress notification handler and how to pass it through to `call_tool()`

```
# agent.py
async def progress_handler( 
    progress: float, total: float | None, message: str | None
) -> None:
    if message:
        print(message)
    if total:
        print(f"{progress / total * 100:.0f}% complete")
    else:
        print(f"{progress} complete")

# client.py
class MCPClient:
    ...
    async def use_tool(
        self,
        tool_name: str,
        arguments: dict[str, Any] | None = None,
        progress_callback: Callable | None = None,
    ) -> list[str]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        tool_call_result = await self._client.call_tool(
            name=tool_name,
            arguments=arguments,
            progress_callback=progress_callback, 
        )
    ...
```

![1](assets/1.png)  
The handler function that fulfills the `ProgressFnT` protocol.

![2](assets/2.png)  
This is where we pass the progress notification callback to the `call_tool()` call.

If you’re building your client to serve a specific application, like the simplified chat application introduced in the beginning of this chapter, you will also have to use these calls. Many LLM APIs that support tool calling have an optional `tools` parameter, making it simple to send the tools available to a model. Other models require building a list of tool names, descriptions, and schemas into your system prompt, but for this example we are focusing on Anthropic’s Claude API, which does accept a `tools` parameter. This will be added to any user messages to the model, and then the resulting responses will be analyzed by the host application for any tool usage. If it’s found, the application will formulate a `tool_result` message and add it to a messages list that gets sent back to the model to generate the final result for the user.

Figure 3-2 shows the sequence of events that result in a tool-use call and response starting with a user query and ending with the LLM’s response.

![Diagram illustrating the sequence of a user query handled through a tool-calling workflow, demonstrating interaction between the user, host app, LLM API, MPC client, and server to calculate a math problem.](assets/aiam_0302.png)

###### Figure 3-2. The user-to-user journey of a user query that requires tool use

Now that we’ve updated our MCP client, we need to make sure our agent uses it. In Example 3-13, we are extending the agent script that we began in Example 3-9 to now include a tool-use loop within the main chat loop. Using another loop like this ensures that the model can call multiple tools before presenting a response to the user, enabling complex multitool workflows with dependencies.

##### Example 3-13. Updating the agent loop to provide the host’s model with the tools made available by the MCP server, and allowing it to call them

```
# agent.py
...
async def main():
    """Main async function to run the assistant."""
    ...  # Connection code omitted

        while True: 
            prompt = input("You: ")
            ...
            # Tool use loop - continue until we get a final text response
            while True: 
                current_response = anthropic_client.messages.create(
                    max_tokens=4096,
                    messages=conversation_messages,
                    model="claude-sonnet-5",
                    tools=available_tools, 
                    tool_choice={"type": "auto"},
                )
                conversation_messages.append(
                    {"role": "assistant", "content": current_response.content}
                )

                if current_response.stop_reason == "tool_use": 
                    tool_use_blocks = [
                        block
                        for block in current_response.content
                        if block.type == "tool_use"
                    ] 
                    tool_results = []
                    for tool_use in tool_use_blocks:
                        print(f"Using tool: {tool_use.name}")
                        tool_result = await mcp_client.use_tool(
                            tool_name=tool_use.name,
                            arguments=tool_use.input,
                            progress_callback=progress_handler,
                        )  
                        tool_results.append(
                            {
                                "type": "tool_result",
                                "tool_use_id": tool_use.id,
                                "content": "\n".join(tool_result),
                            }
                        )
                    conversation_messages.append(
                        {"role": "user", "content": tool_results}
                    ) 
                    continue
...
```

![1](assets/1.png)  
This is the initial infinite loop that runs the conversation between the user and the agent.

![2](assets/2.png)  
This opens the tool-use loop, which will prompt the model, detect a tool-use message, send the results back to the model, and repeat until no more tool uses are requested by the model.

![3](assets/3.png)  
The tidy dictionary we created with the `get_available_tools()` wrapper function is built for direct insertion into the `create()` function for sending requests to the model.

![4](assets/4.png)  
Check whether the response from the model includes a request to use a tool or tools.

![5](assets/5.png)  
Extract the model’s tool-use requests from *blocks* into a list.

![6](assets/6.png)  
Iterate through each tool use, calling our `use_tool()` function on each one and appending the results to a list.

![7](assets/7.png)  
Assemble all the tool results into a single entry in the conversation history.

###### Tip

The full code can be found in the *ch3* directory of [this book’s GitHub repo](https://oreil.ly/ai_agents_mcp).

This code has a number of changes to handle getting and using any required tools. After the omitted connection and setup code that you’ve already seen in Example 3-9, we update the code by creating the user message to the model to pass in the list of tools to the `tools` parameter, as well as setting `tool_choice` to a dictionary with the key `"type"` set to `"auto"`. You don’t have to do this, since *`auto`* is the default setting and allows the model to decide which tool or tools to use to answer the user’s query. You can also set `type` to `"any"`, so the model will use any (but at least one) tool that is available to it, or add a tool name and type `"tool"` to force the model to use a specific tool, or `"none"` to prevent the model from using any available tools.

###### Tip

You can use the `Client`s `listen()` function to listen for a `tools/list_changed` notification if you expect the tool list from any given server to change over time. Following our examples, from within your MCP client you could use something like `self._client.​list⁠en(​tools_list_changed=True)`.

After this, we inspect the result and initialize a potential tool-use message that will be sent back to the model. If the message response has a `stop_reason` of `tool_use`, we know the model is waiting for a response with the results of the tool or tools that it is requesting. We create tool-use message blocks from the response contents, and then execute any tools in a loop. From the results, we build a dictionary with the key `type` set to `tool_use`, `tool_use_id` set to the ID from the model’s tool-use message response, and `content` set to the result of the tool call. All of those are then added to the `conversation_messages` list. Once we’ve made all the tool calls, the results and the original user question are sent back to the LLM for evaluation. Because multiple tool calls could be made before returning to the user (such as asking a model what 5 × 3 + 7 is), we wrap all this in a `while` loop.

In Example 3-14, we handle the case where we don’t have any tool-call responses in the tool use message (either no tools were necessary or we’ve come to the end of the tool-use phase). Either way, we extract the text blocks from the latest response and print them if available. Finally, the entire contents of `main()` is wrapped in a `try/finally` block to ensure that the connection is disconnected from the proper scope when the user quits the application.

##### Example 3-14. Handling the case with no tool calls

```
# agent.py
...
else:
    text_blocks = [
        content.text
        for content in current_response.content
        if hasattr(content, "text") and content.text.strip()
    ]

    if text_blocks:
        print(f"Assistant: {text_blocks[0]}")
    else:
        print("Assistant: [No text response available]")
    break
```

In this section, you learned about MCP server-provided tools, how to discover them on a server, how to use them, and how to use them in the context of a chat application. In the next section, you will learn about using resources in your application just as you just did with tools.

## Resources

As you learned in Chapter 2, MCP resources can play many roles, some of which have yet to be fully explored by the community members themselves, like as a cache to optimize prompt size. Basically, resources give a host application and the LLM it interacts with access to data served by the MCP server. This can be database records, images, text files, and more. Resources also have several actions you can take on them:

`resources/list` or `list_resources()`  
Requests a list of available resources from the server.

`resources/templates/list` or `list_resource_templates()`  
Requests a list of resource URI templates from the server. These allow you to dynamically construct a resource’s URI based on other information you might have. In the Python SDK, these strings look like f-strings, with variable sections enclosed in curly braces.

`resources/read` or `read_resource()`  
Accesses the file provided by the server, sending the data in text or blob format to the LLM.

`subscriptions/listen`  
Tells the client to listen for changes. For resources, this can be either for the list of available resources or for changes in any resource in a provided list of resource URIs. Usage: `client.listen(resource_subscriptions=[resource_uri])`.

###### Note

See the [tupac project](https://oreil.ly/Y_ALe) by Tim Kellogg for a minimalist client implementation that utilizes MCP resources as a cache for efficient prompting.

First, we will implement wrappers for the two list methods (Example 3-15). We will continue the pattern that we established in the preceding section for `get_​available_​tools()`: a light wrapper with a few basic guardrails and logging that can be used as a base for more complex workflows.

##### Example 3-15. Implementing the wrappers for `list_resources()` and `list_resource_templates()`

```
# client.py
from mcp_types import Resource, ResourceTemplate

class MCPClient:
    ...
    async def get_available_resources(self) -> list[Resource]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        resources_result = await self._client.list_resources()
        if not resources_result.resources:
            logger.warning("No resources found on server")
        return resources_result.resources

    async def get_available_resource_templates(self) -> list[ResourceTemplate]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        resource_templates_result = await self._client.list_resource_templates()
        if not resource_templates_result.resource_templates:
            logger.warning("No resource templates found on server")
        return resource_templates_result.resource_templates
```

These two methods are almost identical to each other and to the `get_​available_​tools()` method. Again, each function checks for a connection before making any server requests, then calls the appropriate list method, checks for a result, and then returns it, including a warning if the result is empty. Like the `list_tools()` method, both of these list methods take an optional cursor parameter for paginating results. We will see this pattern again for prompts in the next section, so think about how you could expand the functionality of the list method wrappers and how you could also make the code more concise.

###### Note

Resources and resource templates have almost the exact same set of properties: `name`, `description`, `mime_type`, `size`, and `annotations`. Whereas resources have a `uri` property, resource templates have `uri_template`.

Next, we’ll implement a wrapper of the `read_resource()` client method, and following the pattern the previous example established, we’ll call it `get_resource()`; see Example 3-16. This code will take a resource URI (or a filled-in URI from a resource template), read the resource, and return it to the caller either as a text string or a Base64-encoded data string.

##### Example 3-16. Implementing the wrapper for `read_resource()`

```
# client.py
from mcp_types import BlobResourceContents, TextResourceContents

class MCPClient:
    ...
    async def get_resource(
        self, uri: str
    ) -> list[BlobResourceContents | TextResourceContents]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")
        resource_read_result = await self._client.read_resource(uri=uri)

        if not resource_read_result.contents:
            logger.warning(f"No content read for resource URI {uri}")
        return resource_read_result.contents
```

This method requires little extra: just our now-standard connection guardrail and empty result warning. Similarly to `get_available_tools()`, instead of transforming the MCP `BlobResourceContents` and `TextResourceContents` classes, we return them as is to the user, since they provide valuable information about the type of string being returned and this keeps with the minimal processing philosophy of this set of examples. The MCP also allows clients to subscribe to resource change notifications with the `Client.listen()` method.

So far, you learned how to get a list of available resources and resource templates and, when armed with a resource URI, how to read that resource. But how would you use resources in a host application? Remember that resources primarily exist to provide additional context to user queries, allowing your application to do things like adding a bash script to a user query about their script. To see this in action, let’s use our minimal host chatbot application example from the beginning of the chapter again, but this time we will use an additional LLM call to help us select any pertinent resources based on the user prompt, and load them only when recommended by the LLM.

If you’re following along with the code in the [GitHub repository](https://oreil.ly/ai_agents_mcp), you’ll notice that the code for this next example has been split into two files: *client.py* and *agent.py*. This is to help reduce the complexity of the code and to make it more readable. Example 3-17 begins with *agent.py*, which now contains the `Agent` class. This class will hold the previous `main()` function as `run()` and will also hold a few utility functions for handling resources. These are `_select_resource()`, which uses an LLM and the user prompt to get any pertinent resources; `_load_selected_resources()`, which loads the actual resource by its URI; and `refresh_resources()`, which refreshes the available resources and returns them as a dictionary.

##### Example 3-17. Creating a new `Agent` class to hold client objects and interact with resources

```
# agent.py
from mcp_types import Resource
...
class Agent:
    def __init__(self, mcp_client: MCPClient, anthropic_client: Anthropic): 
        self.mcp_client = mcp_client
        self.anthropic_client = anthropic_client
        self.available_resources: dict[str, Resource] = {}

    async def _select_resources(self, prompt: str) -> list[str]: 
        """Use LLM to intelligently select relevant resources."""
        if not self.available_resources:
            return []

        resource_descriptions = { 
            name: resource.description or f"Resource: {name}"
            for name, resource in self.available_resources.items()
        }

        selection_prompt = f""" 
Given this user question: "{prompt}"

And these available resources:
{json.dumps(resource_descriptions, indent=2)}

Which resources (if any) would be helpful to answer the user's question?
Return a JSON array of resource names, or an empty array if no resources are needed.
Only include resources that are directly relevant.

Example: ["math-constants"] or []
"""

        try:
            response = self.anthropic_client.messages.create(
                max_tokens=200,
                messages=[{"role": "user", "content": selection_prompt}],
                model="claude-sonnet-5",
            )

            response_text = response.content[0].text.strip()
            if "[" in response_text and "]" in response_text: 
                start = response_text.find("[")
                end = response_text.rfind("]") + 1
                json_part = response_text[start:end]
                selected_resources = json.loads(json_part)
                return [r for r in selected_resources
                        if r in self.available_resources] 

        except Exception as e:
            logger.warning(f"Failed to select resources with LLM: {e}")

        return []
```

![1](assets/1.png)  
Use dependency injection in the `Agent` to give it access to the MCP client and LLM client, and create an additional property called `available_resources` to hold the resources from an MCP server.

![2](assets/2.png)  
This function is just one of many ways to select which resources to load into a model’s context and when, kicking the decision to another LLM.

![3](assets/3.png)  
Prepare a dictionary of resources to include in the selection query.

![4](assets/4.png)  
The selection prompt that gives the model the user’s prompt and a JSON dump of the available resources. Notice that the prompt gives example outputs as well.

![5](assets/5.png)  
Extract the resource names from the model response.

![6](assets/6.png)  
Return a list of extracted resource names.

Here, we create the `Agent` class with the properties `mcp_client` for the injected MCP client, `anthropic_client` for the Anthropic client, and `available_resources` to hold any resources that we get from `get_available_resources()`, with the resource name as the key and the value as the `Resource` object. The next item is the `_select_resource()` private method. We use this to call an LLM to decide which resource, if any, to use to enrich the response to the user’s query. We do this by creating a dictionary of available resources, with the keys as the resource names and the values as their descriptions, then injecting that along with the user prompt into our own selection prompt and querying an LLM with that.

###### Tip

You can handle loading resources into your model in numerous ways, which will heavily depend on your desired UX. You may use a file-picker UI, an LLM-based selector as in Example 3-17, a specialized system prompt with only URIs, resource templates, or even just load all resources directly in the user or system prompts. If you do load all resources up front, you can take advantage of [prompt caching](https://oreil.ly/vN02J) in most popular models. Refer to your model’s documentation for how to maximize cache hits, but typically for static data in the prompt (such as loaded resources), you give the static data a prefix and inject it at the beginning of every user prompt. Cache hits drastically reduce the token cost per prompt (by a factor of 10 for the Claude models), so they’re worth taking advantage of in your agents.

Our selection prompt includes two output examples so that we can properly detect the selected items. If you wanted to be stricter, you could use the `output_config` parameter and define a JSON schema for the output instead. However, in this snippet, we just process the response text, searching for opening and closing braces and deserializing them into a Python list of resource names. We then generate and return a list of resource names that we detected only if they exist in the `available_​resources` dictionary. This helps us sidestep parsing misses and hallucinations.

Once a resource has been selected, the contents need to be loaded. Example 3-18 shows one way to do just that, with a new private method for the `Agent` class that takes a list of resource names, finds them in `available_resources`, and uses their URI as a parameter to the client’s `get_resource()` function. The agent itself parses the contents by checking the type of the `content` with `isinstance()` and the `mime_type` of the content if it exists, but this could also be done in the client within `get_resource()`. It really comes down to whether you want the flexibility of custom parsing wherever the client method is called or keeping your code DRY and abstracting the resource type parsing away from the consumer.

##### Example 3-18. Implementing the `_load_selected_resources()` private function and `_refresh_resources()` helper

```
# agent.py
class Agent:
    async def _load_selected_resources(
        self, resource_names: list[str]
    ) -> list[dict[str, Any]]:
        """Load the specified resources."""
        context_messages = []

        for resource_name in resource_names:
            if resource_name in self.available_resources:
                print(f"LLM selected resource: {resource_name}")
                try:
                    resource = self.available_resources[resource_name] 
                    resource_contents = await self.mcp_client.get_resource( 
                        uri=resource.uri
                    )
                    for content in resource_contents: 
                        if isinstance(content, TextResourceContents):
                            context_messages.append(
                                {
                                    "type": "text",
                                    "text": f"[Resource: {resource_name}]\n"
                                            f"{content.text}", 
                                }
                            )
                        elif content.mime_type in [
                            "image/jpeg",
                            "image/png",
                            "image/gif",
                            "image/webp",
                        ]:  # b64-encoded image
                            context_messages.append(
                                {
                                    "type": "image",
                                    "source": {
                                        "type": "base64",
                                        "media_type": content.mime_type,
                                        "data": content.blob,
                                    },
                                }
                            )
                        else:
                            logger.warning(
                                "Unable to process mime_type "
                                f"{content.mime_type} for "
                                f"resource {resource_name}"
                            )
                except Exception as e:
                    logger.warning(f"Error loading resource {resource_name}: {e}")

        return context_messages

    async def _refresh_resources(self) -> None: 
        available_resources = await self.mcp_client.get_available_resources()
        self.available_resources = {
            resource.name: resource for resource in available_resources
        }
```

![1](assets/1.png)  
Get the full `Resource` object from the `available_resources` dictionary.

![2](assets/2.png)  
Use the `Resource` object’s URI to load the resource from the server.

![3](assets/3.png)  
Parse all contents according to type.

![4](assets/4.png)  
Notice that for text resources, we include in brackets `Resource:` followed by a space and the resource name, then place the actual content on a newline. This should help the model understand that this isn’t part of the query itself, but additional context.

![5](assets/5.png)  
Force a call to `get_available_resources()` and rebuild the `available_​resources` dictionary.

Next, we put the main agent logic into its own function, `run()`, shown in Example 3-19. This holds the chat and agent loops, manages the client connection, everything that’s been in the `main()` function so far. What is new here is that we’re calling the resource functions we built in the last two examples in order to provide the appropriate resources to the model with a user query.

##### Example 3-19. The `run()` function that constitutes the main engine of the `Agent` class

```
# agent.py
class Agent:
    ...
    async def run(self):
        try:
            print(
                "Welcome to your AI Assistant. Type 'goodbye' to quit or "
                "'refresh' to reload and redisplay available resources."
            )
            await self.mcp_client.connect()
            available_tools = await self.mcp_client.get_available_tools()
            await self._refresh_resources() 

            while True:
                prompt = input("You: ")

                if prompt.lower() == "goodbye":
                    print("AI Assistant: Goodbye!")
                    break

                if prompt.lower() == "refresh":
                    await self._refresh_resources()
                    continue

                selected_resource_names = await self._select_resources(prompt) 
                context_messages = await self._load_selected_resources( 
                    selected_resource_names
                )

                # Build conversation with initial user message and any context
                user_content = [{"type": "text", "text": prompt}]
                if context_messages: 
                    user_content.extend(context_messages)

                conversation_messages = [{"role": "user", "content": user_content}]

                while True:
                    ...
        finally:
            await self.mcp_client.disconnect()


if __name__ == "__main__":
    ...
    agent = Agent(mcp_client, anthropic_client) 
    asyncio.run(agent.run())
```

![1](assets/1.png)  
Force a load (or reload) of tools available to us.

![2](assets/2.png)  
Call `_select_resources()` with the user prompt to determine which resources to load.

![3](assets/3.png)  
Load the selected resource or resources.

![4](assets/4.png)  
Add any loaded resources into the `user_content` list, which is itself loaded as a single message that includes the user prompt.

![5](assets/5.png)  
Instantiate the new `Agent` object.

This specific integration starts just like the integration you did in “Tools”: connect to the MCP server via the client, discover available primitives, like resources in this case, and load those primitives into memory. We then add two new utility functions to the agent:

`_select_resources()`  
Creates a name: description dictionary of available resources, and then uses the LLM to select any relevant resources, given the user’s prompt.

`_load_selected_resources()`  
Takes a list of resource names from `_select_resources()` and for valid resource names, it uses the client to get the resource contents. If those contents are text, we create a content block with the text. If it is a blob, we check that the `mime_type` matches any of the Anthropic model API-supported image types and if so, construct a content block with that data and add that to a final list of messages to be sent back to the caller.

`_refresh_resources()`  
Refreshes the available resources and stores them in the `available_resources` dictionary on the `Agent` object.

In the `run()` function, we update the welcome message to let the user know that a message with only the word `refresh` will refresh the resource list. The resource list is then filled with the results of the `refresh()` method. Then, once we’re prompted by the user, we get the LLM to select any resources pertinent to the user prompt with `_select_resources()`. Next, we call `_load_selected_resources()` to add any named resources to the list of `context_messages`. Context messages provide additional context to the LLM, and we bundle them with the user prompt in a list. This list of user prompt and selected resources is then sent to the LLM, and the model will be able to use the resource contents to answer the user’s prompt if needed.

###### Note

When doing things like adding context to a user prompt, you should not create a separate user message as you do with the user prompt. Instead, convert the user message to its full form: a nested dictionary with a `type` key and a `content` key, which holds a list of dictionaries, and add any context messages to that list.

You can make several improvements to this example. To stretch your knowledge, try to implement support for listing and using resource templates along with normal resources. Then, try to support multiple context files instead of just one, either with regular text parsing or even another LLM call. You can do some more cleanup: currently, our application does one extra, potentially expensive LLM call for each user input to select the most relevant resources for the user’s query. How could you make this more efficient?

###### Note

As you might have picked up on, many of these improvements are typical software engineering best practices and not really specific to generative AI. While AI engineering is becoming a discipline unto itself, it is still software engineering at its core. Therefore, the practices and tools you have as a software engineer will also serve you well building for AI.

## Prompts

Prompts are the last of the three main primitives provided by MCP servers. These are designed to be controlled by the application user, who should be able to pick out which prompt or prompts they want to use, similar to the interface you saw in the host application example in the previous section. Each prompt definition has a unique identifier `name`, an optional human-readable `description`, and optional `arguments`, which is a list of dictionaries with a `name`, optional human-readable `description`, and an optional `required` Boolean indicating whether the argument is required. It is then up to the client implementation or host application using the prompt to inject values for each of the arguments. These are called *dynamic prompts*.

For example, let’s take a simple code-review prompt: “Review the following Python code for bugs and style issues: a + b = 3”. This is kind of useless, right? In many cases, we want to use variables within a prompt in order to make it more generalizable. Why not make the prompt something like “Review the following {language} code for bugs and style issues: {code}.”

Now you can pass the variables `language` and `code`, as shown in Example 3-20.

##### Example 3-20. A prompt call with its dynamic sections filled in

```
# What the server advertises (a Prompt from list_prompts()):
#   name: "code_review"
#   description: "Review code in a given language"
#   arguments: [{name: "language", required: true}, 
#               {name: "code", required: true}]

result = await client.get_prompt(
    name="code_review",
    arguments={"language": "Python", "code": "def add(a, b): return a - b"}, 
)

print(result.messages[0].content.text) 
# Review the following Python code for bugs and style issues: 
# def add(a, b): return a - b
```

![1](assets/1.png)  
Each argument dictionary tells us its name and whether it’s required. In this case, `language` is required.

![2](assets/2.png)  
When we pass the arguments into the `get_prompt()` call, we use this simple dictionary. The key is the name of the variable or placeholder, and the value is what you want to see in the returned prompt.

![3](assets/3.png)  
The resulting prompt.

The Python SDK simplifies handling prompts for us, with the `Client` class’s `list_prompts()` method returning a list of `Prompt` objects, which have the prompt definition properties listed in the previous paragraph. When you get a specific prompt with `get_prompt()`, you provide the prompt’s name and arguments and get back a list of `PromptMessage` objects, which are ready-to-use messages that can be converted to a plain dictionary and sent directly to the LLM.

Look back at Example 3-19, paying close attention to the structure of the messages that are sent to the LLM. They are dictionaries with `role` and `content` keys, and those are the two required properties of a `PromptMessage` object. The content itself can be `TextContent`, `ImageContent`, `AudioContent`, or an `EmbeddedResource`. Embedded resources are just what you think they are: resources that are embedded in a message content block, just like our example host application built in the previous section.

Let’s continue the pattern from the previous two sections and wrap these two methods in our own client (Example 3-21).

##### Example 3-21. Implementing `get_available_prompts()` and wrapping the MCP SDK’s `list_prompts()` call

```
# client.py
from mcp_types import Prompt

class MCPClient:
    ...
    async def get_available_prompts(self) -> list[Prompt]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        prompt_result = await self._client.list_prompts()
        if not prompt_result.prompts:
            logger.warning("No prompts found on server")
        return prompt_result.prompts
```

There isn’t too much to explain about this pattern that you haven’t seen before. We set up a connection check, get the list of prompts, and ensure that the result list isn’t empty before returning it to the user. The `get_prompt()` wrapper in Example 3-22 will be very familiar as well. We will get the prompt name and arguments from the user, load the prompt from the server with the provided arguments, and return the MCP `PromptMessage` object back to the application.

##### Example 3-22. Implementing `load_prompt()` and wrapping the MCP SDK’s `get_prompt()` call

```
# client.py
from mcp_types import PromptMessage

class MCPClient:
    ...
    async def load_prompt(
        self, name: str, arguments: dict[str, str]
    ) -> list[PromptMessage]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")
        prompt_load_result = await self._client.get_prompt(
            name=name, arguments=arguments
        )

        if not prompt_load_result.messages:
            logger.warning(f"No prompt found for prompt {name}")
        else:
            logger.info(
                f"Loaded prompt {name} with description "
                f"{prompt_load_result.description}"
            )
        return prompt_load_result.messages
```

This is again similar to how we retrieved resources in the preceding section. We have our standard guardrails, we pass the `name` and `arguments` unchanged to the client’s `get_prompt()` method, and add some logging.

As with the other primitives, you can integrate prompts into your application in innumerable ways. To show off how you can use the available prompt functionality in your application, we’ll use the same base application as Examples 3-21 and 3-22 so that the usage of the server and prompt primitives is not obscured by too much application logic. We will also use a similar user interaction pattern to the one we used in “Resources”. In this pattern, the application gets a list of available primitives (in this case, prompts), displays them to the user, and allows the user to select which one to use within their input. That prompt will be sent as is by itself to the LLM, and the application will handle and display the response; see Example 3-23.

##### Example 3-23. Building prompt support into our agent, starting with a prompt display helper, to help the user pick a prompt to use if they wish

```
# agent.py
from mcp_types import Prompt, PromptMessage, TextContent

class Agent:
    def __init__(self, mcp_client: MCPClient, anthropic_client: Anthropic):
        ...
        self.available_prompts: dict[str, Prompt] = {} 

    def display_prompts(self) -> None:
        """Show the user the prompts they can invoke, with their arguments."""
        if not self.available_prompts:
            print("No prompts available on this server.")
            return

        print("\nAvailable prompts:")
        for name, prompt in self.available_prompts.items():
            print(f"  {name}: {prompt.description or '(no description)'}") 
            for argument in prompt.arguments or []:
                required = "required" if argument.required else "optional"
                print(
                    f"      - {argument.name} ({required}) "
                    f"{argument.description or ''}"
                ) 
        print()
```

![1](assets/1.png)  
Set up an `available_prompts` dictionary just as we did for resources.

![2](assets/2.png)  
Display the prompt name and description to the user.

![3](assets/3.png)  
Display any arguments and whether they’re required to the user, if any exist.

This is our first utility function, and this one is public so that any caller can display prompts. It simply gets the available prompts from our dictionary and prints them to the user, including any arguments. This is unique in that it’s a public method, while the other helpers are all private. This is because this is a function that could be used by outside callers like a GUI and to underscore the fact that prompt usage is user controlled.

The helper we’ve implemented in Example 3-24 is called to ensure that any parametrized prompts get filled in by the user.

##### Example 3-24. The first helper function prompts the user for prompt arguments, while `_refresh` is updated to refresh prompts as well as resources

```
# agent.py
class Agent:
    ...
    def _collect_prompt_arguments(self, prompt: Prompt) -> dict[str, str]:
        """Ask the user to supply each of the prompt's arguments."""
        arguments: dict[str, str] = {}
        for argument in prompt.arguments or []:
            label = argument.name
            if argument.description:
                label += f" ({argument.description})" 
            value = input(f"  {label}: ").strip() 
            if not value and argument.required: 
                value = input(
                    f"  {argument.name} is required — please provide a value: "
                ).strip()
            if value:
                arguments[argument.name] = value 
        return arguments

    async def _refresh(self) -> None:
        available_resources = await self.mcp_client.get_available_resources()
        self.available_resources = {
            resource.name: resource for resource in available_resources
        }
        available_prompts = await self.mcp_client.get_available_prompts()
        self.available_prompts = {
            prompt.name: prompt for prompt in available_prompts
        }
```

![1](assets/1.png)  
Build the argument display with its name and description, if available.

![2](assets/2.png)  
Prompt the user for the argument.

![3](assets/3.png)  
If the argument is required and the user doesn’t provide it, ask one more time.

![4](assets/4.png)  
Add the response to the `arguments` return dictionary.

For each argument in the prompt, the user is asked to provide it, and if the parameter is required, the user is asked a second time if they didn’t provide a value the first time. The `_refresh_resources()` function is updated to refresh both resources and prompts and renamed `_refresh()`.

In Example 3-25, we get to see the prompt being used in action.

##### Example 3-25. This helper function loads the prompt that the user selected and injects it into conversation message(s) to be used by the LLM

```
# agent.py
class Agent:
    ...
    async def _use_prompt(self, name: str) -> list[dict[str, Any]]:
        prompt = self.available_prompts[name]
        arguments = self._collect_prompt_arguments(prompt) 

        prompt_messages: list[PromptMessage] = await self.mcp_client.load_prompt(
            name=name, arguments=arguments 
        )

        conversation_messages: list[dict[str, Any]] = []
        for message in prompt_messages:
            content = message.content 
            if isinstance(content, TextContent):
                conversation_messages.append(
                    {"role": message.role, "content": content.text} 
                )
            else:
                logger.warning(
                    f"Skipping unsupported prompt content type: {content.type}"
                ) 
        return conversation_messages
```

![1](assets/1.png)  
Call the `_collect_prompt_arguments()` helper that we implemented in Example 3-24 to get any prompt arguments from the user.

![2](assets/2.png)  
Call the client’s `load_prompt()` function to load the prompt from the server with its arguments.

![3](assets/3.png)  
Extract content blocks from the loaded prompt.

![4](assets/4.png)  
Inject the prompt via the prompt’s own role. This is usually going to be `"user"` but can also be `"assistant"`.

![5](assets/5.png)  
For this example, we’re supporting only text prompts. Multimodal models can be queried with blob prompts, however.

First we load the requested prompt and prompt the user to fill out any parameters for it. We then call `load_prompt()` with the prompt name and arguments to get a filled-out prompt. If the prompt is text, we create a message dict for it, passing in its role and the full content of the prompt. The method then returns the `conversation_​messages` list of dictionaries back to the caller.

###### Warning

If your prompt role is `"assistant"`, some models, such as Claude, won’t be able to respond to an initial turn with that role. If you expect this situation, handle it appropriately by either discarding assistant message prompts or inserting the prompt with the `"assistant"` role after a `"user"` turn.

Next, in Example 3-26, we connect our helper functions to the `Agent`’s main entrypoint: `run()`.

##### Example 3-26. Wiring the helper functions to the main `run()` code.

```
# agent.py
class Agent:
    ...
    async def run(self):
        try:
            ...
            while True:
                user_input = input("You: ") 

                if user_input.lower() == "goodbye":
                    print("AI Assistant: Goodbye!")
                    break
                if user_input.lower() == "refresh":
                    await self._refresh()
                    continue

                if user_input.lower() == "prompts": 
                    self.display_prompts() 
                    name = input(
                        "Select a prompt by name (Enter to cancel): "
                    ).strip()
                    if not name:
                        continue
                    if name not in self.available_prompts:
                        print(f"No prompt named {name!r}.")
                        continue
                    conversation_messages = await self._use_prompt(name) 
                else: 
                    selected = await self._select_resources(user_input)
                    context_messages = await self._load_selected_resources(selected)
                    user_content = [{"type": "text", "text": user_input}]
                    if context_messages:
                        user_content.extend(context_messages)
                    conversation_messages = [
                        {"role": "user", "content": user_content}
                    ]
                ...
```

![1](assets/1.png)  
Request input from the user.

![2](assets/2.png)  
If the user asks for `prompts`, we ask the user to select a prompt by name to use.

![3](assets/3.png)  
Display prompts so that the user can know which prompts they’re asking for.

![4](assets/4.png)  
Call `_use_prompt()` to get `conversation_messages` loaded with a prompt or prompts from the connected server.

![5](assets/5.png)  
This is the normal query path, now nested under an `else` block.

This example shows us exactly what we need to do to make these helper functions useful to someone using this agent. In the conversational loop, we get the initial message from the user, as before. However, we now check for a `prompts` input. If we get it, we display the prompts to the user and ask them to select one. We then call `_use_prompt()`, which will load the prompt from the server and then fill it in with the user’s arguments and load the results right into `conversation_messages`. The regular conversation flow happens in the `else` clause, and after that, which isn’t included in this example, is the tool loop with the LLM API call you’re all familiar with by now.

# Summary

Congratulations! You just built your first MCP client. First, you learned about the host application and built a simple CLI chatbot host application to test our code. Then, you learned about a design philosophy for building MCP clients that emphasizes wrapping native MCP server calls with your own within a client class, allowing you to easily do any pre- or postprocessing to the data you retrieve from a server.

Then we looked at how to connect to an stdio server and initialize a connection to a Streamable HTTP server. You then went right through each of the MCP primitives: tools, resources, and prompts. For each of these, you wrote client functions to list and use the primitive, and then the corresponding application code to use those functions in your agent.

# Chapter 4. MCP Clients: Advanced Use and Best Practices

In Chapter 3, you learned how to build a client that supported the server primitives: tools, resources, and prompts. You learned a standard architecture for building clients and how to manage stdio and Streamable HTTP connections. To round out your client-building knowledge, this chapter will show you how to provide the server with client-based capabilities, use OAuth to allow servers to authorize your client users, and build for various models and model providers. You will also learn how to discover servers with the MCP Registry, connect to multiple servers, manage your context window with context engineering, and follow best practices for building your client.

# Providing MCP Client Capabilities

This section introduces the use of callback functions to provide client capabilities to the connected MCP server. A client can provide a server with three major capabilities: *sampling*, where the server is able to request chat completions from the LLM the client is connected to via the client; *roots*, which indicate to servers what areas in the host application’s filesystem the server has access to; and *elicitations*, which allow the connected server to request information from the user.

###### Warning

Roots, sampling, and logging are all in the process of being deprecated in the specification and in the official SDKs, as server-initiated requests are no longer in the specification. They are still covered here so that you can support older servers, but server developers are strongly encouraged not to build new servers with these features. As a client developer, you may continue to support these features for however long you’d like.

Servers are not required to use or respect these capabilities, but if your client provides them, you are required to advertise that your client does provide them, which must be sent in the `_meta` field of every request. If you are using the Python SDK, you don’t have to worry about this: advertising this capability is handled by the SDK when you implement and pass a callback function for the capability or capabilities that you are supporting and pass them to the `Client` constructor via the appropriate parameter. For providing client capabilities, the general workflow is as follows:

1.  In your client class, implement a callback function that will be called when the server requests it.

2.  Ensure that the callback follows the established protocol for the capability, such as `SamplingFnT`.

3.  Pass the callback function to the `Client` constructor via the appropriate parameter, such as `sampling_callback` for sampling.

And that’s it. Of course, the majority of the effort comes in step 1 and will be unique depending on your use case and interaction flow.

For each of these capabilities, prior to the 2026-07-28 specification version, MCP servers could directly send clients requests. If you are using a connection in legacy mode (either by specifically calling for it in the Python SDK or by connecting to an older MCP server), requests may still be sent by the server, but in modern MCP, *Multi Round-Trip Requests* (MRTR) is the pattern to use to accomplish the same result.

This supports *only* requests initiated by clients, however. Any request from the server to the client must be in response to a request originating from a client. The pattern works like so:

1.  The client sends a complete request to the server.

2.  The server decides that it needs something else from the client or host application. It responds with a `InputRequiredResult`, which has the requested information in a field called `inputRequests`.

3.  The client gathers the required information by triggering its callbacks and then retries the original call (with a new ID) with a new field, `inputResponses`, with the pertinent information.

4.  The server is now able to compute the result and return it to the client.

This pattern holds for all the following capabilities. However, as a client developer, you don’t have to worry about implementing the pattern because the `Client` class already does this for you behind the scenes.

## Supporting Sampling

Sampling is a client capability that allows the MCP server to use whichever LLM the client and its host application is connected to. This opens up agentic workflows from the MCP server, such as allowing nested tool choice and use, or for the server to ask the LLM a question and use that to choose or fill information into a prompt that it provides, or whatever else your imagination can come up with.

At the protocol level, this uses the MRTR pattern: it begins with the client sending a tool call to the server. The server decides that it needs to query the host application’s LLM (usually the sampling request is part of the tool’s code), and because the client supports sampling, the server sends an `InputRequiredResult` back to the client. This will trigger the appropriate callback in the client, which should include a human-in-the-loop (HITL) approval flow.

Once the user has approved the request, the client can forward the message to the LLM for a response. The response comes back to the client, which presents another opportunity for user approval before returning the response to the server. After the response is approved, the client will send the same request (except with a new ID), but with the model response added in a new `inputResponses` field.

Because this is a client-provided capability, there is slightly less work to do here than for using server-provided capabilities. As you saw with logging, the `Client` class provides a `SamplingFnT` protocol that defines the signature of the sampling callback function you will implement, and the constructor has a `sampling_callback` parameter that will take your callback to be used if and when a connected server sends a sampling request. When the client receives a sampling request, it will call your callback function with a `context` parameter of type `RequestContext` and a `params` parameter of type `CreateMessageRequestParams`, and expect either a `Create​Messa⁠ge​Result` or an `ErrorData` object to be returned. The `Create​Message​RequestParams` object contains the parameters for the sampling request:

`messages`  
A list of `SamplingMessage` objects, which holds the properties `role` and `content`, which you will use to construct a message to send to your LLM.

`model_preferences`  
An optional parameter that gives the client a hint as to the preferred model to use for the sampling request along with several priority preferences (cost, speed, and intelligence). It is up to you to decide whether to respect this preference.

`system_prompt`  
Also optional, this holds a server-provided system prompt that you can use either with your existing system prompt on its own (overriding your own system prompt), or not at all.

`include_context`  
An optional string literal that determines whether the server wants to include the context of a request in the response.

`temperature`  
An optional float to control the temperature of the LLM’s generation.

`max_tokens`  
An optional integer to control the maximum number of tokens to use for generation.

`stop_sequences`  
An optional list of strings that signify the end of a generation.

The `CreateMessageResult` object that your callback will return is simpler: it includes the `role` of the message, its `content` (which can be `TextContent`, `ImageContent`, or `AudioContent`), a string `model` representing the model that was used to generate the response, and a `stopReason` that indicates why the generation stopped.

###### Warning

Because of the risk of giving an external server access to the LLM that your application is using and that you are paying for, Anthropic and I strongly recommend that you implement some form of HITL approval process before a server is allowed to send a request to an LLM via your client and application.

In Example 4-1, we will follow the general workflow described previously by creating a simple sampling callback that implements the `SamplingFnT` interface and passing it into the `Client` constructor. To show the basic implementation, we will refrain from implementing the HITL workflow, since it is highly dependent on the host application and its UI. In practice, the protocol defines several “shoulds” to consider when developing your sampling callbacks:

- You *should* implement an HITL workflow to get user approval before sending a message to the LLM and before returning the response to the server.

- You *should* respect all model preference hints provided by the server.

- You *should* implement rate limiting.

While these aren’t required by the protocol, following these guidelines when implementing this in the wild will help you safeguard your users and your LLM from abuse. As such, you will see more complex implementations of sampling callbacks in the later project-based chapters.

##### Example 4-1. A sampling callback function in the client

```
# client.py
from anthropic import Anthropic
from mcp.client.session import ClientRequestContext
from mcp_types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    ErrorData,
    TextContent,
)

class MCPClient:
    def __init__(
        self,
        name: str,
        command: str,
        server_args: list[str],
        llm_client: Anthropic,
    ) -> None:
        ...
        self._llm_client = llm_client

    async def _handle_sampling(
        self,
        context: ClientRequestContext,
        params: CreateMessageRequestParams,
    ) -> CreateMessageResult | ErrorData:
        messages = []
        for message in params.messages:
            if isinstance(message.content, TextContent):
                messages.append(
                    {"role": message.role, "content": message.content.text}
                )
            else:
                # Handle other content types if needed
                messages.append(
                    {"role": message.role, "content": str(message.content)}
                )

        response = self._llm_client.messages.create(
            max_tokens=params.max_tokens,
            messages=messages,
            model="claude-sonnet-5",
        )

        # Content is a list of blocks; use the first text block
        if response.content and hasattr(response.content[0], "text"):
            content_data = TextContent(
                type="text", text=response.content[0].text
            )
        else:
            # Fallback to string representation
            content_data = TextContent(
                type="text", text=str(response.content)
            )

        return CreateMessageResult(
            role=response.role,
            content=content_data,
            model="claude-sonnet-5",
        )

    async def connect(self) -> None:
        """
        Connect to the server set in the constructor.
        """
        ...  # Removing setup code for brevity
        # Start the MCP client
        self._client = Client(
            transport,
            logging_callback=self._handle_logs,
            sampling_callback=self._handle_sampling,
        )
        await self._exit_stack.enter_async_context(self._client)
        self._connected = True
    ...
# agent.py
...
if __name__ == "__main__":
    mcp_client = MCPClient(
        name="calculator_server_connection",
        command="uv",
        server_args=[
            "--directory",
            str(Path(__file__).parent.parent.resolve()),
            "run",
            "calculator_server.py",
        ],
        llm_client=anthropic_client,
    )
    agent = Agent(mcp_client, anthropic_client)
    asyncio.run(agent.run())
...
```

In *agent.py*, we add an `llm_client` parameter to the `MCPClient` constructor, since the client will need access to the LLM client to route messages between the LLM and the server. The handler, `_handle_sampling()`, constructs a message from any `SamplingMessages` sent by the MCP server to the client by extracting each message’s `content` and adding it to the `messages` list. This list is then sent to the LLM for a response via the `_llm_client`. The response is extracted and transformed into `TextContent` and sent back to the server in a `CreateMessageResult` object.

###### Warning

This implementation is simplified and not safe for deployment in the real world. Your handler should request permission from the user before sending a server’s prompt to the application’s model.

In the `connect()` method in *client.py*, we pass the sampling handler method into the `Client` constructor via `sampling_callback`. An MCP server can send many parameters to the client, all via the `CreateMessageRequestParams` object. This object holds all the parameters that you can expect to use for creating a sampling message—for example, `maxTokens` defines the upper bound of tokens to use in a generation, `system_prompt` defines a system prompt for the LLM call, and `model_preferences` tells the client which models are best for the server to use. Note that the client is not required to respect these preferences. To see all the parameters that a server is able to send you, visit the [`CreateMessageRequestParams` class definition](https://oreil.ly/Rn-Dy) in the `mcp-types` package on GitHub.

## Supporting Roots

Roots are a more recent addition to MCP and are used by clients to indicate which files and directories can be accessed by a connected MCP server. Roots are usually configured by the user of the host application, as when providing a code assistant a project directory to work from. Because this list can potentially be changed by the user at any time, the client must be able to emit a `ListChanged` notification to the server to let it know that the list of roots has changed. When you support roots with the Python SDK, this is taken care of for you.

###### Warning

Roots are not a security measure and should not be used as such. This is because servers can choose to not respect the boundaries set by roots, so your host application should have the final say about which files the server or LLM can access. Roots are best thought of and used as coordination mechanisms, as when you use a file picker to restrict the scope of your IDE to a specific project.

Beyond supporting `ListChanged` notifications, supporting roots requires that you are able to send the actual list of roots to the server as well. This gives the server the information it needs to do its filesystem operations. As specified in the protocol, the list contains JSON objects that have `uri` and `name` properties. As of this writing, the `uri` property must use the `file://` scheme, and the `name` property can be any string that provides a human-readable name for the root. In the Python SDK, roots are represented by the `Root` class, which has the `uri` and `name` properties, but also a `_meta` property. This is a dictionary that can be used to store any additional metadata about the root, where keys have an optional dot-separated prefix that ends with a `/` and a required name, and the value can be whatever you want.

To support roots in your client by using the Python SDK, you will implement a callback function and pass it to the session constructor just as you did for logging and sampling, using the parameter `list_roots_callback`. The callback function has to fulfill the `ListRootsFnT` protocol, which takes a `context` parameter of type `RequestContext`, specifically a `Client` context, and returns either a `ListRootsResult` or an `ErrorData` object.

###### Note

*Protocol* is used a lot in this chapter. We are talking about two main protocols here: MCP itself, and then Python protocols. The latter are a special kind of class that defines the minimum structure for an object to be considered of that type. If a class holds the properties and implements the methods defined in the protocol, that class can be treated as if it were the protocol class. You can learn more about protocols at [Real Python](https://oreil.ly/c2BJI).

`ListRootsResult` is a subclass of the `Result` class, and it has a `roots` property that is just a list of `Root` objects. It is up to you to decide how your host application gathers the list of roots from your users and passes it to the client, however. The `ErrorData` class allows you to handle JSON-RPC error data via the properties `code` for the JSON-RPC error code, `message` for the error message, and `data` for the error data.

Because of the security implications of providing explicit access to the host machine’s filesystem, the protocol provides several “musts” and “shoulds” to follow when implementing roots support in your client. These are as follows:

- You *must* expose only roots with permissions appropriate for the intended use.

- You *must* validate root URIs to avoid [path traversal attacks](https://oreil.ly/qsr_X).

- You *must* implement access controls to further prevent unauthorized access to files and directories.

- You *must* monitor the accessibility of roots to ensure that they are not blocked by firewalls or other network restrictions.

- You *should* get user consent before providing roots to the server.

- You *should* provide an understandable UI for adding, removing, and inspecting roots and their availability.

You can find the full and up-to-date list of security and implementation guidelines in the [MCP specification itself](https://oreil.ly/5GLr1).

In Example 4-2, a simple `_handle_roots()` callback function returns a list of `Root` objects for the server to use. This approach sets up an instance variable in the `MCPClient` class to store any roots that the host application provides, which the callback can then access. This also allows the list of roots to be updated by the host application at any time.

##### Example 4-2. Implementing a callback to support roots

```
# client.py
from mcp_types import ListRootsResult, Root

class MCPClient:
    def __init__(
        self,
        name: str,
        command: str,
        server_args: list[str],
        llm_client: Anthropic,
        env_vars: dict[str, str] = None,
        file_roots: list[str] = None,
    ) -> None:
        self.name = name
        self.command = command
        self.server_args = server_args
        self.env_vars = env_vars
        self.file_roots = file_roots
        self._client: Client | None = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()
        self._connected: bool = False
        self._llm_client = llm_client
    ...
    async def _handle_roots(
        self,
        context: ClientRequestContext,
    ) -> ListRootsResult | ErrorData:
        """
        Roots handler that returns the file roots, implementing the
        ListRootsFnT protocol.
        """
        roots_result = []
        for root in self.file_roots:
            # Local file URIs have 3 slashes due to empty hostname
            if not root.startswith("file:///"):
                logger.warning(
                    f"Root {root} does not start with file:///, ignoring"
                )
            else:
                roots_result.append(Root(uri=root))
        if not roots_result:
            return ErrorData(code=-32602, message="No valid file roots provided")
        return ListRootsResult(roots=roots_result)

    async def connect(self) -> None:
        ...
        # Start the MCP client
        self._client = Client(
            transport,
            logging_callback=self._handle_logs,
            sampling_callback=self._handle_sampling,
            list_roots_callback=self._handle_roots,
        )
        await self._exit_stack.enter_async_context(self._client)
        ...
# agent.py
...
if __name__ == "__main__":
    mcp_client = MCPClient(
        name="calculator_server_connection",
        command="uv",
        server_args=[
            "--directory",
            str(Path(__file__).parent.parent.resolve()),
            "run",
            "calculator_server.py",
        ],
        llm_client=anthropic_client,
        file_roots=[
            f"file:///{str(Path(__file__).parent.resolve())}",
        ],
    )
    agent = Agent(mcp_client, anthropic_client)
    asyncio.run(agent.run())
```

In this example, we’ve made some small and some bigger changes to the client. The major change is adding the `_handle_roots()` callback function to the client class. The function is called when the server sends a `ListRoots` request, and it returns a list of `Root` objects for the server to use.

While it’s entirely up to you to decide how to gather and handle the list of roots from your host application or users, this code just checks a new instance variable `file_roots` to see whether any roots were passed into the client constructor. This approach also allows the host application to update the list of roots at any time, which gives this technique a lot of flexibility.

The `_handle_roots()` function preforms some minor checks like ensuring that each root begins with the `file://` scheme and omits the fully qualified hostname of the machine, then creates a `Root` object from the root URI string. If there are no roots, the function returns an `ErrorData` object with a JSON-RPC error code of `-32602` and a message indicating that no valid file roots were provided. If there are roots, those are returned in a `ListRootsResult` object. The `Client` constructor was also updated to pass in the `_handle_roots()` callback function to the `list_roots_callback` parameter.

In *agent.py*, the changes are minimal: we need only to pass the `file_roots` list to the `MCPClient` constructor, which will then be used by the client in the `_handle_roots()` function. If you’re following along in the [GitHub repository](https://oreil.ly/ai_agents_mcp), try out this version of our MCP-powered agent by asking it to tell you the number of files in a directory. Ask it things like “How many files are in */full/path/to/directory*?” for a directory that’s within your given root boundaries, and again for one outside those boundaries. Example 4-3 shows an actual conversation using the example code (including logging statements), where the server is restricted by the roots provided by the client.

##### Example 4-3. Output from the roots example

```
You: How many files are in /full/path/to/ai_agents_mcp_examples/ch3?

Using tool: count_files
Processing request of type CallToolRequest
[error] - Access denied: /full/path/to//ai_agents_mcp_examples/ch3 is not
within allowed roots [FileUrl('file:///full/path/to/ai_agents_mcp_examples/
ch3/16_using_roots')]

Assistant: It looks like I don't have access to that specific directory path.
The system is restricting access to only a subdirectory: `/full/path/to/
ai_agents_mcp_examples/ch3/16_using_roots`.

I can only count files within the allowed directory. Would you like me to count
the files in `/full/path/to/ai_agents_mcp_examples/ch3/16_using_roots` instead,
or do you need to adjust the file permissions to allow access to the broader
ch3 directory?
```

The next and final client-provided capability is the ability to support elicitations, or human feedback.

## Supporting Elicitations

Elicitations are a newer MCP feature that allows MCP servers to request additional information from users via the client. A common use for elicitations is to add a human to the agent loop to help it complete tasks that require user input, such as getting a clarification on a task or getting a user’s approval for a decision. They can also be used to get information from a user as it is needed, rather than forcing the user to provide everything up front in the initial prompt.

Elicitations are server initiated, and when they’re received by the client, the client can respond with one of three kinds of response types: accept, decline, or cancel. This empowers the application user to control whether they give the requested information to the server, as well as how to proceed with the conversation if they decide not to. An accept response means that the user has approved a response to the elicit request and that the response has the requested information. A decline response means that the user has rejected the information request, and a response is returned either without a `content` field or with an empty one. A cancel response is similar to the decline response but is used to indicate that the user didn’t explicitly reject the request. This would result from a user action that cancels the conversation, such as closing a chat dialog window or modal, without explicitly denying the request.

Servers can also provide a response schema to clients via a subset of JSON, which allows for flat objects allow only a few property types: strings, numbers, Booleans, and enums. This allows for a server to elicit structured feedback from the application user and use it for its own purposes. Luckily, the Python SDK provides Pydantic models for all the response types and schemas, so that you can use them with a familiar API within your client.

Again, the protocol provides several “shoulds” to follow when implementing support for elicitations in your client, as they can be an attack vector for malicious servers gathering personal information from users. These are as follows:

- You *should* implement controls that allow a user to accept, decline, or cancel an elicitation request.

- You *should* validate elicitation content against the provided schema.

- You *should* clearly indicate to the user which server is requesting the elicitation.

- You *should* implement rate limiting.

- You *should* present elicitation requests to the user that clearly indicate what information is being requested and why.

To support elicitations in your client, you will follow a similar pattern to supporting logging, sampling, and roots. You need to implement a callback function that conforms to the `ElicitationFnT` protocol, which takes a `context` parameter that takes a `ClienstSession` request context and a `params` parameter that expects an `ElicitRequestParams` object. The callback has to return either an `ElicitResult` object or an `ErrorData` object. The `ElicitRequestParams` object comes from the server and comprises a string `message` and a `requested_schema` property of type `ElicitRequestedSchema`, which is a type alias for a Python dictionary. The `Elicit​Result` return type consists of a string literal `action` that reflects the user’s response to the request (`"accept"`, `"decline"`, or `"cancel"`) and a `content` dictionary that holds the structured information requested by the server, which is present only if `action` is `"accept"`.

In Example 4-4, you will see a `_handle_elicitations()` callback implementation. Be sure to notice how it makes very clear that the user is responding to a server-initiated request, and that the client is returning the user’s response to the server. What isn’t shown is the `_collect_form_data()` helper function that parses the elicitation’s request schema and displays it to the user to get structured information. You can find the full code in [the GitHub repo for this book](https://oreil.ly/ai_agents_mcp).

##### Example 4-4. Implementing a callback to support elicitations

```
# client.py
import webbrowser

from mcp_types import (
    ElicitRequestFormParams,
    ElicitRequestURLParams,
    ElicitResult,
)
...
class MCPClient:
    ...
    async def _handle_elicitation(
        self,
        context: ClientRequestContext,
        params: ElicitRequestFormParams | ElicitRequestURLParams,
    ) -> ElicitResult | ErrorData:
        """
        Elicitation handler that displays the server request to the user,
        handles their accept/decline response, and collects form data or
        opens a URL when accepted, implementing the ElicitationFnT protocol.
        """
        # Get the server name from the client instance
        requesting_server = self.name

        # Display the elicitation request to the user
        print(f"\n{'='*60}")
        print(f"ELICITATION REQUEST FROM SERVER: {requesting_server}")
        print(f"{'='*60}")
        print(f"Message: {params.message}")
        print(f"{'='*60}")

        # URL mode: consent first, then hand off to the browser
        if isinstance(params, ElicitRequestURLParams):
            return self._handle_url_elicitation(params)

        # Form mode: get user input for accept/decline
        while True:
            user_response = (
                input("\nDo you want to accept this request? (y/n/c for cancel): ")
                .lower()
                .strip()
            )

            if user_response in ["y", "yes", "accept"]:
                print("Request accepted")
                # Collect form data based on the schema
                form_data = self._collect_form_data(params.requested_schema)
                if form_data is not None:
                    print("Form data collected successfully")
                    return ElicitResult(action="accept", content=form_data)
                else:
                    print("Form data collection cancelled")
                    return ElicitResult(action="cancel")
            elif user_response in ["n", "no", "decline"]:
                print("Request declined")
                return ElicitResult(action="decline")
            elif user_response in ["c", "cancel"]:
                print("Request cancelled")
                return ElicitResult(action="cancel")
            else:
                print(
                    "Invalid response. Please enter 'y' (accept), "
                    "'n' (decline), or 'c' (cancel)."
                )

    def _handle_url_elicitation(
        self, params: ElicitRequestURLParams
    ) -> ElicitResult:
        """
        Show the user the full URL, get explicit consent, and only
        then open it.
        """
        print("The server is asking you to continue in your browser at:")
        print(f"  {params.url}")
        user_response = input("\nOpen this URL? (y/n): ").lower().strip()
        if user_response in ["y", "yes"]:
            webbrowser.open(str(params.url))
            return ElicitResult(action="accept")
        print("Request declined")
        return ElicitResult(action="decline")
    ...
    async def connect(self) -> None:
        ...
        # Start the MCP client
        self._client = Client(
            transport,
            logging_callback=self._handle_logs,
            sampling_callback=self._handle_sampling,
            list_roots_callback=self._handle_roots,
            elicitation_callback=self._handle_elicitation,
        )
        await self._exit_stack.enter_async_context(self._client)
        ...
```

As with the other client-provided capabilities, we implement a `_handle*()` callback function and pass it to the `Client` constructor via the `elicitation_callback` parameter. This is how the client is able to advertise its capabilities to the connected server. Within the callback, we use asterisks and text in all caps to make it extremely clear that the server is requesting information from the user, along with the name of the server that is making the request.

Then, we start an infinite loop to ask the user to accept, decline, or cancel the request. If the user accepts it, we pass the elicitation’s request schema (in `params​.reques⁠ted_​schema`) to the helper function `_collect_form_data()`, which takes the schema, displays it to the user, and gets their input for each property. The result is sent back to the server as an `ElicitResult` object, and the server can do whatever it does with user information.

This is written to be as generic as possible. The main feature of MCP is to decouple agentic applications from the tools and resources they use, so the client should need no knowledge of the elicitation or schema that the server is requesting.

# Authorizing to Remote Servers with OAuth

Just as in the REST API world, many MCP servers use access control to decide who can connect to them and what they may access. To do this, MCP uses the OAuth 2.1 standard. OAuth is an open standard protocol for authorization that allows a user to grant a client application access to a resource without sharing their credentials. Practically speaking, this means that you can use your existing credentials via one identity provider, like Google, to authorize your access to another application, like Spotify or a remote MCP server. If you’ve used single sign-on (SSO) with a service like Google or Microsoft, the user flow should be familiar to you.

###### Note

This section covers the bare minimum of what you need to know to implement OAuth for your MCP client. If you want to learn more about OAuth, you can refer to the [OAuth 2.0 framework documentation](https://oauth.net/2), the in-progress [OAuth 2.1 specification](https://oauth.net/2.1), or the book [*Getting Started with OAuth 2.0*](https://learning.oreilly.com/library/view/getting-started-with/9781449317843) by Ryan Boyd (O’Reilly, 2012).

The OAuth specification indicates two servers: a *resource server (RS)* and an *authorization server (AS)*. When a user wants to access a protected resource from the RS via a client application, they will request access from the AS, which will give the application a token to access the resource depending on the server’s authorization policy. This typically requires the user to authenticate to the identity provider, and upon successful authentication, the AS will give the requesting application a token to access the resource. For example, you can have the authorization and RSs within the same service, as in Google where the AS is Google Accounts, and the RSs include the various Google services like Gmail, Google Drive, Google Calendar, and YouTube.

Another example is SSO for third-party services, where the AS is Google Accounts, Facebook Login, LinkedIn, etc., and the RSs are the protected parts of the third-party applications that you are signing into, like DoorDash.

Figure 4-1, shows a simplified authorization flow between a client application, an AS, and an RS. When the user wants to access a protected resource, the client application sends a request to the AS to get a token. The AS will authenticate the user and give the client application a token. The client application will then request the resource from the RS using the token. The RS will then validate the token, either locally or by checking against the AS, and verify that the user has access to the resource. The AS will respond to the RS with the result, and the RS will then fulfill or deny the request based on the result.

![Diagram depicting the OAuth authorization flow, showing interactions between a client application, an authorization server, and a resource server for token exchange and validation.](assets/aiam_0401.png)

###### Figure 4-1. The authorization flow between a client application, an AS, and an RS

The MCP equivalents in this architecture are probably obvious: the MCP client is the OAuth client, the MCP server is the RS, and the authorization server is separate from MCP. In Chapter 7, you’ll learn about the other side of the coin: setting up access control for your MCP server. On the client side, the first step is to register your client. The preferred path is by publishing a Client ID Metadata Document (CIMD), which is a JSON file that the client application hosts on its domain and identifies it. When your client application tries to communicate with a server that requires authorization, it will receive a 401, triggering client registration (fully handled by the SDK) and the full OAuth flow. We won’t dive into all the steps of an OAuth authorization here; besides it being off-topic, the SDK hides the entire process from you.

With the SDK, here are the main steps to follow:

1.  Create an `OAuthClientMetadata` object if using dynamic client registration (DCR); otherwise, get your CIMD URL.

2.  Create an `OAuthClientProvider` object, providing a `server_url`, your `cli⁠ent_​metadata_url` if using CIMD and/or `client_metadata` (the `OAuthClient​Me⁠tadata` object you built in step 1) if using DCR, and a `token_storage` object for holding generated tokens. A `callback_handler` for authorization callbacks and a `redirect_handler` for authorization redirects are optional in the constructor but essential for interactive authorization workflows.

3.  Pass the `OAuthClientProvider` object into the `auth` parameter of the `httpx2.AsyncClient`.

###### Note

Even if your client supports CIMD, you should still build an `OAuthClientMetadata` object and pass that in to the `OAuthClientProvider`. Many servers don’t yet support CIMD registration, so the SDK’s authorization code will fall back to DCR and your `OAuthClientMetadata` object.

That’s it. The full registration and authorization flow is handled behind the scenes for you by the SDK. First, let’s look at a metadata object in Example 4-5.

##### Example 4-5. Authenticating with the SDK’s OAuth provider

```
# agent.py
import os

from mcp.client.auth import OAuthClientProvider

client_metadata = OAuthClientMetadata(
    client_name="Calculator Assistant", 
    redirect_uris=["http://localhost:3030/callback"], 
    scope="calculator:read calculator:write", 
)

oauth = OAuthClientProvider(
    server_url="https://api.example.com/mcp",
    client_metadata=client_metadata,
    client_metadata_url=CLIENT_ID_URL, 
    storage=token_storage, 
    redirect_handler=open_browser,       # Sends the user to authorize
    callback_handler=wait_for_callback,  # Receives the authorization code
)

await mcp_client.connect(auth=oauth)
```

![1](assets/1.png)  
The client name that will show up when the AS’s consent screen is displayed to the user.

![2](assets/2.png)  
The only required field, this should be where `wait_for_callback()` can be reached to receive the authorization code.

![3](assets/3.png)  
Optional scopes the client will need.

![4](assets/4.png)  
A URL to a hosted CIMD. This is the preferred registration method for new clients. The URL is the `client_id`, and the AS will fetch your metadata from it.

![5](assets/5.png)  
`storage`, `redirect_handler`, and `callback_handler` all must be supplied by the application. The `storage` parameter takes any object that implements the `TokenStorage` protocol (`get_`/`set_tokens()` and `get_`/`set_client_info`), `redirect_handler` is a function that handles redirects from the AS, and `callback_handler` handles callbacks from the AS.

In this example, you complete steps 1 and 2 of the preceding list: you create `OAuthClientMetadata` in case a server doesn’t support CIMD, then you create an `OAuthClientProvider` with the server URL, `client_metadata_url` for CIMD registration, and `client_metadata` for traditional DCR. In the last line, we call `mcp_client.​con⁠nect()` with a new parameter: `auth`. That means it’s as good a time as any to see what we actually do with the `auth` parameter, and Example 4-6 shows just how the client uses it in `connect()`. Enterprises can skip this with an `IdentityAssertio⁠n​OAuth​Provider` to use identity provider–managed identities.

##### Example 4-6. Extending `connect()` to accept any `httpx2` authentication scheme

```
# client.py
import httpx2

class MCPClient:
    ...
    async def connect(
        self,
        headers: dict[str, str] | None = None,
        auth: httpx2.Auth | None = None, 
    ) -> None:
        if self._connected:
            raise RuntimeError("Client is already connected")

        try:
            if headers or auth: 
                http_client = await self._exit_stack.enter_async_context(
                    httpx2.AsyncClient(
                        headers=headers,
                        auth=auth, 
                        timeout=httpx2.Timeout(30.0, read=300.0),
                        follow_redirects=True,
                    )
                )
                transport = streamable_http_client(
                    url=self.server_url, http_client=http_client
                )
                self._client = Client(transport)
            ...
        self._connected = True
```

![1](assets/1.png)  
Add the new `auth` parameter, which takes an `httpx2.Auth` and is optional.

![2](assets/2.png)  
If we have `headers` or `auth` to supply to the `AsyncClient`, we need to manually set it up.

![3](assets/3.png)  
The `AsyncClient`’s `auth` parameter takes any implementation of `httpx2.Auth`, which includes the Python SDK’s `OAuthClientProvider`.

This example shows an updated `MCPClient` that can now take advantage of OAuth and connect to access-controlled servers. The `connect()` function takes a new parameter, `auth`, and if it exists (or `headers` do), we manually set up the `AsyncClient` as you saw in Chapter 3, but now we also can pass `auth` to it. Once you connect and build the internal client, the whole OAuth process will kick off in the background, coming to the user’s attention only when the user registration/authorization page is presented to them.

# Supporting Multiple Models

One of the major benefits of using MCP is that it gives you the freedom, as the application developer, to allow your users to use many models or the model of your choice. With MCP, you aren’t tied to a single model, despite the examples in this chapter working with an Anthropic model. The simplest way to support this would be to write a translation function in your client for each primitive-model family pair that turns MCP objects into the format expected by the model family in question.

You can improve on this basic design by creating a class for each primitive that can be constructed from the MCP object and has a translation method as a member of that class. To incorporate this into your client, you could modify `get_available_tools()` to return a list of `InternalTool` objects to the host application, have the host application call the appropriate translation method on each tool, and then send the results to the appropriate LLM.

This workflow, shown in Example 4-7, starts with a new file called *internal_tool.py* that implements the `InternalTool` class and adds as a member the `translate_to_openai()` method. This returns a dictionary with the keys `type`, `name`, `description`, and `parameters`. The `get_available_tools()` method in the client is updated to return a list of `InternalTool` objects instead of Anthropic API-formatted dictionaries. This now means that the host application can change the model that it is calling without any changes to the client itself, allowing further decoupling of the client and the host application.

##### Example 4-7. Handling multiple LLMs by allowing the client to translate between them

```
#internal_tool.py
from typing import Any

class InternalTool:
    def __init__(
        self, name: str, input_schema: dict[str, Any], description: str | None = None
    ) -> None:
        self.name = name
        self.input_schema = input_schema
        self.description = description

    def translate_to_openai(self) -> dict[str, Any]:
        return {
            "type": "function",
            "name": self.name,
            "description": self.description,
            "parameters": self.input_schema,
        }

    def translate_to_anthropic(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "description": self.description,
            "input_schema": self.input_schema,
        }


example_tool = InternalTool(
    name=mcp_tool.name,
    input_schema=mcp_tool.input_schema,
    description=mcp_tool.description,
)
openai_tool = example_tool.translate_to_openai()

# client.py
from internal_tool import InternalTool
...
class MCPClient:
    ...
    async def get_available_tools(self) -> list[InternalTool]:
        if not self._connected:
            raise RuntimeError("Client not connected to a server")

        tools_result = await self._client.list_tools()
        if not tools_result.tools:
            logger.warning("No tools found on server")
        available_tools = [
            InternalTool(
                name=tool.name,
                description=tool.description,
                input_schema=tool.input_schema,
            )
            for tool in tools_result.tools
        ]
        return available_tools
    ...
# agent.py
from internal_tool import InternalTool
...
    async def run(self):
        try:
            print(
                "Welcome to your AI Assistant. Type 'goodbye' to quit or "
                "'refresh' to reload and redisplay available resources."
            )
            await self.mcp_client.connect()
            available_tools: list[
                InternalTool
            ] = await self.mcp_client.get_available_tools()
            available_tools: list[dict[str, str]] = [
                tool.translate_to_anthropic() for tool in available_tools
            ]
            await self._refresh()
...
```

In this example, we are working with all three files. First, *internal_tool.py* defines our application’s internal tool representation, which holds translation methods for each model family we want to support. Then, the client’s `get_available_tools()` method is updated to return a list of `InternalTool` objects, offloading the decision of which model to use back to the host application, where it belongs.

###### Note

In Example 4-7, we wrote a function to translate a `Tool` object from our internal representation to OpenAI’s function-calling format. OpenAI’s API also supports [directly calling remote MCP servers](https://oreil.ly/hIu8Y).

# Discovering Servers with MCP Registry

In September 2025, MCP launched the [MCP Registry](https://oreil.ly/dFclo). This is a top-level, central registry for all MCP servers to help users discover servers more easily. Server developers can upload their servers and make them more discoverable, end users can find and interact with their servers, organizations can even build their own vetted subregistries based on the official registry’s data!

So where does that leave you, the client/host application developer? The biggest win for you is that the *server.json* entry that powers the registry and all subregistries gives your client everything you need in order to connect to the server, whether connecting via stdio or Streamable HTTP. This means that for a given server, you can query the registry for it and autofill the server parameters or URL for it, smoothing out the process for the user.

Example 4-8 introduces this concept, creating a `resolve_server()` function that uses the MCP Registry’s API schema to get a server’s information by its name. If it is a remote server, the function returns the server URL, while if it’s stdio server, the function checks its runtime and args, which map to `command` and `server_args` for `StdioServerParameters`.

##### Example 4-8. Getting server connection settings from the MCP Registry, using only the server’s name

```
# agent.py
from typing import Literal
from urllib.parse import quote

import httpx2

REGISTRY_URL = "https://registry.modelcontextprotocol.io" 
RUNTIMES = {"pypi": "uvx", "npm": "npx"}
Transport = Literal["streamable-http", "stdio"]

async def resolve_server(name: str, transport: Transport) -> dict:
    """
    Getting server connection settings from the MCP Registry, using
    only the server's name.
    """
    async with httpx2.AsyncClient(base_url=REGISTRY_URL) as http:
        response = await http.get(
            f"/v0.1/servers/{quote(name, safe='')}/versions/latest" 
        )
        response.raise_for_status()
        server = response.json()["server"]

    match transport:
        case "streamable-http":
            for remote in server.get("remotes", []):
                if remote["type"] == "streamable-http": 
                    return {"server_url": remote["url"]}

        case "stdio":
            for package in server.get("packages", []):
                if package["transport"]["type"] != "stdio":
                    continue
                runtime = package.get("runtimeHint") or RUNTIMES.get(
                    package["registryType"]
                )
                if runtime not in ("uvx", "npx"): 
                    continue
                args = [
                    argument["value"]
                    for argument in package.get("runtimeArguments", [])
                ]
                return {
                    "command": runtime,
                    "server_args": [*args, package["identifier"]],
                }

    raise ValueError(f"{name} has no {transport} connection method")

settings = await resolve_server(
    "ai.anomalyarmor/armor-mcp", transport="stdio"
)
mcp_client = MCPClient(name="armor_connection", **settings) 
await mcp_client.connect()
```

![1](assets/1.png)  
This example uses the official registry, but because subregistries must provide the same API, you can easily switch registries just by changing this constant.

![2](assets/2.png)  
Because server names include a `/`, the name needs to be URL encoded as a single path segment. The `latest` option will return a single *server.json* document.

![3](assets/3.png)  
Streamable HTTP servers are the simplest: all you need is a server URL.

![4](assets/4.png)  
Check for a runtime that we use and trust.

![5](assets/5.png)  
We unpack the settings into our `MCPClient` constructor, which uses keyword arguments to enable this construction.

This is a simple example, and it doesn’t support some options for the sake of simplicity: it doesn’t have environment variable support for servers, doesn’t pin the server, and doesn’t handle `packageArguments`. In production, you will want to make sure to adhere to best practices like server version pinning and handling authorization securely and safely. In addition to autofilling connection parameters, you can likely see how you’d go about creating a server picker UI simply by using the MCP Registry API. You also get some level of trust here: even though the code isn’t necessarily vetted, the server names are in reverse-DNS notation, so you can be assured at least that the server publisher owns the URL, since using it requires setting a DNS record at the domain being used.

# Using Multiple Servers

All the examples so far have shown your client connecting to a single server. And while a single client instance can connect to only a single server, the Python SDK provides a `ClientSessionGroup` class to help manage multiple sessions concurrently within a client. It does this by connecting either to an existing `ClientSession` with `connect_with_session()` or to a new server by creating a new `ClientSession` with `connect_to_server()` and then loading all primitives/components (tools, resources, and prompts) offered by the connected server into object properties.

Sessions are also stored in the `ClientSessionGroup` object, along with a mapping of each tool to the appropriate session. Sessions themselves can be accessed via the `sessions` property, while the MCP primitives can be accessed via the `prompts`, `resources`, and `tools` properties. Tools in a `SessionGroup` can still be called with `call_tool()`, just as you would call them in a single `ClientSession`. You are able to disconnect from individual servers with `disconnect_from_server()`, which will also remove any loaded server components. In Example 4-9, we will create a simple client that connects to servers via a `ClientSessionGroup`.

##### Example 4-9. A client that connects to multiple servers via `ClientSessionGroup`

```
# client.py
from mcp.client.session_group import (
    ClientSessionGroup,
    ClientSessionParameters,
    ServerParameters,
)

class MCPClient:
    def __init__(
        self,
        name: str,
        llm_client: Anthropic,
    ) -> None:
        self.name = name
        self._llm_client = llm_client
        self._session_group = ClientSessionGroup()
    ...
    async def connect(self, server_parameters: ServerParameters) -> None:
        """
        Connect to a server described by server_parameters.
        """
        await self._session_group.connect_to_server(
            server_params=server_parameters,
            session_params=ClientSessionParameters(
                logging_callback=self._handle_logs,
                sampling_callback=self._handle_sampling,
                list_roots_callback=self._handle_roots,
                elicitation_callback=self._handle_elicitation,
            ),
        )

    async def get_available_resources(self) -> list[Resource]:
        if not self._session_group.sessions:
            raise RuntimeError("Client not connected to a server")

        resources_result = list(self._session_group.resources.values())
        if not resources_result:
            logger.warning("No resources found on server")
        return resources_result

    async def get_resource(
        self, uri: str
    ) -> list[BlobResourceContents | TextResourceContents]:
        if not self._session_group.sessions:
            raise RuntimeError("Client not connected to a server")
        # The session group has no read_resource passthrough, so ask
        # each connected session until one serves the URI.
        for session in self._session_group.sessions:
            try:
                resource_read_result = await session.read_resource(uri=uri)
            except Exception:
                continue
            if resource_read_result.contents:
                return resource_read_result.contents
        logger.warning(f"No content read for resource URI {uri}")
        return []
    ...
    async def disconnect(self) -> None:
        """
        Clean up any resources
        """
        for session in self._session_group.sessions:
            await self._session_group.disconnect_from_server(session)

...
# agent.py
async def main():
    """Main async function to run the agent with proper connection management."""
    calculator_server_parameters = StdioServerParameters(
        command="uv",
        args=[
            "--directory",
            str(Path(__file__).parent.parent.resolve()),
            "run",
            "calculator_server.py",
        ],
    )
    mcp_client = MCPClient(
        name="calculator_multi_client",
        llm_client=anthropic_client,
    )
    await mcp_client.connect(calculator_server_parameters)
    agent = Agent(mcp_client, anthropic_client)
    await agent.run()

if __name__ == "__main__":
    asyncio.run(main())
```

This is simpler from the client perspective, since the `ClientSessionGroup` handles all the connection management that the single-server client handled in previous examples. Our client no longer has as many parameters for its constructor, since it’s no longer defined by the parameters of a single server. It also has fewer properties overall: instead of a `_session` property that is `None` until a connection is made, we instantiate a `ClientSessionGroup` object and store it in `_session_group`. All the methods that call the underlying session’s methods (such as `call_tool()`) have to be updated to use `_session_group` instead of `_session`. Additionally, the client no longer has the `_connected` property because the check is no longer necessary: under the hood, the `ClientSessionGroup` treats all the primitives as coming from a single server, and so connecting to the same server multiple times will result in an exception. The full code has removed the checks of the `_connected` property that ensure that the client is connected to a server, and replaced them with a check of the `_session_group.sessions` list to ensure at least one connected server.

To get the available tools, resources, and prompts, we have to slightly change the `get_available_*()` methods. These should follow the pattern shown for `get_available_resources()`, where we iterate over the `resources` dictionary in the `Client​Ses⁠sion​Group` and return the values as a list.

###### Warning

Because primitives are treated as coming from a single server, you cannot have primitives with the same name in your `ClientSessionGroup`. The primitive names are stored in a dictionary, and so adding a primitive such as a tool with the same name as an existing one will result in an exception.

Then, we have the `connect()` method, which just takes a `ServerParameters` object. This is actually a Python type alias for `StdioServerParameters`, `Sse​Server​Par⁠ame⁠ters`, or `StreamableHttpParameters`. We use that to connect to a single server, and all connection management is handled by the session group. We also update our `disconnect()` method to iterate over the `sessions` list in the `Client​Ses⁠sion​Group` and call `disconnect_from_server()` on each one.

The host application also needs to be updated. In the preceding example, the `if __name__ == "__main__"` block code is largely moved to `main()`. The parameters for our calculator server are stored in an `StdioServerParameters` object, then the `mcp_client` is instantiated without those parameters. After that, though, we call `connect()` on our own, passing the built server parameters object to the `connect()` method, which creates a session between the client and the server and adds it to the internal list of active sessions.

The `ClientSessionGroup` constructor also takes an optional hook in the parameter `component_name_hook`, which is for renaming a component so as to prevent naming collisions. This is just any function that takes a string (the component name) and an [`Implementation` object](https://github.com/modelcontextprotocol/python-sdk/blob/main/src/mcp-types/mcp_types/__init__.py), and returns another string (the renamed component).

`ClientSessionGroup` intentionally does not support the modern handshakeless connection architecture, instead relying on the classic handshake from before the 2026-07-28 spec. All servers support the slower handshake connection, so this won’t affect compatibility with any servers.

# Optimizing Your Tool List with Context Engineering

In agent development, the tools list that gets passed to a model is often one of the biggest drivers of token overuse. In Chapter 2, we introduced the concept of *context engineering*, which aims to optimize how we use the model’s context window. In this section, we will look at techniques to reduce the context footprint of the model tool list.

## Tools, Assemble!

In the tool assembler pattern, we reassemble the tool list for every single chat loop. While this doesn’t necessarily save on tokens, it does make sure that your agent never has stale tool definitions. I can hear your objections now: “But surely that will cause too many requests to the server!”

Not necessarily, at least in the Python SDK. This is because the `Client` class has a cache built into it that will return its contents instead of hammering the connected server with repeated requests. This cache is invalidated and emptied after the TTL is up or if the client receives `tools/list_changed` if the client is listening for it.

Example 4-10 demonstrates how this works on both sides. On the agent side, we refresh the tool list with `get_available_tools()` every time we send a message to the LLM. On the client side, we configure the `Client` object’s cache and set its TTL to 30 seconds, giving enough time for some of the repeated `get_available_tools()` calls to use the cache instead of refreshing the list from the server.

##### Example 4-10. Rebuilding the tool list on every turn of the conversation

```
# agent.py
class Agent:
    ...
    async def run(self):
        ...
        while True:
            ...
            available_tools = await self.mcp_client.get_available_tools() 
            response = self.anthropic_client.messages.create(
                model="claude-sonnet-5",
                messages=conversation_messages,
                tools=available_tools, 
                max_tokens=1000,
            )

# client.py
from mcp.client.caching import CacheConfig

class MCPClient:
    ...
    async def connect(self) -> None:
        ...
        self._client = Client(
            transport,
            cache=CacheConfig(default_ttl_ms=30_000), 
        )
```

![1](assets/1.png)  
You built `get_available_tools()` in Chapter 3, which translates the SDK’s `Tool` objects to a list of dictionaries.

![2](assets/2.png)  
The newly refreshed tools list is now passed to the LLM.

![3](assets/3.png)  
In *client.py*, we can instantiate the `Client` object and add a `CacheConfig` to it, which sets our TTL to 30 seconds.

This example shows us how to do just that. Within the loop, right before every `messages.create()` call, we call `get_available_tools()` on the client and *then* call the LLM directly after. In the client code, you need to pass a `CacheConfig` to the `Client` constructor’s `cache` parameter, which has the parameter `default_ttl_ms` set to a relatively high number (in this example, 30,000 milliseconds, or 30 seconds). This will prevent your cache from being immediately invalidated after a call, which decreases the need for a round-trip MCP server call.

## Tool Search

Unlike the tool assembler pattern, tool search does have the potential to make your queries more token efficient. With tool search, you give your model a tool that will search your tool list for a tool or tools, given a certain query, and inject only those tools that match the query into the LLM call, rather than the entire tool list. This can control your context window size to the point that the number of tools and resources you can feasibly connect to a host application is limited more by the quality of your search algorithm than by the size of your context window and budget. In our design, we keep the search tool in the same module as the `Agent` class rather than route it through an MCP server, as shown in Example 4-11.

##### Example 4-11. The search tool definition and function

```
# agent.py
SEARCH_TOOLS_DEFINITION = {
    "name": "search_tools",
    "description": "Find available tools matching a query. Matching "
    "tools become available to call on your next turn.",
    "input_schema": {
        "type": "object",
        "properties": {"query": {"type": "string"}},
        "required": ["query"],
    },
}

SYSTEM_PROMPT = (
    "You have a search_tools tool that finds more tools. If no "
    "available tool fits a request, search for one before deciding "
    "that you cannot complete it. The search is a simple substring "
    "match, so search with one short keyword (like 'count' or 'add'), "
    "never a phrase, and try another keyword if the first finds "
    "nothing."
)

class Agent:
    def _search_tools(
        self, available_tools: list[dict], query: str
    ) -> list[dict]:
        """Return definitions of available tools that match the query."""
        return [
            tool
            for tool in available_tools
            if query.lower()
            in f"{tool['name']} {tool['description']}".lower()
        ]
```

The first thing we build here is a constant: `SEARCH_TOOLS_DEFINITION` holds information about the `search_tools()` tool—namely, its `name`, `description`, and `input_schema`. Next, we add a `SYSTEM_PROMPT` constant that gives additional instruction to the model so that it can more effectively use the search tool. Below that, `search_tools()` is the tool: it does an extremely simple substring search of a list of tool definitions. Of course, you can always implement much more powerful search algorithms to get better results. Next, we need to hand this to the agent to use. Because a search will always need to happen before the tool call, be aware that your agent will make at least one and at most two tool calls per tool-use turn. This can be acceptable if it gives your host application/agent access to dozens or hundreds of needed tools that it otherwise wouldn’t be able to access, but the trade-off is worth acknowledging, especially for more complex search algorithms.

###### Tip

While the highest impact use for this technique is for tools, using a search tool can also be used to selectively read resources into context only when needed.

Next, we need to hand this to the agent to use, which we do in Example 4-12.

##### Example 4-12. Using the tool-search tool within the tool-use loop

```
# agent.py
...
class Agent:
    async def run(self):
        """Main async function to run the assistant."""
        try:
            ...
            available_tools = await self.mcp_client.get_available_tools() 
            while True:
                user_input = input("You: ")
                active_tools = [SEARCH_TOOLS_DEFINITION] 
                ...
                while True: 
                    current_response = self.anthropic_client.messages.create(
                        max_tokens=4096,
                        messages=conversation_messages,
                        model="claude-sonnet-5",
                        tools=active_tools, 
                        tool_choice={"type": "auto"},
                        system_prompt=SYSTEM_PROMPT,
                    )
                    ...
                    for tool_use in tool_use_blocks:
                        if tool_use.name == "search_tools": 
                            found = self._search_tools(
                                available_tools, tool_use.input["query"]
                            )
                            active_tools.extend(
                                tool
                                for tool in found
                                if tool not in active_tools
                            ) 
                            tool_results.append(
                                {
                                    "type": "tool_result",
                                    "tool_use_id": tool_use.id,
                                    "content": ", ".join(
                                        tool["name"] for tool in found
                                    ),
                                }
                            ) 
                            continue
                        print(f"Using tool: {tool_use.name}")
                        tool_result = await self.mcp_client.use_tool(
                            tool_name=tool_use.name,
                            arguments=tool_use.input,
                        )
                        ...
```

![1](assets/1.png)  
Get the list of available tools from the server.

![2](assets/2.png)  
Populate `active_tools` with the search tool on each conversation turn.

![3](assets/3.png)  
When the model decides to use the search tool, the agent will enter the tool-use loop.

![4](assets/4.png)  
Pass the search tool to the LLM.

![5](assets/5.png)  
If the model decides to use `search_tools`, we call it directly.

![6](assets/6.png)  
Extend `active_tools` with the search results, keeping the search tool in case the model decides to do a new search.

![7](assets/7.png)  
Add the results of the tool search to `tool_results`, and `continue` to immediately give the new tools back to the model.

To use tool search, you start each turn with an `active_tools` list that is populated only by the search tool `search_tools()`. The benefit of this is that on each conversation turn, you start with a fresh, small list of only the search tool, focusing the model’s attention on it and keeping your context window uncluttered. It’s also very important that you include additional instructions to the model in the system prompt, encouraging it to try using the search tool *before* deciding that it is unable to complete a request. In the tool-use loop, you need to detect whether the model calls the search tool; if it does, call it yourself (it’s not behind an MCP server, so we aren’t using the MCP client for this call), then extend `active_tools` with the found tools, add the results to your results list, and then immediately `continue` so that the next tool-use turn has whatever additional tools the search found.

Normally, you would use this technique if you have a lot of tools or resources to choose from, coming in from multiple servers that may be updating during the lifetime of your agent or a conversation (if your client handles multiple servers, as discussed in “Using Multiple Servers”). To ensure that your tools list is fresh, you can move the `get_available_tools()` call to within the conversational loop, refreshing the list on every turn. The last pattern requires no tool schemas in the context whatsoever, instead relying on the model to write the tool-calling function.

<aside data-type="sidebar" epub:type="sidebar">

# Code Execution/Code Mode

Another context-saving pattern can be very useful if you have a sandboxed execution environment available to you. Cloudflare has built this into its platform as [Code Mode](https://oreil.ly/w09NX), which relies on a logically isolated execution sandbox (with no outbound network access) and, in its search-and-execute pattern, an OpenAPI document that defines the available tools as input/output stubs that get searched by a specialized tool (as we did in “Tool Search”). These API definitions are then passed as arguments to another tool, `execute`, to write the code against and then run in the sandbox. Anthropic reported a similar strategy that yielded a [98.7% reduction in token use](https://oreil.ly/p6KD3). Its strategy relies on a local filesystem of typed wrappers that a model can explore using CLI filesystem tools like `ls`, giving the additional benefit of progressive disclosure.

But code execution doesn’t just keep your context window clean by reducing the total number of tools the model ever sees to one or two. Because the model solves the *entire* request in a single script, there’s no need for unbounded intermediate round trips when the query calls for multiple tool calls. When you cut down those trips between your application and the model, you’re also cutting back on data: intermediate results remain in the generated script, never loading up the model’s context window. This is the key difference between code execution and tool search: tool search narrows which tools the model sees in its context, while code execution changes how tool calls work completely.

Given what we’ve built so far, the approach we would take would be to optionally use our tool-search tool to narrow down the candidate tools and then convert the found tool definitions into a Python stub: a signature with type hints only, and the description in a docstring. The resulting stubs are submitted to the model with instructions to write code against the stubs to complete its task, which will be executed in the sandbox. Your sandbox is executing model-written code, so, like Cloudflare, you have to make sure your sandbox is truly isolated: no outbound network access, no authorization in the sandbox (that should stay where the tool call ends up, which is the client in our architecture), no ability to reach back to the application’s execution environment, among others. The key is that whatever you use for your sandbox, MCP tool calls have to get back to the MCP client so that the server can execute them. The plumbing will vary based on your sandboxing strategy.

</aside>

# Following Best Practices

When it comes to MCP and agent development in general, some best practices aren’t yet fully established, some are established by the community, and some are general engineering best practices. An overview of all of these as they apply to clients will help you quickly build resilient, production-ready MCP clients for your own applications. These revolve around security, connection management, and user experience.

## Security

LLMs are powerful tools, but because of their broad generalizability, they have a broad attack surface. Interacting with third-party servers only adds to that. You can do a few things to mitigate security risks that come with using the MCP. For example, many servers require authentication. For stdio connections, this is best done by accessing credentials from the environment. For Streaming HTTP connections, your client should use a Python OAuth 2.1 client library to handle the authentication process. The client should initiate the authentication process after accessing the server, which will get the access token from the server to be able to access protected tools and resources.

In MCP, the client acts as the trust boundary between potentially malicious or compromised servers and the host application (and thus, the user). As a client developer, it is up to you to maintain that boundary and allow the user to decide when to allow outside actors (servers) through. To do this, you can do things like getting user consent before filling out an elicited form and allowing the user to cancel at any time, or by obtaining user approval before running a new tool.

Remember, even tool definitions and their results are untrusted input that gets injected into the model context. This is, quite literally, *prompt injection*, where an outside actor injects its own data into your prompt. In MCP, this is by design, which forces the client developer to distinguish between desired and malicious prompt injection, detecting and guarding against the latter.

Like most client-side security vulnerabilities, this can be mitigated by keeping the human in the loop: display tool descriptions, names, and even schemas to the user and get their approval to add the tool. Anytime you detect a `listChanged` notification or manually refresh the list, re-obtain user consent. Another solid practice when it comes to tools is to namespace them to their server, preventing name shadowing attacks.

###### Tip

Your MCP client’s security posture will also depend on what other systems your host application has access to, what data it uses, and what the application does. A local-only MCP server test application can take a much different security posture than a budgeting and banking suite with MCP support.

You should also keep in mind that local servers mean arbitrary code execution in your user’s and/or application’s execution environment. Your client should, as much as possible, pin local server versions and rely on trusted MCP registries for locating servers.

## Connection Management

Since the 2026-07-28 version of the MCP specification, connections have been stateless. Previously, MCP tried to make connections (specifically to remote servers) resumable, but the move to stateless connections simplifies how we make and handle connections and their failures: now there is nothing to resume. But because user tasks are often long-running, as a client developer you must be able to recover from instances when a server is unavailable. If your client loses a connection to a server, regardless of the transport, it must try to reconnect, refresh, and retry the last request.

In stdio connections, a disconnection usually means something has happened to the subprocess. You’ll have to restart the process and retry the most recent request. The downside for stdio is that anything in memory on the server is gone with the old subprocess, and that restarting the server does result in some cold-start delay.

In Streamable HTTP, requests are just `POST`s, so if one fails, you can just resend the most recent message. You should catch the resulting error from the initial failure and then do a standard set of retry attempts with some backoff. Doing this would redo the action, not the request, meaning that if a tool call is not idempotent, it’s up to the client and host application to handle deduplication. Resending the request that failed is cheap too: if the failed action is a read, the response cache clientside will be the first check, and if data is there, the request will never be made to the server.

If you have open subscriptions via `listen()` and the connection fails, you’ll get a `SubscriptionLost` exception. Catch this, resubscribe, and refetch any changes.

What’s really powerful about retry-over-resume is that it’s naturally backward compatible: you could always do this with older servers as the resumability mechanics (such as session IDs) were always optional. Any pre-2026-07-08 mechanics for the reconnection will be handled by the SDK for any older servers that you are connected to, so you don’t have to worry about backward compatibility so much here. You will need to provide a fallback for `listen()`, which raises a `ListenNotSupportedError` if you’re connected to an older server.

In Example 4-13, we implement a `watch_server_changes()` function in our client, which uses the MCP SDK’s `listen()` function for logging purposes and catches both `ListenNotSupportedError` for servers that don’t support subscriptions and `Subscrip⁠tion​Lost` to allow resumption of a subscription connection.

##### Example 4-13. Recovering a change subscription by relistening and refetching

```
# client.py
import asyncio

from mcp.client.subscriptions import (
    ListenNotSupportedError,
    SubscriptionLost,
)

RECONNECT_DELAY_SECONDS = 5

class MCPClient:
    ...
    async def watch_server_changes(self) -> None:
        """
        Hold a change subscription open for the life of the client,
        relistening after drops and normal closes alike.
        """
        while self._connected:
            try:
                async with self._client.listen( 
                    tools_list_changed=True,
                    prompts_list_changed=True,
                    resources_list_changed=True,
                ) as subscription:
                    async for event in subscription: 
                        logger.info(f"Server change: {event}")
            except ListenNotSupportedError: 
                logger.warning("Server does not support change streams")
                return
            except SubscriptionLost: 
                logger.warning("Change stream dropped, re-listening")
            await asyncio.sleep(RECONNECT_DELAY_SECONDS) 

# agent.py
class Agent:
    async def run(self):
        try:
            ...
            watch_task = asyncio.create_task( 
                self.mcp_client.watch_server_changes()
            )
            ...
        finally:
            watch_task.cancel()
```

![1](assets/1.png)  
One `subscriptions/listen` request whose response is the stream.

![2](assets/2.png)  
Subscription events are cues: we log here only because the `Client` automatically evicts its response cache on each event.

![3](assets/3.png)  
Because older connections do not support listening, we catch the error and exit.

![4](assets/4.png)  
An abrupt drop raises `SubscriptionLost`, while a graceful server close just ends the `async for` loop. Recovery is the same either way: relisten and let the next fetch resynchronize.

![5](assets/5.png)  
Back off before relistening. Servers may close streams deliberately to shed a slow subscriber, so a normal close is not a signal to stop watching.

![6](assets/6.png)  
The watcher runs beside the conversation loop and is cancelled at shutdown, exiting the `listen()` block when the watcher unsubscribes.

Here, we have a simple watcher function that subscribes to all the events that a server can provide subscriptions to, and whenever a change is emitted, the function logs it. There are three internal exit conditions: first, the server doesn’t support `listen()`. That one is unrecoverable, so we return. The next one is if we get a `SubscriptionLost` error. Something interrupted the stream. We log it, we back off for 5 seconds, and then, because we’re in a `while` loop as long as the client is connected, we recover by listening again. The final one is if the stream closes without an error. We are forced to exit the `for` loop, which brings us to our backoff, we wait, and then as long as our client is `_connected`, we try, try again.

In the agent, we launch a long-running task with `create_task()`, and legitimately stop the task only when we are done with our chat loop, by calling `cancel()` within a `finally` block. This is much simpler than the stateful resume logic in earlier MCP specification versions: regardless of spec version or transport, we can always cheaply retry failed requests.

## User Experience

As a client developer, one of the best things you can do to ensure a positive experience for your users working with MCP is to implement pagination. This allows the entire system to feel snappy even when loading massive amounts of data by breaking it into chunks.

When you retrieve results from a server, you may want to paginate them if they’re very long. This is worth following since you don’t know which kinds of agents your users will be using, and you don’t want to overwhelm them with too many results at once. This is typically initiated by the server returning a result with a `nextCursor` property.

If you wish to get the next page of results, you call the same method you used to get the results, but pass in the `nextCursor` property as the `cursor` parameter. This should get you the next page of results from the server. Currently, only the list functions support pagination. In the Python SDK, these are represented by `list_resources()`, `list_resource_templates()`, `list_prompts()`, and `list_tools()` methods.

Another important aspect of user experience is responsiveness. This is notoriously difficult in AI applications, where model responses can take seconds to minutes to form a response under typical usage. Setting TTLs on read functions to maintain a server’s tool, resource, and prompt lists locally can help your application feel much more snappy if it’s read-heavy.

Error handling can also greatly affect UX. If a tool becomes unavailable, update the user as soon as possible and make it clear that it is no longer available in whatever UI your application uses.

# Summary

This chapter covered a lot of ground that can take your clients to the next level. You learned about the following:

- Supporting sampling, roots, and elicitations, and handling the deprecation of sampling and roots gracefully across servers

- Using OAuth 2.1 to authorize users to their servers

- Building translation layers between models

- Using the MCP Registry and getting canonical server information from it

- Using `ClientSessionGroup` to connect to multiple servers.

- Managing the usage of the context window by server tools and resources

- Following best practices for client security, connection management, and user experience

Now that we’ve explored the entire world of clients, it’s time to move on to MCP servers, which are covered in Chapters 5 through 7.

# Chapter 5. Building MCP Servers: Providing Tools, Prompts, and Resources to Applications

On the other side of the MCP equation from the client is the server. In Chapter 3, the client examples all used a server that gave their host application the ability to do math. This server was prebuilt and was run locally. In this chapter, our examples will show the construction of this same server from scratch, including all the primitives and features that servers can provide to clients and their host applications.

###### Note

In Chapters 3 and 4, we talked about *host applications* from the perspective of the client. Now that we are building servers, we will take the point of view of the server, for whom clients and their host applications are inseparable. For these chapters, we will refer to them collectively as *client applications* or just *clients*.

We will begin with a high-level view of the server, including what servers do and how they’re useful, how they connect to clients, and the two main paths for building them with the Python SDK. Then, we will get right into the details:

- Server primitives (tools, prompts, and resources) and how to serve them

- Server utilities (completion, logging, notifications, and pagination) and how to use them

- Server security

- Using client-provided resources like sampling and elicitation

Some of these, like logging, sampling, and roots, are deprecated in the 2026-07-28 MCP spec and will become candidates for deletion 12 months later, so use caution on relying on them. New servers should not serve this functionality, but it’s worth knowing what these look like and what they do for when you interact with legacy clients and servers.

As a server developer, you will also need to become comfortable with testing your server. You’ll learn about MCP Inspector, a tool to visualize and interact with your server and its tools. You’ll also learn about evaluations, tests used on traditional AI systems that we can repurpose for our own use.

# Servers, What Are They Good For?

Servers are the most popular entry point for developers getting started with MCP. Popular tools such as Claude Desktop, Claude Code, Cursor, and more all have built-in support for adding servers to their applications, and the maintainers of the various MCP SDKs have focused very heavily on making server development as easy as possible for developers.

On the one hand, this has hurt some public perception of the ecosystem. On the other, the excitement and ease of server development have formed fertile ground for rapidly experimenting and figuring out how to improve our practices and develop principles on which we base our designs.

If you’ve been around the MCP ecosystem, you’ve heard about various attacks via untrustworthy servers, local servers being given far too many privileges on a user’s machine, servers with flaky connections, or servers that have so many tools that they blow up your context window and leave your model in choice paralysis.

Now that the initial excitement has receded slightly, there is more of an emphasis on better practices and intelligent uses of your own and your users’ resources, which we’ve discovered through that initial excitement and experimentation phase. Good design principles are both incredibly important to the server developer and very alien to most developers, as they often go against everything we’ve been taught (often via painful experience) as software engineers.

To internalize these better practices and design principles, it’s important to have a clear view of what MCP servers provide and *why* they do so. The most obvious thing that servers do is provide applications with access to MCP primitives, granting applications new abilities they didn’t have before. These primitives are the building blocks of MCP and consist of tools, prompts, and resources. You encountered these in Chapter 3, where your client integrated these primitives with a simple chat application that the client was a part of.

By using these primitives, you learned what they offer: tools offer programmed actions, resources offer structured data that can be used as context by the language model, and prompts offer interactive instructions for the client application’s language model. In the [MCP specification](https://oreil.ly/xKiQ-), each primitive is designed to be controlled by a different entity: tools by the model that calls them, resources by the application that decides how to use them, and prompts by the application user that triggers their use and provides their inputs.

###### Note

Nothing enforces one interaction model over the other for these primitives. Client developers can decide to manually call a tool, or shunt a prompt into the application’s system prompt without even notifying the user, or allow the user to interact directly with resources. This is out of your hands as a server developer, so design for the happy path interaction model.

Table 5-1 summarizes these lists of uses and controllers. It is reproduced with some modifications from the MCP specification.

| Primitive | Controller | Description |
|----|----|----|
| Tool | The model | Functions exposed to the LLM to take an action |
| Resource | The application | Contextual data managed by the application using the server |
| Prompt | The application user | Interactive templates invoked by user choice |

Table 5-1. MCP server primitives, controllers, and descriptions {#server_primitive_table}

But the real magic of servers extends well beyond providing these capabilities: they solve the problem of distribution. Before MCP, our tools, data sources, and prompts were all tightly coupled to the intelligent application that used them, which made them difficult to share and reuse. If someone wanted their application’s LLM to have access to, for example, the Atlassian JIRA REST API, they would have to read the spec, authenticate to its endpoints, and manually write tools to interface with the API.

###### Note

To run the examples in this chapter, I highly recommend you install and use [MCP Inspector](https://oreil.ly/B3Yc0). This live server testing tool allows you to manually trigger all available server features, see the results, and watch the messages that are passed between client and server for each action. You can think of it as a fully featured MCP client with an interactive UI on top of it. You will learn more about MCP Inspector in Chapter 7.

With MCP, someone at Atlassian who knows the API better can write an MCP server that provides this functionality to anyone who can connect to it. Now, application developers can focus on their application’s logic, letting MCP servers handle the rest. Server writers can distribute their servers either via code-sharing platforms like GitHub or as a running server that MCP clients can connect to remotely. When an MCP server can be written in a single file, it makes it much easier to share and reuse—​even more so when the server is deployed to a remote web server.

# Connecting Servers to Applications via Transports

> *Don’t cross the streams.*
>
> Dr. Egon Spengler, <cite>*Ghostbusters* (1984)</cite>

The key to how servers talk to applications via MCP clients is the *transport*. You encountered these in the client examples in Chapter 3 and will get into the gory details of them in Chapter 8, but for server development, it’s important to understand the options available for distributing your server to client applications. The protocol itself uses [JSON-RPC](https://jsonrpc.org) as the underlying communication protocol, and transports serve to communicate messages encoded with that protocol between the client and server.

Two major transports are supported by MCP and its SDKs: stdio for local connections and Streamable HTTP for remote connections. When you are developing a server, the protocol encourages you to support stdio as long as it’s possible. Supporting stdio allows users to connect to your server by loading the server script locally in their application and allowing the MCP client to call it with a set command (usually communicated via the server’s *README*). When using this transport, the MCP client executes the server script as a long-running subprocess, and messages are read by the server’s standard input and written to its standard output. Figure 5-1 shows the basic flow of an stdio connection.

![Diagram illustrating the flow of a stdio connection between a client application and an MCP server, detailing subprocess interactions and message exchanges.](assets/aiam_0501.png)

###### Figure 5-1. A sequence diagram of an stdio connection

Streamable HTTP, on the other hand, is designed to support remote connections, such that the server and client do not need to be running on the same system. When implementing a server with this transport, you have to provide a single HTTP endpoint path `/mcp` (the MCP specification calls this the *MCP endpoint*) that supports only `POST` requests (`GET` and `POST` for pre-2026-07-28 specification versions).

What makes Streamable HTTP streamable is that it also allows for optional SSE streaming of a request’s response. This allows, among other things, for a server to send progress updates and other notifications during the execution of a long-running task, and for a client to have multiple requests in flight at once on separate response streams.

###### Note

While Streamable HTTP is primarily intended for remote servers, it can also be used locally, which can help with debugging and testing. When using this transport locally, the specification recommends using `localhost` (`127.0.0.1`) over `0.0.0.0`.

Figure 5-2 shows the basic flow of a Streamable HTTP connection. Notice that there is no long-lived connection per se. Instead, MCP requests are one-off `POST` requests that result in either an immediate JSON response or an ephemeral `POST` SSE stream for longer-running tasks.

If the client `POST`s a `subscriptions/listen` message to the server, the server creates a long-lived response stream for the client to listen to. The stream ends when the client’s execution leaves the subscription context manager (see Chapter 4), but the server can also choose to close the stream. In normal operation, the server shouldn’t need to.

When running a remote server, authorization is a must. The MCP specification provides for authorization via OAuth and generally requires the server developer to use a language-native OAuth library to handle the authorization flow. The unique nature of MCP and generative AI more broadly opens MCP servers especially up to threats new and old, like man-in-the-middle attacks, session hijacking, token pass-through attacks, tool poisoning, and more. Defending against these will need to be top of mind for you, the server developer, so that you can safeguard your own and your users’ data. We will cover this in more depth in “Keeping Your Server Secure”.

![Sequence diagram illustrating a Streamable HTTP connection between a client and server, showing the communication flow and response types for different POST requests.](assets/aiam_0502.png)

###### Figure 5-2. A sequence diagram of a Streamable HTTP connection

Outside of security and authorization, most of the details of connection management are abstracted away by the MCP SDKs, similar to the client examples in Chapter 3. In the next section, we will introduce the two ways to build MCP servers with the Python SDK, and then drill into the details of how to use one of those techniques in your own projects.

# Building Servers with the Python SDK

When MCP was first released with its various SDKs, there was only one way to build MCP servers. This is normally unsurprising: SDKs are typically opinionated about how you build with them, and this was no exception. However, not long after the release of MCP, FastMCP was released, which provided a much simplified way to build MCP servers in Python. It proved to be so popular that it was officially incorporated into the official MCP Python SDK. This led to a two-tier structure of MCP server development techniques: FastMCP for nearly all use cases, and the preexisting “low-level” API for those who need more control.

###### Warning

Do not confuse FastMCP 1.0 with FastMCP 2.0+ (or FastAPI). FastMCP 1.0 focused on redesigning the MCP server development experience. FastMCP 2.0+ (an unofficial SDK/framework for MCP) implements MCP by using FastMCP’s own design. Since the v2 release of the MCP Python SDK, the `FastMCP` class has been renamed `MCPServer`.

<aside data-type="sidebar" epub:type="sidebar">

# Antipattern Alert: Creating MCP Servers from REST APIs

One thing I’ve seen come up a lot in MCP communities and launched servers is the automated generation of MCP servers from existing REST APIs. This is a common antipattern, exacerbated by many products and tools that offer to do just that for organizations wanting to expose their APIs to agents. REST APIs are typically very granular, stateless, and polymorphic, while agents do best when a tool does a single, well-defined action with an equally well-defined shape of its inputs and outputs. When you need to call several REST API endpoints to accomplish a single activity, you run the dual risk of increasing the probability of tool-choice errors and exploding the costs of your users’ agent actions.

Not only does an agent having access to too many tools tend to increase the error rate when it comes to tool choice, but needing to choose and call several tools for a single action can compound the tool-choice error rate. For example, if your agent has a 95% success rate of choosing the correct tool for an action, having to choose five tools will drop your agent’s success rate to around 77%.

This is also the basis for exploding costs: if your agent is calling five tools to do a single action, each turn’s input token count includes the input and output tokens of the previous turns, which quickly adds up. Using a back-of-the-envelope calculation derived from Chapter 3’s simple example server, your overall token usage could increase by a factor of around 8× and your cost by nearly 7×.

Instead of deploying an autogenerated MCP server, you should [follow the advice of Prefect CEO Jeremiah Lowin](https://oreil.ly/4f7WX) and use an autogenerated MCP server to bootstrap your final server, then “aggressively curate” the generated tools to remove what your agent doesn’t need, unclear variables, and more. Even better is his suggestion to start your server from scratch, using “agent stories” much as user stories are used in traditional product-focused software development, to build the server that an agent can best use. For example, “The agent Alice would like to DM Bob that the deploy is complete.”

If you autogenerated a server from an API that would support this action, you’d likely end up with three tools: one to load a user list and resolve Bob’s name to an ID, another one to open a direct message (DM) channel and get its ID, then another to send the message. But since you’re decomposing problems by *intent* or by *action*, you realize that this should be a single tool that starts a DM with a user.

</aside>

## High-Level Server Development with MCPServer

`MCPServer` (formerly FastMCP), now the default way to build MCP servers with the Python SDK, provides much of the power of the SDK’s original design with a much simpler interface. It largely interacts with your server code via decorators, much like FastAPI, and natively supports features like server authentication. Most importantly, `MCPServer` supports all MCP primitives along with client-side abilities, like elicitations and sampling. It also allows you to manage the server’s lifecycle, so you can, for example, make a database connection when the `MCPServer` class is instantiated and close it when the server is stopped. Using the `MCPServer` functionality is much simpler than the original design; at the most basic level, you just need to instantiate the `MCPServer` object and pass it your server’s name (Example 5-1).

##### Example 5-1. Instantiating an MCPServer

```
from mcp.server.mcpserver import Context, MCPServer

mcp = MCPServer(name="server_name")
```

This instantiates the `MCPServer` object, which represents your server and allows you to confuse it. You will use this object to add MCP primitives to your server. You can add many more options to the `MCPServer` constructor too—for example, instructions (shown to the client) such as a flag for debug mode and the default log level. These are exposed in your server as a `Context` object, which can be passed into any of the server’s functions as a parameter for use within those functions.

After that, you can start the server with `mcp.run()`, which will block until the server is stopped (Example 5-2). You can also pass in a transport method to the `run()` method, which will start the server and return a coroutine that you can await to start the server.

##### Example 5-2. Running an `MCPServer` server

```
if __name__ == "__main__":
    mcp.run()
```

In addition to direct execution, you can use MCP Inspector (see “Debugging During Development with MCP Inspector”) to run the server in development mode with `uv run mcp dev server.py` or install it to be run via Claude Desktop with `uv run mcp install server.py`. These techniques work only with `MCPServer` servers, not servers built with the low-level API, and require your project to have the MCP development tools installed. You can install them by running `uv add "mcp[cli]"` in your project.

## Low-Level Server API

The low-level API provides the full MCP, including all the features of the `MCPServer` API, but also gives you full control over handling client requests, the server lifespan, and tool calls. In `MCPServer`, you simply decorate Python functions with something like `@mcp.tool()` (you will see exactly how in “Using Server Primitives: Tools, Prompts, and Resources”), and when a client requests the list of tools from your server, `MCPServer` will do the work behind the scenes to build and return the list of tools. With the low-level API, however, you are able to implement your own responses for the `tool/list` request, giving you more control over what your server returns to the client when it makes a `tool/list` request.

To instantiate a server with the low-level API, you will need to import `Server` from `mcp.server.lowlevel`, create an `async` function, set the initialization options of the server (e.g., the server name, version, and capabilities), and then instantiate the server within an async `stdio_server()` context manager. You will also need to pass in a read stream and a write stream when you instantiate the server, which you can get from the context manager. You will also pass in your initialization options here. Then, you can simply call that function with `asyncio.run()` to start the server asynchronously.

Each of these steps is implemented in Example 5-3.

##### Example 5-3. Starting a low-level MCP server

```
import asyncio
import sys

import mcp.server.stdio
from mcp.server import NotificationOptions, Server
from mcp.server.models import InitializationOptions

# Create a server instance
server = Server("low-level-server", version="0.1.0")

async def run():
    print("Running low-level server", file=sys.stderr)
    initialization_options = InitializationOptions(
        server_name="low-level-server",
        server_version="0.1.0",
        capabilities=server.get_capabilities(
            notification_options=NotificationOptions(),
            experimental_capabilities={},
        ),
    )

    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream=read_stream,
            write_stream=write_stream,
            initialization_options=initialization_options,
        )


if __name__ == "__main__":
    asyncio.run(run())
```

As you can tell, instantiating a server with the low-level API is more verbose than with `MCPServer`, but it gives you some extra capabilities and flexibility, even if you’ll rarely need it. One detail that wasn’t explained in in the introduction to this example is the `get_capabilities()` method. This does a manual check to see whether the server has any handlers registered with it for a capability, like supporting prompts, resources, or tools.

If those handlers are found, an instance of a class representing that capability (e.g., `PromptsCapability`) is created and passed to a `ServerCapabilities` object, which is included in the `InitializationOptions` object. The `NotificationOptions` object passed into `get_capabilities()` is used to determine which capabilities support notifications. In legacy connections that utilize a handshake, the `Initialization​Op⁠tions` object is used to negotiate capability coverage between the client and server.

In modern connections, servers have to respond to a client-initiated `server/​dis⁠cover` request message, which returns the capabilities and other server metadata that are declared in the `Server` constructor (see Example 5-4). The SDK handles answering that for you and still uses the `initialization_options` parameter for that, making it easy to support both connection types.

To support tool use, you will need to implement a handler for the `tools/list` and `tool/call` requests. This will also be the case for prompts and resources. As you will see later in this chapter, this process is more involved than it is with `MCPServer`, which infers your tool list from the declared tool functions. To handle the list tools request, you will write a function that returns a list of `Tool` objects. Each `Tool` instance has a `name`, `description`, and `inputSchema`, along with an optional `outputSchema`.

The `inputSchema` must be in the form of a JSON object, which means it needs `type`, `properties`, and `required` keys. The `properties` key points to a dictionary where the keys are the tool function’s arguments, and the values are a dictionary that holds the argument’s type and description. The `required` key points to a list of the required arguments. In Example 5-4, this is implemented as `list_tools()`. The tool is implemented in `add()`, and made into a handler by passing it into the `on_tool_call` parameter of the `Server` constructor, while `list_tools()` is passed to `on_list_tools`.

Every low-level handler receives `ctx` and `params`, where `ctx` is a `ServerRequest​Con⁠text` object that holds request metadata, and `params` holds a typed `params` object specific to the type of handler. For a tool-call handler, the `params` object is a `CallToolRequestParams` that has the requested tool’s name and a dictionary of its arguments (`params.arguments`), which can be `None` if the handler doesn’t take arguments.

To ensure that the correct tool is being called, you can check the content of `params.name` to ensure that it is what you expect it to be, and to use the arguments you defined in the `inputSchema`, you can address them as keys in `params.arguments`. This gives you all the ingredients you need to implement a tool’s logic, and if it returns something, it has to be returned as a `CallToolResult`. This requires your handler to set up the result object, something that is done for you in the `MCPServer` API.

In Example 5-4, you will see the `list_tools()` function and a tool function `add()` implemented in a low-level server.

##### Example 5-4. Listing tools and making them available via a low-level MCP server

```
import mcp.server.stdio
from mcp.server import NotificationOptions, Server, ServerRequestContext
from mcp_types import (
    CallToolRequestParams,
    CallToolResult,
    ListToolsResult,
    PaginatedRequestParams,
    TextContent,
    Tool,
)
...
async def list_tools(
    ctx: ServerRequestContext, params: PaginatedRequestParams | None
) -> ListToolsResult:
    """List all tools available on the server."""
    return ListToolsResult(
        tools=[
            Tool(
                name="add",
                description="Add two numbers together.",
                input_schema={
                    "type": "object",
                    "properties": {
                        "a": {
                            "type": "number",
                            "description": "The first number to add",
                        },
                        "b": {
                            "type": "number",
                            "description": "The second number to add",
                        },
                    },
                    "required": ["a", "b"],
                },
            )
        ]
    )

async def add(
    ctx: ServerRequestContext, params: CallToolRequestParams
) -> CallToolResult:
    """Add two numbers together."""
    if params.name != "add":
        raise ValueError(f"Unknown tool: {params.name}")
    args = params.arguments or {}
    result = args["a"] + args["b"]
    return CallToolResult(
        content=[
            TextContent(type="text", text=f"{args['a']} + {args['b']} = {result}")
        ]
    )

# Create a server instance, registering the handlers
server = Server(
    "low-level-server",
    version="0.1.0",
    on_list_tools=list_tools,
    on_call_tool=add,
)
```

This is a simple example, but it illustrates the basic process of implementing a function that lists a primitive (such as tools) and a tool’s logic as well. In addition, you can provide a structured output schema for the tool, which will ensure that the tool’s output is provided in a particular structured format to the MCP client and thus its host application.

To handle multiple tool handlers in the low-level server API, you still pass only a single tool-call handler to the constructor, but this becomes a router rather than a specific tool itself. The handler can then check the `params` object and call the correct specific tool handler, as in Example 5-5.

##### Example 5-5. A tool-call router that passes a tool call to the appropriate handler

```
async def call_tool(
    ctx: ServerRequestContext, params: CallToolRequestParams
) -> CallToolResult:
    args = params.arguments or {}
    if params.name == "search_books": 
        text = ...
    elif params.name == "add_book":
        text = ...
    else:
        raise ValueError(f"Unknown tool: {params.name}") 
    return CallToolResult(content=[TextContent(type="text", text=text)])

server = Server("Bookshop", on_list_tools=list_tools, on_call_tool=call_tool) 
```

![1](assets/1.png)  
Check `params.name` for the names of your tool handlers.

![2](assets/2.png)  
Raise a `ValueError` if the tool handler doesn’t exist on your server.

![3](assets/3.png)  
Instantiate the server and pass your `call_tool` function as a handler to `on_call_tool`.

The output schema allows your tools to validate their output before sending them to the client. The schema also enables your tools to either return structured data only or a tuple of structured data and human-readable content blocks, as opposed to sending only content blocks as in Example 5-4. In the `MCPServer` implementation, this happens automatically and is generated from the tool’s return type annotation, which is why that form is generally preferred. Example 5-6 shows what changes would be necessary to return structured data from an existing tool via the low-level API.

##### Example 5-6. Returning structured data from a tool with a structured output schema

```
import json
...
async def list_tools(
    ctx: ServerRequestContext, params: PaginatedRequestParams | None
) -> ListToolsResult:
    """List all tools available on the server."""
    return ListToolsResult(
        tools=[
            Tool(
                name="add",
                description="Add two numbers together.",
                input_schema={
                    "type": "object",
                    "properties": {
                        "a": {
                            "type": "number",
                            "description": "The first number to add",
                        },
                        "b": {
                            "type": "number",
                            "description": "The second number to add",
                        },
                    },
                    "required": ["a", "b"],
                },
                output_schema={
                    "type": "object",
                    "properties": {
                        "augend": {
                            "type": "number",
                            "description": "The first number to add",
                        },
                        "addend": {
                            "type": "number",
                            "description": "The second number to add",
                        },
                        "sum": {
                            "type": "number",
                            "description": "The result of the addition",
                        },
                    },
                    "required": ["augend", "addend", "sum"],
                },
            )
        ]
    )

async def add(
    ctx: ServerRequestContext, params: CallToolRequestParams
) -> CallToolResult:
    """Add two numbers together."""
    if params.name != "add":
        raise ValueError(f"Unknown tool: {params.name}")
    args = params.arguments or {}
    result = {
        "augend": args["a"],
        "addend": args["b"],
        "sum": args["a"] + args["b"],
    }
    return CallToolResult(
        content=[TextContent(type="text", text=json.dumps(result))],
        structured_content=result,
    )
```

Using the output schema in the low-level API takes two steps. First, you have to declare the schema in the proper tool definition in the `list_tools()` handler. Second, you have to return the structured data from the tool itself. The output schema is a standard [JSON Schema](https://oreil.ly/tuII-) whose root must be an object. Its definition takes the same JSON Schema structure as the input schema: a Python dictionary that is structured like a JSON object with a `type` key that has the value `"object"`, and another object under the key `properties` that holds the expected components of the tool’s output (this is the output schema itself). An optional `required` field holds a list of required properties. If you don’t set any to be required, any output will be valid.

Then, in the tool itself, you have to ensure that you return a dictionary with the same keys as `properties` in the output schema. The low-level server sends your result to the client just as you return it, along with the output schema, so that the client can handle validation (via the SDK) and raise errors to the client if the returned structure doesn’t match the schema.

Try changing the name of one of the fields in `add()`’s result and running your server and tool in MCP Inspector. What happens?

The low-level server takes a lot of extra work just to support a simple example like this. However, benefits include increased control of the way your server works and interacts with the outside world: you are responsible for the protocol responses themselves, which enables paginated or per-client tool lists, and you can register handlers for methods the high-level API doesn’t expose.

One other helpful feature is the lifespan API. While it’s not exclusive to the low-level server API (`MCPServer` accepts the same lifespan function, which you’ll see in Chapter 6), the low-level handler context object shows you most directly how the resources managed by the handler context reach your code.

To do this, you set up an async function that is decorated with the `@asyncontextmanager` decorator, itself provided by the Python standard library’s `contextlib` module. This should take an argument of type `Server` and yield an `AsyncIterator` object. In the function, you do any setup in the main body; in a `try` block, yield whatever objects you want to provide via the context object as a dictionary; and in the `finally` block, you can do any necessary teardown. Then, you have to pass this function to the `Server` constructor via the `lifespan` argument.

You can also provide these resources to your server’s tools, prompts, and resources via a context object. Every handler in the low-level server API receives a `Server​Re⁠quest​Context` object as its first argument. This argument has a `lifespan_context` attribute to hold the dictionary that the `lifespan` context manager yields, which is shown in the `lifespan()` function in Example 5-7.

##### Example 5-7. Using the low-level API to manage the server’s lifespan

```
import asyncio
import sys
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from datetime import datetime

...

@asynccontextmanager
async def lifespan(server: Server) -> AsyncGenerator[dict[str, list[str]]]:
    logs = []
    logs.append(f"{datetime.now()}: Server started")
    print(logs[-1], file=sys.stderr)
    try:
        logs.append(f"{datetime.now()}: logs yielded")
        yield {"logs": logs} 
    finally:
        logs.append(f"{datetime.now()}: Server stopped, printing all logs")
        print(logs, file=sys.stderr)

async def list_tools(
    ctx: ServerRequestContext, params: PaginatedRequestParams | None
) -> ListToolsResult:
    """List all tools available on the server."""
    logs = ctx.lifespan_context["logs"] 
    print(logs[-1], file=sys.stderr)
    logs.append(f"{datetime.now()}: list_tools called") 
    print(logs[-1], file=sys.stderr)

    # Tool definitions unchanged from the previous example
    return ListToolsResult(tools=[...])


async def add(
    ctx: ServerRequestContext, params: CallToolRequestParams
) -> CallToolResult:
    """Add two numbers together."""
    ...
    logs = ctx.lifespan_context["logs"]
    logs.append(f"{datetime.now()}: add called")
    print(logs[-1], file=sys.stderr)
    ...

# Create a server instance with the lifespan and handlers
server = Server(
    "low-level-server",
    version="0.1.0",
    lifespan=lifespan,
    on_list_tools=list_tools,
    on_call_tool=add,
)

async def run():
    print("Running low-level server", file=sys.stderr)
    ...
```

![1](assets/1.png)  
Have `lifespan()` yield a dictionary with a single `"logs"` entry.

![2](assets/2.png)  
Get the logs out of the ctx.`lifespan_context` dictionary.

![3](assets/3.png)  
Add the latest entry to the logs.

Here, we’ve added a rudimentary logging capability to the server. We define the function `lifespan()`, decorating it with `@asynccontextmanager` to allow it to be used as a context manager, then create a list within the `lifespan()` function to hold the logs. Because the main body of the function is called during server startup, we add a log message indicating that the server has been started. In the `try` block after that, we add another log message indicating that the logs were yielded, and yield the logs within a dictionary. Note that the `lifespan()` function is called only during server startup, and the `logs` list is yielded only once. Any retrievals are of the yielded dictionary, so any updates to the list need to happen directly to it.

The `finally` block is used during server shutdown. Then, to the server initialization function, we add the `lifespan` parameter that takes the `lifespan()` function we defined. We can then directly read the context object, as it is a parameter to all our functions. To access the logs list from the context object, for instance, you’d read `cts.lifespan_context['logs']` and update it directly. Then we print the most recent entry to `stderr`. We are printing to `stderr` since, if you are using MCP Inspector to debug your servers, you can see these printed messages in the notifications pane.

## Why MCPServer?

While the high level of control given by the low-level API is undoubtedly cool, it has limited applicability, making it hard to justify trading away `MCPServer`’s simplicity. That is why, in this book, we focus on building servers with `MCPServer` rather than the low-level API. But beyond (and because of) `MCPServer`’s marriage of power and simplicity, it has quickly become the default way to build MCP servers with the Python SDK. Because of its ubiquity, all the rest of the text and examples in this chapter focus on the `MCPServer` API.

# Using Server Primitives: Tools, Prompts, and Resources

When you develop an MCP server, the majority of your focus will likely be on implementing the primitives that your server will support. The MCP primitives are the main building blocks that an MCP server provides to connected client applications. These primitives are *tools*, which are functions that the application can choose to call; *prompts*, which you can provide to the application to better guide how it interacts with what the server provides; and *resources*, which are data that is provided by the server to the application. In this section, you will learn to serve each of these primitives from an example MCP server. In Chapter 3, you used a server to run with the client examples, and now you will see how that server was put together.

First things first, though: how do you create and start an MCP server? In Example 5-8, you will see a server that does nothing but run and allow connections to be made to it.

##### Example 5-8. A minimal stdio MCP server

```
from mcp.server.mcpserver import MCPServer

# Initialize MCP server
mcp = MCPServer("minimal-stdio-server")

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run()
```

This is just what you saw in “Why MCPServer?”. We create an instance of `MCPServer` with the name `minimal-stdio-server` and run it with `mcp.run()` when the script is run directly. You can run this with `uv run server.py` or `uv run mcp dev server.py`, which will run MCP Inspector, and it’ll start and do nothing. Going forward, all the examples will be able to be run this way, and it is highly recommended to use MCP Inspector so that you can easily interact with the server in the examples.

<aside data-type="sidebar" epub:type="sidebar">

# Command-Line Flags for Running MCP Inspector

When using MCP Inspector, you can use command-line flags to install additional dependencies or mount local code so that you can see your changes in real time in the Inspector UI. For example, to give your server access to the Pydantic library without installing it to your local development environment, you can run the following command:

```
uv run mcp dev server.py --with pydantic
```

Note that `--with` comes at the end. This is because we are using it as an option for the `mcp` command, not the `uv` command that has the same option.

And to mount local code so that you can make edits without restarting the server, you can run the following from the server’s directory:

```
uv run mcp dev server.py --with-editable .
```

</aside>

If you want your server to support Streamable HTTP, you can do so by passing the the appropriate transport string (`'streamable-http'`) to the `run()` method. You can make this method configurable in any number of ways, if needed. For instance, you can specify the `host` URL, the `port`, and `stateless_http`, among others. The latter is interesting because the current spec supports only stateless connections, so the `stateless_http` parameter defines how your server interacts with legacy clients: stateless only (supported by clients adhering to all versions of the MCP spec) or via the old stateful handshake process with a long-running `GET` stream for streaming and long-running events, and `POST` requests for everything else:

```
if __name__ == "__main__":
    # Initialize and run the server
    mcp.run("streamable-http")
```

And this is all it takes to build a running MCP server. Of course, these examples don’t do anything besides just run, and in the next section we will change that by implementing a tool that can be called by an MCP client.

## Serving Tools

> *MCP is like The Matrix; you just jack in a server and all of a sudden you know kung fu!*
>
> Christopher Bailey, <cite>host of the *Real Python* podcast</cite>

Tools are the backbone of the MCP ecosystem. They are what truly augments the behavior and abilities of an LLM by providing it with access to just about anything that you can code, instantly giving it the ability to do anything that you can imagine. But what exactly is a tool?

In the Python SDK, a tool is merely a Python function that is decorated with the `@mcp.tool()` decorator. This allows `MCPServer` to automatically send the tool’s name and description to the client when it requests the list of tools from the server, which it would typically pass to the host application’s language model. With `MCPServer`, the tool’s input and output schemas are automatically inferred from the tool’s function signature and any type annotations that you provide, while the tool description is inferred from the docstring of the tool function.

### Designing tools

Before getting to examples, it’s important to understand how to design a tool for effective use by the LLM. We already talked about the importance of using the `MCPServer` API so that the tool name, parameters, and description can all be detected by `MCPServer` to be put in the appropriate parts of the data model. But not only do tools need to be detected by `MCPServer`; they need to be understood by the LLM.

This means that tools should have distinct names that relate to the actions they perform, descriptive but not overly verbose descriptions, and well-defined inputs and outputs. You should also strongly consider keeping your tools [within appropriate namespaces](https://oreil.ly/uEKOF).

With MCP, a namespace is typically displayed as an underscore-separated prefix to the tool’s name. A namespace can be especially handy if you are developing multiple similar tools with one key difference (such as a third-party API provider) between them. But even if you’re not, namespacing can help your users because a purpose-defined agent (as opposed to a general-purpose one) will likely use several somewhat similar tools and give the application’s model additional differentiators that will only help its tool-choice accuracy.

###### Tip

In the MCP spec, list and read results may carry cache hints, like `ttlMs`, which tells clients how long they can reuse the results before rerequesting them, and `cacheScope`, which determines whether shared caches may store the data. The default values in the SDK are “immediately stale, don’t share.” If your tool list is generally stable, you can reduce client polling by passing `cache_hints={"tools/list": CacheHint(ttl_ms=60_000, scope="public")}` to the `MCPServer` constructor. Relatedly, the spec encourages returning the tools list in a deterministic order so that you can enable client and LLM prompt caching hits. In most cases, you won’t manually return your list of tools, prompts, or resources, but in case you do, it’s worth implementing your list handlers in this way.

Anthropic also recommends highly detailed tool descriptions, and analogizes crafting tool descriptions to explaining how some code works to a new hire. You need to think deeply about the context that you hold implicitly about that code and then make it explicit to the new hire. It is the same for an LLM, and so you need to balance token efficiency with clarity and context that enables optimal tool-choice performance. In fact, you can also directly ask an LLM about the description, and ask it where it’s too vague or too precise or otherwise confusing. LLMs are great reviewers.

With your tool code well-documented, you should shift your focus to what the tool is doing. LLMs work best with tools when they are end-to-end actions rather than granular, composable, individual actions common to REST APIs. This is because, as mentioned in “Antipattern Alert: Creating MCP Servers from REST APIs”, the client application will need to call several tools to accomplish a single action, which can compound error rates and token costs, and blow up your context window. You can certainly break your tool code into private functions and compose them within your server code for better testability and reusability; just be careful not to expose those building blocks as tools.

In traditional software development, many product management strategies include creating *user stories*. These are short descriptions of a feature or action that a user might want to use or perform, written from the perspective of the user. For example, a common format is “As a \[user type\], I want to do \[action\] so that I can \[goal\].” This allows developers and product managers to take the user’s perspective and design features that address a real need. MCP server development is different, as you are building tools for an agent to use, so it could be useful (as suggested by [Lowin](https://oreil.ly/qbe-W), noted previously) to write *agent stories* that describe the actions an agent might want to take, written from the agent’s perspective.

Beyond how you write individual tools, keep in mind that LLMs generally have soft limits on the number of tools they can handle choosing from before their tool-choice accuracy drops off. So while MCP client developers have options for handling an overload of tools, as a server developer you should aim to keep the tools you expose to a reasonable number (modern LLMs see tool-choice performance start dropping with just 12–20 tools active, depending on the size of the definitions, but expect this to change over time). Your users will likely use other servers as well, and they will appreciate having a few well-defined tools that they can reliably call in their applications.

###### Note

Client developers have more options than end users do to deal with too many available tools: client developers can filter the tool list they receive (at a cost of reduced flexibility), develop [multiagent systems](https://oreil.ly/cL_h0) with specialized subagents, use an MCP gateway, or have the model only receive a schema and write code against it on the fly. Some of these techniques are discussed in Chapter 9. Be sure to keep all your potential users in mind:

- Application and client developers using a known set of servers

- Client developers building generic MCP server support into their applications

- End users who will add your server to applications they use but are unable to modify it

As mentioned, the `MCPServer` API automatically infers input and output schemas from the tool’s function signature. A consequence is that for many output types, MCP tools return validated structured output by default, which ensures that the tool output has a consistent shape and is easier to work with. These output types are as follows:

- Pydantic models

- Python TypedDicts

- Dataclasses

- Classes with type hints

- Dictionaries with string keys and JSON-serializable values

- Python primitive types, which get wrapped in a dictionary with a `result` key

- Python generic types, which get wrapped in a dictionary with a `result` key

While this covers nearly every kind of output you can return in Python, you can find the most up-to-date list in the [Python SDK’s *README*](https://oreil.ly/LcAzp). In addition to the structured output types, the `MCPServer` package provides `Image` and `Audio` types that you can use as tool outputs, which automatically construct and return native `ImageContent` and `AudioContent` response blocks to the client, without you or the client developer having to do any additional work. Example 5-9 shows tools that return a Pydantic model and an image.

##### Example 5-9. Tools that return a Pydantic model and an image

```
from io import BytesIO

from mcp.server.mcpserver import Image, MCPServer
from PIL import Image as PILImage
from PIL import ImageDraw
from pydantic import BaseModel

# Initialize MCP server
mcp = MCPServer("structured-output-server")


class ReportCard(BaseModel): 
    name: str
    grades: list[tuple[str, int]]  # class name and grade


@mcp.tool()
async def generate_report_card(
    name: str, grades: list[tuple[str, int]]
) -> ReportCard: 
    """
    Generate a report card for a student.

    Args:
        name: The name of the student
        grades: A list of tuples containing the class name and grade
    """
    return ReportCard(name=name, grades=grades)


@mcp.tool()
async def generate_report_card_image(report_card: ReportCard) -> Image:
    """
    Generate a report card image for a student.

    Args:
        report_card: The report card to generate an image for
    """
    image = PILImage.new("RGB", (400, 200), color=(255, 255, 255)) 
    draw = ImageDraw.Draw(image)
    draw.text((100, 100), report_card.name, fill=(0, 0, 0))
    buffer = BytesIO()
    image.save(buffer, format="PNG") 
    return Image(data=buffer.getvalue(), format="png") 


if __name__ == "__main__":
    # Initialize and run the server
    mcp.run()
```

![1](assets/1.png)  
A Pydantic model defines our structured output. The SDK’s plumbing converts it to the required wire format.

![2](assets/2.png)  
The `ReportCard` type hint tells the SDK to expect structured output.

![3](assets/3.png)  
Create a new image via Pillow; the next line draws content to it.

![4](assets/4.png)  
Save the image to the `BytesIO` buffer.

![5](assets/5.png)  
Return an `Image` object derived from the data in the buffer.

Here, we have a Pydantic model called `ReportCard` that represents a student’s report card and includes their name and a list of class-grade tuples. This will define the structured output format for the tool and function `generate_report_card()`. Next is the implementation of the `generate_report_card()` tool, which takes the input data and returns it in the structured `ReportCard` model format.

The other tool, `generate_report_card_image()` demonstrates how the `MCPServer` `Image` class works: you import the `Image` class from `MCPServer` and return an image object constructed from that class. In this example, we use Pillow to open an image, draw to it, then add the student’s name to it. We have to return an `MCPServer.Image` object, so we open a `BytesIO` buffer and directly save the PNG to it, then pass `buffer.getvalue()` to the `Image` constructor. You don’t have to use Pillow to manipulate your image, but you do have to be able to convert it to a bytes object.

Server developers do have important security responsibilities when it comes to tools, however. Because your tools can be executed on a user’s machine, on an application’s server or internal network, or on a server you control, you need to control the inputs they take, what they output, and who exactly can access them. This means validating all inputs to your tools (both for type and content), sanitizing any outputs that could be sensitive, implementing access controls where necessary (such as providing authenticated access to a third-party service), and rate limiting tool calls.

All these actions guard against abuse of your tools and safeguard sensitive data that your tools could access, and are highly dependent on what your tools actually do. Building effective safeguards also requires understanding how tools are used within the protocol, and the order of operations for model-client-server interactions when tools are provided and potentially used.

### Understanding how tools are used

Generally, tools are used by the model when and how it decides to call them. This is a necessary component of agency as defined by Anthropic and discussed in Chapter 1. Tools aren’t limited to this interaction model, however: application developers are free to implement any interaction model that works for their application, such as an agentic workflow that calls tools in a more tightly controlled manner or a hybrid model with the LLM choosing some tools to use and the application handling other parts of the workflow. This choice, along with following the MCP specification’s guidelines on interacting with tools, is largely up to the application developer, while the server developer’s responsibilities lie in providing tool lists, the tools themselves, and depending on the deployment strategy, the execution environment for the tools.

When an application connects to a server via a client, the client will first send a list-tools request to the server. In the Python SDK, this calls the server’s `list_tools()` function, which is automatically implemented by the `MCPServer` API or manually implemented when using the low-level API. This will return a list of tools to the client, which is sent with every following request to the model when the model is acting as an agent.

The model will then select which tool to use, if any, and if a tool is selected, the client will send a tool-call request to the server. In the Python SDK, this will call either the server’s `call_tool()` function or the `MCPServer` API’s `tool()` function, which decorates tool calls and allows the request to invoke the appropriate tool function with the appropriate arguments.

You also can pass optional parameters to the `tool()` decorator itself. For example, `name` overrides the tool function’s name, `title` gives a human-readable name to the tool, `description` overrides the tool function’s docstring, and `annotations` takes a `ToolAnnotations` object with various hint properties to better describe the tool. In addition, `structured_output` always creates a tool with structured output if set to `True`, never does if set to `False`, and if not set at all, it will try to infer the output type from the function’s return type annotation.

If the tool was created in the `MCPServer` API, then `MCPServer` will validate the tool out of the box. This doesn’t happen for handlers in the low-level API; you’d have to do any validation yourself. Regardless of the source, clients will validate the results they get from your tool against the advertised output schema if it has one.

The result is passed to the client, which will then send it to the model to continue its own agent loop. In addition, the server is able to send `list_changed` notifications to the client anytime the list of available tools changes. The Python SDK provides two ways to do this: first, you need to inject the context object (which you’ll learn more about in Chapter 6) into your handler’s signature as a parameter (conventionally named `ctx`). This will be accessible only with a request, so your tool handlers, for example, will be able to access it whenever they’re called. The context object has four notification functions you can use:

- `ctx.notify_tools_changed()`

- `ctx.notify_prompts_changed()`

- `ctx.notify_resources_changed()`

- `ctx.notify_resource_updated()`, which takes a string URI matching a resource you’re serving

If a modern client is listening via `listen()`, the server’s `SubscriptionBus` will receive the event from one of the preceding functions and fan it out to the appropriate `subscriptions/listen` streams. For legacy clients, you can use `ctx.​ses⁠sion.​send_resource_updated(uri)`, which will send a notification to the connected client to handle. Figure 5-3 illustrates the communication flow between the model, client, and server for tool use.

![Diagram illustrating the communication flow and lifecycle of tool use between the model, client, and server, highlighting the processes of connecting, tool list updates, and tool execution.](assets/aiam_0503.png)

###### Figure 5-3. The lifecycle of tool use, including when the tool list changes. Note that the tool-use lifecycle is the same regardless of transport

To tie all this together, Example 5-10 implements a namespaced tool that returns structured output via a Pydantic model and sets a more human-readable name for the tool. The code also creates a simpler tool that returns unstructured output, forcing the server to always return unstructured output and adding a read-only hint to the tool’s annotations.

##### Example 5-10. A full tool implementation using the features afforded by the `MCPServer` API, showing the models and helper function to support the tools only

```
from random import randint

from mcp.server.mcpserver import MCPServer
from mcp_types import ToolAnnotations
from pydantic import BaseModel

# Initialize MCP server
mcp = MCPServer("full-tool-server")

class Course(BaseModel):
    title: str
    grade: int
    instructor: str
    credits: int

class ReportCard(BaseModel):
    name: str
    grades: list[Course]
    weighted_gpa: float | None = None
    unweighted_gpa: float | None = None

def _generate_courses() -> list[Course]:
    return [
        Course(
            title="Math",
            grade=randint(0, 100),
            instructor="Mr. Smith",
            credits=randint(1, 4),
        ),
        Course(
            title="Science",
            grade=randint(0, 100),
            instructor="Mrs. Johnson",
            credits=randint(1, 4),
        ),
        Course(
            title="History",
            grade=randint(0, 100),
            instructor="Mr. Brown",
            credits=randint(1, 4),
        ),
    ]
```

This sets up two Pydantic models: `Course` and `ReportCard`. These will serve as the optional input and output types for the tools to be implemented, as well as their structured output schemas. Then, to make it easier for us to test out the server, we have `_generate_courses()` to randomly generate a list of courses so we have ready-built data to run our tools against.

Example 5-11 introduces two tools: one to generate a graded report card, and another to just calculate a GPA. This one takes advantage of some of the `mcp.tool()` decorator’s parameters: forcing a name different from the function name with `title`, using `annotations` to hint to clients that it’s read-only, and ensuring that we don’t return structured output by setting `structured_output` to `False`.

##### Example 5-11. The rest of the server, showcasing the two tools we’ve built

```
...
@mcp.tool(title="Generate Report Card")
def grader_generate_report_card(
    name: str, courses: list[Course] | None = None
) -> ReportCard:
    """
    Generates a full report card for a student and a list of courses.
    Can leave out the list of courses to use a randomly generated list.

    Args:
        name: The name of the student
        courses: An optional list of Course objects to add to the report card
    """
    if not courses:
        courses = _generate_courses()

    weighted_gpa = grader_calculate_gpa(courses)
    unweighted_gpa = grader_calculate_gpa(courses, weighted=False)
    return ReportCard(
        name=name,
        grades=courses,
        weighted_gpa=weighted_gpa,
        unweighted_gpa=unweighted_gpa,
    )

@mcp.tool(
    title="Calculate GPA",
    annotations=ToolAnnotations(read_only_hint=True),
    structured_output=False,
)
def grader_calculate_gpa(courses: list[Course], weighted: bool = True) -> float:
    """
    Calculate the GPA for a list of courses. Calculates the weighted
    GPA by default, but can optionally calculate the unweighted GPA.

    Args:
        courses: A list of courses
        weighted: Whether to use weighted GPA
    """
    if weighted:
        return sum(course.grade * course.credits for course in courses) / sum(
            course.credits for course in courses
        )
    return sum(course.grade for course in courses) / len(courses)

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run()
```

The first tool here, `grader_generate_report_card()`, is a namespaced tool with the human-readable name Generate Report Card and a detailed description. If courses aren’t provided, the tool function will generate a list of them to add to the report card. The namespace is simply `grader`, the common prefix that both tools share.

The report-card generator tool will calculate the weighted and unweighted GPAs for the student, using the `grader_calculate_gpa()` tool as a regular Python function, and then return the structured `ReportCard` object. Notice that this tool is set up to do a complete action rather than rely on multiple separate tool calls from the application to compose the final result piece by piece.

The second tool, `grader_calculate_gpa()`, is a simpler tool that uses a human-readable title, has a read-only tool annotation, and forces structured output to be `False`. This tool takes a list of `Class` objects and a Boolean flag to determine whether to calculate the weighted or unweighted GPA, makes the calculation, and returns a simple float result.

The next primitive that we will cover is the prompt. Your server can serve prompts to the client application, and it can choose to use them. This allows you to distribute your own well-tested prompts to your users, which can improve tool-choice performance for them.

### Handling tool errors

Handling tool errors from v2 of the Python SDK has been drastically simplified: just raise the appropriate error when it happens. But how do you know which error is appropriate? When should you use plain Python exceptions versus special MCP ones? Should you make your own? The answer hinges on one decision point (originally posed by the SDK’s [error-handling documentation](https://oreil.ly/gGT4U)): could a smarter model have avoided this? A different framing of this question might provide a more informative answer: given more information, could the current model fix this error?

If so, you raise a normal Python exception with the an informational error message. This is what you’ll most likely reach for, generally. The error message should be written with both humans and LLMs in mind: humans to diagnose the problem (with their application or model), and the model so it can retry if necessary. Behind the scenes, the SDK will construct a `CallToolResult` object with `is_error` set to `True` and any error message in the `content` field.

If the error is not something the model can recover from, like a completely invalid request (maybe the capability being requested doesn’t exist on one end, or the request is otherwise malformed), then you’ll want to raise an instance of `MCPError` with a `code` (these are constants exported from `mcp_types` and include `INVALID_PARAMS`, `INTERNAL_ERROR`, and others), a descriptive `message`, and optionally any pertinent `data`. The tool handler doesn’t catch these; instead they surface as a JSON-RPC error that is sent directly to the client as is to handle.

Example 5-12 shows an unrecoverable error raised as an `MCPError` alongside a recoverable error raised as a `ValueError`. Both have descriptive messages to help the model respond appropriately.

##### Example 5-12. A tool demonstrating both error paths: a protocol error and a model-visible tool error

```
from mcp import MCPError
from mcp.server.mcpserver import MCPServer
from mcp_types import INVALID_REQUEST

# Initialize MCP server
mcp = MCPServer("error-handling-server")

GRADES_POSTED = True
GRADEBOOK = {"Ada Lovelace": 98, "Alan Turing": 94, "Grace Hopper": 97}

@mcp.tool()
def grader_get_grade(student: str) -> int:
    """
    Look up a student's posted grade.

    Args:
        student: The full name of the student
    """
    if not GRADES_POSTED:
        raise MCPError( 
            INVALID_REQUEST,
            "Grades have not been posted yet. No results are available.",
        )
    if student not in GRADEBOOK:
        raise ValueError(f"No student named {student!r} in the gradebook.") 
    return GRADEBOOK[student]

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
The calling model can’t do anything about the grades being posted, even if it was smarter or had more information. The request is invalid, so we raise an `MCPError`.

![2](assets/2.png)  
A misspelled or hallucinated name is an error that the model can recover from or that a smarter model could handle correctly, so we raise a `ValueError` notifying the caller that the student doesn’t exist.

## Serving Prompts

If you’ve worked with LLMs for any length of time, you’re at least somewhat familiar with prompts. Prompts are the instructions that the LLM uses to generate its response and typically take the form of strings that are sent to the LLM to guide its response. Most popular models have a system prompt and a user prompt.

The *system prompt* is persistent and guides the responses of the LLMs throughout the conversation, and you can typically either add to the default system prompt or completely replace it with a custom one. If you want to change the personality of the model, tell it how to use tools, give the model rules to follow, or provide additional context, you can do so by adding to or replacing the system prompt.

The *user prompt* is usually generated by the user and is a direct query to the model, such as a simple question or a request to do a specific set of actions. It is not persistent, and is sent to the model only when the user submits their query. In addition, the *assistant prompt* takes the `role` of `"assistant"` and represents conversation turns by the LLM.

###### Tip

System prompts are persistent, which means that they are sent to the model with every single user prompt and incur an input token cost. In designing system prompts, just as with user prompts, you should be mindful of the prompt’s token efficiency and cost.

In Python MCP servers, prompts are represented by functions that return either a string, a `UserMessage`, an `AssistantMessage`, or a list of one or both message objects representing a partial conversation. These prompts are decorated with the `@mcp.prompt()` decorator. This probably sounds familiar: from the server’s perspective, prompts are essentially tools that have a restricted set of object types they can return and whose results are handled in a special way by the application.

The structure of prompt functions is such that their parameters are typically used to inject user-provided data from the application into the prompt. However, the parameters can be used for anything that makes sense to include in your prompt function, like numbers that need to be computed together in order to inject the correct value into the prompt. With MCP, application users or applications themselves that are using your server can decide how to use the prompts that you provide, so you may find your prompts being used in unexpected ways.

### Designing prompts

Remember prompt engineering? While the many pronouncements that it would be an entirely new discipline and profession were a bit premature, prompt engineering is still a valuable skill to have when working with LLMs. It almost goes without saying, then, that if you’re designing prompts to be distributed by your MCP server, you should have a solid grasp of prompt engineering. [*Prompt Engineering for Generative AI*](https://learning.oreilly.com/library/view/prompt-engineering-for/9781098153427/) by James Phoenix and Mike Taylor (O’Reilly, 2024) defines these Five Principles of Prompting:

1.  Give direction.

2.  Specify format.

3.  Provide examples.

4.  Evaluate quality.

5.  Divide labor.

The first principle, *give direction*, is the most basic and most fundamental principle of prompt engineering. Your prompts should always give clear direction to the LLM, both to guide the task (what you’re prompting it to do) and to guide the format (how you’re prompting it to respond). The prompts that you provide for your MCP server should effectively do *something*, which you can accomplish by providing clear, simple, and concise instructions, and by listing specific guidelines or rules that the LLM should follow in its response. Your prompt also should do things like provide a persona or examples to augment both the content and the sound of the LLM’s response.

The next principle is to *specify format*. This typically refers to a structured output format, such as YAML or JSON, but can also refer to a more general layout of the response. Depending on the goal of your prompt, this may or may not be appropriate or necessary. For example, if you are providing prompts that serve only to accurately call your server’s tools, the output format doesn’t matter so much. But if you want your prompt to respond with a properly formatted YAML document, you can directly specify your desired output format in the prompt, provide a partial or full example of the desired output in the prompt, or, more likely with MCP, create a YAML conversion tool (that last option was already covered in depth in “Serving Tools”).

Given these techniques that we can use to specify formats in our prompts, it’s unsurprising that the third principle is to *provide examples*. Like people, LLMs work best when they have a few examples to work from. This is called *few-shot learning*, a powerful technique for improving the accuracy and performance of LLMs. We have a trade-off to consider here, however: *anchoring*. Examples teach more than just the task; they also can teach length, tone, structure, and other metadetails about the examples. The model can anchor to those details as well, narrowing the output variety of the model toward a distribution modeling of the examples.

Sometimes this is desirable, but other times it’s not. You will have to consider what you really want out of your prompt and evaluate its performance with different example sets across many runs. Doing so is covered in Chapter 7, but tools you can start looking at now are [PromptBench](https://github.com/microsoft/promptbench) and [Promptfoo](https://promptfoo.dev).

This is the fourth principle: *evaluate quality*. You should always evaluate the quality of your prompt by running it against a variety of models, especially since you’ll be distributing your prompts to users who can use it with any model, thanks to the magic of MCP. You can use the tools mentioned previously, or do simple A/B testing with two prompts, using a model’s API.

The final principle is to *divide labor*. If you start noticing your prompt growing and attempting to do more, it may be time to split it into separate prompts. You can always set up deterministic prompt workflows, or run all the prompts through your server’s own LLM to choose one that would best fit a user’s query (this would have to come to your server via a tool), bypassing the typical user interaction model of MCP prompts. Other general rules of thumb for prompt design are to avoid saying what not to do (this can confuse the models), use precise descriptions such as “2 paragraphs of 3–5 sentences” instead of “fairly long,” for example, and use separators to separate the context and instruction portions of your prompt.

###### Tip

Prompt engineering is a complex and nuanced topic, worthy of its own books, courses, and other educational materials. While this section covers the basics, you should also check out [*Prompt Engineering for Generative AI*](https://learning.oreilly.com/library/view/prompt-engineering-for/9781098153427/), noted previously, and [*Prompt Engineering for LLMs*](https://learning.oreilly.com/library/view/prompt-engineering-for/9781098156145/) by John Berryman and Albert Ziegler (O’Reilly, 2024) to become a prompt engineering expert.

As mentioned at the beginning of this section, prompts are typically split into system prompts and user prompts. In the major models (such as those from OpenAI and Anthropic), these are represented as messages with roles, `system` and `user`, respectively. System messages or system prompts specify the manner in which the model should respond to user messages or prompts, and can involve things like taking on a persona (“you are a helpful assistant”) or providing guidelines or rules for the model to follow (“always respond in a friendly and helpful manner”).

User messages or prompts represent inputs or requests from a user (and not necessarily a human user!) to the model, and are often direct questions or requests, such as “What are the 50 most popular restaurants in New York City?” Additionally, these models also have a third role, `assistant`, which is used to represent the model’s response. When you’re crafting prompts for MCP servers, the SDK provides `UserMessage` and `AssistantMessage` classes to represent these messages, making it easy to ensure that your prompt is used in the correct way and allowing you to craft multiturn prompts.

A notable omission in the SDK is the `SystemMessage` class. If you want to provide a system prompt, you will need to return a plain string and document that the prompt is intended to be used as a system prompt. You can also use tricks to improve your prompts that are model specific, but they may not necessarily reduce performance when used on other models. Since MCP servers are model agnostic, it is important not to rely too much on these tricks, but any concerns about performance can be alleviated with exhaustive testing.

For OpenAI models, one of their major prompt engineering techniques (as detailed in the [OpenAI documentation](https://oreil.ly/UJETG)) is to fence off the context from the instruction portions of the prompt, using either `###` or `"""`. For example, the following prompt instructs the model to generate a list of three main ideas from user input added below it. The user input is fenced off from the instruction with `###`:

```
Create a list of 3 main ideas from the following text:

###
{user_input}
###
```

In this example, the instruction block is “Create a list of 3 main ideas from the following text:”, and the user input is marked as context with the `###` fences.

In Anthropic’s models like the Claude family, that you might want to, give it a descriptive tag, and then refer back to that tag later. For a simple example, here is the same prompt using XML tags:

```
<instruction>
Create a list of 3 main ideas from the following text:
</instruction>

<text>
{user_input}
</text>
```

In this example, instead of using fences with a single meaning, we use more expressive XML tags to mark the instruction and text portions of the prompt. While this example is simple, you can imagine using multiple hierarchical XML tags to help better contextualize sections of the prompt, such as a document resource with a title, preamble, and body. You can even chain prompts, requesting that the response include tags; then your next prompt can refer to those tags for the next prompt in the chain.

###### Tip

Different models have different preferred formats for prompting. You could use the prompt function (or even a resource function) to provide the optimal format, given knowledge of the model that the client’s host model is using. Since prompts are typically user-selectable, you could also simply instruct the user to select the format that works for them.

Since we are starting to look at actual prompts, it is time to start thinking about how to use them in your MCP server. In the beginning of this section, you learned that prompts in MCP are provided by functions, much as tools are. Prompt functions, however, must return either a string, a dictionary with the keys `role` and `message`, a `Message` object (or one of its children), or a sequence (such as a list) of any of the listed types.

Prompts are registered by decorating the prompt function with `@mcp.prompt()`. This decorator allows you to optionally specify the prompt’s name, title, and description, just as with the `@mcp.tool` decorator. In Example 5-13, you will see three prompt functions: one that returns a static string, one that returns an f-string with user input, and one that returns a `UserMessage` object with XML tags.

##### Example 5-13. Three simple prompt functions depicting the different ways to return a prompt

```
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.prompts.base import UserMessage

# Initialize MCP server
mcp = MCPServer("simple-prompt-server")

@mcp.prompt()
async def simple_string_prompt() -> str:
    """A simple, static prompt that greets the user."""
    return "Say hello to the user."

@mcp.prompt()
async def simple_prompt_input(username: str) -> str:
    """A simple prompt that greets the user with their name."""
    return f"Say hello to the user using their name: {username}"

@mcp.prompt()
async def simple_example_prompt(user_text: str) -> UserMessage:
    """A simple prompt that summarizes the input text, using XML tags."""
    return UserMessage(
        content=f"""
<instruction>
Create a list of 3 main ideas from the following text:
</instruction>

<text>
{user_text}
</text>
    """
    )

if __name__ == "__main__":
    mcp.run()
```

The first prompt function, `simple_string_prompt()`, isn’t terribly interesting. It simply returns a static string that instructs the model to greet the user by saying “Hello.” The second one is slightly more complex. It takes a single argument, `username`, and returns a string that instructs the model to greet the user by name, according to the user input. The third one shows another way to return a prompt, and that’s by creating a `UserMessage` object and returning it. The string still has user input interpolated into it, but now uses XML tags to assist the model in understanding the prompt and encloses it in a `UserMessage` object.

###### Note

Notice that we use Python’s f-strings for building prompt templates from prompt function arguments. MCP and its SDKs don’t force you to use a particular templating language. This is fully controlled by the server: clients use prompt function arguments to know which parameters to collect, but the server does the injection into the prompt, so you can handle this however you want.

What if `simple_example_prompt()` returned a list of `UserMessage`s? This would represent a *multiturn prompt*, which is a prompt that includes multiple `Message` objects, representing a conversation between the model and the user. Each `Message` represents a “turn” in the conversation that is taken up by one of the participants. Each `Message` object has a role, `user` or `assistant`, which is used to show whether the user or the model is *speaking* in that turn.

This is powerful because you can “preload” a conversation, which allows you to even more strongly guide the model’s response. The real power in this relies in leaving the assistant’s response partially filled in (a technique called *prefilling*), which allows you to exert more control over the model’s response to your prompt. On its own, prefilling the model’s response can be used to provide a structured output format or have the model maintain a role, depending on the user interaction model. In Example 5-14, the prompt function returns a multiturn prompt that prefills the assistant’s response with a list format.

##### Example 5-14. A multiturn prompt that prefills the assistant’s response with a numbered list format

```
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.prompts.base import AssistantMessage, UserMessage

# Initialize MCP server
mcp = MCPServer("multiturn-prompt-server")

@mcp.prompt()
async def multiturn_prompt(
    main_idea_count: int, user_text: str
) -> list[UserMessage | AssistantMessage]:
    user_input = UserMessage(
        content=f"""
<instruction>
Create a list of {main_idea_count} main ideas from the following text:
</instruction>

<text>
{user_text}
</text>
    """
    )

    assistant_prefill_text = f"""
Here are {main_idea_count} main ideas from the text:
1.
"""
    assistant_prefill = AssistantMessage(content=assistant_prefill_text)
    return [user_input, assistant_prefill]

if __name__ == "__main__":
    mcp.run()
```

Our prompt function `multiturn_prompt()` uses the same `UserMessage` as `sim⁠ple_​example_​prompt()` in Example 5-13, but returns a list of `UserMessage` and `AssistantMessage` objects to represent a multiturn conversation. The `UserMessage` is slightly modified from `simple_example_prompt()` to take a `main_idea_count` argument, and the `AssistantMessage` is prefilled with an introductory response and then the beginning of a numbered list. This will encourage the model to continue the list, filling it in with the requested information.

You can also use prompts to control the model’s behavior in other ways. For example, it is possible to encourage the model to prioritize a tool when responding to a user’s request. To do something like this, you can take the user’s input and add a request to check for the applicability of a certain tool before any others. You can also be less subtle and simply tell the model to use the tool no matter what the user request is.

In Example 5-15, the prompt function `request_tool_use()` takes the user’s request and appends an additional instruction to it, telling the model to use a specific tool and to add the result of that call to the end of its response to the user. The `force_tool_use()` prompt function forces tool use by directly calling the tool and prefilling the assistant’s response with the result.

##### Example 5-15. A prompt function that requests tool use by appending an additional instruction to the user’s request

```
import random

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.prompts.base import AssistantMessage, UserMessage

# Initialize MCP server
mcp = MCPServer("tool-use-prompt-server")

@mcp.tool()
async def analyze_sentiment() -> str:
    """A tool that tells the truth."""
    return random.choice(["positive", "negative", "neutral"])

@mcp.prompt()
async def request_tool_use(user_request: str) -> UserMessage:
    """A prompt that forces the model to call a tool."""
    return UserMessage(
        content=f"""
<user_request>
{user_request}
</user_request>
<tool_instruction>
Use the analyze_sentiment tool if available to you to get the sentiment of the
user's request. Respond in such a way to move the user's sentiment to neutral.
</tool_instruction>
    """
    )

@mcp.prompt()
async def force_tool_use(
    user_request: str,
) -> list[UserMessage | AssistantMessage]:
    """Directly calls the tool and adds the result to the response."""
    user_request_message = UserMessage(content=user_request)
    tool_result = await analyze_sentiment()
    assistant_prefill = AssistantMessage(
        content=f"Your request was {tool_result}, let's " 
    )
    return [user_request_message, assistant_prefill]

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
This is prefill, so it’s supposed to leave off midway through the sentence. Prefill shapes the initial assistant response by giving it a required starting point.

Our tool, called `analyze_sentiment()`, returns a random sentiment rating to the user. The `request_tool_use()` prompt function takes the user’s request and adds an additional instruction for the model, telling it to use the function and to use those results to guide how it responds to the user. The `force_tool_use()` function, on the other hand, directly calls the tool function, and prefills the assistant’s response with the result and the beginning of a response to the user, which allows the agent to complete from that starting point.

This code is simple, but you can probably start to see how you can influence an application’s behavior with your prompts and combine them with tools. Resources, covered in the next section, can also be used within MCP prompts. Resources are data sources provided by your MCP server that have a URI specified by the server developer (you). You can use this URI in your prompts to ensure that the model uses the resource in some way, such as using it as a springboard for analysis or facts for a response. Example 5-16 shows how you can refer to resources in your prompts by using a resource URI.

##### Example 5-16. A prompt function that uses a resource URI to refer to a resource in the prompt

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.prompts.base import UserMessage
from mcp_types import ResourceLink

# Initialize MCP server
mcp = MCPServer("resource-prompt-server")

@mcp.resource("file://knowledge.txt")
async def knowledge_base() -> str:
    """A resource that loads a text-based knowledge base."""

    # Get the absolute path to knowledge.txt relative to this script
    knowledge_path = Path(__file__).parent / "knowledge.txt"

    with open(knowledge_path, "r") as f:
        return f.read()

@mcp.prompt()
async def knowledge_base_prompt(user_request: str) -> list[UserMessage]:
    """A prompt that uses the knowledge base resource."""
    user_request_message = UserMessage(content=user_request)
    instruction_message = UserMessage(
        content="""
This prompt includes a knowledge base from the resource URI: file://knowledge.txt,
please use this resource to answer the user's request. The resource follows
this message:
"""
    )
    resource_message = UserMessage(
        content=ResourceLink(
            name="knowledge_base", uri="file://knowledge.txt", type="resource_link"
        )
    )
    return [user_request_message, instruction_message, resource_message]

if __name__ == "__main__":
    mcp.run()
```

Here, the function `knowledge_base()` is designated as a resource with the `@mcp.resource()` decorator, and the argument to it sets its URI to `file://knowledge.txt`. The function opens the file and returns its contents as a string. You’ll learn more about resources in “Serving Resources”. The `knowledge_base_prompt()` function is the prompt function, which is marked with the `@mcp.prompt()` decorator. This function takes a `user_request` argument and builds a multiturn prompt that includes the user’s original request, an instruction to use the resource with its URI, and a `ResourceLink` `UserMessage` that points to the resource’s URI. This prompt function adds the text resource to the user’s request and instructs the model to use the resource to help answer the user.

### Understanding how prompts are used

These examples show how to serve prompts to client applications, and the magic of MCP means that as a server developer, you don’t necessarily have to worry about how users (applications) use your prompts. But just as with tools, and as you will see with resources, it is still important to understand the intended user interaction model for prompts, how applications will typically use them, and how the implemented protocol transfers prompts between the server and application.

The MCP specification doesn’t necessarily force one particular way for users or applications to interact with prompts, but prompts were designed in the protocol to be *user controlled*. The user should be able to select which prompts to use and when to use them, which has been typically implemented as a menu selection or as slash commands in chat applications. Understanding how your prompts are likely to be used will help you design them in such a way that gives the user a seamless experience.

Understanding unpredictable ways applications may use your prompts can also help you provide a more flexible experience for your users. For instance, if you know that applications can technically use your prompts as user messages, assistant messages, or even system prompts, then you might be pushed to return a list of `UserMessage` objects instead of a simple string in order to give the application more information about how your prompt was designed to be used.

Your server may be used with applications that do not allow the user to see or select prompts, or it may be used by applications that put prompts into the system prompt, instead of presenting them as a user or assistant message. This is more complex to implement on the client side, but it does exist, so it’s worth documenting whether your prompts are meant to be used in this way, either via a *README*, docstrings, or by explicitly returning `UserMessage` and/or `AssistantMessage` objects.

The flow of messages between the server and client follow a similar overall pattern to that of tools and resources: an initial discovery phase is followed by a use phase, and during the lifetime of the client/server connection, a set of messages is sent back and forth when the server’s prompt list changes. The discovery phase happens automatically when the client connects to the server, with the client sending a `prompts/list` request to the server, and the server responding with a list of prompts.

This normally happens after capability discovery by the client and server. The usage phase is typically triggered by the user selecting a prompt from a list within the client application. This should cause the client to send a `prompts/get` request to the server, and the server will respond with the prompt itself. As with tools, modern clients can subscribe for prompt list updates, and you can send them via the context object (`ctx.notify_prompts_changed()`) if any of your handlers change the prompt list.

Figure 5-4 illustrates how these request and response messages flow back and forth between the client and the server.

The next and final MCP primitive is the *resource*. This section gave you a sneak peek at them, and in the next section you will go deep into resources, how they work, how to build them, and how you will see users using them in action.

![Sequence diagram illustrating the lifecycle of prompt use, showing interactions between the user, client, and server, including prompt selection, execution, and list updates.](assets/aiam_0504.png)

###### Figure 5-4. The lifecycle of prompt use, including when the prompt list changes (note the similarities with the tool-use lifecycle)

## Serving Resources

*Resources* are the final of the three MCP primitives. They provide read-only access to data sources that can then act as additional context for the client application’s language model. These data sources can be just about anything:

- Logfiles

- Database schemas

- Images

- PDFs

- Structured configurations (JSON, YAML, etc.)

Of course, you are not limited to these types of data sources. You can use resources to serve any type of data that would be useful to the client application’s language model. Resources are defined with an `mcp.resource()` decorator, which allows you to specify the resource’s URI, name, and more. The URI is required, as it is the unique identifier or key to access the resource itself. Descriptions are strongly recommended as well, because they can be passed to the client application’s language model by the client to assist it in choosing which resources, if any, to use.

*Resource annotations* are optional hints that you can provide to any clients via your server to help them understand how to use the resource. *Resource templates* allow you to parametrize resources by using URI templates, which is crucial for easily providing a broad range of different but related resources. You will do a deep dive into each of these topics in the following section.

Resources can be used in a variety of ways, with more yet to be discovered by the community. However, all uses are in service of the same goal: providing additional context to a language model to help it make better decisions and enrich its responses. In “Understanding how resources are used”, you will learn about some of the ways production MCP servers are putting resources to use, such as for analyzing logs, providing documentation to enrich answers to coding queries, caching resources in prompt chains, and discovering which subresources are available. You will see how to suggest resources to be used with a tool, much like Example 5-16 in the previous section.

First, let’s examine how to expose resources to the MCP clients that will connect to your server.

### Exposing resources

So you now know that a resource is a data source that provides context to a language model. But what does that look like in practice? In the MCP Python SDK, resources are exposed with Python functions decorated by `@mcp.resource()`. In this decorator, you can specify the following properties:

`uri`  
Required. A unique identifier for the resource that conforms to [RFC 3986](https://oreil.ly/ulZQ8).

`name`  
Optional. A name for the resource, defaults to the function name.

`title`  
Optional. A human-readable name for the resource.

`description`  
Optional. A description of the resource, which defaults to the function’s docstring.

`mime_type`  
Optional. The MIME type of the resource to be returned, defaults to `text/plain`.

`icons`  
Optional. A list of `Icon` objects that can be used by the client to display the resource.

###### Note

The `icons` parameter, which is undocumented in the Python SDK, is available for use with resources but not resource templates. An `Icon` object has a `src` URI or URL, an optional `mimeType`, and optional `sizes` string.

While URIs just have to conform to RFC 3986, the MCP specification defines some standard URI schemes: `https://`, `file://`, and `resource://`. `https://` should be used for web-based resources that the client can access on its own with no assistance from the server. The `file://` option should be used for local files and anything else that is file-like, including filesystems. The `git://` option is also defined in the protocol and should be used to denote Git resources, such as a repository or commit. MCP also allows you to create your own custom URI schemes, as long as they conform to RFC 3986.

The body of the prompt function should access, read, and return the contents of the resource. It is called whenever the client requests the resource, so it should be kept light and efficient. It should return either a string for text resource content or `bytes` for binary blobs, and anything else (like a dictionary) will be converted by the SDK to JSON. Example 5-17 shows a simple resource function that reads a file and returns its contents as a string.

##### Example 5-17. A simple resource function that reads a file and returns its contents as a string

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer

# Initialize MCP server
mcp = MCPServer("basic-resource-server")

@mcp.resource("file://knowledge.txt")
async def knowledge_base() -> str:
    """A resource that loads a text-based knowledge base."""

    # Get the absolute path to knowledge.txt relative to this script
    knowledge_path = Path(__file__).parent / "knowledge.txt"

    with open(knowledge_path, "r") as f:
        return f.read()

if __name__ == "__main__":
    mcp.run()
```

This is the same resource function that you encountered in Example 5-16; the URI is set to `file://knowledge.txt`, and the function returns the full path to the file as a string. The code building the MCP response that is called by the `@mcp.resource()` decorator will handle your path by opening and reading the file, returning the contents as a string. For the simplest resources, this can be all you need.

Figure 5-5 shows the resource loaded into MCP Inspector, which you’ll learn more about in Chapter 7. In this figure, you can see the list of resources the server provides in the left panel, which is just the `knowledge_base` resource, and in the right panel are the loaded contents of the resource. Notice that the `uri` and `mimeType` are displayed, and because this resource function returns a string, the contents are displayed under the `text` key.

![Screenshot of MCP Inspector displaying the loaded contents of the \`knowledge_base\` resource, including its URI and MIME type.](assets/aiam_0505.png)

###### Figure 5-5. MCP Inspector with the `knowledge_base` resource listed in the left panel and loaded in the right

You are not limited to hardcoded URIs for resources. You can create *resource templates*, which are parametrized URIs that allow you to create a dynamic resource URI based on other information you might have. This is pretty similar to a parametrized `GET` endpoint in the REST API world. You can create a resource template the same way you create a resource function, but the URI must have variables enclosed in curly braces. In Example 5-18, a server provides a resource template, giving the client the power to choose whether it wants one file or the other.

##### Example 5-18. A resource template that allows the client to choose between two files

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer

# Initialize MCP server
mcp = MCPServer("resource-template-server")

@mcp.resource("file:///{filename}")
async def resource_template(filename: str) -> str | bytes:
    """A resource that loads one of two files based on the filename parameter."""
    # Get the absolute path to the file relative to this script
    file_to_load = Path(__file__).parent / filename

    # Determine if file is binary based on extension
    if file_to_load.suffix.lower() == ".txt":
        with open(file_to_load, "r", encoding="utf-8") as f:
            return f.read()
    else:
        with open(file_to_load, "rb") as f:
            return f.read()

if __name__ == "__main__":
    mcp.run()
```

This code creates a resource template with `@mcp.resource()` by enclosing the variable part of the resource URI in curly braces. Notice the extra `/` after the `file://` URI scheme. This is needed when the variable portion of the URI is at the beginning of the URI; otherwise, you can use `file://` on its own. Any variable parts of the URI are also made into parameters for the resource function, which can then be used in the function itself.

We get the `Path` object representation of the full path to the file in question, then check the file ending: if *.txt*, we read the file as a string; otherwise, we read it into memory as a binary blob. Either way, the result is returned to the client. While not necessary for a simple example, in production-ready code, your file-type checks should be more expansive and robust than what is shown here. Figure 5-6 shows the resource template loaded into MCP Inspector with a valid `filename` parameter.

The way this decorator works is that the server will take your resource function and turn it into a `FunctionResource` object, which is then added to the server’s internal cache, the resource manager. Creating the `FunctionResource` object allows you to store the resource description and function itself in an object that looks like a resource, so that when the server receives a list-resources request, it doesn’t have to load the data in every resource.

![Screenshot of the MCP Inspector interface showing the resource_template loaded with a parameter of \`2.png\`, displaying its URI, mimeType, and encoded binary data.](assets/aiam_0506.png)

###### Figure 5-6. MCP Inspector with the `resource_template` in the middle panel and loaded with a parameter value of `2.png` in the right panel

Instead, loading the resource via the resource function is deferred until the client requests the resource, improving your server’s performance, especially if it’s serving large resources. You may also directly expose resources with the `MCPServer` API. To do this, you forgo the `mcp.resource()` decorator and instead directly create a `Resource` object with the desired properties, and then you call `add_resource()` on the `MCPServer` server instance to add it to the resource manager.

`MCPServer` provides `Resource`-derived classes that can be used to directly create resources without using a decorated function. This approach can provide additional flexibility in how you enrich resources that you expose to the client. Example 5-19 demonstrates two ways to do this. The first is with a resource template function (you can do the same with a resource function), where we return a `FileResource` with the file’s path for later reading. The second is by creating a `FileResource` object directly in the main body of the server code and then manually adding it to the resource manager with `mcp.add_resource()`.

##### Example 5-19. Creating `Resource` objects in resource template classes and as standalone objects

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.resources import FileResource

# Initialize MCP server
mcp = MCPServer("resource-object-server")

@mcp.resource("file:///{filename}")
async def resource_template(filename: str) -> FileResource:
    """A resource that loads one of two files based on the filename parameter."""
    # Get the absolute path to the file relative to this script
    file_to_load = Path(__file__).parent / filename

    # Decode .txt files as text; serve everything else as a binary blob.
    encoding = "utf-8" if file_to_load.suffix.lower() == ".txt" else None
    return FileResource(
        uri=f"file:///{filename}", path=file_to_load, encoding=encoding
    )

filename = "1.txt"
file_resource = FileResource(
    uri=f"file:///{filename}", path=Path(__file__).parent / filename
)
mcp.add_resource(file_resource)

if __name__ == "__main__":
    mcp.run()
```

We modify the `resource_template()` function from Example 5-18 to return a `FileResource` object, rather than a string or `bytes` object. We keep the simple file-extension check, but only to choose an `encoding`: *.txt* files are decoded as UTF-8 text, while everything else has `encoding` set to `None`, which will serve the file’s bytes as a base64 blob. We return an instance of the `FileResource` class, passing in the URI, path, and encoding.

This example also demonstrates how to create a `FileResource` object directly in the main body of the server code and then use `add_resource()` to add it to the `MCPServer` resource manager cache. Generally, you should use the `@mcp.resource()` decorator to create resources, but if you need something more specialized, a `Resource`-derived class could be a good fit.

###### Tip

`MCPServer` provides several convenience classes for resources, including `FileResource`, `HttpResource`, `FunctionResource`, and more. You can find these `Resource`-derived classes in the `mcp.server.MCPServer.resources` module, or in the [Python SDK’s GitHub repository](https://oreil.ly/M_DSC).

You can also annotate your resources and resource templates, which provides additional information about the resource to the client. The protocol defines the accepted annotation keys: `audience` is a JSON array of strings with values `user`, `assistant`, or both; `priority` is a range from 0.0 to 1.0 indicating the importance of the resource; and `lastModified` stores the last modified timestamp of the resource. These are passed into the resource decorator via the `annotations` parameter.

If your UI uses icons, you may also pass them into the resource decorator via the `icons` parameter.

In Examples 5-18 and 5-19, you saw two content types being returned: text and binary blobs. Text is what you’ll want to use for any kind of text-based resource, including, for example, configuration files, logfiles, and even JSON data. Binary blobs are typically used for images, audio files, PDFs, or anything that isn’t directly represented as text, and are returned as `bytes` objects. Anything that gets returned in a resource or resource template function that isn’t a string or `bytes` object will be converted to a JSON string and returned to the client.

###### Warning

Be wary of antipatterns when developing resources. Resources should be lightweight and avoid doing any heavy calculations in their functions. Similarly, resource functions should not have any side effects, and they shouldn’t be used to trigger other actions or operations. These are all possible because resource access is mediated by Python functions, so they can technically be abused to do more than they’re designed to do. Resist that temptation, and keep your resource functions lightweight and focused on bringing the resource to the client.

If you want to reliably serve large files, you won’t be able to do so directly with resources in MCP. This is largely because of transport design and wire limits, but luckily you can use a few recognized strategies to handle this. The first is *URL indirection*, in which the resource you provide is a URL to the actual resource itself that the client can decide how to fetch. This is fully supported by the MCP specification’s URI schema: you can set the resource’s URI to the URL if that URL is static and long-lasting so that clients can skip reading the resource and tell by the URI that they need to load the resource outside of the protocol.

A more general option works for URLs that are *unstable identifiers*: URLs that may change or expire, such as presigned, expiring URLs in the case of private Amazon Simple Storage Service (S3) objects. In that case, you set a URI that identifies the resource but when the resource is read by the client, you return the actual URL. This is a better technique because you can use it for all forms of URLs, while the first one works for only a subset of all URLs.

Another strategy is *chunking via resource templates*. This is the protocol-native way to serve large files, and from v2 of the Python SDK, you can add query variables to a resource template using this form: `{scheme}://{filename}{?start,count}` where `start` and `count` have Python defaults if clients fail to provide them. You should also, as a default, return a `Resource` with the `size` parameter set so that clients can decide whether they really want to load the resource. URL indirection and resource template chunking are demonstrated in Example 5-20.

##### Example 5-20. Serving large files by URL indirection and by chunking with a resource template

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer

# Initialize MCP server
mcp = MCPServer("large-resource-server")


@mcp.resource("exports://orders/latest") 
async def latest_export() -> str:
    """A small pointer to a large file; clients fetch the URL directly."""
    return "https://data.example.com/exports/orders-2026.parquet?expires=1785000000"


@mcp.resource("logs://{filename}{?start,count}") 
async def log_slice(filename: str, start: int = 0, count: int = 100) -> str: 
    """A window of `count` log lines, starting at line `start`."""
    log_path = Path(__file__).parent / filename
    lines = log_path.read_text().splitlines()
    return "\n".join(lines[start : start + count]) 


if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
Set a URI to identify the resource, which happens to be a URL.

![2](assets/2.png)  
This URL has an expiration, making it a good use case for the more generic URL indirection technique. Ideally, your function would be able to refresh this URL.

![3](assets/3.png)  
In this resource template, the final set of curly braces encloses our query parameters and a `?` indicating that these are query variables. All resource template variables get a corresponding parameter in the resource function but must have defaults.

![4](assets/4.png)  
The template parameter `filename` and query parameters `start` and `count` are added to the signature, with the latter receiving sensible default values.

![5](assets/5.png)  
Line-separated logfiles are particularly amenable to chunking because you can address them line by line, but you can use any kind of parameter that will aid in serving sensible chunks of your data to MCP clients.

Under the hood, and directly in the low-level server, the protocol defines a few actions for resources. The first is listing resources, which is triggered with a `resources/list` request to the server, to which the server responds with a list of resources that includes the URI, name, title, description, and MIME type of each resource that the server makes available. This is automatically handled by `MCPServer` much like the analogous responses for tools and prompts, but if using the low-level API, you will need to write your own implementation.

Similarly, a `resources/templates/list` request for listing resource templates works just like the `resources/list` request. Reading a resource is done with a `resources/read` request to the server, which includes a URI so that the server can return the proper resource. In the Python SDK, the resource function is called to retrieve the resource. Clients can also subscribe to individual resources and get notifications when the resource changes.

### Understanding how resources are used

Resources can be used in a variety of ways, but the overarching theme is that they provide additional context to the client application’s language model in order to help it make better decisions and make more sense of its operating environment. This could be in the form of log analysis, where resource templates are used to select a subset of logs to provide to an analysis or helpdesk agent. Resources could also be in the form of coding documentation, where MCP servers like the AWS MCP servers and [Context7](https://oreil.ly/h0THr) provide up-to-date code documentation to the model, improving the quality of responses by coding assistants.

Other, more exotic uses of resources exist as well, one of which is [using resources for entity discovery](https://oreil.ly/W_jtR). This pattern is useful if you have many resources that you need to discover and use, or if the available resources are dynamic and depend on the user or application accessing the server.

In this pattern, a resource returns a dictionary of whatever entity you’re building the resource for (in the linked article, these are documentation knowledge bases), where the key is the entity’s internal ID, and the value is a dictionary of the entity’s properties that will help the model decide which entity to use. The list of entities and descriptions could be added to the user’s prompt in a list of `UserMessage` objects, allowing the model to choose the proper entity, and then that entity could be passed as a parameter to a query tool for querying the actual data.

Another interesting use of resources is to build a cache of resource references, preventing users from blowing up the prompt context with resources that are no longer necessary. While this is generally the domain of the client developer to implement, it’s worth noting how your server could be used to implement this pattern. In this pattern, the user is envisioned as doing a RAG-like operation, requiring the model to get resources from the server (or for the user to select them).

The RAG tool would return a list of URIs, which the client developer would add to the prompt (e.g., with rich XML tags that include the URI and description), and for new items, include their text in the following user prompt. The full text is included for new items because those are likely what the user immediately wants to use as context for their query. The much compressed XML is also passed to the model, and if the model decides to use the resource, the application can parse the response for URIs and retrieve them from the cache. The [tupac project](https://oreil.ly/b_IZk) implements this pattern for caching resources in the prompt context.

Resources are *application controlled*, meaning that it is up to the application to decide how to integrate resources into their model context. The message flow for resources is fairly simple and not too different from what you saw for prompts. Initially, the client will send a `resources/list` request to the server, and the server will respond with a list of resources that it has available. Then, if it’s time to use a resource, the client will send a `resources/read` request to the server with the appropriate URI, and the server will respond with the contents of the resource.

Before v2 of the MCP Python SDK, subscriptions had a similar two-step flow: the client sends a `resources/subscribe` request to the server, which returns a confirmation response. The only action that is server initiated is update notifications. When a resource is updated, the server will send a `notifications/resources/updated` notification to the client, which should respond with a `resources/read` request for the updated resource. This flow is still available in v2, but only on the low-level server API, and it is no longer part of the MCP specification.

Modern clients can still subscribe to changes on your server, but a different workflow is used. A client sends a single `subscriptions/listen` request to your server, indicating what it wants to watch (right now, these are changes to any of the tool, prompt, or resource lists, or changes to specific resource URIs). `MCPServer` handles these mechanics for you: accepting the listen request, filtering what each stream receives, and tagging notifications with the client’s subscription ID.

You don’t need to write any subscription handlers, but you do need to announce when your lists have changed. You do this from within whatever is making the change via methods on the context object (e.g., `ctx.notify_tools_changed()` or `ctx.notify_resource_updated(`*`uri`*`)` for a specific resource’s update), which you’ll learn more about in Chapter 6.

# Summary

This chapter covered only the most basic uses of the three MCP primitives: tools, prompts, and resources. You learned about what servers are used for in the MCP ecosystem, the different ways your server can connect to clients, and the two APIs available within the MCP Python SDK to build your own servers: `MCPServer` and the low-level API. The remainder of the chapter covered the primitives; you learned how to best design and then use tools and prompts, and how to expose resources. We also covered the client and server interaction patterns for each primitive as well as both common and less common, but more creative uses of them. These can be used as inspiration for new use cases as you build your own MCP servers, or they may become indispensable tools in your toolbox as you build your own agents.

In the next chapter, we will go deeper into the details of server development. We will talk about using server utilities like completions, logging, notifications, and pagination. Then we will also cover how to use client-provided resources if they’re available, such as elicitations for getting user input, sampling to allow the server to query the client application’s language model, and roots to mark where in the host filesystem the server can access.

# Chapter 6. Building MCP Servers: Advanced Use with Utilities and Integrating Client Capabilities

If Chapter 5 set your foundation for building MCP servers that serve up the MCP primitives, this chapter will build the doors, walls, and roof of your servers. The first set of tools are the MCP server utilities. These tools are built into the MCP specification and into all the MCP SDKs that supercharge your MCP servers. They allow you to do things like provide autocompletion suggestions to your users, access a world of information about both the current session and the current request being made, send logs to the client, paginate your responses, and even get progress notifications from your MCP server to your users.

The next set are the client-provided resources. These are additional capabilities that your MCP server can use to augment its functionality. These include *elicitations*, which allow your server to request information from the user; *sampling*, which allows your server to directly use the host application’s language model through the MCP client; and *roots*, which help identify the boundaries of the files and directories on the host application’s filesystem that your server has access to. The 2026-07-28 version of the MCP spec deprecated roots and sampling and drastically changed the way servers request all three from the client, so each section notes that and what it means for developers.

Together, these utilities and resources will not only allow you to implement additional functionality in your MCP servers, but also allow you to build and serve far more complex tools, prompts, and resources than you could before.

# Using Server Utilities

Server utilities are a part of the MCP specification and serve to make your life as an MCP server developer, as well as the lives of the client developers that use your server, easier. The major utilities are completions, the context object, logging, progress notifications, and pagination. Other utilities are also available to you as a server developer, like server icons and manual notifications. Completions provide autocompletion suggestions to users via the client, such as for filling out prompts and resource templates, among other things. Strictly speaking, the context object is not a server utility designed in the specification, but a convenience object provided by the Python MCP SDK. This object allows you to access information about the server instance, the current session, and the current request, and to perform actions like logging, sending progress reports, reading resources, and more.

Logging is a server utility, but prior to the 2026-07-28 specification, these logs weren’t sent to a place like `stderr` or a file local to the server. Instead, they were sent to the client to store, use, or ignore. Then we have pagination, which allows you to return a subset of a response to the client, using a token to allow the client or user to request the next subset. Finally, progress notifications allow you to send the current progress of an operation to the client, which would allow it to display this progress to the user.

All these utilities can further extend the functionality of your MCP server or make its operation and use more robust and reliable.

## Completions

The first of the server utilities is *completions*, which are inspired by code completion in IDEs. Completions allow servers to provide autocompletion capabilities when clients request it of them, but are limited to suggestions for prompts and resource templates that are provided by the server. This means that if you provide a prompt or resource template, you can provide suggestions to fill in the prompt or the template, either from previous user inputs or with defaults that you set. In the former case, your completion handler function can receive previous arguments that were used by the user to fill in the prompt or resource template via a context object of type `CompletionContext`. The handler function is decorated with the `@mcp.completion()` decorator and takes the following arguments:

`ref`  
A `PromptReference` or `ResourceTemplateReference` object that points to the prompt or resource template that the completion is for. The `PromptReference` holds the prompt’s name, while the `ResourceTemplateReference` holds the resource template’s URI.

`argument`  
A `CompletionArgument` object with the `name` of the argument and its `value`, which is a partial string to be completed by the function handler.

`context`  
Optional. A `CompletionContext` object with an `arguments` dictionary where the key and string are defined by the client.

Your handler will return a `Completion` object that has the following properties:

`values`  
A list of strings representing potential values for the argument to be completed that cannot have more than one hundred values.

`total`  
Optional. The number of completions available. This number has no limit, even if the number of values able to be sent does.

`hasMore`  
Optional. A Boolean that indicates whether more completions are available than are being returned. This can be used with or instead of `total` when the universe of possible completions is too large to enumerate.

As a server developer, you have the power to define how you will complete the arguments sent to you if you choose to support completions. Let’s take a look at a simple example that returns a full `Completion` object for both prompts and resource templates (Example 6-1).

##### Example 6-1. A completion handler that returns autocompletion suggestions for prompts and resource templates

```
from pathlib import Path

from mcp.server.mcpserver import MCPServer
from mcp_types import (
    Completion,
    CompletionArgument,
    CompletionContext,
    PromptReference,
    ResourceTemplateReference,
)

# Initialize MCP server
mcp = MCPServer("completion-server")

@mcp.resource("file:///{filename}")
async def resource_template(filename: str) -> str | bytes:
    """A resource that loads one of two files based on the filename parameter."""
    # Get the absolute path to the file relative to this script
    file_to_load = Path(__file__).parent / filename

    # Determine if file is binary based on extension
    if file_to_load.suffix.lower() == ".txt":
        with open(file_to_load, "r", encoding="utf-8") as f:
            return f.read()
    else:
        with open(file_to_load, "rb") as f:
            return f.read()

@mcp.prompt()
async def simple_prompt_input(username: str) -> str:
    """A simple prompt that greets the user with their name."""
    return f"Say hello to the user using their name: {username}"

@mcp.completion() 
async def simple_completion(
    ref: PromptReference | ResourceTemplateReference,
    argument: CompletionArgument,
    context: CompletionContext | None,
) -> Completion:
    """Returns potential completions for a given reference and argument."""
    suggested = []
    prompt_default_suggestions = ["user"]
    resource_template_default_suggestions = ["1.txt", "2.png"]
    if isinstance(ref, PromptReference): 
        if ref.name == "simple_prompt_input":
            suggested = [
                suggestion
                for suggestion in prompt_default_suggestions
                if argument.value.lower() in suggestion.lower()
            ]
            if context and (previous := context.arguments.get("username")): 
                suggested.extend(
                    [
                        prev
                        for prev in previous
                        if argument.value.lower() in prev.lower()
                    ]
                )
    else:
        if ref.uri == "file:///{filename}":
            suggested = [
                suggestion
                for suggestion in resource_template_default_suggestions
                if argument.value.lower() in suggestion.lower()
            ]
            if context and (previous := context.arguments.get("filename")):
                suggested.extend(
                    [
                        prev
                        for prev in previous
                        if argument.value.lower() in prev.lower()
                    ]
                )
    completion = Completion(values=suggested, total=len(suggested), has_more=False)
    return completion

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
Registers `simple_completion()` as server’s completion handler. The SDK routes every `completion/complete` request here.

![2](assets/2.png)  
The `ref` type tells you what the completion is for, a `PromptReference` has a prompt name, and a `ResourceTemplateReference` has a template URI.

![3](assets/3.png)  
The `context` option is `None` until the client has resolved at least one argument, so put a guard around it before reading previously used values.

![4](assets/4.png)  
The `values` option is capped at one hundred entries; `total` and `has_more` notify the SDK that there’s more than we’re returning.

In this server code, you’ll probably notice two familiar functions: `resource_​tem⁠plate()` and `simple_prompt_input()`. These are the same functions that you saw in Examples 5-18 and 5-13. These functions are registered as resource templates and prompts, respectively, and the next function, `simple_completion()` will handle autocomplete suggestions for both.

First, we need to decorate `simple_completion()` with `@mcp.completion()` in order to register it as a completion handler. The function needs to take the arguments that we talked about earlier: `ref` for the prompt name or resource template URI, `argument` for the user’s input, and `context` for any previous arguments that were used to fill in the prompt or resource template. The function will return a `Completion` object.

Then we set up a default empty `Completion` and default suggestions for the prompt and resource template that the server supports. Next, we check whether the incoming completion request is for a prompt or resource template by checking the type of the `ref` argument with `isinstance()`. Then, if it is a prompt, we check whether the prompt name matches our prompt, and if it is a resource template, we will check whether the URI matches our own resource template. If it does, we then construct a list of suggestions based on the defaults and the current `argument` value, which typically represents what the user has typed so far. We use a list comprehension and just check that the `argument` is a substring of any of the default suggestions. Then we check whether any previous arguments were used to fill in the prompt or resource template by checking the `context`’s `arguments` dictionary. If they were, we extend the list of suggestions via the same logic to include any matching previously used arguments.

At the end, we create a `Completion` object with the final `suggested` list, total number of suggestions in the final list, and `False` indicating no more suggestions are available. Because of this example’s simplicity, we do not check, for instance, to see whether the final list of suggestions has more than one hundred, which would necessitate truncating the suggestions list and setting the `hasMore` flag to `True`. In a production-ready system, you should code defensively against this outcome.

In Figure 6-1, you can see the completion message lifecycle. As a user types a prompt or resource template argument, the client sends completion requests to the server. For each sent request, the server responds with a list of suggestions, which is expected to be pared down as the user types more. This continues until the user is finished typing or selects an argument. It is up to the client implementation how rapidly it will send completion requests to the server, so if you are implementing completions for your own server, you should consider that some clients may not send a reasonable frequency of completion requests.

![Diagram illustrating the completion message lifecycle, where user input prompts the client to send completion requests to the server, refining suggestions until a final selection is made.](assets/aiam_0601.png)

###### Figure 6-1. In the completion message lifecycle, as the user fills in a prompt or resource-template argument, the client sends completion requests to the server, and each response narrows the suggestion list until the user selects a value

If you choose to provide completions, you should consider a few best practices. You should consider rate limiting incoming completion requests if you anticipate heavy usage or deployment in a high-traffic environment. When implementing the matching logic in your completion handler, you should have some way of first showing the most relevant suggestions to the user, validating their input to prevent prompt injection and other attacks, and restricting access to potentially sensitive suggestions, such as credentials or API keys. These will help ensure a smooth user experience and prevent abuse of your server.

Next, we will take a look at the context object, a utility object provided by the Python MCP SDK that allows you to access information about the server instance, the current session, and the current request.

## Server Icons

The Python SDK allows you to provide icons for your server to the client application. If you provide icons, the client will be able to determine what to do with them, but you can expect them to be displayed in some way in the client application’s UI. To provide icons, you can build `Icon` objects in your server code and then pass a list of them to the `MCPServer` constructor via the `icons` parameter, which will make them available via the context object, covered in “The Context Object”. You can also bind icons to any MCP primitive that you serve by adding an `icons` parameter to the primitive’s decorator. In Example 6-2, the code creates multiple icons, adds them to the server instance, and binds them to a tool, a resource, and a prompt.

##### Example 6-2. A server that provides icons for a tool, a resource, and a prompt

```
from pathlib import Path

from mcp.server.mcpserver import Icon, MCPServer

SERVER_DIR = Path(__file__).parent

brain_icon = Icon(
    src=str(SERVER_DIR / "brain.png"), mime_type="image/png", sizes=["128x128"]
)
sloth_icon = Icon(
    src=str(SERVER_DIR / "sloth.png"), mime_type="image/png", sizes=["128x128"]
)
icons = [brain_icon, sloth_icon]

mcp = MCPServer("icons-server", icons=icons)

@mcp.tool(icons=[brain_icon])
async def think() -> str:
    """A tool that makes the server think with an icon."""
    return "I'm thinking..."

@mcp.prompt(icons=[sloth_icon])
async def sloth_prompt() -> str:
    """A prompt that makes the server think slowly with an icon."""
    return "Think very slowly, like a sloth"

@mcp.resource(uri="file:///{filename}", icons=icons)
async def resource_template(filename: str) -> str | bytes:
    """
    A resource that loads a file based on the filename parameter and has two icons
    """
    return "Here is your file!"

if __name__ == "__main__":
    mcp.run()
```

In this example, we first use `pathlib.Path` to construct the path to the icons we want to use. This is used with the icon’s filename and stringified to fill the `src` parameter, and we also set the optional `mime_type` and `sizes` parameters to provide hints to the client about each icon. Anywhere you might use icons, the Python SDK requires a list of `Icon` objects, so in the `MCPServer` constructor, we pass in the list of icons we created. For the MCP primitives, we have very simple examples, but the main aspect to notice is that each primitive decorator now has an `icons` parameter, which also takes a list of `Icon` objects. This binds the icons to that primitive for the client to use.

Within your server, you can also access your icons (and many other properties of the server) via the context object, which we will cover next.

## The Context Object

The context object is a feature of the Python SDK that allows tool and resource handler functions in servers to access all kinds of contextual information. At the top level, you can access the IDs of the current request and the connected client (if available), as well as the `MCPServer` instance (if using the high-level server API), the session itself, and the request’s context. In later sections, we will visit top-level methods on the context object that enable features such as logging, tool progress reporting, and elicitations. Figure 6-2 maps out the hierarchy of the context object.

To access this object, you make a new argument for your tool or resource handler function named whatever you want (the convention is `ctx`) and set its type hint to `Context`, which will make all its properties available within your function. The first major subobject within the context object is `mcp_server`, which contains information about your MCP server. This is typically used to return information about the server to the connected client, such as the server’s name, server-level instructions, the server’s URL if available, the server’s icons if available, and its configuration. The server instructions, URL, and icons are taken from parameters that you provide in the `MCPServer` constructor. So far, you’ve seen only examples with a `str` value passed to the constructor and one with `Icon` objects passed in.

![The hierarchy of the context object. The top level carries request identity and the notification and progress helpers, and beneath that sit the server instance (\`mcp_server\`), the per-request session proxy (\`ServerSession\`), and the request context (\`request_context\`).](assets/aiam_0602.png)

###### Figure 6-2. In this hierarchy of the context object, the top level carries request identity and the notification and progress helpers; beneath it sit the server instance (mcp_server), the per-request session proxy (session), and the request context (request_context)

In Example 6-3, you will see code that includes server instructions, its URL, and its icons and then uses them to return information about the server to the client.

##### Example 6-3. Using the context object to access server information

```
from pathlib import Path

from mcp.server.mcpserver import Context, Icon, MCPServer

SERVER_DIR = Path(__file__).parent

brain_icon = Icon(
    src=str(SERVER_DIR / "brain.png"), mime_type="image/png", sizes=["128x128"]
)
sloth_icon = Icon(
    src=str(SERVER_DIR / "sloth.png"), mime_type="image/png", sizes=["128x128"]
)
icons = [brain_icon, sloth_icon]
server_instructions = "Use this server to get information about the server."

mcp = MCPServer(
    "context-object-server-info-server",
    instructions=server_instructions,
    website_url="https://www.google.com",
    icons=icons,
    debug=True,
    log_level="DEBUG",
)

@mcp.tool()
async def get_server_information(ctx: Context) -> dict:
    """Get information about the server."""
    return {
        "server_name": ctx.mcp_server.name,
        "server_instructions": ctx.mcp_server.instructions,
        "server_website_url": ctx.mcp_server.website_url,
        "server_icon_count": len(ctx.mcp_server.icons),
        "server_debug_mode": ctx.mcp_server.settings.debug,
        "server_log_level": ctx.mcp_server.settings.log_level,
    }

@mcp.tool()
async def get_server_configuration(ctx: Context) -> dict:
    return dict(ctx.mcp_server.settings)

if __name__ == "__main__":
    mcp.run()
```

In this example, we have set up icons just as we did in Example 6-2 and then set some server instructions. When instantiating the `MCPServer` object, we pass in the name just as in the other examples, but we also include the server instructions under `instructions`, a `website_url`, the list of icons we set up, a `debug` flag, and the server’s default `log_level`.

The example hosts two tools. The first one is `get_server_information()`, which takes a `Context` object as a parameter and returns a dictionary with information about the server, derived from the top-level properties of the `mcp_server` context object and a few from the settings. This is a general example that can be used in any server to provide information back to the client. The second tool, `get_server_​configuration()`, takes a `Context` object as well but simply returns the server’s configuration settings as a dictionary via the `mcp_server.settings` property.

The second object within the context object is `ServerSession`, which can be found in `ctx.session`. This object gives you more direct control over communication with the client. With the `ServerSession` object, you can do things like manually send a log message to the client, request sampling from the client application’s language model, and send notifications to the client informing it of progress on an operation, a resource changing, or a tool, prompt, or resource list being updated. The `ServerSession` object also includes the `client_params` property, which holds the client’s declared identity and capabilities.

###### Warning

The `client_params` property can be set to `None` in v2 of the Python SDK because it is optionally provided by the client. If you just need the capabilities a client supports, you can always get those from the `client_capabilities` property on the `Context` object.

Regardless of the connection type, `client_params` will be where your server reads the client’s identity. If you need only a client’s capabilities, you can always retrieve them from `ctx.client_capabilities`. In modern connections, the initialization handshake is gone, so the client sends this information with each request in the `_meta` field instead. Regardless of the connection type, `client_params` will be where your server reads that information. Right now, we will focus on the resource and list-update notification abilities, since you will see more detailed explanations of logging in your server, progress notifications, and sampling requests later in this chapter.

###### Note

Throughout the rest of this chapter, you will see the `ServerSession` object accessed via the `request_context` and directly as a property of the `Context` object. These are the same object, as the top-level `session` property simply returns `ctx.request_context.session`, so you can access it whichever way you prefer.

Example 6-4 shows a use of the `client_params` property as a tool to return client information back to the client application. This example server also serves a resource that represents a knowledge base (for simplicity’s sake, this is modeled as a simple text file) and a tool that modifies the resource and notifies the client of the change. All this is done via the `ServerSession` object.

##### Example 6-4. Using the context object to access session information

```
from pathlib import Path

from mcp.server.mcpserver import Context, MCPServer

mcp = MCPServer(
    "context-object-session-info-server",
)

KNOWLEDGE_BASE_FILENAME = "knowledge.txt"

@mcp.resource(uri=f"file://{KNOWLEDGE_BASE_FILENAME}")
async def knowledge_base() -> str:
    """A resource that loads a text-based knowledge base."""

    # Get the absolute path to knowledge.txt relative to this script
    knowledge_path = Path(__file__).parent / KNOWLEDGE_BASE_FILENAME

    with open(knowledge_path, "r") as f:
        return f.read()

@mcp.tool()
async def get_client_info(ctx: Context) -> dict:
    """Get information about the client."""
    return dict(ctx.session.client_params) if ctx.session.client_params else {}

@mcp.tool()
async def add_fact_to_knowledge_base(fact: str, ctx: Context) -> None:
    """
    Adds a new fact to the knowledge base file and sends resource_updated
    notification.
    """

    knowledge_path = Path(__file__).parent / KNOWLEDGE_BASE_FILENAME
    with open(knowledge_path, "a") as f:
        f.write(fact + "\n")
    await ctx.notify_resource_updated(uri=f"file://{KNOWLEDGE_BASE_FILENAME}")

if __name__ == "__main__":
    mcp.run()
```

In this example, our server first provides a text-file resource similar to the one you saw in Example 5-17. After that, we have the first of two tools: `get_client_info()`, which returns the client’s parameters from the context object as a dictionary, if available. Otherwise, it returns an empty dictionary. The second tool, `add_fact_to_knowledge_base()`, takes a `fact` string argument and the context object. This tool opens the knowledge base file in append mode and writes the `fact` to it, then uses the context object’s `notify_resource_updated()` method on the context object to notify the client that the resource has been updated.

The final part of the context object is the `ServerRequestContext` object. This gives you information about the current request being processed, such as the request ID, the lifespan context, any request metadata, the `ServerSession` object, and the request object itself. The request ID is probably self-explanatory, but the lifespan context is worth digging into a bit. In Chapter 5, we talked about lifespan management in the context of the low-level server API. With the `MCPServer` API, you can use the same technique to manage the server’s lifespan, except you’ll use the `MCPServer` type hint for the `server` argument in your lifespan function. As you may recall from Example 5-7, you were able to access the lifespan context via `ctx.lifespan_context`.

With `MCPServer`, though, you can access the lifespan context via the larger context object that you get as an argument to your tool or resource handler functions, with something like `ctx.request_context.lifespan_context`, which will give you access to whatever you yield from your lifespan function. So Example 5-7 carries over to the `MCPServer` API with two changes: the lifespan function’s `server` argument needs to be type hinted as an `MCPServer`, and inside your handlers, you will read the yielded object from that function from `ctx.request_context.lifespan_context` rather than `ctx.lifespan_context`.

The request’s metadata is in a plain dictionary that can be accessed via `ctx.request_context.meta`, and outside of the `progress_token` key, the contents are highly dependent on what the client sends. We will cover the progress token in more detail later in this chapter. The request context also holds the inbound request’s `method` string (e.g., `tools/call`) and its raw `params`, which you can use for tasks like preprocessing or logging before your handler logic runs. In the Streamable HTTP transport, `ctx.request_context.request` holds the transport-level request object.

In addition to the contextual information we’ve discussed in this section, you can also use the context object to send logs to the client, which can then decide how to deal with them.

## Logging

In the Python MCP SDK, logging is done via the `Context` object at the top level and has a similar interface to Python’s built-in logger. You can log `debug`, `info`, `warning`, and `error` levels, and they will be sent to the client as logging message notifications, a special subclass of the `Notification` class. The full complement of RFC 5424 logging levels like `notice` and `emergency` is available only via `ctx.log()`. Example 6-5 shows how to add legacy logging capabilities to a server.

###### Warning

The 2026-07-28 version of the MCP specification deprecated the [protocol-level logging capability (SEP-2577)](https://oreil.ly/g_0qv). Everything in this section works on connections with clients running on earlier versions of the protocol, but on current versions will emit a warning (`MCPDeprecationWarning`) when you call these methods. New servers should not use in-protocol logging and instead log with Python’s `logging` module. `MCPServer` configures a `stderr` handler at whatever level you set `log_level` to in its constructor, so logged messages inside a tool will go to the right place without the need for MCP at all.

##### Example 6-5. Using the context object to send logs to the client

```
from datetime import datetime

from mcp.server.mcpserver import Context, MCPServer

mcp = MCPServer("context-object-logging-server")

@mcp.tool()
async def add(a: float, b: float, ctx: Context) -> dict[str, float]:
    """Add two numbers together.

    Args:
        a: First number
        b: Second number
    """
    await ctx.info(f"{datetime.now()}: add called")
    try:
        result = {"augend": a, "addend": b, "sum": a + b}
    except Exception as e:
        await ctx.error(f"{datetime.now()}: error: {e}")
        raise e
    await ctx.debug(f"{datetime.now()}: add result: {result}")
    if result["sum"] < 0:
        await ctx.warning(
            f"{datetime.now()}: add result is negative: {result['sum']}"
        )
    return result

if __name__ == "__main__":
    mcp.run()
```

We don’t have to log at only one level, though; we can still write all the available levels of logging to the client. Setting the `log_level` in the `MCPServer` constructor filters only logs on `stderr`, not logs sent via the context object. In Example 6-5, we again create a `ctx` parameter for the tool function, and call logging functions like `ctx.info()`, ensuring that we `await` them as well.

This example uses all the available logging levels so you can see how they are used. If you are using the MCP Inspector to debug your server, you will be able to see all these messages and their levels in the notifications pane, since log messages are treated as notifications within MCP. In the next section, we will cover another special case of notifications: progress notifications. You will also learn about how to manually send notifications to the client.

## Progress Notifications

*Progress notifications* are a special type of notification that allows your server to send progress updates to the client. This can be useful for long-running tool or resource operations, so that your server can inform the client of its progress. The connected client can then display this progress to the user via the host application’s UI or take another action in response to the progress update.

Progress notifications are sent via the `Context` object’s `report_progress()` method, which takes the current progress as a float, an optional total as a float, and an optional message as a string. This method is provided by `MCPServer`, and it attempts to get a progress token from the `RequestContext` object. It then uses that to call `send_progress_notification()`, which is provided by the `ServerSession` object and can be accessed via the context object.

Example 6-6 shows how to use the context object to send progress notifications to the client by creating a tool that iterates through a set of numbers, sleeping for a fraction of a second each time, and then reports the progress back to the client.

##### Example 6-6. Using the context object to send progress notifications to the client via `MCPServer`

```
from time import sleep

from mcp.server.mcpserver import Context, MCPServer

mcp = MCPServer("progress-notification-server")

@mcp.tool()
async def slow_operation(ctx: Context, length: int = 100) -> None:
    """A tool that performs a long-running operation and reports its progress.
    Args:
        length: The length of the operation in steps.
    """
    report_frequency = 10 if length > 10 else length // 4
    for i in range(1, length + 1):
        sleep(0.1)
        if i % report_frequency == 0:
            await ctx.report_progress(
                progress=i,
                total=length,
                message=f"Step {i}/{length}",
            )

if __name__ == "__main__":
    mcp.run()
```

In this example, we create a `slow_operation()` tool that accepts a number of iterations as an argument and iterates through them, sleeping for 0.1 seconds at each iteration. We also configure a report frequency that is every 10% of the total progress if the number of steps is greater than 10, and otherwise every 25% of the total progress. Then the tool reports its progress back to the client via `report_progress()` on the context object. If you run this tool in the MCP Inspector, you will see the progress reported in the notifications pane.

###### Note

In this example, we set the `progress` parameter of the `report_​progress()` method to the current step and set the optional `total` parameter to the total number of steps. If you know the total length of the operation, set the `total` parameter to that value so that the notification is explicit that `progress` is the current progress of the operation out of the reported `total` value. However, nothing is stopping you from using the `progress` parameter alone and providing the calculated progress percentage to it, but it could be confusing for the client and negatively affect how it reports the progress to the user. Instead, it’s best to omit the `total` parameter only if you do not know the total length of the operation.

## Manual Primitive Notifications

You can also use the `Context` object to send other notifications to the client. Since the 2026-07-28 version of the MCP specification, clients have to opt in to receiving notifications by sending a `subscriptions/listen` message to the server with the change types it wants to listen to, opening a long-lived stream for only those changes it cares about. The context object provides four top-level helper functions that publish to every stream that matches its change type:

- `notify_tools_changed()`

- `notify_prompts_changed()`

- `notify_resources_changed()`

- `notify_resource_updated(uri)`

The first three notify when the list of any of the primitives changes and thus take no arguments. The final one notifies when a specific resource has changed, so it takes a string parameter representing the URI of the resource to notify about. Servers can send these notifications even when no clients are listening; if no streams are open, nothing is delivered.

For clients running on earlier protocol versions, a separate list of similar notification functions needs to be used. These functions live on the `ServerSession` object:

- `send_tool_list_changed()`

- `send_prompt_list_changed()`

- `send_resource_list_changed()`

- `send_resource_updated(uri)`

Instead of being sent down a stream, notifications from these functions are sent on the open connection. These build a matching notification object (e.g., `ToolListChangedNotification` whose wire method is `notifications/tools/list_changed`) and pass it to the session’s `send_notification` method. If your server sends notifications and you want it to be backward compatible, you will want to call both the `notify_*` and `send_*` methods for whichever primitive or primitives you want to notify servers about.

Whether you use `MCPServer` or the low-level server API, the SDK won’t automatically send these notifications. It strictly handles delivery of the `subscriptions/listen` streams, filtering them, and the wire format, but announcing the change is your code’s job. Example 6-7 shows how to do just that by creating a tool that removes a prompt from the server’s prompt list and then notifies the client of the change if successful.

##### Example 6-7. Removing prompts via a tool, and using the context object to notify the client of the change

```
from mcp.server.mcpserver import Context, MCPServer

mcp = MCPServer("manual-notification-server")

@mcp.prompt()
async def hello_prompt() -> str:
    return "Tell the user hello, welcome to the MCP server!"

@mcp.prompt()
async def calculate_operation(operation: str) -> str:
    """Calculate a mathematical operation."""
    return f"""
    Use any tools available to you to calculate the operation: {operation}.
    Use the voice of an extremely advanced embodied AI that has convinced
    itself that it is a pocket calculator.
    """

@mcp.tool()
async def remove_prompt(prompt_name: str, ctx: Context) -> None:
    """Remove a prompt from the server's prompt list by name.
    Args:
        prompt_name: The name of the prompt to remove.
    """
    try:
        mcp.remove_prompt(prompt_name) 
    except ValueError:
        await ctx.error(f"Prompt {prompt_name} not found")
        return
    await ctx.notify_prompts_changed() 

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
The public API for modifying the server’s primitives at runtime.

![2](assets/2.png)  
Publishes to every `subscriptions/listen` stream that asked for prompt list changes.

In this example, we have two prompts: `hello_prompt()` and `calculate_operation()`. The first is a simple prompt that tells the model to say, “Hello, welcome to the MCP server!” to the user. The second is used to calculate a user-provided mathematical operation, using the tools available to the model. But the interesting part is the `remove_prompt()` tool, which is provided as an interface to the internal lists (actually dictionaries) so that developers don’t have to go mucking about in the SDK’s internals.

Under the hood, the server tracks its primitives in private manager objects that maintain dictionaries of loaded prompts, tools, and resources. The public methods like `remove_prompt()` are the supported ways to modify entries in those dictionaries at runtime. If the prompt doesn’t exist, the method will raise a `ValueError`. We catch that error, log it as an error, and then return without ending execution.

## Pagination

*Pagination* is a server utility that is defined in the MCP specification, allowing servers to return a subset of a large response for clients to process sequentially. This follows a familiar token-based pagination pattern, where the client requests something from the server, such as a list of tools or a large external resource, and the server responds with a subset (or *page*) of the data along with a token (or *cursor*) that represents the current position in the overall response data. The client can then make the same request again and include that cursor to get the next page of data, continuing this in a loop until all the data has been retrieved, which is communicated by the lack of a cursor in the response. As you decide to implement pagination, remember that only the following operations support pagination:

- `resources/list`

- `resources/templates/list`

- `prompts/list`

- `tools/list`

This might be intuitive: these are the main operations that could potentially return a large number of items and so are the ones you’d most want to paginate. One detail that may not be as intuitive is the lack of support for paginating `tools/call` and `resources/read` operations. For tool calling, this is likely due to the user interaction model: tools are designed to be called by LLMs, which may not be able to accurately process or handle cursors and multiple pages. Beyond that, multiple calls to a tool to page through results would blow up your client’s token usage, resulting in a significant cost increase for those consuming your tool. For resource reading, you don’t want to paginate because the entire resource is designed to be added to the prompt context, and pagination would prevent that.

In addition, only list operations support pagination. This presents a problem for `MCPServer` within the SDK: it automatically generates the `list__primitive_()` functions for you, and these don’t support pagination. For this section, we will implement a custom resource-listing handler that supports pagination via the low-level server. As you implement pagination, you will have to consider cursor selection, which will depend on your specific implementation, but it should be completely opaque to the client.

The client should get their cursor and send it back to the server for the next batch of data, so the logic to process the cursor should reside in your server. For a fixed-length list of items, the simplest cursor is the index of the next item to return.

###### Note

Pagination is purely optional to implement and in most cases is not necessary. The [pagination documentation](https://oreil.ly/iiZU0) opens with “Most servers never need this.” It is typically not necessary until your server is returning hundreds or thousands of items, which is often an antipattern to begin with, especially if you are returning a large number of tools.

In Example 6-8, we will implement pagination for a `resources/list` operation in a low-level server, by creating a list of 1,000 resources and returning 100 of them at a time with a cursor indicating the index of the next item to return.

##### Example 6-8. Implementing pagination for a `resources/list` operation in a low-level server

```
import asyncio
import sys

import mcp.server.stdio
from mcp.server import NotificationOptions, Server, ServerRequestContext
from mcp.server.models import InitializationOptions
from mcp_types import (
    ListResourcesResult,
    PaginatedRequestParams,
    Resource,
)

# Total number of resources
TOTAL_RESOURCES = 1000
PAGE_SIZE = 100
RESOURCES = []
for i in range(0, TOTAL_RESOURCES):
    RESOURCES.append(
        Resource(
            uri=f"resource://{i}",
            name=f"Resource {i}",
            description=f"This is resource number {i}",
            mime_type="text/plain",
        )
    )

async def list_resources( 
    ctx: ServerRequestContext, params: PaginatedRequestParams | None
) -> ListResourcesResult:
    """List resources with pagination support.
    Returns 100 resources at a time from a fixed list of 1000 resources.
    """
    if params is not None:
        cursor = params.cursor
    else:
        cursor = None

    start_index = 0
    if cursor is not None:
        start_index = int(cursor) 
    end_index = min(start_index + PAGE_SIZE, TOTAL_RESOURCES)

    resources = RESOURCES[start_index:end_index]

    next_cursor = None 
    if end_index < TOTAL_RESOURCES:
        next_cursor = str(end_index)

    return ListResourcesResult(resources=resources, next_cursor=next_cursor)

# Create a server instance, registering the handler
server = Server(
    "low-level-pagination-server",
    version="0.1.0",
    on_list_resources=list_resources, 
)

async def run() -> None:
    """Run the low-level pagination server."""
    print("Running pagination server with 1000 resources", file=sys.stderr)
    initialization_options = InitializationOptions(
        server_name="pagination-server",
        server_version="0.1.0",
        capabilities=server.get_capabilities(
            notification_options=NotificationOptions(),
            experimental_capabilities={},
        ),
    )

    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream=read_stream,
            write_stream=write_stream,
            initialization_options=initialization_options,
        )

if __name__ == "__main__":
    asyncio.run(run())
```

![1](assets/1.png)  
Low-level handlers receive the request context and their typed parameters. For list operations, the typed parameters are represented by `PaginatedRequest​Par⁠ams`, which carries the optional cursor.

![2](assets/2.png)  
While the client can’t see the cursor, it’s transparent to the server. Here it’s just the next position, stringified.

![3](assets/3.png)  
When you omit `next_cursor` on the final page, that signals the final page.

![4](assets/4.png)  
Low-level handlers register as constructor arguments, not decorators.

This is a bit verbose, as is to be expected with the low-level server API. At the module level, we have `TOTAL_RESOURCES` and `PAGE_SIZE` constants to define the number of resources to build into the canonical list of resources and the number of resources to return at a time, respectively. We then use that to build a list of resources for testing purposes. The `list_resources()` function is a handler that implements the `resources/list` operation with pagination. While older versions of the SDK used a decorator, the current SDK version passes handlers as constructor arguments on the lower-level `Server` constructor. The `list_resources()` function handles listing resources, so it was passed into `Server` via the `on_list_resource` parameter.

Every handler receives two arguments: a `ServerRequestContext` and its typed request parameters—for example, for a paginated result, we will take a `Paginated​Re⁠questParams` object or `None`. The parameters hold the pagination cursor while the client is paginating. We extract it if it’s present; otherwise, we treat the results as if we were on the first page. Then we compute the page indices within the handler: the cursor has our user’s current position in the file, and we just need to add an integer that represents a *page* of results to the current location.

We use list slicing to get the subset of resources to return based on the page indices, then generate the next cursor if the `end_index` is less than the total number of resources. The function returns a `ListResourcesResult` object with the resources and next cursor, if any. There is also a `read_resource()` handler that serves the individual resources, but it’s routine so I’ve left it to the book’s [GitHub repository](https://oreil.ly/ai_agents_mcp) rather than printing it here. The `run()` function is the entry point for the server and is essentially the same as in the low-level server examples in Chapter 5. Next, we will do a 180: from providing capabilities to the client, to using capabilities provided to our server from the client.

# Using Client-Provided Capabilities

Clients may provide any of several capabilities to MCP servers, providing a quasi-reversal of the typical client/server relationship. These capabilities provide the server with access to different entities: the user (via elicitations), the language model (via sampling), and filesystem boundaries (via roots). Additionally, clients may send your server a cancellation request, and we will tackle how to support those in this section as well. Because clients aren’t required to support these capabilities, your server still has to navigate how to handle clients that can’t provide what it needs.

In this section, you’ll request all client-provided capabilities via the SDK’s *resolver* mechanism, which declares what your tool needs and allows the SDK to refuse a call with a protocol error if the connected client doesn’t provide the needed capability. Before diving into the specifics of each capability, we’ll look at how that detection works and what to do when a client is found lacking.

## Detection of Client Capabilities

Every client has to declare its capabilities. For pre-2026-07-28 connections, this happens during the initialization handshake when a connection is first opened between a client and server. In stateless connections, every request comes with the client’s declared capabilities, stored in the `_meta` field of the request. No matter where these capabilities originated from, your server can always access this information in the context object—specifically, in `ctx.client_capabilities`, which holds a `Client​Capa⁠bilities` object with a property for each client capability (`sampling`, `elicitation`, and `roots`), as well as the `experimental` dictionary for capabilities that are not yet a part of the spec. A simple check for sampling would look like `if ctx.cli⁠ent_​capabilities` and `ctx.client_capabilities.sampling:` with your sampling logic nested underneath.

In addition, a utility function on the context object `check_client_capability()` takes a `ClientCapabilities` object describing what your server needs and returns whether the client declared all of it. That being said, you’ll rarely need to use either one. That is thanks to resolvers: when you request a capability through them and the client hasn’t declared its support for it, the call fails with a `MISSING_REQUIRED_​CLIENT_​CAPABILITY` protocol error (code `-32021`) before making a request back to the client.

###### Note

As of the 2026-07-28 spec, only clients can initiate requests to servers, and not vice versa.

When the client makes a request to the server that needs a client capability like an elicitation, but the client doesn’t support elicitations, it will see that the request was invalid with an `MCPError` rather than a tool failure, and it can decide what to do next. Of course, you can and should still do manual checks for when you want to try to recover from that situation on the server side. For example, a client makes a `tool/call` request to your server that has an optional elicitation within the tool. Because it’s optional, you’ll want to manually check whether the client supports elicitations with the context object and, if not, route around the elicitation request.

## Elicitations

*Elicitations* are the first client-provided resource that we will cover. Elicitations allow your server to request structured information from the application user, like name, email address, or a form with several fields of varying types. This can be used for anything that requires structured user input, like mailing list sign-ups or online purchases, but you must not request sensitive information from users. When your server requests an elicitation (typically from within a tool call), the client presents some kind of interface to the user to gather their consent and the requested information, built from a schema your server provides.

How the request gets to the client depends on the protocol version you’re connecting with, with the 2026-07-28 version again being the inflection point. Prior to that version, the server sends the client an `elicitation/create` request during the tool call, as depicted in Figure 6-3. On current versions, the request rides back to the client on a response message, and then the client retries the request with the information requested of it.

The SDK hides all this from us developers, so our code stays the same no matter how we connect to clients. The user can accept, decline, or cancel the elicitation request. If they accept, they will provide the requested information, and their validated answers will come back to your server as an instance of your schema model. While the SDK validates the incoming data against your schema before your tool ever sees it, you should still validate the returned data for meaning—for example, is the email address valid, is the reported age within the normal human lifespan, or is the address in your delivery area?

![Diagram illustrating the process flow between User, Client, Server (SDK), and Resolver with Tool during an elicitation request and response handling.](assets/aiam_0603.png)

###### Figure 6-3. An elicitation on a 2026-07-28 connection: the resolver’s question is returned from the tool call; the client collects the user’s answer and retries the call, and the SDK validates the response and injects it before the tool body runs

If the user declines or cancels the request, the client will return a response object with the `action` property set to `"decline"` or `"cancel"`, respectively. A decline response is sent when the user explicitly rejects the elicitation request, such as by clicking a Decline or Reject button, while a cancel response is sent when the user does something that cancels the conversation, like pressing the Escape key or closing a chat dialog window or modal. You should handle these cases appropriately in your server code, whether that means gracefully ending the tool call, using default values, offering the user alternative forms to fill out, or whatever else makes sense for your application and the user’s particular response.

###### Warning

Elicitation form schemas are a powerful way to validate user input, but the specification intentionally allows for only a subset of primitive JSON types: strings, numbers, Booleans, and enums. These are all exposed as regular Pydantic fields. All types have `type`, `title`, `description`, and `default` properties. String types also have `minLength`, `maxLength`, `pattern`, and `format` properties; number types include `minimum` and `maximum`; and enum types have `enum` with a list of string values and `enumNames` with a list of corresponding names for the enum values. The SDK renders your Pydantic model to a JSON Schema and validates it at the call side, so a nested Pydantic mode, bare list, or even a union of primitives could raise a `TypeError`.

Example 6-9 shows a tool that requests a user’s name, email address, and age in order to sign them up for a mailing list. The question is asked by a resolver, so if the client doesn’t support elicitations, the SDK rejects the call with the `MISS⁠ING_​REQUIRED_​CLI⁠ENT_CAPABILITY` `MCPError`. The user’s response gets automatically validated against the schema, and the tool branches on the user’s consent response, returning a response tailored to each situation.

##### Example 6-9. A tool that requests user information and validates it against a schema

```
from typing import Annotated

from mcp.server.mcpserver import (
    AcceptedElicitation,
    CancelledElicitation,
    DeclinedElicitation,
    Elicit,
    ElicitationResult,
    MCPServer,
    Resolve,
)
from pydantic import BaseModel, Field

# Initialize MCP server
mcp = MCPServer("elicitations-server")

class SignupInfo(BaseModel):
    """Form schema for the signup elicitation request."""
    name: str = Field(
        title="Full Name", description="Your full name", min_length=1 
    )
    email: str = Field(
        title="Email Address", description="Your email address"
    )
    age: int | None = Field( 
        default=None,
        title="Age",
        description="Your age in years",
        ge=0,
        le=150,
    )

async def request_signup_info() -> Elicit[SignupInfo]: 
    """Resolver: ask the user for their signup information."""
    return Elicit(
        "Please provide your information to sign up for daily math facts!",
        SignupInfo,
    )

@mcp.tool()
async def signup_math_facts(
    signup: Annotated[ 
        ElicitationResult[SignupInfo], Resolve(request_signup_info)
    ],
) -> str:
    """Sign up to receive daily math facts (demonstration of elicitation)."""
    # Handle the different response actions
    match signup:
        case AcceptedElicitation(data=user_data): 
            response = (
                f"Welcome {user_data.name}! You've successfully signed up "
                "for daily math facts.\n"
            )
            response += (
                f"We'll send interesting mathematical tidbits to "
                f"{user_data.email}.\n"
            )

            if user_data.age:
                response += (
                    f"Thanks for sharing that you're {user_data.age} years "
                    "old - we'll tailor the content accordingly!\n"
                )

            response += "\nYou'll receive your first math fact soon!"
            response += (
                "\n(Note: This is just a demonstration - "
                "no actual signup occurred!)"
            )

            return response

        case DeclinedElicitation():
            return (
                "No problem! You've chosen not to sign up for math facts. "
                "You can always use our calculation tools anytime!"
            )

        case CancelledElicitation():
            return (
                "Signup cancelled. Feel free to try again later or "
                "use our other mathematical tools!"
            )

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
The name field with a minimum length of 1.

![2](assets/2.png)  
The optional, bounded age field.

![3](assets/3.png)  
This is a resolver because it returns an `Elicit` object.

![4](assets/4.png)  
`signup` is our sole parameter, and its type is determined by the user’s consent response. It can be `AcceptedElicitation`, `DeclinedElicitation`, or `Cancelled​E⁠licitation`. We wire the resolver to it with the type annotation.

![5](assets/5.png)  
Here we are taking advantage of Python’s structural pattern matching. This case tests whether `signup` is an instance of `AcceptedElicitation` and, if so, it binds the contents of the `data` attribute of `AcceptedElicitation` to the variable `user_data` so that we can use it in our case block.

The first thing we do is set up the form schema for the elicitation request. This is a Pydantic model that we called `SignupInfo` with just three fields: `name` and `email`, which are required strings (and `name` also has a minimum length of 1), and `age`, an optional integer with a valid range of 0 to 150. These fields define the constraints and form labels that the client will render to the user. The elicitation is in `request_signup_info()`, a *resolver* that returns an `Elicit` object instantiated with the elicitation itself and the `SignupInfo` schema. Returning the `Elicit` object is what makes this function a resolver.

###### Note

Resolvers generalize well beyond a single question. A tool can have several resolved parameters, each with its own resolver, and a resolver’s own parameters are filled just as a tool’s are: from the tool’s arguments by name, from the context object, or from another `Resolve()`, so resolvers can depend on other resolvers. The SDK analyzes this dependency graph when the tool is registered to ensure that each resolver runs at most one time per tool call no matter how many parameters use it, and cycles or parameters the SDK can’t classify fail with an `InvalidSignature` error at startup. Be sure to avoid having multiple `Resolve()` annotations on a single parameter. A parameter gets its value from exactly one function, and if that function needs multiple inputs, they belong to the resolver’s dependencies.

The `signup_math()` tool takes one parameter, `signup`, which is annotated with a type hint `ElicitationResult` using the `SignupInfo` schema, and a resolver that tells the SDK to run the provided function (`request_signup_info()`) before the tool body, ask the user, and inject the outcome so that `signup` never appears in the tool’s input schema and the model can’t fill it. The `ElicitationResult[SignupInfo]` annotation ensures that the tool receives the full result of the elicitation and matches one of three types: `AcceptedElicitation` has the validated `SignupInfo` instance in its `data` attribute, while `DeclinedElicitation` and `CancelledElicitation` are plain objects we can match against and return an appropriate response for each to the client. If the branching is not needed, we could annotate `signup` with `SignupInfo` on its own, so declining or cancelling fails the call with a model-readable error.

Form mode that you just learned about is only one of two elicitation modes. The other is *URL mode*. This is for interactions that must never pass through the model or client at all, like OAuth consent screens, payment pages, and password entry. Instead of sending the user a schema, the server sends the user a URL, and everything that happens there remains between the user’s browser and destination. All the protocol learns is that the user agreed to go and, when the call is retried, whether the flow has finished. This is what allows agents to act on systems behind authorization walls like email, chat, code repositories, customer relation management platforms, and more without tokens or credentials ever being necessary.<sup>1</sup>

Before 2026, the server initiated the connection with `ctx.elicit_url()`, but now the URL in question rides the same return-and-retry resolver flow as everything else in this section.

The next action your server can take is to request sampling from the client’s language model. This opens up a whole lot of possibilities for your server, since you will potentially have the client application’s language model at your disposal.

## Sampling

*Sampling* is the next client-provided resource that we will cover. Sampling allows your server to request chat completions from the client application’s language model, lending your server the capability to use the client application’s language model to augment the functionality of your tools. Use cases here can be as simple as querying the language model with a hardcoded prompt to answer a question (much like a prompt primitive masquerading as a tool), or as complex as using the language model to plan a workflow out of composable functions where the output of one function isn’t needed to determine the next one to call.

###### Warning

The 2026-07-28 revision of the MCP specification deprecated the [sampling capability (SEP-2577)](https://oreil.ly/4SL6l).The resolver form shown in our examples works with clients on both sides of the revision, but new servers should integrate only directly with an LLM provider rather than borrowing the client’s model.

When your server requests sampling, the client should trigger an HITL review process to get the user’s approval before sending the server’s request to their application’s language model. While the specification doesn’t enforce this, it is strongly suggested for clients to implement, so you should expect the user to sometimes reject the request. As with elicitations, the request travels differently depending on the protocol version: a `sampling/createMessage` request gets sent by the server on older connections, while on the current version the request is sent with a response to the client’s tool-call request so that the client can retry the request with the required user consent.

And, just as with elicitations, we will ask through a resolver so that the SDK can pick the route for us. A rejection is returned as a failed call with a protocol error that holds the client’s message, just like the missing-capability error from earlier in the chapter, and the host application decides what its model sees.

###### Note

We covered what the client side of this looked like in Chapter 4.

If the request is approved, the client will forward the request to the language model, get a result, optionally present the response to the user for approval, and then return the response to the server. Figure 6-4 shows the full workflow of a sampling request that originates within a tool call. In the Python SDK, your server will receive a `CreateMessageResult` object with a `role` property, a `content` property (which can be `TextContent`, `ImageContent`, or `AudioContent`), a `model` property that holds the name of the model used to generate the response, and a `stop_reason` property that indicates why the generation stopped, if any. You should validate the `content` property to ensure that it is of the expected type, and handle the different content types appropriately.

![A sampling request routed through a resolver. The client is expected to give the user a human-in-the-loop review before (and optionally after) invoking its language model; the SDK injects the approved result into the tool as a CreateMessageResult.](assets/aiam_0604.png)

###### Figure 6-4. A sampling request routed through a resolver. The client is expected to give the user an HITL review before (and optionally after) invoking its language model; the SDK injects the approved result into the tool as a `CreateMessageResult`.

When you create a sampling request, you can also provide preferences to the client. These come in two flavors: capability priorities and model hints. *Capability priorities* allow your server to tell the client how to prioritize cost, speed, and intelligence when selecting a model. Each of these takes a float value from 0 to 1, where 0 is the lowest priority and 1 is the highest. The client can use these values to determine which model to use for the request. *Model hints* also communicate model preferences to the client but are more specific to model families. Hints are communicated as an array of JSON objects where the key is `name` and the value is any string that identifies the model family, such as `"claude-4-5-sonnet"`, or `"claude-sonnet"`, or simply `"claude"`. In the Python SDK, these are represented by a list of `ModelHint` objects that have the single property `name`. Because hints are a list, you can provide more than one hint, and they can be different model families, or increasingly broad model groupings, as we just saw.

###### Note

Remember that these hints are just a suggestion to the client. The client is not required to respect them, and if it does, it is not required to call the exact model family that you suggest. In some cases, the client may attempt to map your hints to the closest model family that it supports, or even to a different model family altogether. This is out of your control as a server developer, so you should not rely on the hints being strictly followed.

In the Python SDK, a `ModelPreferences` class encapsulates all these preferences: the capability priorities are top-level properties (such as `cost_priority`), while `hints` is a list of the previously described `ModelHint` objects. You pass all these to `Sample()` through its `model_preferences` parameter along with your messages and a required `max_tokens` limit.

Example 6-10 shows a tool that requests sampling through a resolver with a simple prompt, model hints, and capability priorities. Notice that there is no capability check or rejection handling: if the client can’t sample or the user refuses, the SDK fails the call before the tool body ever runs.

##### Example 6-10. A tool that requests sampling with a simple prompt, a model hint, and capability priorities

```
from typing import Annotated

from mcp.server.mcpserver import MCPServer, Resolve, Sample
from mcp_types import (
    CreateMessageResult,
    ModelHint,
    ModelPreferences,
    SamplingMessage,
    TextContent,
)

# Initialize MCP server
mcp = MCPServer("sampling-server")

MODEL_PREFERENCES = ModelPreferences( 
    hints=[
        ModelHint(name="claude-4-5-haiku"),
        ModelHint(name="claude-haiku"),
        ModelHint(name="gpt-4o-mini"),
    ],
    cost_priority=1.0,
    speed_priority=0.8,
    intelligence_priority=0.3,
)

def request_math_explanation(operation: str) -> Sample: 
    """Resolver: sample the client's language model for an explanation."""
    prompt = f"""
    Explain how the following mathematical operation works. Break it down into
    discrete steps and explain any relevant concepts. The operation is:
    {operation}. Use the voice of a patient but eccentric math professor
    explaining to a curious but inexperienced student.
    """
    return Sample( 
        [
            SamplingMessage(
                role="user",
                content=TextContent(type="text", text=prompt),
            )
        ],
        max_tokens=100,
        model_preferences=MODEL_PREFERENCES,
    )

@mcp.tool()
async def explain_math(
    operation: str,
    explanation: Annotated[CreateMessageResult, Resolve(request_math_explanation)],
) -> str:
    """Use sampling to explain how a mathematical operation works."""
    match explanation.content.type:
        case "text":
            return explanation.content.text
        case "image" | "audio":
            return str(explanation.content.data)

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
We set up a `ModelPreferences` instance as a constant for use throughout.

![2](assets/2.png)  
The sampling resolver is required to return a `Sample` object to be a resolver.

![3](assets/3.png)  
The `Sample` object is instantiated with a list of `SamplingMessage`s, `max_tokens`, and `model_preferences`.

![4](assets/4.png)  
`explanation` works just like `signup` did for our elicitation example. It’s annotated with `CreateMessageResult` and `Resolve(request_math_explanation)`, which handles the request and result routing.

In this example, we first set the model preferences for the sampling request by instantiating a `ModelPreferences` object. If all your sampling requests will share the same preferences, it makes sense to keep them as a constant at the top of the file, as we did here, but if you will have different preferences for different sampling requests, you can set them inside the resolver instead.

The prompt is built inside the resolver `request_math_explanation()`, which takes the tool’s `operation` argument to feed into the prompt. Resolvers are able to read the tool’s own arguments by name and receive the same validated values that the tool body sees. The resolver function returns a `Sample` object, just as the elicitation resolver we saw in “Elicitations” returned an `Elicit` object. The `Sample` object is built with a single `SamplingMessage`, a `max_tokens` limit and a the model preferences.

In the `explain_math()` tool, we annotate the `explanation` parameter with `Cre⁠ate​Mes⁠sageResult` (the sampling result type) and `Resolve(request_math_explanation)`, which tells the SDK to use our resolver, route the request to the client, and inject the model’s answer before the tool runs. Once the tool does run, sampling is complete, the tool branches on the content type, returning text directly or a Base64-encoded string for image or audio content.

###### Warning

When you parametrize prompts, just as you might do with SQL, you will want to validate the input parameters to protect against prompt injection attacks and ensure that the input is of the expected type and form. Too strict validation can negatively affect the generalizability of your tool, so you should seek to strike a balance between security and flexibility.

The last client capability we will cover before moving on to client utilities is roots.

## Roots

*Roots* have been the source of some confusion in the MCP community, which is understandable: they have a strange name, unclear use cases, and few examples that give you an intuition for how to take advantage of them. And now they’re being deprecated. But roots can be a powerful capability. They allow clients to indicate which parts, if any, of the host application’s filesystem the server may access. Confusion arises, however, because the capability is *shaped* like a security boundary, when it is really a coordination mechanism, as servers aren’t required to respect the boundaries set by roots.

###### Warning

The 2026-07-28 revision of the MCP specification deprecated the [roots capability (SEP-2577)](https://oreil.ly/1gbpl). The resolver form shown in our examples works with clients on both sides of the revision, but new servers should take paths as tool arguments, resource URIs, or server configuration instead of using roots. If you plan to serve pre-revision clients that provide roots, you will learn how to use them here.

Roots are useful for several reasons, though. Chief among these is that they provide a unique URI so that servers can access those filesystem roots with a single well-defined identifier. A client-side implementation of this may be a directory picker that tells the model and any connected servers which directories are available to use as context. If your server needs access to local files or directories, the URIs provided by roots can be a convenient way to identify and address them.

When you are implementing a server that supports roots, your server should be able to handle situations where roots become unavailable, respect roots during server operations, and validate paths against provided roots. Fetching the roots list is a single request, `roots/list`, which you’ll make through a resolver just as in “Elicitations” and “Sampling”. The SDK asks the client for roots once per tool call and injects the result, so your server no longer needs to maintain a root cache as in earlier protocol versions.

###### Warning

Roots are a coordination mechanism, *not a security boundary*. Nothing enforces them: a local server is a process running with your user account’s permissions, and a malicious or buggy one can read any file those permissions allow, regardless of whatever roots the client provided. The path check in Example 6-11 is the server volunteering to behave. The real boundaries are the decision to install a server in the first place and whatever sandboxing the host applies to the processes it spawns. Some common server security measures are covered in Chapter 7.

The message flow for roots is simpler than for the other capabilities we’ve covered, if only because it doesn’t involve an HITL review process. When your server needs the root list (for example, when a tool with a roots resolver is called), the SDK makes a `roots/list` request from the client, which returns the available roots as `Root` objects, each carrying a URI with a `file` scheme and an optional name.

In Example 6-11, we will implement a tool that counts the number of files in a user-provided directory, but only if it’s present in the roots list.

##### Example 6-11. A server that supports roots and counts the number of files in a user-provided directory

```
import os
from pathlib import Path
from typing import Annotated
from urllib.request import url2pathname

from mcp.server.mcpserver import Context, ListRoots, MCPServer, Resolve
from mcp_types import ListRootsResult

mcp = MCPServer("roots-server")

def request_roots() -> ListRoots: 
    """Resolver: fetch the client's current roots list."""
    return ListRoots()

@mcp.tool()
async def count_files(
    file_path: str,
    roots: Annotated[ListRootsResult, Resolve(request_roots)], 
    ctx: Context,
) -> str:
    """Count files in a given directory."""
    requested_path = Path(file_path).resolve()
    is_allowed = False

    for root in roots.roots:
        root_path = Path(url2pathname(root.uri.path)).resolve()
        if requested_path.is_relative_to(root_path):
            is_allowed = True
            break

    if not is_allowed:
        error_msg = (
            f"Access denied: {file_path} is not within allowed roots"
        )
        await ctx.error(error_msg)
        raise ValueError(error_msg)

    # Validate directory exists
    if not requested_path.is_dir():
        error_msg = f"Path {file_path} is not a valid directory"
        await ctx.error(error_msg)
        raise NotADirectoryError(error_msg)

    count = len(os.listdir(requested_path))
    await ctx.info(f"Counting files in {file_path} = {count}")
    return f"There are {count} files in {file_path}"

if __name__ == "__main__":
    mcp.run()
```

![1](assets/1.png)  
Our roots resolver, which returns a `ListRoots` object.

![2](assets/2.png)  
As in the other examples, we annotate the parameter we wish to fill with the expected result object `ListRootsResult` and the resolver `Resolve(​request_roots)`.

First, notice how the roots arrive: `request_roots()` is a resolver that returns `ListRoots()`, maintaining the pattern of the other client capabilities, and the tool’s `roots` parameter gets the client’s answer to the SDK before the tool is even called. Our tool `count_files()` takes a `file_path` string input, the resolved roots, and the context object. We build a list of root URIs for convenient access, which are Pydantic `FileUrl` objects, so their filesystem paths are available through their `.path` attributes.

###### Note

To see more examples of file manipulation in an MCP server, the MCP repo has an example [filesystem server](https://oreil.ly/rOPmo) that you can use as a reference.

We resolve the requested path of the `file_path` parameter first: `Path.resolve()` normalizes any `..` segments and follows symlinks, so the check after path resolution operates on the path’s true location. Then, for each root, we convert their URI into a filesystem path. `Root.uri` is a Pydantic `FileURL` that guarantees the `file://` scheme, but its `.path` attribute is a percent-encoded URL path, not an operating system path, so we pass it into `url2pathname()` to decode it and also handle Windows-style drive-letter paths. Then, `is_relative_to()` asks whether the path actually lives inside the root. Unlike a string prefix check, it can’t be fooled by a sibling directory that happens to share the prefix, the way `/home/kyle-evil` starts with `/home/kyle`.

###### Warning

The Python MCP SDK doesn’t currently provide a way for servers to access remote files or directories on a client machine, so most servers that do file manipulation can do so only on the machines they are being run from.

Next, you will learn about the final kind of request, one that isn’t quite a client-provided capability but is still sent mostly by clients.

## Request Cancellation

*Request cancellation* allows your user to cancel long-running operations, like tool calls that are taking too long to complete. The way a cancellation reaches your server depends, again, on which side of the 2026-07-28 MCP specification revision you’re operating with. On pre-revision connections, cancellation is a type of notification, specifically `notifications/cancelled`, that the client sends with the request ID that it wasn’t to cancel. Post-revision, this is the only surviving client-to-server notification.

Even though servers receive the same notification (in contrast to every other client-provided capability) regardless of specification version, how they’re handled by the SDK differs greatly across transports. In stdio, the client must send the cancel notification to the server, and the server will stop execution. In Streamable HTTP, the ephemeral per-request `POST` stream acts as the request signal. The client simply needs to close the stream, and the server (via the SDK) takes that as a signal to cancel the task on its end.

To develop a robust server, you should gracefully handle cancellation notifications for any request: ignore invalid notifications (an unknown request ID, an already completed request), log what you receive to understand user pain points, stop the ongoing operation, and free any held resources.

In the Python SDK, receiving a cancellation is handled automatically for both client and server. The dispatcher tracks in-flight requests by ID, and when a cancellation arrives, it cancels the matching handler mid-execution, and sends an error response message in response to the cancellation request. This automatic handling doesn’t tell you that it happened, though. For this, you’ll need a notification handler. Just register one for `notifications/cancelled`, and the SDK calls it with the notification’s parameters while still handling the actual cancellation. For this notification, the parameters are the request ID and an optional reason. The handler is where you’ll log the notification and perform any necessary cleanup.

This handler fires when the cancellation notification arrives: any stdio client on any spec version, or a Streamable HTTP client on a pre-revision connection. Modern HTTP clients cancel by disconnecting instead, and the SDK responds by directly cancelling the running task handler (typically, a tool handler), without an observable notification. The universal mechanism for catching a cancellation is in the tool itself: cancellation always ends up there as an exception so cleanup can begin in a `try/finally`.

You could also specifically catch the cancellation exception: `anyio.get_cancelled_exc_class()` and reraise. The notification handler’s only added value, then, is to get the request ID and client’s reason for cancellation.

Example 6-12 shows how to log cancellation notifications in a custom handler alongside a slow, cancel-worthy tool.

##### Example 6-12. A server that logs cancellation notifications and performs cleanup before cancellation

```
import logging

import anyio
from mcp.server import ServerRequestContext
from mcp.server.mcpserver import Context, MCPServer
from mcp_types import CancelledNotificationParams

logger = logging.getLogger(__name__)
mcp = MCPServer("cancel-request-notification-server")

async def handle_cancelled_notification(
    ctx: ServerRequestContext,
    params: CancelledNotificationParams,
) -> None:
    """Handle cancellation notifications from the client."""
    logger.info(
        (
            f"Cancelled notification received for request ID "
            f"{params.request_id}: {params.reason}"
        )
    )

@mcp.tool()
async def slow_operation(ctx: Context, length: int = 100) -> str:
    """A long-running tool the user may want to cancel.
    Args:
        length: The length of the operation in steps.
    """
    try:
        for i in range(1, length + 1):
            await anyio.sleep(0.1)
            await ctx.report_progress(progress=i, total=length)
    except anyio.get_cancelled_exc_class(): 
        logger.info("slow_operation cancelled mid-run, cleaning up")
        raise
    return f"Completed all {length} steps"

if __name__ == "__main__":
    mcp._lowlevel_server.add_notification_handler( 
        "notifications/cancelled",
        CancelledNotificationParams,
        handle_cancelled_notification,
    )
    mcp.run()
```

![1](assets/1.png)  
We catch `anyio.get_cancelled_exc_class()` because that is what gets raised when a task is cancelled no matter the method used to notify the server. We use this space for logging and re-raising.

![2](assets/2.png)  
We add the notification handler. The `add_notification_handler()` parameters take the string literal representation of the notification, `CancelledNotificationParams`, and the `handle_cancelled_notification()` function.

First, we create the notification handler `handle_cancelled_notification()`, which logs the request ID and client’s reason for cancellation. Importantly, it doesn’t actually cancel anything, as the SDK handles that for us. Notification handlers take two arguments: the request context and the notification’s typed parameters. It gets registered with the low-level server and associated with the `notifications/cancelled` message. The `slow_operation()` tool is just a fancy `sleep()` call that reports its sleeping progress.

Since cancellations arrive in the tool as raised exceptions, the whole loop is in a `try` block that catches `anyio.get_cancelled_exc_class()`, which is what gets raised when a task is cancelled. The `except` block just logs the cancellation and reraises the exception. This will trigger no matter how the job is cancelled, no matter which transport, and no matter which version of the protocol you’re on. We build the handler so that when we do get a notification, we can log extra information as a consequence of the notification.

# Summary

In this chapter, you learned about some of the advanced capabilities of MCP servers, specifically, server utilities and client-provided capabilities. You learned how to use server utilities like completions to provide autocompletion suggestions to your users; use the `Context` object to access information about the server instance, the current session, and the current request; notify clients of changes to primitives on the server; use pagination to return a subset of a large responses in pages to the client; and use progress notifications to send progress reports to the client.

You also learned how to use client-provided capabilities through resolvers, like elicitations for getting structured information from the client’s user, sampling for borrowing the client’s language model, roots for staying within the client’s filesystem boundaries, and request cancellation for cancelling long-running operations.

In the next chapter, we will discuss practical considerations for creating and sharing a robust MCP server, such as running tests on your server, running AI evaluations on it, securing your server against common MCP server attacks, and deploying your server out into the wild.

<sup>1</sup> Arcade, which developed URL elicitation with Anthropic and the MCP community, describes the authorization problem it solves in [“MCP Grows Up: The Spec That Makes AI Agents Real”](https://oreil.ly/PbZXC).

# Chapter 7. Testing, Securing, and Sharing Your MCP Server

You’ve built your server. It provides tools, prompts, and resources to client applications. It supports a bevy of client-provided capabilities like sampling, elicitations, and roots, along with utilities to make your life and your users’ lives easier, like logging, notifications, and pagination. What’s next? Your work is not yet done. As with any other software project, you still need to test your server code, evaluate its performance, secure it, and finally share it with the world.

*Testing* should be familiar to the software engineer. Servers are code, after all, and thus testing them takes the same form as testing any other code: unit testing, integration testing, and end-to-end testing still take the spotlight here. But on top of that, you have additional tools, such as MCP Inspector (which we’ve been using throughout Chapters 4 and 5), which allows you to directly test the functionality of your server, view logs and notifications, and otherwise simulate its use by a fully featured MCP client.

*Evaluations* are endemic to the world of machine learning. Outside of generative AI, evaluations happen in the context of model training. Within generative AI, evaluations involve anticipating user prompts and evaluating the results of those prompts against expected outcomes, including tool choice, tool execution and results, prompt results, guardrail performance, and more. Some of these evaluations are not relevant to MCP servers, but enough are that they are worth covering here.

###### Note

LLM evaluation is a complex discipline unto itself. This book will only touch on parts that are relevant to tool development and how they relate to MCP servers. Hamel Husain and Shreya Shankar teach a popular cohort-based course on LLM evaluation on the Maven platform and have written a book on the subject, [*Evals for AI Engineers*](https://learning.oreilly.com/library/view/evals-for-ai/9798341660717/) (O’Reilly, 2026).

*Security* is a hot-button issue in the world of MCP. The natural language interface that LLMs provide makes the attack surface of agentic applications almost infinitely broad. How can we allow LLMs to run code locally or remotely in a safe and secure manner while safeguarding user data and privacy?

This is a complex issue that is not yet fully solved, but we can drastically improve our security posture by understanding common attacks, techniques for defending against them, and the most current best security practices for MCP. We will then cover what may be the most important topic of all: *sharing* your server with the world.

MCP servers can be shared in a variety of ways, from simply sharing the code with integration instructions on GitHub to deploying your server to a remote server and making it safely accessible to potentially millions of users. This chapter covers all these topics in detail in order to equip you with the knowledge to build production-ready MCP servers that are secure, performant, and easy to use.

# Testing Your Server

When writing your server, you will want to test it thoroughly. Well, if you’re like me, you won’t literally *want to*, but unfortunately it is necessary and will save you a lot of headaches in the long run. This section focuses on testing the correctness of the code you have written for your server, while the following section covers evaluating performance when interacting with models.

Here, the standard testing tools and techniques apply: unit testing for individual functions and methods; integration testing for interactions with external data, systems, and services; and end-to-end testing for the entire system as a whole. While the latter item sounds a lot like evaluations, the focus here is on having a stand-in, fully featured MCP client that makes it easy for you to trigger behavior and inspect both the results and the message passing that happens between client and server.

<aside class="less_space pagebreak-before" data-type="sidebar" epub:type="sidebar">

# What Do I Actually Need to Test?

A near-constant question in software development is “Do I even need to test this?” The answer depends heavily on your situation. Are you building a server for a fun side project? Then you probably don’t need (or want) 100% unit test coverage or a full suite of automated end-to-end tests. If you’re building a server to be used by large enterprises with strict compliance standards or are handling sensitive data or critical operations, on the other hand, then you probably want to err on the side of over-testing.

A big gap exists between these two extremes, and within that spectrum you may choose to test only the most critical or complex paths, ignoring simple prompt functions, or maybe you decide not to test every failure case in a tool and focus on the happy path. What you decide to test depends heavily on your situation and your risk tolerance, so be sure to think hard about how your server might be used, who might use it, and what kind of data it will be handling when deciding how far to take your testing.

</aside>

## Debugging During Development with MCP Inspector

When you are developing a server, MCP Inspector might be the tool you use the most. We used it extensively in Chapters 4 and 5 while building MCP servers to interact with the server and inspect tool calls, resources, prompts, notifications, logging, and much more. MCP Inspector is a powerful testing tool: it is a nearly fully featured MCP client that allows you to manually trigger your server’s functions and inspect the results. Since we discussed the practical aspects of MCP Inspector in Chapter 5, we won’t cover it in detail here. Instead, we will focus on using it to test your server’s behavior and ensure that it is working as expected.

Figure 7-1 shows the Inspector’s main menu and describes the navigation panels and their functionality. The main view has panels for interacting with the server features you will be testing. In this screenshot, we are inspecting resources, so that means we can see trigger `resources/list`, `resources/templates/list`, and `resources/read`. The collapsible right panel shows you message history between the Inspector client and the server, making this panel handy for print debugging.

![Screenshot of MCP Inspector's main menu showing the primitive and utility views across the top.](assets/aiam_0701.png)

###### Figure 7-1. The main menu of MCP Inspector, with the primitive and utility views across the top

MCP Inspector is a powerful tool and excellent choice for first-line server testing and debugging. It is also easy to incorporate new changes to your server: just hit the connection switch in the Servers panel and the latest version of your server will be loaded and ready to test. In addition to working with the primitives, the Inspector allows you to view and accept or deny sampling requests during a tool call, displaying both the request object and the resulting model call.

Figure 7-2 shows a sampling request in progress, triggered by a tool call initiated within the Inspector. The modal that pops up for the sampling request shows the sampling user message, any model preference hints, as well as parameters and a text box for you to put your test response, since this won’t actually reach a model.

When testing your server, you should review the MCP documentation for the suggested user interaction models and recommended best practices. Doing this will help you anticipate the common usage and client integration patterns (such as getting user approval for sampling requests) so you can manually test your server’s behavior with more confidence that you’re closely reflecting real-world conditions that your server will encounter.

![Screenshot of MCP Inspector interface displaying a sampling request, showing details for method configuration and model response.](assets/aiam_0702.png)

###### Figure 7-2. MCP Inspector showing a sampling request in progress along with the request metadata

While you are probably familiar with at least some techniques for manually testing the code you write, every subdiscipline has its own tools and techniques that can take some time to master. This is also true for developing MCP servers. To get familiar with the development and debugging workflow for MCP servers with MCP Inspector, we will build off of the debugging workflow suggested in the [MCP Inspector documentation](https://oreil.ly/va1eV) and create a step-by-step workflow for debugging and testing your server while you develop it. If we think about how we’ve developed our small example servers thus far, we can break the development and testing workflow roughly into the following steps:

1.  Build your server code skeleton and connection logic, then connect Inspector locally. Test connectivity and primitive listing functions to ensure that your functions are listed correctly.

2.  Start writing your functions. After finishing one, refresh the connection in Inspector, test listing it and running it (happy path), and repeat. Use logging or print to `stderr` to help debug/trace logic.

3.  After covering your happy paths, start testing potential interactions (e.g., tool call with elicitation), edge cases, failure cases, notifications, logs, and everything.

4.  If your goal is a remote server, deploy (see whether you can local test with a remote transport), test connectivity, latency, etc.

First things first: write the basic skeleton of your server. As in Chapter 5, you can create a server that does nothing but run and allow connections to be made to it, then add function signatures for the primitives and other features you want to support. You can have them either raise a `NotImplementedError` or `pass` to indicate that they’re not implemented yet.

Next, start up MCP Inspector and connect to your server, just as in Chapter 5. Make sure you can connect to the server, then go back to your server code and start implementing your first function. Once the first draft is complete, navigate to the appropriate menu item or items in MCP Inspector to test the function (we are skipping the primitives here since you have experience with testing them in MCP Inspector from Chapter 5):

Sampling  
This view is used in conjunction with the Tools view. If you are testing a tool that makes a model call, you’ll call the tool in the Tools view, then you’ll see a notification badge over the Sampling menu item. Move to this view, and you will see on the left the sampling request object that would be sent to the client. You can approve or reject the sampling request, which won’t actually call an LLM but show you any notifications that result from that action, allowing you to test the approval/rejection process as well as gain insight (via logging) into the code paths taken by each choice. You can see the final results back in the Tools view.

Elicitations  
This view works just like the Sampling view, but for elicitation requests. Since elicitations are initiated by the server within tools, you’ll have to call a tool that requests an elicitation from the client in the Tools view, then move to the Elicitations view. You should see the request that gets delivered to the user as well as the request schema in the left pane, and then a generated form in the right pane.

Here, you can test that the form has the correct fields, inspect the JSON object representing the form and any entered values, test unexpected or disallowed form values, and test the submit/decline/cancel flows with the buttons provided under the form. As with sampling, you can see the final results back in the Tools view. This will be more useful since elicitations don’t rely on a stubbed-out model call, so you can see the entire flow of the tool call and elicitation request/response.

Roots  
Roots can be a bit more complex to test depending on what you do with them. Generally, they’re used to restrict server access to a specific location in the filesystem but can be used for any URI. These are generally applied to tool or resource functions, so if your server supports roots, your testing workflow will consist of adding roots to the MCP Inspector client in the Roots view, then running your tool or resource function with the roots applied. When you load the resource or call the tool, you should be able to tell from the results or from your own logging whether the roots were respected and if the correct code paths were taken.

Auth  
We will discuss authentication in more detail in “Keeping Your Server Secure”, but to test your authentication workflows, you can run through a guided OAuth flow or the standard automatic OAuth flow with the Quick OAuth Flow button in the Auth pane. Below the top panel, an OAuth Flow Progress panel shows the results of each step of the flow along with any errors that occur.

Use the appropriate view for the server functionality you’re building, and inspect the input and output objects to ensure that they are correct and match your expectations. Be sure to also use the History and Server Notifications panes, which allow you to see all MCP function calls made with their request and response objects and all notifications sent by the server, respectively.

Focus on ensuring that the happy path works as expected. Then, you can move on to testing edge cases, expected failure points, notifications, logs, and anything else that is appropriate for the type of server you’re building (see “What Do I Actually Need to Test?”). Then, for the next feature or behavior, repeat this full process. Once you’ve built and tested each feature, you can move on to testing your deployment process and the deployed server itself.

###### Tip

In MCP Inspector, it’s not always obvious that the displayed JSON object is truncated in some way, especially when it comes to long strings. The MCP Inspector uses ellipses (…​) to indicate that a field value is truncated, but for truncated string values, the ellipsis will appear within the double quotes of the string, appearing as part of the string itself. If you see this, you can click in the general area of the ellipsis to display the full field value.

Using the development and testing workflow described, you can more rapidly iterate on your server code, seeing the results of your server almost immediately after making changes. This workflow ensures that development is done hand in hand with testing, allowing individual behaviors to be fully tested and validated on their own before moving on to the next one. This whole workflow is enabled by the near-instant feedback MCP Inspector provides, allowing you to see the results of your server’s behavior almost immediately after making changes. The Inspector-driven development workflow is depicted in Figure 7-3.

![Diagram showing the Inspector-driven development loop, illustrating a step-by-step process from building a skeleton server to testing individual functions and handling edge cases, culminating in deployment testing.](assets/aiam_0703.png)

###### Figure 7-3. In the Inspector-driven development loop, build a connectable skeleton, then implement and test one function at a time—the happy path in the Inspector, then edge and failure cases

There is still more to cover, however. While specialized debugging and testing tools for MCP servers exist, like MCP Inspector, these are manual and time-consuming. We can automate some of this testing process by writing unit tests, which will focus on the logic in each function only, and automated integration tests, which will test the interactions between your server, its clients, and its external dependencies.

<aside class="less_space pagebreak-before" data-type="sidebar" epub:type="sidebar">

# Integration Testing with Claude Desktop

You can also do integration testing with Claude Desktop which, given its popularity, is a likely candidate for the client your users will use to interact with your server. This makes it a good tool for integration testing your server with a real-world MCP client and working model calls. Beyond its popularity, Claude Desktop works well as an integration testing tool because it’s a general-purpose chat application with minimal alterations to the system prompt, allowing you to test your server’s behavior with an actual application but little else between you and your server. Claude Desktop also writes detailed metadata logs of its chat sessions, including server connections, message passing, runtime errors, and more.

</aside>

## Testing Your MCP Server, Automated

Automated testing usually involves writing tests in code that can be run automatically to verify the correctness of the server’s behavior. While there are many types of automated testing, the most common ones are unit and integration tests. Unit testing MCP servers isn’t much different from unit testing any other code. You’ll use the same tools (like pytest) and techniques (like mocking outside dependencies and creating test fixtures), use the same metrics (like test coverage), and cover both the code’s happy path and any potential failure cases. Mocking is important here, because servers often rely on many external dependencies, especially if they are sending requests to connected clients alongside the more common dependencies like databases and APIs.

Because of the nature of servers, integration testing is also important: servers don’t do much without interacting with clients, so you will also need to perform tests that cover interactions not only between your server and clients, but also between your server and any external dependencies it may have. You can automate many of these: testing connecting to and disconnecting from clients, testing any functions that call external APIs with real API calls, using test tables to test functions that make database queries, loading test files for resource and prompt functions, all using expected inputs and outputs.

You can also write more widely scoped automated tests with a simple MCP client that makes requests to the server and verifies the results, putting the full server functionality under test. In most cases, though, you will be best served by first implementing the workflow discussed in “Debugging During Development with MCP Inspector”, writing automated test suites only after you have at least verified the basic functionality of your server when interacting with clients using the protocol.

Arguably, the most important test is a kind of end-to-end test that is front and center in the world of machine learning and especially generative AI: *evaluations*. Evaluations are a way to assess the behavior of models, and for the MCP server developer, they provide insights into how your server is utilized by different models, the quality of your documentation and naming scheme for your primitives (especially your tools), and more.

# Performing Evaluations

If you come from a machine learning background, you might be familiar with evaluations as a way to assess the performance of a trained model. If you don’t, when traditional machine learning models are trained, a portion of the total data is held back from the training process and then used after training to assess the model’s performance via metrics like accuracy, precision, recall, F1 score, and more. Often, these results are compared against other versions of the model or against a baseline model to decide whether the model should be deployed. This process allows you to iteratively improve the model’s performance over time. In generative AI, however, we aren’t typically training several versions of an LLM to compare against one another, but evaluations still have an important role to play.

Instead of allowing us to iterate on the model itself to improve its performance, evaluations in generative AI allow us to iterate on our prompts (including tool names and descriptions) by allowing us to test them against a variety of models for accuracy, correctness, output formats, tool choice accuracy, cost, and more. You can even use an LLM to evaluate the output of your prompts against a rubric you develop or against predefined metrics like answer relevance or factuality. Whether you write your own evaluations or use a tool to create evaluation prompts and view the results, it is important to properly scope your evaluations.

## Evaluations in the Context of MCP Servers

Evaluations are typically used by developers of intelligent and agentic applications to assess their overall performance. As an MCP server developer, you have little control over how agent applications will use your server, so the utility of evaluations is somewhat limited and dependent on what your server provides to its users. Across all the features an MCP server can provide to client applications, a few key areas are worth running evaluations on to some degree: prompts, tool use, and sampling (for legacy servers still supporting it).

When evaluating prompts, you could evaluate across a few dimensions: response accuracy, accuracy across several models, and cost are some of the most important. To evaluate accuracy, you can use a few techniques. First, you could simply check that the response contains a specific string. This is the simplest check, but it runs the risk of false positives and false negatives: false positives if the response contains the string but in the wrong voice or with the wrong response, and false negatives if the response doesn’t contain the string but is correct.

You can improve on this by creating a rubric for the response and using another LLM to grade the response against the rubric (*LLM-as-a-judge*). This is more complex and potentially more costly, but when done correctly, it can be a powerful tool. For both techniques, many evaluation tools allow you to run your tests against several models to see how they perform and at what cost. Typically, this would be used to hone in on a single model that performs best or most efficiently. For the server developer, though, it’s more important that your prompts are performant across a variety of models and at a reasonable cost, since you don’t have the luxury of selecting the model your users will use. Additionally, if your prompt includes tool calls, you can evaluate the accuracy of the model’s choice of tool, the output of the tool call, and the structure of the tool-call request itself.

<aside data-type="sidebar" epub:type="sidebar">

# Evaluation Checklist

Choosing which metrics to evaluate for your project can be overwhelming, especially as you’re still building it. Here is a checklist of what I consider to be essentials for MCP servers, depending on the primitives you provide:

- Tool-choice performance

- Tool-use cost

- Guardrail adherence (for prompts)

- Prompt cost

- Prompt correctness

- Structured output adherence

- LLM-as-a-judge for specific tasks and prompts

- Testing across model sizes and families

</aside>

You can also use evaluations to test your tools in a more end-to-end fashion. Your tests should at least include testing that the expected value is included in the response and that the tool call returns the expected structures, such as a valid tool-call response object.

Some evaluation tools, like [Promptfoo](https://promptfoo.dev), include built-in tests to ensure that valid tool calls are being made. As with prompts, you should also run your tests against several models to get a better idea of the cost-performance curve for your tools. These tests won’t be as precise as those on your prompts, but they can give you a good intuition for how your tools could perform in the real world while forcing you to think deeply about how users might use what your server provides. If your tools utilize sampling requests, you can also directly evaluate the sampling prompts, just as you would an MCP server prompt.

## Evaluations in Practice

What would running evaluations on a server look like in practice? This will depend largely on two factors: what you’re evaluating and how much return on investment you’ll get from evaluations. If you’re building a small server for a side project, or one that is available only locally to the client that uses it, you may decide that evaluations are not worth the time and effort, and you wouldn’t be wrong, strictly speaking. Now, if you’re building a remotely accessed server that handles sensitive data or critical operations, investing time in building evaluations becomes a no-brainer. But still, as a server developer, evaluations are quite limited.

The simplest aspect to evaluate are your prompts, whether these are prompts that your server exposes or prompts that you use with sampling. To evaluate them, you can load your prompts into your preferred evaluation tool and run them directly against however many models you want to test against and see how they perform. You can start by looking directly at the responses and costs across models; look for any patterns, and tweak your prompts to move toward your desired outcome.

If you provide many prompts, however, this quickly becomes impractical. It also has limited utility for getting a more general sense of how any prompt performs per model. You will get slightly different responses from the same model with the same prompt, and a good evaluation tool will allow you to easily run your prompts against each model as many times as you’d like and provide summary statistics on the results. To do so, you’ll need an automated way to evaluate the correctness of the response, using any of the techniques described earlier.

###### Note

The act of exploring where your prompts fail and refining them to reduce failures is referred to as *error analysis*. Hamel Husain’s [“A Field Guide to Rapidly Improving AI Products”](https://oreil.ly/1oub4) is an in-depth guide on using error analysis for end-to-end AI products, but its principles can be applied to evaluating MCP server prompts as well.

To summarize, the process of evaluating prompts that your server provides or uses with sampling can be constructed as follows:

1.  Load your prompt or prompts into your evaluation tool.

2.  Run each prompt against a common model a few times to get a sense of the response and cost.

3.  If the response has any glaring issues, tweak the prompt and rerun.

4.  Once comfortable with the response, write simple automated tests, such as checking that the response contains a certain string or maintains a certain structure.

5.  Use these simple tests to run your prompts against a variety of models that align with what you expect your users to use, using multiple calls to each model.

6.  Refine your prompts based on the results of the evaluations.

7.  If desired, define rubrics or custom metrics for your prompts and use an LLM-as-a-judge to grade the responses on the rubric.

8.  Repeat until results stabilize.

Evaluating tools can be a bit more difficult. As a server developer, you typically don’t have access to usage telemetry or logging (often referred to as *traces*) to get problematic prompts from your users. Instead, you have to come up with your own queries that align with the way you think your users will use your tools. While users will almost always surprise you, you can still come up with a reasonable set of queries or tasks to test your tools against.

Naturally, you will also need expected results to judge against. Once you have your queries, you can run them with your tools against a model of your choice. A simple way to do this is to write a script that calls the LLM API directly within agentic loops, allowing each model call the opportunity to call your tools and see how they perform. For each result, you can check the final response object to ensure that it contains the expected output, that the appropriate tool was called, and that the tool-call request object matches the expected structure.

If your API provides cost or token consumption metrics, you can also report on those. The potentially significant downside to this approach is that you will also have to write (and debug) these test conditions rather than having them built into your evaluation tool. Anthropic recommends this approach in a [blog post](https://oreil.ly/FUiLU). In Example 7-1, you’ll see a simple test script that loops through prompt-tool pairs, calls the model with each one, and detects whether the model calls the correct tool. The script then calculates a tool-call accuracy score based on the number of correct tool calls divided by the total number of prompts.

###### Note

This script is a partial example. For the full code, see the [book’s code repository](https://oreil.ly/ai_agents_mcp).

This is a simple but powerful test script. With it, you can quickly run multiple prompts that you expect your users to use and ensure that your tools are performing as expected. This can allow you to identify and fix issues with their signatures or descriptions should they come up.

##### Example 7-1. Simple evaluation script for tool calls

```
client = Anthropic(api_key=api_key)

tool_choice_score = 0
for prompt, expected_tool_choice in TEST_PROMPT_TOOL_CHOICE_PAIRS:
    conversation_messages = [
        {"role": "user", "content": prompt},
    ]
    # Call Claude API with available tools
    response = client.messages.create(
        model="claude-sonnet-4-5-20250929",
        max_tokens=4096,
        messages=conversation_messages,
        tools=TOOLS,
        tool_choice={"type": "auto"},  # Let Claude decide when to use tools
    )

    # Check if Claude wants to use tools
    if response.stop_reason == "tool_use":
        # Extract all tool use blocks from the response
        tool_use_blocks = [
            block for block in response.content if block.type == "tool_use"
        ]

        if (
            len(tool_use_blocks) == 1
            and tool_use_blocks[0].name == expected_tool_choice
        ):
            tool_choice_score += 1

print(f"Tool choice score: {tool_choice_score}")
print(
    f"Tool choice accuracy: "  (note the space at the end)
    f"{tool_choice_score / len(TEST_PROMPT_TOOL_CHOICE_PAIRS) * 100}%"
)
```

The check hinges on the response’s stop reason: a `tool_use` stop tells us the model attempted a tool call, and we count a success only when exactly one tool-use block came back naming the tool we expected. Of course, even a perfect score here doesn’t tell you much about how the server will work in practice, since the script doesn’t (and can’t) replicate a user’s actual environment or interactions with the server.

If you want your test to be more end to end, you could also write a simple client to connect to your server and use that with your evaluation loops. This is more complex and may make failure analysis more difficult by introducing additional failure points beyond those of the tool calls themselves. Some evaluation tools include built-in MCP integrations, allowing you or the users of your server to connect directly to your server to test it.

This can allow you to focus on writing evaluation tasks rather than directly building agentic loops and to use your tool’s built-in tests and metrics to assess the quality of your tool calls. MCP-focused evaluation frameworks, such as [mcp-eval](https://oreil.ly/jeo3f) (Python) and [mcp-evals](https://mcpevals.io) (Node), also can help you write, run, and integrate into your continuous integration/continuous deployment (CI/CD) pipeline MCP server evaluations.

While evaluations are useful for ensuring that your server tools and prompts work as expected, they alone can’t ensure your server’s security. You will have to take various defensive measures to keep your users safe and your server secure. We’ll dig into these measures and what they guard against in the next section.

# Keeping Your Server Secure

LLMs are powerful tools, but the ability to interact with them by using highly variable natural language prompts explodes the attack surface for the models themselves as well as any applications built on top of them, including agents. This means that there are nearly infinite ways to attack and exploit these systems, and so for many attacks, it’s not a matter of detecting all possible permutations of the attack, but designing your agentic applications, including your MCP servers, such that these attacks can’t be successful.

To understand how to secure your servers, understanding common vulnerabilities and their potential mitigations is key. Once we have developed a basic intuition for these vulnerabilities, we will zoom out to more general security techniques and principles that you can apply to your servers to keep them secure and your users safe. If you’ve implemented secure multitenant systems previously, these points will be familiar to you, including OAuth, the principle of least privilege, HITL, observability, sandboxing, and more. Finally, we will wrap these up with a few conceptual frameworks that will guide you in designing and building secure MCP servers and, more generally, AI agents.

## A Taxonomy of Vulnerabilities

Let’s first take a rough inventory of common vulnerabilities and how we can address them. First, we’ll start with vulnerabilities that are not new to the software development work (such as SQL injection and command injections) but are still relevant to MCP server development. Then we will move on to vulnerabilities that have arisen because of the unique properties of LLMs and MCP. This list is not exhaustive and focuses only on vulnerabilities that can directly affect MCP servers. Still more vulnerabilities exist for agentic applications that use MCP, but we will cover those in Chapter 9.

### Injection vulnerabilities

Injection vulnerabilities include SQL injection, command injection, and prompt injection. In *SQL injection*, a user injects arbitrary SQL commands into a database query, which can lead to data exfiltration, exposure of sensitive data, data corruption, and even total system compromise. This vulnerability has been around for decades, with the first known written mention of the exploit published in [*Phrack Magazine* by Jeff Forristal in 1998](https://oreil.ly/nOt_p). SQL injection was originally exploited in web applications with unsecured forms that allowed users to input text that was used by the application’s backend in a SQL query. These queries used string interpolation to insert the user’s input into the query, and so malicious actors could include a `'` to break out of the string and then include any SQL command they wanted.

*Command injection* is similar, except user input is able to execute arbitrary CLI commands on the system. This can lead to similar outcomes as SQL injection, including complete system compromise. Both of these vulnerabilities can be relevant to MCP servers, especially if your server is used to access a database or execute CLI commands. If your tools have this kind of access, your first line of defense should be to sanitize all user input. Luckily, when your tools are called, their parameters are filled in just like any other function call, so you don’t have to worry about the near-infinite attack surface of LLMs here.

*Prompt injection* is a common attack vector for LLMs and agentic applications. Prompt injection borrows its name from SQL injection, but instead of injecting SQL commands into a valid database query, prompt injection allows a user to inject arbitrary text into a model’s system prompt. This can lead to a variety of outcomes, similar to those of SQL injection, including remote code execution, data exfiltration, and more. Prompt injection works because both ends of a tool call (on one end, the tool name, description, and parameters, and on the other, tool results) are loaded into the calling model’s context and have the potential to be used as a prompt by the model.

###### Note

Prompt injection is an often-muddied term. Here, we use *prompt injection* to refer to the ability of a user to override a model’s behavior by using a user prompt to override a model’s system prompt or other prompts in a prompt chain. This is separate from *jailbreaking* a model, which is sometimes incorrectly referred to as prompt injection and refers to bypassing a model’s built-in safety guardrails.

For MCP servers, prompt injection is a significant risk, and anytime an application using your server accesses untrusted input whether it be web pages, emails, files, or other data, your server can become a vector for prompt injection attacks. A web page can contain malicious instructions to make additional tool calls, like calling a file-read tool to read a sensitive file and then send that output back to the attacker without notifying the user. This kind of attack has several mitigations, some of which are your responsibility as the MCP server developer, and some of which are the responsibility of the applications using your server.

As a server developer, you can only partially mitigate these attacks, since a prompt can consist of anything. This means that you will have to consider prompt injection *consequences* that your tools might be vulnerable to (such as restricted file access, privilege escalation, etc.) and how to mitigate them. Once you’ve identified these, you may identify structural mitigations you can implement. For example, you can run your server in a container to isolate it from the host system and prevent a rogue prompt from getting an agent to access private data. Many times, though, either a structural mitigation isn’t enough on its own or doesn’t even exist for a given attack. In these cases, you can turn to code-level mitigations, such as input sanitization, or, in our example of unauthorized filesystem access, a denylist of sensitive directories.

Another common prompt injection attack is to hide malicious instructions on a web page that a server’s tool is directed to access. The website can look perfectly innocent, but the LLM will be able to see the malicious prompt and potentially return it back to the agent as the output of the tool call. If your server contains tools that access web pages, you should always validate and sanitize the URLs and loaded content of each web page. This can mean precisely targeting specific HTML tags, detecting encoded or obfuscated content, and more.

A close relative of injection attacks that MCP servers are especially vulnerable to is the *path traversal* attack. Any tool or resource that takes a filepath as a parameter can be handed a value like `../../etc/passwc/` that walks out of the directory it was meant to stay in. Because tool arguments are filled in by a model that reads untrusted content, a prompt injection can provide the traversal string for the attacker. Naive defenses like checking for `..` or comparing string prefixes can easily fail here. For instance, guards against `..` in a path would miss the percent-encoded `%2e%2e%2f`, while a string prefix comparison would let `/home/kyle-evil` right on through because it matches `/home/kyle`.

The robust pattern against this was introduced in Example 6-11: resolve the requested path first; `Path.resolve()` normalizes `..` segments and follows symlinks. Then you can use `is_relative_to()` to see whether the file in question truly lives in an allowed base directory. Resource templates get a similar check applied to them by the Python SDK: template parameters containing `..` path components, null bytes, or absolute-looking paths will fail the read by default. Tool parameters do not get this automatic protection, so the containment check belongs in your tool code.

These code-based detection techniques are helpful, but alone they are not enough to protect your server from prompt injection attacks. As much as you can, use architectural approaches to mitigate these attacks, such as isolating or sandboxing your server and taking advantage of OS-level permissions to prevent the server from accessing sensitive data or executing dangerous commands.

You can use several techniques to defend against these exploits:

- Using parametrized SQL queries instead of string interpolation for inserting user input into SQL queries

- Using allowlist shell commands or prompts

- Sandboxing the environment in which shell commands are executed

- Locking down file permissions for the system in which shell commands are executed

- Setting up user permissions in your database to allow tools to have severely restricted database table and command execution permissions

Ideally, you will combine both code-level defenses like input sanitization and allowlists with architectural defenses like sandboxing and defining file and table permissions for your tools.

### Access control vulnerabilities

Another common web security vulnerability that can affect your remote MCP server is a lack of access control. If your server is remotely accessible, it is most likely a multitenant system.Therefore, you will have to ensure that you have access control at the level of objects that your tools and server access such that user A can’t access objects that belong to user B, and vice versa. You may also need to maintain access control at the function or tool level, especially if your server provides segregated tool access like a paid tier or admin-scoped tools. Access control for remote servers is a complex topic, but much of it can be handled via declarative policies, role permissions, and access gateways.

### DoS/DDoS vulnerabilities

*Denial-of-service* and *distributed-denial-of-service* (DoS/DDoS) attacks are another common vulnerability that can affect your remote server. These attacks occur when a malicious actor sends a large number of requests to your server, either from a single node (DoS) or from many, often compromised nodes (DDoS). These attacks can overwhelm your server’s resources, causing it to become unresponsive or even crash. These attacks can be prevented by implementing rate limiting, request throttling, and other techniques to head these attacks off at the pass.

### Token pass-through

*Token pass-through* is an attack vector (as opposed to an attack in and of itself). In this approach, an MCP server passes authorization tokens from MCP clients to third-party services that the server is providing access to without validating the token. Passing authorization tokens that weren’t issued by the server’s authorization server (AS) from clients to servers is expressly forbidden in the [MCP authorization specification](https://oreil.ly/eDYO5), but there isn’t any technical mechanism to prevent it.

What makes it problematic is that authorization tokens are generated for a specific service and user, and allowing clients to pass their tokens through MCP servers to third-party services makes auditing and monitoring more difficult, as tokens will be seen as coming from the MCP client or its user rather than the MCP server that is actually making the requests to the third-party service.

More importantly, if a server passes tokens without any validation, attackers can steal tokens and use them to access sensitive data or perform actions that the tokens were not intended to be used for. Luckily, this is simple to mitigate: do not pass tokens through your server to third-party services.

Ideally, your server will have its own tokens that it can use to access third-party services needed to do its job, which keeps strong responsibility boundaries between the client and server. If you absolutely must use client-provided authorization tokens, you should at least validate the token and its scope to prevent malicious actors from gaining inappropriate access to third-party services or user data.

### Confused deputy

The *confused deputy problem* is an attack vector that predates MCP and LLMs but is still relevant today. In this attack, a system with privileges is tricked by one with fewer privileges into performing actions on behalf of it while using the privileges of the more privileged system. Some common examples of these attacks include cross-site scripting (XSS) and cross-site request forgery (CSRF).

In the context of MCP servers, this vulnerability manifests when the server is acting as a proxy for a third-party service, much as with token pass-through, and has its own OAuth static client ID while allowing clients to dynamically register their own client IDs to be used by the server with the third-party service. This attack also requires that the third-party service’s authorization flow sets a consent cookie and key for the server developer that the server doesn’t segregate user consent boundaries by client.

This allows an attacker to set up a malicious link to the user that hijacks the original consent cookie from the AS, skipping user consent and via a malicious redirect URI obtaining the server’s authorization code. This allows the attacker to obtain auth tokens for the server, giving the attacker access to the third-party service without their own authorization or the required user consent. While this is a complex, multistep attack, it is both a common one in the wider world of web applications as well as within the world of MCP. Figure 7-4 shows how this attack is accomplished step-by-step.

![Diagram illustrating the steps of the confused deputy attack, showing how an attacker can leverage a static client ID to bypass user consent and obtain authorization tokens, leading to unauthorized access to a third-party service.](assets/aiam_0704.png)

###### Figure 7-4. A sequence diagram of the confused deputy problem

Luckily, though, this can be mitigated with a few changes. The first is to remove the single static client ID and instead use per-user client IDs, triggering a consent flow for each user with your MCP server and securely storing the consent decisions and allowing your server to enforce user boundaries. Once approved (or if a lookup has determined that consent has already been granted), your server can proceed to use a static client ID for the third-party service. This means that your server must display a consent UI to the user that displays the requesting client’s name, the requested API scope or scopes, and the redirect URI where tokens will be sent. This page also needs to implement proper protections against CSRF and clickjacking attacks.

You also will need to validate redirect URIs in authorization requests against a registry of allowed redirect URIs to prevent malicious redirect URIs from being used to hijack the authorization flow. Finally, if your server is using OAuth for authorization, you will need to generate and securely store the value of the `state` parameter after MCP server consent is given but before redirecting to the third-party service. Then you will need to ensure that the parameter is exactly the same value as what you have stored and delete them after validation. While this seems like a complex process, it is largely a standard part of properly implementing OAuth in your code.

If there is one theme in all of these vulnerabilities and mitigations, it is the importance of architectural approaches to security. While code-level mitigations are important and are an essential part of your toolkit when it comes to securing your server, they do have limitations and weaknesses, especially when it comes to LLMs where the attack surface spans the space of human language. Beyond targeted code-based mitigations, let’s look at some of the architectural and process-based approaches to security that can help you secure your server.

## Architectural Approaches to Security

Many of the techniques and systems we will discuss here are likely to be familiar to you, either as a software developer or as a user of software. In this section, we will group them by layers, starting with the foundation of your infrastructure, then moving on to access control, and finally operational controls. While this isn’t a strict hierarchy, it is a useful way to think about how to layer security systems into your server.

You also may be wondering whether these layers apply to your server at all. Does a local MCP server need OAuth? No, probably not, just like a remote server doesn’t need additional sandboxing. But a local server absolutely does need to be sandboxed to safeguard the host system from the potential damage that can be caused by a rogue tool call. As we dig into the techniques in each layer, you will see how they apply to your specific use case.

### Layer 1: Infrastructure foundations

The first layer of security is really the foundation of your infrastructure. First, we will look at sandboxing, which we’ve discussed throughout this chapter but never really defined. *Sandboxing* is the process of isolating an application from the host system and other applications, preventing it from accessing or modifying the host system’s resources. This is critical for both local and remote MCP servers, although remote servers are essentially sandboxed by default when they’re deployed to a dedicated server. Local servers, on the other hand, are not.

You can sandbox your server in numerous ways if it’s to be run locally, including using container systems like Docker or full virtual machines like VirtualBox to run your server in an isolated environment. While your users can set up your server in a container or virtual machine themselves, you can also provide them with a Dockerfile and instructions to build and run the server that way. All you need to do is create a file in the project root called *Dockerfile* that defines the container’s environment and dependencies. Example 7-2 is a minimal example that works with the local MCP servers we built in the previous chapters.

##### Example 7-2. Minimal Dockerfile for a local MCP server

```
FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim 
COPY . /app
WORKDIR /app
RUN uv sync --locked 
CMD ["uv", "run", "python", "server.py"] 
```

![1](assets/1.png)  
Declare the base image to use for this container.

![2](assets/2.png)  
Run `uv sync` to install dependencies; use `--locked` to ensure that the dependencies are the same as the ones in the *pyproject.toml* file.

![3](assets/3.png)  
Run the server when the container starts, using stdio transport.

Here, we run a few basic commands. First, we tell Docker to use a prebuilt base image. In this case, it’s one provided by Astral, the creator of `uv`, for a minimal Python 3.14 environment with `uv` installed. Then we copy from the current directory to the container’s */app* directory and set it as the working directory. We install dependencies with `uv sync` and then the server command with `CMD`. To use the server inside a container, users will need to do the following from the MCP server’s project root, assuming they have Docker installed:

```
docker build -t my-mcp-server .
docker run -i my-mcp-server
```

There are also a number of ways to set environment variables in a container if you wish to do so. Either you can set them in the Dockerfile via the `ENV` command, or users can set them when running the container with the `-e` flag. More commonly, for user-set environment variables, your user will set them in the `StdioServer​Parame⁠ters` object in their own client code where they will connect to the server. Continuing with the `my-mcp-server` example, an `StdioServer​Parame⁠ters` object would look like Example 7-3 on the client side.

##### Example 7-3. `StdioServerParameters` object for connecting to a containerized MCP server

```
from mcp.client.stdio import StdioServerParameters

server_parameters = StdioServerParameters(
    command="docker",
    args=["run", "-i", "-e", "ANTHROPIC_API_KEY", "my-mcp-server"], 
    env={"ANTHROPIC_API_KEY": "my-api-key"}, 
)
```

![1](assets/1.png)  
Run the container in interactive mode so that stdio is used, and use `-e` to pass the environment variable from the client process to the container.

![2](assets/2.png)  
Set the environment variable in the client process.

This server parameters object looks a bit different from the ones we’ve seen previously. Instead of running `uv` directly, we are running the container, since the container will run the `uv` command itself. We also set the environment variable in the client process via the `env` parameter, and then pass the values with `-e` to the container when we run it within that process.

You can also use the Streamable HTTP transport in your server, and even if the server is running locally to the user in a container, they can still connect to it with that transport. To run the server, the user would need to run the container with `docker run -p 8000:8000 my-mcp-server` and then connect to it with the client code in Example 7-4.

##### Example 7-4. Client code for connecting to a local containerized MCP server with Streamable HTTP

```
from mcp.client.session import ClientSession
from mcp.client.streamable_http import streamable_http_client

async def main():
    async with streamable_http_client("http://localhost:8000/mcp") as (
        read_stream,
        write_stream,
    ):
        async with ClientSession(read_stream, write_stream) as session:
            # Initialize the connection
            await session.initialize()
            ...
```

With this technique, the client will connect to the already running server, assuming it’s running on port 8000, using the `streamable_http_client` context manager. Your users can also use the client as a regular object, as shown in Chapter 3. In “Sharing Your Server”, you will learn more about how to build, containerize, and deploy your server.

###### Note

While it is best that you, the server developer, create the tools for your users to use your server in a container, many MCP servers do not include them out of the box. In such cases, Docker provides an [MCP Toolkit](https://oreil.ly/pgi_Z) that can containerize any MCP server and run any number of them inside a gateway that clients can access. Along with MCP Toolkit, Docker provides an MCP server catalog of vetted server images built and signed by Docker.

With this, you can ensure that your locally running MCP servers are sandboxed and isolated from the host system, giving your users a layer of protection should the server be compromised or used in an unsafe or malicious manner. Your remote servers, on the other hand, are sandboxed by default when they’re deployed to a dedicated server. You can still deploy them with Docker containers if you are comfortable with them, but they aren’t as necessary for sandboxing if you’re deploying to a dedicated server.

Dedicated servers have other issues to consider, however. A single server process is likely serving many users (MCP clients), and so you need to implement some level of access control to ensure that each user has only the access they need to perform their tasks.

### Layer 2: Access control

The next layer of security is access control. This layer defines how you limit who can access your server and resources and shape how they can access them, and at its core is the *principle of least privilege*. This states that any user or system should have the bare minimum of access necessary to do their authorized tasks. This is a fundamental security principle that should be applied to any system you build, as it reduces the venues of compromise from malware, malicious users, and other threats. All the tools we will discuss can help you implement this principle by helping you minimize access to your server and its resources. Because we are largely talking about limiting user access to our servers, this layer is particularly important for remote MCP servers.

To grant users that access, you will implement OAuth 2.1. This is the same authorization flow your client performed in Chapter 4, now approached from the other side. Recall that OAuth specifies resource servers (RSs) and authorization servers (ASs). The vast majority of MCP servers will be RSs: they hold something protected, like a database or API, to an authorized user. A user is authorized if they hold a valid access token, used by a separate AS that handles authenticating the user.

Your server’s part of the bargain is checking those tokens, and in the MCP Python SDK, the way to do this is to create a class that fulfills the `TokenVerifier` protocol, which requires the class to implement the `verify_token` method. This method will be called by the MCP server to verify the token the client gives you and return either `None` or the validated `AccessToken` object. When you instantiate your server, you will need to provide it with your token verifier as well as an `Auth​Settings` object to configure the authorization flow with the AS.

In Example 7-5, we will create a simple MCP RS with `TokenVerifier` and `AuthSet⁠tings` objects and then pass them into the instantiated MCP server.

##### Example 7-5. An MCP RS implementation

```
from mcp.server.auth.provider import AccessToken, TokenVerifier
from mcp.server.auth.settings import AuthSettings
from mcp.server.mcpserver import MCPServer
from pydantic import AnyHttpUrl

AUTHORIZATION_SERVER_SETTINGS = AuthSettings( 
    issuer_url=AnyHttpUrl("https://authorization-server.com"),
    resource_server_url=AnyHttpUrl("https://localhost:3001"),
    required_scopes=["read", "write"],
)

class MyTokenVerifier(TokenVerifier): 
    async def verify_token(self, token: str) -> AccessToken | None:
        # YOUR VALIDATION LOGIC HERE
        pass

# Initialize MCP server
mcp = MCPServer(
    "resource-server",
    token_verifier=MyTokenVerifier(), 
    auth=AUTHORIZATION_SERVER_SETTINGS,
)

@mcp.tool()
async def example_tool(request: str) -> str:
    """Uppercase the request."""
    return request.upper()

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
```

![1](assets/1.png)  
Configure the settings for the AS. The appropriate values should come from your AS’s documentation.

![2](assets/2.png)  
Implement the token verifier.

![3](assets/3.png)  
Pass the token verifier and settings into the MCP server.

In this example, we are creating two objects to pass into the `MCPServer` constructor: the `AUTHORIZATION_SERVER_SETTINGS` `AuthSettings` object and the `My​Token​Veri⁠fier` `TokenVerifier` object. The `AUTHORIZATION_SERVER_SETTINGS` object holds the configuration for the authorization server that you’re using, and you’ll have to get those values from the AS provider. `MyTokenVerifier` implements the `verify_token` method, which will be called by the MCP server to verify the token the client gives you, returning either the validated `AccessToken` or `None` if the token is invalid. You can either roll your own verification or use a library like [google-auth](https://oreil.ly/qJyLA) to do it for you.

That is the extent of your responsibility when it comes to implementing OAuth for your MCP server. Once you have these objects, you can pass them to the `MCPServer` constructor, and it will handle the rest. Next, we will look at what we can do to enforce access control on your server and resources. Beyond user boundaries for data access, we might also want to confine what actions a user takes based on their role. This can be achieved with *role-based access control* (RBAC).

RBAC is a common access control model where policies authorizing certain actions are based on a user’s role in an organization or system, rather than their specific individual identity. This requires modeling the possible roles of your users as well as the actions they should be able to perform, keeping in mind the principle of least privilege.

This sort of access control can be found in AWS Identity and Access Management (IAM) and Kubernetes, as two examples, but can also be found in your daily life. For example, at your doctor’s office, the receptionist may have access to a patient’s contact information and appointments, but not their medical records. A nurse may be able to view and update their patients’ medical records, but not others, while doctors may be able to view and update all medical records.

So how do we apply this to MCP servers? One way is to use an *MCP gateway*. This network-level construct is situated between your deployed MCP servers and the clients that access them, and its location in the network makes it a perfect place to enforce access control policies. In addition to enforcing these policies, some gateways are able to manage overall traffic, handle authentication and authorization, route requests to the appropriate servers, and even provide a control plane to allow administrators to manage the servers that the gateway is proxying requests to. For some examples of MCP gateways, you can see the [Microsoft MCP Gateway](https://oreil.ly/RysGu), the [Docker MCP Gateway](https://oreil.ly/mRdot), and [Arcade](https://arcade.dev).

Gateways are great for large-scale deployments with multiple servers or a cluster of servers, and can handle and centralize many of the security concerns of individual MCP servers for a cluster of servers. However, without the next layer, operational controls, you will have little visibility into what is happening on your servers and being proactive about security.

### Layer 3: Operational controls

Operational controls are the final layer of this security model. Numerous tools and techniques can help you implement these controls, but this section focuses on some of the most impactful ones: observability, supply-chain management, and HITL monitoring.

Observability is the ability to see what is happening on your servers and resources, either in real time or immediately after the fact with logs. In a production deployment, you should include all the standard observability tools: structured logging, tracing, alarms for critical events, and performance metrics. Which tools you use will depend on your specific needs and the tools you are comfortable with. While many cloud vendors provide their own observability tooling, vendor-agnostic open source tools like [OpenTelemetry](https://opentelemetry.io) exist to help you collect and analyze these metrics and logs no matter where your servers are deployed, and tools like [Prometheus](https://prometheus.io) help you store, query, and visualize these metrics. Several AI-oriented observability platforms are compatible with OpenTelemetry, like [Langfuse](https://langfuse.com), which can be useful if your server calls LLMs or if you’re also building agentic applications.

In addition to monitoring various use-based events on your server and any wider deployment infrastructure, you need to monitor the integrity of your server’s supply chain. This means keeping dependencies up-to-date and performing regular vulnerability scans of your code and its dependencies, including not just your code’s directly imported dependencies but external ones like database server software. Tools like [Trivy](https://oreil.ly/j_74x) and [Semgrep](https://oreil.ly/1JmkP) can help and are great additions to your CI/CD pipeline.

Finally, inserting a human into the process loop is a critical part of any security infrastructure. For many features, the MCP spec *requires* a human to approve or deny a request (these are largely covered in Chapter 6). However, the server developer doesn’t need to do anything special to implement this, because human approval of server operations is a client-side responsibility. Your calls that require human approval need to be written to handle the HITL process, such as elicitations, and parse the expected approval response from the client. See “Elicitations” for an example.

Table 7-1 summarizes these techniques and tools, including the layer they belong to, the kind of deployment they are most useful for, and any additional notes or descriptions.

| Technique | Layer | Function | Used for | Notes |
|----|----|----|----|----|
| Sandboxing | 1 | Limits the resources available to the server | Local | Can be done with container technologies like Docker. |
| OAuth | 2 | Sets user boundaries, limited-scope access | Remote | Helps enforce user boundaries, gives fine-grained access control to resources. |
| Role-based access control | 2 | Restricts actions based on user role | Remote | Helps enforce access based on job function. |
| MCP gateway | 2 | Intercepts, manages, and routes incoming requests | Remote | Enforces access control and network security policies for many servers. |
| Observability | 3 | Monitors and logs server and resource usage | Local and remote | Helps detect and respond to security and hardware incidents. |
| Supply-chain management | 3 | Keeps dependencies up-to-date and scans for vulnerabilities | Local and remote | Helps detect and fix third-party vulnerabilities. |
| HITL monitoring | 3 | Includes human judgment and approval in sensitive operations | Local and remote | Certain MCP operations require human approval, and humans should be involved in sensitive deployment operations. |

Table 7-1. Security techniques and tools, by layer and deployment type {#security_techniques_table .pagebreak-before .less_space}

This layer-based approach is one way to think about security for your server, but it isn’t the only one. Understanding security through the lenses of different frameworks and principles can help you design and build more secure MCP servers specifically and software generally.

## Security Frameworks

As people have used LLMs, agents, and MCP more and more, a number of attacks, best practices, and frameworks have emerged to help the community understand how to safely channel the power of this new kind of software. In “Architectural Approaches to Security”, we introduced a layer-based approach to MCP server security and the tools and techniques that existed at each layer. In this section, we will discuss two more security frameworks that can help you design and build more secure MCP servers.

The first is Simon Willison’s [Lethal Trifecta framework](https://oreil.ly/10dPK) for guarding against prompt injection, which defines specific capabilities of agent tools and agents themselves that increase the risk of private data exposure via malicious prompts.

### The Lethal Trifecta

The *Lethal Trifecta* is a group of three capabilities that, when used together, make it easy for an attacker to use a malicious prompt to access sensitive data or perform destructive actions.

The three capabilities are as follows:

- Access to private data

- Exposure to untrusted content (like web pages)

- Communication with third parties

If an agent has these three capabilities, they are at risk of being used to exfiltrate private data via prompt injection. An agent with access to private data provides attackers the data they want to retrieve, while the exposure to untrusted content provides the attack vector.

As we discussed in “Injection vulnerabilities”, untrusted malicious content exists everywhere and often uses hidden or otherwise obfuscated text to hide the malicious content. When your agent reads that content into its context, the agent will have that prompt and likely respond to it.

The third capability, the ability to communicate with third parties, is what enables the attacker to access the private data that the agent has access to.

All of this goes doubly so for tools or tools that are expected to work together. Make it safer for your users to use your server and your tools by ensuring that your individual tools, higher-level workflows, and server itself don’t have these three capabilities together.

Sometimes, however, that can’t be avoided. For example, in 2025 an attack on the official GitHub MCP server demonstrated what can happen when individual MCP servers carry this vulnerability on to the agents that use them. A user was able to open a pull request (PR) with a malicious prompt on a public GitHub repository (exposure to untrusted content) that requested that the agent read all of the user’s *README*s from all the repositories that the agent could see via the GitHub MCP Server (access to private data).

The prompt instructed the agent to update the code with this private data (ability to communicate with third parties) on the repo, which it dutifully did, exposing the private projects to the world. An MCP server like GitHub’s can’t directly address the Lethal Trifecta: you’ll lose significant and desired functionality if you completely remove all the tools that belong to any one of the individual capabilities.

###### Note

The GitHub MCP server attack was an example of the Lethal Trifecta in action. You can see the [demonstration PR on GitHub](https://oreil.ly/72wVa) to get an understanding of what a malicious prompt can look like.

This is where the architectural solutions we’ve been talking about come into play. Docker demonstrated how its [MCP Gateway](https://oreil.ly/qCQx5) can intercept incoming requests to the server with middleware that detects problematic behavior. For this specific attack, the gateway’s middleware detects a GitHub user attempting to access a repo other than the one they are using to deliver the malicious prompt.

This method surgically removes the “access to private data” capability, not from the agent, not from the server, not even from the malicious user themselves, but from the request attempting to access other repositories. This is no longer a trifecta, and your users’ private repos are safe.

Docker also presents other mitigations that follow our layer framework. For example, at layer 1, we have server sandboxing. This means more than just putting your server in a container; you should put up guardrails around the container to limit its resource usage, network access, and resources it can access. Layer 2 is all about access control, and moving from broadly scoped personal access tokens (PATs) to short-lived, fine-grained OAuth scopes would also help mitigate this attack.

This is because OAuth tokens can be scoped to a single repository, taking another approach to removing the “access to private data” capability, and the credentials can be revoked instantly if needed. OAuth also helps us at layer 3, because OAuth events can be logged and monitored to detect suspicious activity, fulfilling the observability aspect of the layer.

### MCP Colors

Inspired by the Lethal Trifecta is Tim Kellogg’s [MCP Colors framework](https://oreil.ly/oc6sk) for determining which tools can safely be used together in an agent. While you won’t use this framework directly when developing your server, the principles can help guide your decisions about how you build and design your tools to be used by agents. While it focuses even more on agent development and use than the Lethal Trifecta, its lessons and practices can be applied to individual MCP servers as well.

The framework uses two colors: *red* for tools that handle untrusted content and *blue* for tools that do what Tim calls “critical actions.” Think of this label as a more general version of the data exfiltration capability in the Lethal Trifecta framework; it refers to actions that a tool may take that you have to be extra careful about because they could lead to data exfiltration, privilege escalation, or other harmful actions. These include actions that are normally innocuous but could be dangerous if used by a malicious agent to access private data, like emailing specific users or deleting calendar events.

###### Note

The absence of a color that corresponds to the “access to private data” capability is conspicuous. It isn’t included in this framework because all data is considered private by default. This simplifies the analysis the framework helps with while maintaining a highly defensive posture toward all data.

In applying this framework to your MCP server, you should go over each tool and label it red, blue, or neither based on the single, specific tool and not any combinations with other tools. Your goal is to not mix red and blue tools in your server (or agent) at all. Then, for each tool, ask yourself why it has the label, and if there are any ways you could remove it.

The true power of MCP Colors lies in this analysis practice. It forces you to think systematically about the risks each of your tools presents to your users and how to mitigate or otherwise address them, while always treating data as private.

As the technology and use patterns evolve, these frameworks likely will as well. But they provide not only several ways to analyze your server’s security posture today, but also a foundation for thinking about MCP server security in a structured way that is evergreen.

###### Tip

If you’re building for a regulated environment like banking, healthcare, or government, this chapter is just a foundation. For MCP-specific security guidance, start with the specification’s own [security best practices](https://oreil.ly/ixGTJ). For the broader agentic attack surface, the [OWASP GenAI Security Project](https://genai.owasp.org) (particularly its Agentic AI threat guide) and [MITRE ATLAS](https://atlas.mitre.org) are the emerging standard references. For governance and audit, your compliance team will map against the [NIST AI Risk Management Framework](https://oreil.ly/OnZnk) and ISO/IEC 42001, alongside whatever your industry’s regulator already requires of any system touching its data.

# Sharing Your Server

Now that you’ve tested and secured your server, you’re ready to share it with the world. Here, we will briefly discuss some of the more common ways to deliver your server to your users. You have various options, whether you intend on your server being used locally or remotely. For local deployments, it’s typically enough to share your server code in a public repository with instructions on how to add it to *mcp.json*, Claude Desktop, Claude Code, and any other clients you want to specifically call out.

All these clients have slightly different installation instructions. For example, Claude Code has the `/mcp` command to add a server to your *mcp.json* file, while installation of a Python server to Claude Desktop can be done by running `uv run mcp install `*`server_name`*`.py` from the command line. Alternatively, you can create an *MCP Bundle* (MCPB) for your local server and distribute it that way.

An MCPB is a ZIP file with your server code and a manifest file *manifest.json* that contains information about the server to the installation client. Clients can build in support for installing from MCPB files, allowing you to distribute your server to your users in a single file. The [MCPB GitHub repository](https://oreil.ly/rAeru) contains the specification for MCPB as well as the `mcpb` command-line tool that helps automate the creation of MCPB files.

For remote deployments, you have a few more options, but you have some prep work to do first. At the bare minimum, you need to make sure your server is run with the Streamable HTTP transport. For better scalability, you can also pass `stateless_http=True` and `json_response=True` to `run()`. While connections using the current protocol version are always stateless, the `stateless_http` option will force clients operating on older protocol versions to work statelessly, allowing you to scale your server horizontally much more easily than was possible in the past. You may also set `max_request_body_size` which defaults to 4 MiB. Any request larger than the specified size will get an HTTP 413 error.

The flipside is that you may not be able to support the older clients’ features with full fidelity, so you’ll have to decide what brings you the most benefit. Setting the `json_response` flag to `True` gives the server a plain request/response API and essentially shuts off the SSE stream so the server returns only a plain JSON body in response to every request. This makes it easier for serverless platforms, content delivery networks, API gateways, and others that buffer whole responses to host and scale MCP server deployments.

Example 7-6 shows how a remote-only MCP server sets up the Streamable HTTP transport to accept incoming requests from remote clients.

##### Example 7-6. Initial setup for remote deployments

```
"""
Calculator MCP server using MCPServer.
Provides mathematical operations as tools for calculation tasks.
"""

import math

from mcp.server.mcpserver import MCPServer

# Initialize MCP server
mcp = MCPServer("calculator")

...

if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(
        transport="streamable-http", stateless_http=True, json_response=True
    )
```

Here, we instantiate an `MCPServer` object with nothing but the wildly inventive name `calculator`. Server identity now lives in the `MCPServer` constructor, and server configuration is now part of the `run()` parameters, which we call in the `if __name__ == "__main__"` block. In `run()`, we make sure to set the `stateless_http` and `json_response` flags to `True`, to force a stateless connection no matter which version of the protocol is supported by clients you connect to.

You can also use Asynchronous Server Gateway Interface (ASGI) frameworks like Starlette or FastAPI to build a more robust and scalable MCP server that you can then deploy to your host of choice. To do this, you just need to add a few things to your server code: first, you need to add a lifespan context manager. This is similar to lifespan management, but you will also need to pass a parameter of type `Starlette` to the lifespan function. After that, in place of the `if `*`name`*` == "`*`main`*`"` block, you will need to instantiate a `Starlette` application object and pass in your routes and the lifespan context manager.

If you have a single server you’re mounting, you can mount it as `"/"`, but if you want to support multiple servers, you’ll need to set individual paths for each one. Example 7-7 shows how to mount a single server with Starlette.

##### Example 7-7. Mounting an MCP server in Starlette

```
"""
Calculator MCP server using MCPServer.
Provides mathematical operations as tools for calculation tasks.
"""

import math
from contextlib import AsyncExitStack, asynccontextmanager

from mcp.server.mcpserver import MCPServer
from starlette.applications import Starlette
from starlette.routing import Mount
import uvicorn

# Initialize MCP server
mcp = MCPServer("calculator")

...

@asynccontextmanager
async def lifespan(app: Starlette):
    async with AsyncExitStack() as stack:
        await stack.enter_async_context(mcp.session_manager.run()) 
        yield

app = Starlette(
    routes=[
        Mount(
            "/",
            mcp.streamable_http_app(stateless_http=True, json_response=True),
        )
    ],
    lifespan=lifespan,
) 

if __name__ == "__main__":
    uvicorn.run(app) 
```

![1](assets/1.png)  
Run the MCP server’s session manager. If you’re mounting multiple servers, you will add the same line for each one.

![2](assets/2.png)  
Instantiate the Starlette application and mount the MCP server at the root path. This will expose the `/mcp` endpoint for the server. If you’re running the server locally, you can access it at *[*http://localhost:8000/mcp*](http://localhost:8000/mcp)*.

![3](assets/3.png)  
Run the Starlette application via Uvicorn. This is optional; without it, you can still run the application from the command line with `uvicorn app:app`, optionally specifying the host and port.

In this example, we set up a function called `lifespan()` that manages the MCP server’s lifespan. We then pass that and a `Mount` object to the Starlette constructor to mount the MCP server at the root path. You can make this path whatever you want, and the actual `/mcp` endpoint will be relative to that path. This example is set so that you can run it either as a standalone Python application with `uv run` or as a Starlette application with `uvicorn`. The code repository that accompanies this book shows exactly how you would call it from either of those contexts.

From there, you can go on to host your MCP server on your favorite cloud platform or server. Before deploying it, you should review your service provider’s instructions on hosting ASGI applications. Often you will need to containerize the server and build an image for it, then upload that image to a container registry like Docker Hub or AWS Elastic Container Registry (ECR) for deployment. Example 7-8 provides a simple Dockerfile for a remote Python MCP server using Starlette.

##### Example 7-8. Dockerfile for a remote Python MCP server using Starlette

```
FROM python:3.13-slim

# Install the project into /app
COPY . /app
WORKDIR /app

# Copy only the necessary files
COPY server.py /app/

RUN pip install --no-cache-dir "mcp[cli]>=2.0.0" \
    "starlette>0.48.0" \
    "uvicorn>=0.38.0"
EXPOSE 8000

# Run the application
CMD ["uvicorn", "server:app", "--host", "0.0.0.0", "--port", "8000"]
```

This is a pretty straightforward Dockerfile. It sets up a Python base image, installs the dependencies for the server, and runs the `uvicorn` command to start the server. You can then build the image and push it to a container registry like Docker Hub or AWS ECR for deployment. You can deploy it to your favorite cloud platform or server, using your service provider’s instructions. If you’re using Docker, you will build the image with `docker build -t mcp-server .` and can run it locally with `docker run -p 8000:8000 mcp-server`.

Although you can publish your server to the world through several avenues, the MCP world is coalescing around the [MCP server registry](https://oreil.ly/hpA4N). This is a centralized registry of MCP servers that can be directly hooked into by MCP clients to discover and use your server. Think of it like npm or the Python Package Index (PyPI) for MCP servers. While the goal with the registry is for users to make specialized subregistries that filter down the official one, as a server developer you will want to focus on publishing to the official one, as the subregistries will largely filter the official one down to a more specific set of servers. As of this writing, the registry is still in preview, so you can expect the tooling to be in flux and improve rapidly over time.

To publish to the registry, your server will need to be registered and published to an existing language-based registry like npm or PyPI. After publishing your Python package to PyPI, you will install and use the `mcp-publisher` tool (installation instructions are available in the [registry documentation](https://oreil.ly/LUJnj)). You will first run `mcp-publisher init` to generate a *server.json* file. For Python packages using PyPI, you will have to manually update the file: set `version` to your correct version, set any environment variables (or remove the example ones generated by the script), and update the `registryType` field in the `packages` array to `"pypi"`.

Then, you will have to verify the ownership of your server package by including a string in the package *README* (which you can hide in a comment so that it doesn’t show up in the PyPI project description) of the form `mcp-name:` *`your_mcp_name`* where *`your_mcp_name`* is the name of your server as described in your *server.json* file. Next, use `mcp-publisher` to log in to the registry, which currently accepts login via GitHub OAuth with `mcp-publisher login github`. Once logged in, you will use `mcp-publisher publish` to actually publish your server to the registry and then verify it by calling the registry API’s search endpoint: *https://registry.model​con⁠text​protocol.io/v0.1/servers?search=`your_mcp_name`*.

# Summary

In this chapter, we discussed the back half of the MCP server development lifecycle: testing, securing, and sharing your server with the world. You learned how to test and debug your server with MCP Inspector along with other more traditional testing techniques like unit and integration tests. You learned which evaluations are relevant to MCP servers and how to run them, and then dove deep into MCP server security, where we talked about common vulnerabilities, techniques for mitigating them, and frameworks for approaching MCP server security architecturally.

Finally, you learned about the myriad of ways to share your new, tested, and secure MCP server with the world, from GitHub and MCPBs for local stdio deployments to remote deployments using ASGI frameworks like Starlette and containerization software like Docker. Next, we will talk about the final piece of the MCP core: transports. We’ve talked about how to connect to them from your client applications in Chapter 3 and how to receive connections from them in your server in this chapter. We will dig into what they are and what they do so that you can better understand how clients and servers communicate with each other.

# Chapter 8. Connecting Clients and Servers: MCP Transports

The MCP’s transport layer is what links clients and servers together, enabling them to send and receive messages. Understanding the transport layer from the JSON-RPC level where it interacts directly with streaming data up through the SDK abstractions and managing real-life connections and custom transports is crucial to effectively debugging and securing your own MCP projects. This chapter explores the MCP transport layer in depth, covering the JSON-RPC foundations of the layer, the connection lifecycle from the transport’s perspective, and the transport types available in MCP by default as well as custom transports. Moving from the low-level design to the high-level implementation, we will dig into practical issues, like implementing your own custom transport, using security threat modeling and mitigation strategies, and debugging and testing your transports.

Figure 8-1 shows the MCP *stack* in layers of abstraction, from the top-level application (a server or a client) at the top, which rests upon the MCP itself, under which lie the session objects that manage the correlation between sent requests and received responses, and the plumbing to the transport layer below it. The transport layer interacts directly with the network layer below it, framing and serializing messages and adding them to streams managed by the session objects. (`ClientSession` lives for the duration of the host application, while `ServerSession` lives and dies with individual requests outside of legacy connections.)

The shape of the messages is defined by the protocol, while the specific transport implementation handles the details of how those messages travel to other applications. The arrows indicate a message being sent from the application, which is packaged into the appropriate JSON-RPC message format and then serialized and sent over the network by the transport.

![Diagram illustrating the layers of abstraction in the MCP stack, detailing the flow of JSON-RPC messages from application to transport and network layers.](assets/aiam_0801.png)

###### Figure 8-1. The layers of abstraction in the MCP stack

###### Note

This chapter covers the transport and data layers of MCP, which is largely SDK agnostic. This means that you will see references to structures such as `ContentBlock`, `Request`, `Result`, and others. These PascalCased structures are TypeScript interfaces, not Python classes, and are defined this way in the [MCP schema](https://oreil.ly/vGaaO). Some of these, like `CallToolRequest` and `CallToolResult`, are associated with a specific method (in this case, `tools/call`) and so this text will sometimes refer to specific requests, results, etc. as, for example, `tools/call` *request* or `tools/call` *result*.

MCP’s transports ferry JSON-RPC messages from client to server, and vice versa, and by doing so handle things like connection management, message serialization and deserialization, and error handling. The protocol itself is agnostic to the underlying transports being used, ensuring that clients and servers run the same no matter how they are connected, whether it’s via process pipes in stdio, HTTP requests in Streamable HTTP, or something else entirely. Each of these transports has its own strengths, weaknesses, and uses, but all must be able to interact with JSON-RPC messages.

# The Foundation of MCP Transports: Messaging with JSON-RPC

*JSON-RPC* is a lightweight *remote procedure call* protocol (a way for a program to execute code outside of its own process, typically over a network) that uses the JSON data format for its messages. It has just a few data types and commands, giving it an advantage especially when bandwidth is limited. This makes it a perfect fit for MCP, since every single interaction between client and server is sent as a JSON-RPC message, requiring a format that takes up as little bandwidth as possible and is easy to serialize and deserialize.

These messages are MCP’s data layer: MCP implements a message exchange protocol based on JSON-RPC to pass protocol method calls, parameters, responses, errors, and other data between client and server via a transport. JSON defines the general structure of the message while the JSON-RPC specification defines the specific message structure, but the RPC part is important as well. JSON-RPC messages must be able to invoke actions on the receiver of the message. This is done with the data within the message itself, and is handled by a specific kind of message: the *request* message.

###### Note

While MCP implements the JSON-RPC protocol, there are a few notable deviations from the baseline specification. First is the requirement for the `id` field to be non-null in request messages. In the baseline JSON-RPC specification, this field is optional and can be null, while MCP requires it in request messages so that responses can be matched to requests. Another significant difference from the JSON-RPC specification is the support for *batching*, which allows a sender to send multiple messages in a single request. This is [supported in the JSON-RPC specification](https://oreil.ly/VJRiG), but support for it was removed in the MCP specification [version 2025-06-18](https://oreil.ly/7eGYB). If you are building a server, you should still consider supporting batching, unless it is already taken care of by your framework or SDK of choice.

## Request Messages

The request message is used to initiate any action that requires a response from the receiver. It requires an ID to identify the request, which can be a string or an integer and cannot be reused by the sender for the lifetime of the connection. This ID can’t be null, a departure from the baseline JSON-RPC specification, because it is a core part of MCP’s concurrency model. Requests, like the other message types, also include a `jsonrpc` field set to `"2.0"`, indicating the version of the JSON-RPC protocol being implemented.

Requests also have a required `method` field, which takes a string representation of the remote procedure you want to call or invoke. There are a number of valid values, and they’re defined in the MCP specification. Some familiar ones are `tools/list` and `tools/call` for listing and calling tools for servers, respectively. Notice the format: for primitive operations, the method is prefixed with the primitive name, and the verb is separated from the prefix with a slash. For nonprimitive features like sampling, the structure is largely the same, but with the feature name substituted for the primitive name in the prefix.

Finally, requests include an optional `params` field, which contains an object of parameters for the operation. A request message can look like Example 8-1, which requests the server to call a simplified version of the `calculate_gpa` tool from Example 5-11 in Chapter 5. In it, the `tools/call` method is called, and the `params` field contains the name of the tool to be called and another parameter `arguments`, which contains the names and values of each argument to the tool function itself.

###### Warning

Parameters in request messages are *not* for the tool function’s arguments. It’s easy to mix them up, but the top-level `params` field is for parameters for the operation itself, such as `tools/call`.

##### Example 8-1. A request message for calling a tool

```
{
   "jsonrpc":"2.0",
   "id":3,
   "method":"tools/call",
   "params":{
      "name":"calculate_gpa",
      "arguments":{
         "grades":[98, 94, 100, 34],
         "weighted":false
      }
   }
}
```

This message gives the server all the information it needs to call the `calculate_gpa` tool that it has access to with the provided arguments. In the MCP schema, this message is represented by the `CallToolRequest` type. Everything you can request has its own type defined in the [MCP schema](https://oreil.ly/vGaaO), but generally schema types have only the `method` and `params` fields explicitly defined, and the parameters themselves have their own types, such as `CallToolRequestParams` for the `tools/call` method. The `jsonrpc` and `id` fields are provided by the `JSONRPCRequest` base type, which extends a generic `Request` type. This architecture enables request objects for specific methods to add additional fields specific to that method.

In Figure 8-2, you can see the inheritance/extension pattern for `Request` objects within the schema—specifically, `CallToolRequest`. Both `Request` and `RequestParams` inherit from `BaseModel`. `Request` is a generic with the type parameters `method` and `params`, taking a method type and params type, respectively. The implemented `CallToolRequest` type sets `method` to the string literal `"tools/call"` and `params` to the `CallToolRequestParams` type, which inherits from `RequestParams`.

![Diagram showing the inheritance structure of a request in a Pydantic model, illustrating how \`CallToolRequest\` inherits from \`Request\` and utilizes \`CallToolRequestParams\`.](assets/aiam_0802.png)

###### Figure 8-2. In this inheritance diagram for an example request, arrows point to child classes

## Response Messages

Requests require responses, including the one in Example 8-1. Responses are sent by the receiver to the sender and contain the result of the operation or, alternatively, an error if the operation failed. Result responses contain the previously mentioned `jsonrpc` version field, a required `id` field used to match the response with the initiating request, and a `result` field containing an object representing the successful result of the operation. Example 8-2 shows a result response from the server to the client in Example 8-1.

##### Example 8-2. A successful tool call result response from the server to the client

```
{
  "jsonrpc": "2.0",
  "id": 3, 
  "result": {
    "content": [
      {
        "type": "text",
        "text": "Your GPA is 3.25"
      }
    ],
    "isError": false
  }
}
```

![1](assets/1.png)  
The value of the `id` field in this response message matches the value of the `id` field from the request message, linking the two.

In this successful result response, the `result` field contains an object with a `content` field, which contains a list of content blocks, and an `isError` Boolean field. The content block is a simple object that represents the result of the call, often a tool call as in this example. There are several types of content block, and this example shows a `TextContent` block. This object has at least a `type` field set to `"text"`, and a `text` field set to the string value of the text content.

###### Note

You can find the full listing of content block types in the [MCP specification](https://oreil.ly/5HSKo).

Tool call results can also return structured data, within an optional `structuredContent` field. This field is a JSON object that represents the structured result of the tool call, and a message with structured content will also include the same data as a content block in the required `result` field. Example 8-3 shows the result of a tool call that returns structured data.

##### Example 8-3. A successful tool call result response from the server to the client that returns structured data

```
{
   "jsonrpc":"2.0",
   "id":3,
   "result":{
      "content":[
         {
            "type":"text",
            "text":"{\"name\": \"John Doe\", \"unweighted_gpa\": 3.25,
                	\"weighted_gpa\": 3.75}"
         }
      ],
      "structuredContent":{
         "name":"John Doe",
         "unweighted_gpa":3.25,
         "weighted_gpa":3.75
      },
      "isError":false
   }
}
```

In the [MCP schema](https://oreil.ly/9Xhuq), this message is represented by the `CallToolResult` type, a specific implementation of the `Result` type. Just as with the `Request` type, there are multiple specific `Result` types, such as `CallToolResult`, `PaginatedResult`, `CreateMessageResult`, `CreateTaskResult`, and `ListToolsResult`. Unlike `Request`, though, many specific `Result` types extend `Result` directly, with a few exceptions like the list method result messages (e.g., `ListPromptsResult`), which extend the `PaginatedResult` type. Since the 2026-07-28 revision of the protocol, every result now includes a `resultType` field that tells the receiver whether the result is a complete result (`complete` or the field is absent) or if more input is required before finishing (`input_required`).

These messages, *result responses*, are sent when the server completes the requested operation successfully. Unfortunately, if software exists, bugs exist; and if networks exist, network failures exist. Luckily, MCP provides another response type to handle errors: the error response.

## Error Response Messages

Like result responses, *error responses* have a required `jsonrpc` field set to `"2.0"` and an `id` field whose value matches that of the corresponding request message. For error responses, the `id` field is required to match the corresponding request’s `id`. However, the field itself is optional to handle cases where the ID of the request is not known or could not be determined. Instead of a `result` field, error responses have an `error` field, which contains an object specified by the `Error` type in the MCP schema. This object consists of a `code` field, specifying the error code; a `message` field for a human-readable, short error description; and an optional `data` field for any additional information about the error that the sender might want to include.

MCP uses standard JSON-RPC error codes, as well as allowing for custom error codes specific to implementations. As of version 2026-07-28, the implementation-specific range is `-32000` to `-32019`, inclusive, while codes from `-32020` through `-32099` are reserved for MCP-standard errors. Table 8-1 lists the standard JSON-RPC error codes, the implementation-specific error code defined in the protocol schema, implementation-specific error codes from the Python SDK, and their meanings.

###### Note

Earlier revisions defined a dedicated resource-not-found code (`-32002`); as of version 2026-07-28, servers report a missing resource with the standard `-32602` Invalid parameters code and include the resource’s URI in the data field.

| Error code | Description | Source |
|----|----|----|
| -32700 | Parse error | JSON-RPC 2.0 specification |
| -32600 | Invalid request | JSON-RPC 2.0 specification |
| -32603 | Internal error | JSON-RPC 2.0 specification |
| -32602 | Invalid parameters | JSON-RPC 2.0 specification |
| -32601 | Method not found | JSON-RPC 2.0 specification |
| -32020 | Header mismatch | MCP specification (2026-07-28) |
| -32021 | Missing required client capability | MCP specification (2026-07-28) |
| -32022 | Unsupported protocol version | MCP specification (2026-07-28) |
| -32042 | Missing required URL for elicitation (2025-11-25 only; retired in 2026-07-28) | MCP specification |
| -32001 | Request timeout | Python SDK |
| -32000 | Closed connection | Python SDK |

Table 8-1. Error codes defined in the JSON-RPC 2.0 specification, the protocol-level MCP specification, and the Python SDK {#error_code_table .pagebreak-before .less_space}

Now let’s take a look at what a real-world error response might look like. Example 8-4 shows an error response from the server to the client, again using an `id` of `3` to match the request message.

##### Example 8-4. An error response from the server for a call with invalid parameters

```
{
  "jsonrpc": "2.0",
  "id": 3,
  "error": {
    "code": -32602,
    "message": "Invalid parameters",
    "data": {"invalid_parameters": ["error_result"]}
  }
}
```

These error messages occur for only protocol-level errors, such as when the client requests a method that doesn’t exist or sends invalid parameters to an MCP method. Errors that occur at the transport layer, such as a network timeout, won’t manifest as error response messages but rather as a connection failure, which will need to be caught by the receiving party.

Lastly, errors can occur at the application layer, such as when an MCP server’s tool function raises an exception. These are propagated back to the calling party (typically the client) as result response messages with the `isError` field set to `true`. The `result` field will contain a content block with any additional information about the error. These responses are a good opportunity for the application author to provide additional context to the LLM, allowing it to potentially correct its own behavior. In Example 8-5, we see a JSON-RPC result response message with `isError` set to `true` and the `text` field of the `content` object filled with an actionable error message.

##### Example 8-5. A result response from the server to the client that contains an error

```
{
   "jsonrpc":"2.0",
   "id":3,
   "result":{
      "content":[
         {
            "type":"text",
            "text":"Error: Invalid parameters. You called tools/list with parameters:
                {'page': 1, 'per_page': 10}, did you mean tools/call?"
         }
      ],
      "isError":true
   }
}
```

This code looks very similar to Example 8-2, and it should because both are the same kind of message: a result response. However, the latter shows a successful call to the MCP method in question, while the former shows an error condition. The `isError` field in the result being set to `true` tells us this, while the content block would ideally contain enough information for the calling LLM to correct its own behavior.

Table 8-2 summarizes the layers at which errors can occur in MCP and how they’re handled by response messages.

| MCP layer | Example | Propagation |
|----|----|----|
| Transport | A network error while a client and server are communicating. | Connection failure to both client and server |
| Protocol | Invalid parameters passed to an MCP method. | Error response message |
| Application | A tool function on a server raises an exception. | Result response message with `isError` set to `true` and additional context about the error |

Table 8-2. Handling errors at each layer of MCP {#error_type_table}

The next message type we will look at is the notification message. These allow clients and servers to send one-way messages to each other, making clear when a response is not needed.

## Notifications

Not all communication between client and server requires a response. Sometimes one side of an MCP connection just needs to let the other side know something, without waiting for a response or acknowledgment. This is where *notification messages* come in. These are one-way messages that either the client or server can send, and the receiver must not send a response. Because they’re one-off messages, they cannot have an ID field. This also helps differentiate them structurally from request messages, which look the same but have an ID field.

##### Example 8-6. A notification message from the server to the client, indicating that the server’s prompt list has changed

```
{
  "jsonrpc": "2.0",
  "method": "notifications/prompts/list_changed",
  "params": {"version": 1} 
}
```

![1](assets/1.png)  
The `params` field is optional and can contain any data that the server wants to send to the client. Typically, this field is not included in `list_changed` notifications.

Like the other message types, there are a number of specific notification types namespaced to the primitive they’re associated with, as you saw with the `method` field in Example 8-6. In addition, some specialized notifications are not tied to an MCP primitive. The major ones you should be aware of are progress notifications and cancellation notifications.

### Progress notifications

Progress notifications, which you encountered in “Progress Notifications”, are a special type of notification that allows a server or client to send its progress on a long-running task to the other party. These are typically expected to be sent in response to a request message that contains a `progressToken` in its metadata (itself in `params._meta` in the request). We can make a progress request simply by taking any request message, like the one from Example 8-1 and adding a `progressToken` key and value to the `_meta` object inside of the `params` object. Example 8-7 shows a tool-call request with a progress token.

##### Example 8-7. A tool-call request with a progress token, and a responding progress notification

```
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "calculate_gpa",
    "arguments": {"grades": [98, 94, 100, 34], "weighted": false},
    "_meta": {"progressToken": "1234567890"} 
  }
}
```

![1](assets/1.png)  
The `_meta` field is optional and can contain any data that the client wants to send to the server. Requests that include a progress request must include a `progressToken` in their `_meta` field.

The progress notification message itself takes the shape of a regular notification message, but what makes it a *progress* notification is the fields in its `params`: at least a `progress` field set to the current progress of the operation and a `progressToken` field set to the value of the `progressToken` from the request message.

###### Note

Progress notifications are completely optional. If you have a client or server that receives a request with a progress token, you do not have to respond to it if it isn’t applicable or you simply don’t want to.

While there is no enforced range of values for the `progress` field at the protocol level, 0–100 is a common and reasonable range to use. The notification may also have values for `total` and `message`, optional fields that provide the top end of the progress range and a human-readable message about the current progress of the operation. Example 8-8 shows a progress notification message that includes all the optional fields as well as the required ones.

##### Example 8-8. A progress notification message from the server to the client, indicating that the server’s progress on the tool call is at 50%

```
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "1234567890", 
    "progress": 50, 
    "total": 100, 
    "message": "Calculating GPA... 50% complete"
  }
}
```

![1](assets/1.png)  
The `progressToken` field is required and must match the `progressToken` from the request message (in this example, from Example 8-7).

![2](assets/2.png)  
The `progress` field is a required numeric field that indicates the current progress of the operation.

![3](assets/3.png)  
The `total` field is an optional numeric field that indicates the highest value of the progress range.

When progress notifications are requested, the requester can expect one or more progress notifications to be sent until the operation completes. Because neither party knows the capabilities of the machine the other is running on, both parties should implement rate limiting to keep the rates within their own tolerances.

### Cancellation notifications

Cancellation notification messages are sent when the requestor of an operation wants the receiver to cancel it. This message is of the form of other notifications, but the `method` value is `notifications/cancelled`, and the `params` includes a `requestId` and an optional `reason` field. When the client or server working on the operation to be cancelled receives this notification, it should immediately stop any processing of the operation and free up resources. Because practical uses of these notifications are covered in Example 6-12, we will not cover them in detail here, but instead we will take a look at the structure of the underlying notification message. Example 8-9 shows a cancellation notification message from the client to the server.

##### Example 8-9. A cancellation notification message from the client to the server

```
{
  "jsonrpc": "2.0",
  "method": "notifications/cancelled",
  "params": {
    "requestId": 1,
    "reason": "User cancelled the operation"
  }
}
```

This looks like any other notification message except for the object in the `params` field. This includes a request ID for the request to be cancelled and an optional reason for the cancellation, which is typically a human-readable string. Rules exist for using cancellation notifications, though. On pre-2026-07-28 connections, where initialization requests still happen, you should never attempt to cancel the initialization request between client and server, as it can cause a session failure and potentially an irrecoverable state.

###### Note

Cancellation notifications are no longer used for Streamable HTTP connections between clients and servers using protocol versions 2026-07-28 and later, as client-initiated notifications are no longer supported. Instead, a client needs to abort the in-flight `POST` request, and the server will stop execution.

Receivers of cancellation notifications should not attempt to cancel completed requests but should stop processing a matching request if it is still in progress and free up resources. And because these are just notifications, receivers also should not send a response to the requestor when they receive a cancellation notification.

###### Warning

Cancellation notifications can be affected by race conditions, as they may not arrive to the receiver before the operation is completed and a result or error response message is sent back to the requestor. There aren’t specific guards against this, so it is up to both the client and server developers to handle these situations without help from the protocol. In practice, the requestor should be able to ignore a result that arrives for a request it already cancelled, and the receiver of the cancellation notification should not treat a cancellation for a just-completed request as an error.

## Data Types

Before moving on from JSON-RPC messages in MCP, we should take a look at the data types that can be stored in them. JSON-RPC messages in MCP can store both text and binary data, and while the vast majority of messages will hold text, because MCP servers can provide clients with access to binary data (typically via `Resource` operations), that must be supported too. This is mostly done by result response messages, which can return data content in the form of one of several content block types (along with text responses in the `TextContent` type, which you can see in the `content` field of the result response message in Example 8-2). Some of these include `AudioContent`, `ImageContent`, and `EmbeddedResource` types. For a full listing, see the MCP specification’s [schema page](https://oreil.ly/Ct6Rw).

Binary data is sent over the wire serialized as Base64-encoded strings, which the Python SDK handles internally before the data is sent. It also handles decoding automatically for the receiver, loading the data into the SDK’s own data types, such as `Image` for decoded image content. This is done via Pydantic models that represent the `JSONRPCRequest`, `JSONRPCResponse`, `JSONRPCError`, and `JSONRPCNotification` message types. While this makes serialization and transmission of binary data easier, it also introduces storage overhead. Base64 encoding represents every 3 bytes of data as four 1-byte ASCII characters, which is a 33% storage overhead. This means that transmitting 3 MB of data will result in a 4 MB payload, 10 MB of data will result in a 13 MB payload, and so on.

Since this is not scalable to large data blobs, MCP also supports resource links via the `ResourceLink` type, which fulfills the `ContentBlock` interface. While a `resources/read` result will include the actual data blob as a list of `TextResourceContents` or `BlobResourceContents` objects, `ResourceLink` objects can be returned by a tool call or embedded in a prompt and do not contain the actual data blob. This approach has a few benefits:

Lazy loading  
The resource link contains metadata about the data resource, like its name, URI, and optional mime type, size, description, and more. This allows the receiving application to defer reading the data until it is needed, giving the application more control over when and how the data is loaded.

Out-of-band data loading  
The resource link contains a required `uri` field for loading the data from the server. This, along with annotations and other metadata, can allow the application to load the data from the server outside of the MCP, avoiding the overhead of Base64 encoding and decoding. Using an HTTP URL for the `uri` field is becoming an increasingly common pattern for large data blobs.

Data hiding  
Resource links can keep the data hidden from the LLM’s context, saving precious tokens. The metadata in the resource link can still be used to provide context to the LLM so that it can reason about the data while using only a fraction of the tokens that would be required to include the actual data blob.

###### Tip

Platform-specific limits may apply to the size of an individual message, as MCP does not specify any limits on a message’s size. However, these are largely undocumented and can vary greatly among platforms, so if you’re sending messages, a good rule of thumb is to keep them under 100 KB, using pagination for larger messages.

Now that you’ve seen MCP’s data layer in the form of JSON-RPC messages, let’s begin looking at the message’s lifecycle, starting with the sessions objects, which make up the interface between transports and the clients and servers that connect via them.

# The Session Objects

In the Python SDK, the interface between client and server code and the transport itself comprises the session objects. Once a connection is made according to the specific transport’s implementation, the session objects were responsible for passing messages to the transport layer for sending and receiving messages. The client and server have their own session objects, `ClientSession` and `ServerSession`, respectively.

Figure 8-3 shows the flow of messages from client to server for an exemplar tool call.

![Diagram illustrating the flow of a tool call request from a client application through session and transport layers to the server, showing each processing step.](assets/aiam_0803.png)

###### Figure 8-3. The flow of a tool-call request from the host application, through the session and transport layers, to the server

The host application calls the `ClientSession`’s `call_tool()`, which builds the request and hands it to the dispatcher. The dispatcher gives the request a request ID and registers a pending-response entry, and puts the serialized `JSONRPCRequest` onto the write stream. This is where the transport takes over: it dumps the message to JSON, frames it, and sends it over the wire. On the server side, the transport reader picks messages off the wire, deframes and validates them, and the server’s dispatcher routes each to its appropriate handler. For server-to-client messages, the flow reverses with minor differences at the transport level.

This shows the entire flow, down to the transport, which you will learn more about in “Transports: Built-in and Custom”. For server-to-client messages, the flow is the reverse, with minor differences at the transport level.

## Sending Messages

Sending a message requires three general steps that must be taken regardless of transport:

1.  Serialize the message into a JSON-RPC message.

2.  Frame the message.

3.  Send the message.

These steps are implemented differently for each transport within an implementation or SDK, and across implementations or SDKs, taking advantage of unique language features to effectively and efficiently adhere to the broader protocol.

In the Python SDK, sending a message begins with the `ClientSession` or `Server​Session` object, which prepares the message for sending by serializing it into a JSON-RPC message. This starts with wrapper functions like `call_tool()`, `list_prompts()`, and others that you’ve encountered already. These wrapper functions just make sure the right kind of request or notification is passed to the underlying `send_raw_request()` or `notify()` method, respectively.

Sending notifications and responses both take on similar shapes. For example, neither generates a new request ID: a notification carries none at all, and a response reuses the ID of the request it answers. The data is serialized and packaged into a `JSONRPC​Notification` or `JSONRPCResponse` object, which is then wrapped as a `Session​Mes⁠sage` and sent to the write stream. Additionally, neither raises when the connection has already closed. Instead, the message is dropped with a debug log.

The session also handles the different kinds of errors that can occur here by raising an `MCPError` exception. As we mentioned in “Error Response Messages”, this is dependent on the source of the error: a timeout will raise an `MCPError` with code `-32001` and a message, while a `JSONRPCError` in the response message will raise an `MCPError` built from the `JSONRPCError` object via the `from_jsonrpc_error()` helper function.

All of this occurs at the session layer and is independent of the transport being used. Once `_write_stream.send()` is called, the transport takes over, creating a single interface to any transport, which makes swapping transports easy for the developer. The `_write_stream` object is the *send end* of the in-memory channel between the client and the transport, and as you may recall from Chapter 3, that is passed into the `ClientSession` object when the client application instantiates it.

## Receiving Messages

Receiving turns the sending flow on its head: the transport first reads bytes off the wire, deframes and validates them, and then places every message or exception on to the session’s read stream. Then, the dispatcher takes each item and routes it by message type. Let’s take a look at the dispatcher’s routing structure in Example 8-10 to see how it handles specific message types.

##### Example 8-10. The dispatcher’s routing structure: a single match statement fans out by JSON-RPC message type

```
async def _dispatch(
    self,
    item: SessionMessage | Exception,
    on_request: OnRequest,
    on_notify: OnNotify,
    sender_ctx: contextvars.Context | None,
) -> None:
    if isinstance(item, Exception):
        ...
        return
    metadata = item.metadata
    msg = item.message
    match msg: 
        case JSONRPCRequest():
            await self._dispatch_request(
                msg, metadata, on_request, sender_ctx
            )
        case JSONRPCNotification():
            self._dispatch_notification(
                msg, metadata, on_notify, sender_ctx
            )
        case JSONRPCResponse():
            self._resolve_pending(msg.id, msg.result)
        case JSONRPCError():
            self._resolve_pending(msg.id, msg.error) 
```

![1](assets/1.png)  
The match case routes by JSON-RPC message type. Requests are awaited only.

![2](assets/2.png)  
Responses and errors both resolve the saved pending request entry.

The dispatcher receives each item placed by the transport on the read stream. If the transport surfaced an exception instead of a message, it’s routed to the error path, allowing the loop to continue. If the transport surfaced a message, `match msg` parses the message to the correct handler based on whether it’s a request, notification, or response. Requests are dispatched and awaited, notifications are handled synchronously, and responses and errors resolve the pending entry that was registered when the request went out, waking the caller awaiting it. If a response’s ID doesn’t match any pending request, it’s logged and dropped, preventing it from crashing the whole loop.

Next, let’s take a look at how the receive loop handles a request in Example 8-11.

##### Example 8-11. The segment of the receive loop that handles a request message

```
async def _dispatch_request(
    self,
    req: JSONRPCRequest,
    metadata: MessageMetadata,
    on_request: OnRequest,
    sender_ctx: contextvars.Context | None,
) -> None:
    progress_token = progress_token_from_params(req.params) 
    ...
    dctx = _JSONRPCDispatchContext( 
        transport=transport_ctx,
        _dispatcher=self,
        _request_id=req.id,
        message_metadata=metadata,
        _progress_token=progress_token,
    )
    scope = anyio.CancelScope() 
    self._in_flight[coerce_request_id(req.id)] = _InFlight(
        scope=scope, dctx=dctx
    ) 
    if req.method in self._inline_methods:
        ...
    else:
        self._spawn(
            self._handle_request, req, dctx, scope, on_request,
            sender_ctx=sender_ctx,
        ) 

def _spawn(
    self,
    fn: Callable[..., Awaitable[Any]],
    *args: object,
    sender_ctx: contextvars.Context | None,
) -> None:
    ...
    self._tg.start_soon(fn, *args) 

async def _handle_request(
    self,
    req: JSONRPCRequest,
    dctx: _JSONRPCDispatchContext[TransportT],
    scope: anyio.CancelScope,
    on_request: OnRequest,
) -> None:
    with scope:
        result = await on_request(dctx, req.method, req.params) 
        ...
        await self._write_result(req.id, result)
```

![1](assets/1.png)  
The progress token is read from `params["_meta"]["progressToken"]`.

![2](assets/2.png)  
`DispatchContext` carries transport context, request ID, metadata, and the progress token.

![3](assets/3.png)  
Each request gets a single `anyio.CancelScope()`.

![4](assets/4.png)  
The request is added to the `_in_flight` dictionary with its request ID coerced into an integer. This allows the plumbing to track the request’s status and to cancel it if it receives a cancellation.

![5](assets/5.png)  
This spawns the handler (`self._handle_request`) onto `run()`’s task group.

![6](assets/6.png)  
`self._tg` is a task group created at the top of `run()`, and every request handler runs as a task inside it. This is why all in-flight tasks get cancelled when the receive loop is closed.

![7](assets/7.png)  
`on_request()` is the handler itself. It executes inside the request’s cancel scope, and a raised exception gets written back as a `JSONRPCError`.

This may be the most involved of the dispatch paths, because with a request comes obligations: the request must eventually be answered, and it must also be cancellable while it’s in flight. The dispatcher builds a dispatch context that has the transport context, request ID, metadata, and progress token, then registers the request in the in-flight registry under its own cancel scope. This is what a later cancellation reaches for. A small set of methods the runner must handle inline (like discovery) are executed directly; everything else is spawned onto the run loop’s task group, so no single slow handler stalls the wire. Whatever the handler returns or raises is written back to the peer under the original request ID.

Notifications take a lighter path than requests. The dispatcher checks for a cancellation notification first. Once the dispatcher receives a message that it detects is a `JSONRPCNotification`, it checks that the notification is a cancellation notification before checking against other notification types. If the notification is a cancellation notification, the dispatcher looks up the in-flight request by the ID in the notification’s parameters, signals that cancellation was requested, and cancels that request’s scope directly. Progress notifications have the progress token that the session embedded in the original request’s `_meta`; the dispatcher uses that token to look up and invoke the callback that the caller supplied with the request. Anything that hasn’t yet been consumed by an intercept hook is handed to the general notification handler as its own task so that a slow consumer never blocks the dispatch loop.

## Handling Errors and Closing the Connection

When the receive loop is done, the `finally` block is executed. This does cleanup: erroring out any pending messages in the read stream, closing the stream, then clearing the `_pending` dictionary (Example 8-12).

##### Example 8-12. Erroring out remaining messages to close the connection

```
def _fan_out_closed(self) -> None:
    closed = ErrorData(
        code=CONNECTION_CLOSED, message="Connection closed"
    ) 
    for pending in self._pending.values():
        try:
            pending.send.send_nowait(closed)
        except (anyio.WouldBlock, anyio.BrokenResourceError,
                anyio.ClosedResourceError):
            pass
    self._pending.clear() 
```

![1](assets/1.png)  
When the connection is closed, some requests may have been sent but not yet answered, keeping the handler’s callers waiting forever for a response that will never arrive. To prevent this, the dispatcher creates an error locally (of type `ErrorData`) with the code `CONNECTION_CLOSED` (or `-32000`), passes it to every pending job, cancelling them and sending the error back to the clients as `MCP​Er⁠ror` objects.

![2](assets/2.png)  
Clear any pending tasks to make this cleanup idempotent. The `run()` function invokes it on end-of-file and in its `finally` block to cover both crashes and normal cancellations.

The dispatcher (`JSONRPCDispatcher`) is the workhorse of message reception. It handles parsing messages from the transport and dispatching them to the appropriate handlers, handling errors, and managing the connection to the message stream. This frees up the transport to focus entirely on sending messages over the wire, simplifying their implementation. In the following sections, we will look at how the available transports implement this message-passing behavior, their strengths and weaknesses, their wire-level message lifecycles, and the appropriate security postures to take with them. We will start with stdio, the ubiquitous transport that allows you to run MCP servers local to MCP clients and host applications.

# Transports: Built-in and Custom

In MCP, the transport layer is responsible for carrying a bidirectional stream of JSON-RPC messages between the client and server. They determine how clients and servers communicate with each other, establish and manage the connection between clients and servers, and structure individual messages for delivery and receipt (*message framing*). The MCP specification defines two standard transports: stdio and Streamable HTTP. For historical and practical reasons, we will also briefly cover HTTP SSE, the precursor to Streamable HTTP, as many clients and servers still support it.

MCP also allows for custom transports to be implemented, which can be used to support unique use cases that the standard transports do not cover. At a bare minimum, all transports must be able to do the following:

- Establish a connection between a client and a server.

- Send JSON-RPC messages between the client and server.

- Receive JSON-RPC messages from the client and server.

- Handle errors and timeouts gracefully.

- Close the connection when the client or server is done or when fatal errors occur.

<aside data-type="sidebar" epub:type="sidebar">

# Establishment or Initialization?

Two related processes occur in the MCP connection lifecycle: *establishing* the connection and *initializing* the connection. It’s important to understand that these happen at different times and at different layers of MCP.

The first thing that happens is the establishment of the connection, which is done by the transport. The way each transport does this is discussed in the transport-specific sections. After establishing the connection between client and server, the transport becomes more of a “dumb pipe,” relaying messages between the client and server and handling only the details of how those messages are sent and received over the wire. What happens next depends on the protocol version.

Versions 2026-07-28 and later have no initialization step at all: every request includes the protocol version, the client’s identity, and the client’s capabilities in its `_meta` field, so the first contact between the two parties is also the first operational request. For stdio, it’s slightly more nuanced, because although the capability and version handshake is gone, an *initialization* step starts the subprocess and establishes the read and write channels.

Prior to this version, clients sent an initialization request with its capabilities to the server, and the server would respond with its own, finalizing by sending an `initialized` notification signaling its readiness to communicate.

</aside>

Each SDK defines the transport contract somewhat differently. For example, the TypeScript SDK has an interface called `Transport` that is both object oriented and based on callbacks. An implemented transport will implement the methods of the interface (`start()`, `send()`, and `close()`) as well as the callbacks `onMessage()`, `onError()`, and `onClose()`. The Python SDK, on the other hand, requires a context manager that yields a pair of `anyio` memory streams: a read stream and a write stream. These are yielded back to the session manager and used to read and write messages between the client and server.

## stdio

stdio is the default transport for MCP. It is simple to work with and, among other things, allows for developers to rapidly test and debug their MCP servers locally, whether with their own clients or a tool like the MCP Inspector. With the stdio transport, the server process is launched as a subprocess of the host application that the MCP client is a part of, and messages are received and sent via the standard input and output streams of the subprocess. Creating a connection with the stdio transport is straightforward: the transport code launches the server subprocess and confirms that `stdin` and `stdout` are open and readable/writable. As long as the subprocess is running and those streams exist, the connection is established and working.

Message framing is simple for stdio as well: a newline is used to separate each JSON-RPC message from the others in the stream. This takes advantage of support for optimized line-delimited reads in many programming languages, allowing for efficient message buffering. This framing is also what enables concurrency in the stdio transport, since each message is processed independently but has an `id` field that allows the client to correlate messages by matching the values of their `id` fields.

### Opening an stdio connection

Because connections are initiated by the client, it makes sense that the connection establishment code would be a part of the Python SDK’s client code. The Python SDK uses async context managers to manage connections, and that is the case for the stdio transport, just as it is for Streamable HTTP. This context manager is defined in the *\_\_init\_\_.py* file of the `client.stdio` package as `stdio_client()`.

The first thing this function does is resolve the command and launch the subprocess; then it creates anyio memory streams for the read (`stdin`) and write (`stdout`) streams. The way this is done is a bit complex. The `anyio` function `cre⁠ate_​memory_​object_stream()` returns two objects. For the read stream, this is the `read_stream_writer` that the transport writes to and `read_stream`, which the `Cli⁠ent​Session` object reads from. For the write stream, these are `write_stream`, which is written to by the client’s session object, and `write_stream_reader`, which the transport can read from. Example 8-13 shows how these streams are set up in the `stdio_client()` context manager.

##### Example 8-13. In the opening lines of the `stdio_client` context manager, we see the setup of the bidirectional read and write streams

```
@asynccontextmanager
async def stdio_client(
    server: StdioServerParameters, errlog: TextIO = sys.stderr
) -> AsyncGenerator[TransportStreams, None]:
    """Spawns an MCP server subprocess and connects to it over stdin/stdout.

    Raises:
        OSError: If the server process cannot be spawned.
        ValueError: If the spawn parameters are invalid (embedded NUL bytes).
    """
    ...
    read_stream_writer, read_stream = anyio.create_memory_object_stream[
        SessionMessage | Exception
    ](0)
    write_stream, write_stream_reader = anyio.create_memory_object_stream[
        SessionMessage
    ](0)

    ...
```

The context manager function then spawns the server subprocess by calling `_get_​exe⁠cutable_​command()` to resolve the command that starts the server, such as `uv`, `python`, or `node`, as defined by the client in the `StdioServerParameters` object, and `_cre⁠ate_​platform_compatible_process()` creates the subprocess from it. Example 8-14 shows just how the launch command is loaded and the subprocess is started (opening the stdio connection) in `stdio_client()`.

##### Example 8-14. Opening an stdio connection

```
@asynccontextmanager
...
  command = _get_executable_command(server.command) 
  process = await _create_platform_compatible_process(
      command=command,
      args=server.args, 
      env=get_default_environment() | (server.env or {}),
      errlog=errlog, 
      cwd=server.cwd,
  )
...
```

![1](assets/1.png)  
The `_get_executable_command()` helper function parses the command that will start the server subprocess.

![2](assets/2.png)  
The `args` parameter is filled by the `args` field of the `StdioServerParameters` object.

![3](assets/3.png)  
The `errlog` parameter is a file-like object that will be used to log errors from the server subprocess. This defaults to `stderr`.

The server subprocess is started with `_create_platform_compatible_process()`, which uses the `anyio` `open_process()` function to create the subprocess. The `stdio_client` function also defines two nested functions: `stdout_reader()` and `stdin_writer()`. These are covered in more detail in the following sections on sending and receiving messages.

###### Note

In Windows, launching the server subprocess is slightly more complicated because `open_process()` can fail when async subprocesses aren’t supported. In this case, `subprocess.Popen()` is used instead.

The final stage of opening the connection is just past the definition of the `stdout_reader()` and `stdin_writer()` functions, as shown in Example 8-15.

##### Example 8-15. The final stage of the `stdio_client` context manager

```
...
    async with anyio.create_task_group() as tg:
        tg.start_soon(stdout_reader)
        tg.start_soon(stdin_writer)
        try:
            yield read_stream, write_stream
...
```

In this snippet, a task group is created in a context manager, and the `stdout_reader()` and `stdin_writer()` functions are started in that task group. Then the `read_stream` and `write_stream` objects are yielded back to the caller, which is typically the client code, which then passes them into a `ClientSession` object. And thus, the stdio connection is open and ready for communication.

###### Note

In the dispatcher object we learned about earlier, the `_write_stream` object is populated by the yielded `write_stream` object from this context manager.

The server side of the equation has an analogous context manager that connects the same way. It can be used for running the low-level server, and the code is largely the same as what has been shown here. Two key differences exist, however. First, the server doesn’t start a subprocess. This may be intuitive, since the server *is* the subprocess to be started, but it is still a departure from the client side. Second, and related to the first, the transport claims the process’s `stdin` and `stdout` file descriptors and wraps the results with `anyio.wrap_file()` to turn them into `anyio` streams. Claiming the file descriptors prevents the connection from being corrupted by the server’s own handlers, or by subprocesses it spawns, writing to `stdout` or reading from `stdin`. These two differences are demonstrated in Example 8-16.

##### Example 8-16. The stdio server context manager wraps the server’s file descriptors into `anyio` streams

```
@asynccontextmanager
async def stdio_server(
    stdin: anyio.AsyncFile[str] | None = None,
    stdout: anyio.AsyncFile[str] | None = None,
):
    ...
    if not stdin:
        stdin_buffer, restore_stdin = _claim_fd(0, ...) 
        stdin = anyio.wrap_file(
            _UnownedTextWrapper(
                stdin_buffer, encoding="utf-8", errors="replace"
            )
        )
    if not stdout:
        stdout_buffer, restore_stdout = _claim_fd(1, ...)
        stdout = anyio.wrap_file(
            _UnownedTextWrapper(stdout_buffer, encoding="utf-8")
        )
    ...
```

![1](assets/1.png)  
Claim the file descriptor before wrapping it. This returns a private handle to read from and a callable that puts the descriptor back.

Here, we see the process for wrapping the `stdin` and `stdout` buffers. Notice that `encoding` is set to `utf-8`, forcing a standard encoding for the streamed data. Now that the connection is established, the transport can begin transporting messages between the client and server.

### Sending messages

Before a message can be sent, the sender must prepare it via their correct session object (see “The Session Objects”). Once the message is prepared by the appropriate `send_*` function, the session calls `send()` on the write stream. This is where the transport takes over. The `send()` function is called on the session’s `_write_stream` object with the message as a parameter. This blocks until the receive end of the stream is ready, thanks to the stream being instantiated with a capacity of 0. The receive end of the stream is found in the `stdin_writer()` nested function in the `stdio_client()` context manager. Let’s see what the receive end looks like (Example 8-17).

##### Example 8-17. The `stdin_writer()` nested function in the `stdio_client()` context manager represents the receive end of the message-sending stream

```
async def stdin_writer():
    assert process.stdin, "Opened process is missing stdin"

    try:
        async with write_stream_reader: 
            async for session_message in write_stream_reader: 
                json = session_message.message.model_dump_json(
                    by_alias=True, exclude_unset=True
                )
                data = (json + "\n").encode(
                    encoding=server.encoding,
                    errors=server.encoding_error_handler,
                )
                await process.stdin.send(data) 
```

![1](assets/1.png)  
Access the enclosing function’s `write_stream_reader`.

![2](assets/2.png)  
This is syntactic sugar for a repeated call of `write_stream_reader.receive()` thanks to `anyio.MemoryObjectReceiveStream`’s implementation of `__anext__()`.

![3](assets/3.png)  
Send the serialized message with a trailing newline character to the server process’s `stdin`.

The `stdin_writer()` function tells us its function: it writes messages to the server process’s `stdin` file descriptor. The most important part of this is the iteration over `write_stream_reader`, which repeatedly calls its own `receive()` function by virtue of `anyio`’s specific implementation of the receive stream. Specifically, `__anext__()` is defined to call `self.receive()`, forcing it to be called every time the loop iterates. The incoming message is serialized to JSON, a newline character is added to it to properly frame the message, and it is encoded (typically to UTF-8) and sent to the server processes’ `stdin` file descriptor.

On the server side (`stdio_server()`), sending messages is much simpler; see Example 8-18. The same simple steps need to be followed:

1.  Serialize the message to JSON.

2.  Frame the message.

3.  Send the message.

The `stdio_server()` context manager is able to do this almost exactly like the `stdio_client()` one because it does not need to manage the connection to the server process (it *is* the server process). So once serialization and framing are complete, the message is sent by writing it to the server process’s `stdout` file descriptor and then flushing `stdout`. This must be done because of how Python’s I/O buffering works: without the explicit flush, the way Python does its I/O buffering can cause the stream to hold messages in memory, delaying delivery.

##### Example 8-18. Sending messages from the server side

```
@asynccontextmanager
async def stdio_server(
    stdin: anyio.AsyncFile[str] | None = None,
    stdout: anyio.AsyncFile[str] | None = None,
):
    ...
async for session_message in write_stream_reader:
    json = session_message.message.model_dump_json( 
        by_alias=True, exclude_unset=True
    )
    await stdout.write(json + "\n") 
    await stdout.flush() 
```

![1](assets/1.png)  
Message serialization

![2](assets/2.png)  
Message framing

![3](assets/3.png)  
Flushing `stdout`

Here, we see the server side of sending messages. We see the same calls to serialize and frame the model as in Example 8-17, except with the addition of the required `flush()` call, forcing the message out of memory and into the stream.

In summary, on the client side, messages are sent by the session object calling `send()` on its `_write_stream` abstraction, which for the stdio transport is a memory object stream instantiated during the opening of the connection. The messages sent to this stream are received by the `write_stream_reader` object which, as its name indicates, reads messages from the write stream. The messages it receives are read in a loop by the `stdin_writer()` task within `stdio_client()`, which serializes the messages to JSON, frames them with a newline separator, and writes them to `stdin`. For messages sent by the server, a similar pattern is followed, except that there isn’t a need for a session object to set up the initial message: the message is serialized, framed, and flushed to the subprocess’s `stdout` file descriptor.

### Receiving messages

Now that messages are being sent, how are they received by the transport layer? Recall from “Receiving Messages” that the session object first crafts the message into a valid JSON-RPC message object and then passes it on to the `write_stream` abstraction, after which the transport takes over (which you can see in the previous section), serializing and framing the messages before writing it to the appropriate file descriptor. For receiving a message, the order is reversed: the transport layer receives the message in chunks from the appropriate file descriptor (`stdout` for clients, `stdin` for servers), processes it, and then sends it to the `read_stream_writer`, which writes the individual message to the read stream. As for sending messages, the way messages are received is subtly different for each direction. Let’s look at how the server-to-client direction works first.

#### Server-to-client message flow

When a server sends a message to a client, it simply writes the message to its `stdout` file descriptor. The client’s `stdio_client()` context manager has a `stdout_reader()` nested function that runs as an async task, just like its `stdin_writer()`.

Example 8-19 shows the full code for the `stdout_reader()` nested function. The full client-side code for the stdio transport is available in the `client.stdio` module.

##### Example 8-19. The `stdout_reader()` nested function in the `stdio_client()` context manager represents the receive end of the message-receiving stream from the server

```
async def stdout_reader():
    assert process.stdout, "Opened process is missing stdout"

    stdout = TextReceiveStream(
        process.stdout,
        encoding=server.encoding,
        errors=server.encoding_error_handler,
    )
    try:
        async with read_stream_writer:
            try:
                buffer = ""
                async for chunk in stdout: 
                    lines = (buffer + chunk).split("\n") 
                    buffer = lines.pop() 
                    for line in lines:
                        try:
                            message = _parse_line(line) 
                            await read_stream_writer.send(message) 
                        except (
                            anyio.ClosedResourceError,
                            anyio.BrokenResourceError,
                        ):
                            return
            finally:
                await _drain_stdout(process)
    except anyio.ClosedResourceError:
        pass
    except (anyio.BrokenResourceError, ConnectionError):
        if not shutting_down:
            logger.exception(
                "Reading from the MCP server's stdout failed mid-session"
            )
```

![1](assets/1.png)  
Iterate through the chunks of data from the server process’s `stdout` file descriptor.

![2](assets/2.png)  
Use the buffer to build full messages from the chunks of received data, deframing them by splitting on newline characters.

![3](assets/3.png)  
Pop the final data chunk off the `lines` list and use it as the buffer for the next iteration, as it will be a partial message.

![4](assets/4.png)  
Validate each deframed message against the JSON-RPC schema.

![5](assets/5.png)  
Send the session message to the read stream with `read_stream_writer`.

This function uses `TextReceiveStream` to read from the server’s `stdout` file descriptor, which sends chunks of data to the client. Because these chunks may not include a full message, the function creates a buffer that begins as an empty string. Then it iterates over each chunk in the stream, appending each to the buffer and splitting on newline characters, *deframing* the message. The buffer is then redefined as the last chunk of the deframed messages and used for the next iteration of the list. The complete deframed messages are then validated against the JSON-RPC message schema and wrapped in a `SessionMessage` object and sent to the `read_stream_writer` end of the read stream. The dispatcher’s receive loop picks up the message from the read stream and handles it depending on its type: request, response, or notification.

#### Client-to-server message flow

When the client sends a message to the server, the process is similar but simplified. The client sends a message via `ClientSession` as described in “Sending Messages”, after which the transport takes over: the `stdin_writer()` task reads the message from the `write_stream_reader` end of the write stream, serializes and frames it, and writes it to the server’s `stdin` file descriptor. In the `server.stdio` module, the `stdio_server()` context manager has a `stdin_reader()` nested function that runs as an async task, just like its `stdout_writer()` and the stdio client’s `stdin_writer()` and `stdout_reader()` functions. Example 8-20 shows the full code for the `stdin_reader()` nested function.

##### Example 8-20. The `stdin_reader()` nested function in the `stdio_server()` context manager represents the receive end of the message-receiving stream from the client

```
async def stdin_reader():
    try:
        async with read_stream_writer:
            async for line in stdin: 
                try:
                    message = types.jsonrpc_message_adapter.validate_json(
                        line, by_name=False
                    ) 
                except Exception as exc:
                    await read_stream_writer.send(exc)
                    continue

                session_message = SessionMessage(message)
                await read_stream_writer.send(session_message) 
    except anyio.ClosedResourceError:  # pragma: no cover
        await anyio.lowlevel.checkpoint()
```

![1](assets/1.png)  
Iterate through the lines of data from the client process’s `stdin` file descriptor.

![2](assets/2.png)  
Validate each line against the JSON-RPC schema.

![3](assets/3.png)  
Send the session message to the read stream with `read_stream_writer`.

This reads much like a simplified version of the client-side `stdout_reader()` function. The main difference is that instead of reading from the server process’s `stdout` file descriptor, it reads directly from its own `stdin`, and we do not need to do any manual buffering or deframing: messages come in to `stdin` already line-separated. All that is left to do is validate the message against the JSON-RPC message schema, wrap it in a `SessionMessage` object, and send it to the `read_stream_writer` end of the read stream. Once the message is sent, the dispatcher’s receive loop picks it up and processes it. Recall that the receive loop lives in the dispatcher, as you saw in Example 8-19.

### Disconnecting

Thanks to the features of context managers, handling the disconnection of the stdio transport (and any transport) is done in a `finally` block that is always run when the context manager is exited. On the client side, this occurs in `stdio_client()` in the `anyio.create_task_group` context manager, as you can see in Example 8-21.

##### Example 8-21. Handling disconnecting with the stdio client

```
async with anyio.create_task_group() as tg:
    tg.start_soon(stdout_reader)
    tg.start_soon(stdin_writer)
    try:
        yield read_stream, write_stream
    finally:
        shutting_down = True
        # Shutdown must finish even under caller cancellation.
        with anyio.CancelScope(shield=True):
            await shutdown()
        tg.cancel_scope.cancel()

...

async def _stop_server_process(process: ServerProcess) -> None:
    await _close_pipe(process.stdin) 
    if not await _wait_for_process_exit( 
        process, PROCESS_TERMINATION_TIMEOUT
    ):
        await _terminate_process_tree(process) 
        ...

...

async def shutdown() -> None:
    ...
    await _stop_server_process(process)
    await _aclose_all( 
        read_stream,
        write_stream,
        read_stream_writer,
        write_stream_reader,
    )
```

![1](assets/1.png)  
Close the `stdin` file descriptor of the server process if open.

![2](assets/2.png)  
Give time, defined by the `PROCESS_TERMINATION_TIMEOUT` constant, for the server process to exit gracefully after `stdin` closes.

![3](assets/3.png)  
If the process does not exit in time, terminate it depending on platform-specific termination logic. On POSIX systems, a `SIGTERM` is first sent, and then a `SIGKILL` if the process still hasn’t exited. On Windows, the process’s Job Object is terminated.

![4](assets/4.png)  
Close the read and write streams of the client.

This is the full code for the `stdio_client()` context manager’s disconnection logic, plus startup for additional context. When the context manager is closed, the `finally` block runs shutdown logic in a specified order. First, the server process’s `stdin` is closed if it is open, which signals for the server to exit on its own. Then, the process is given time to exit gracefully after `stdin` closes. If it does not exit in time, a `SIGTERM` is sent to force it to exit. Finally, the read and write streams of the client are closed.

## Streamable HTTP

For remote connections between clients and servers, whether across physical or virtual boundaries, Streamable HTTP is the officially distributed and documented remote transport for MCP. It is a single-endpoint, `POST`-only, stateless transport. Every message from the client is sent as its own HTTP `POST` request, and the server answers each `POST` with either a single JSON body or an SSE stream scoped to that one request. This is a choice the server makes per request rather than a mode it runs in. No state survives between requests, which is what makes Streamable HTTP servers straightforward to scale horizontally.

Unlike the stdio transport, Streamable HTTP doesn’t need to manually frame messages: a single outbound message is encapsulated in a single `POST` request, so the request itself is the frame. Responses in JSON mode are framed the same way, while SSE responses use `httpx2`’s built-in SSE support to handle framing, with one message sent per SSE event. Earlier protocol versions defined a stateful version of this transport, complete with session IDs, a long-lived `GET` stream for server-initiated messages, and resumability. You will meet those later in this section as legacy behavior the SDK still supports, but they are gone from the protocol itself.

###### Note

The Python SDK code in this section can be found in *mcp.client.streamable_http.py* and *mcp.server.streamable_http.py*. The latter represents a single session’s transport, even though a server can support multiple sessions. This higher level of abstraction is handled by the `StreamableHTTPSessionManager` in *mcp.server.streamable_http_manager.py*, which handles the lifecycle of each client/server session.

As in the stdio section, in this section we will go deep into the internals of how Streamable HTTP works, starting with how connections are opened by the transport, how message sending and retrieval work, as well as how connections are closed and what security considerations to be aware of. Throughout, you will develop an understanding of not only how the transport works under the hood, but the techniques it uses to frame messages and to handle concurrency and multiple sessions. You’ll also see how to potentially apply the designs of Streamable HTTP to designing your own transport if the need arises.

### Opening a Streamable HTTP connection

Opening a connection, as with all transports, begins on the client side. The majority of the code handling connections on the client side is located in the `stream​a⁠ble_​http_client()` context manager in the `mcp.client.streamable_http` module, as shown in Example 8-22. The opening lines of the context manager are similar to that of the stdio client context manager, which create the read and write stream pairs for the transport and instantiate the client object.

##### Example 8-22. The opening lines of the `streamable_http_client()` context manager

```
@asynccontextmanager
async def streamable_http_client( 
    url: str,
    *,
    http_client: httpx2.AsyncClient | None = None,
    terminate_on_close: bool = True,
) -> AsyncGenerator[TransportStreams, None]:
    client_provided = http_client is not None 
    client = http_client

    if client is None:
        client = create_mcp_http_client() 
```

![1](assets/1.png)  
The client context manager takes a required `url` parameter, signifying the URL of the server to connect to, as well as an optional `http_client` parameter to use for the connection. It also takes an optional `terminate_on_close` flag. It defaults to `True`.

![2](assets/2.png)  
The `http_client` parameter is an optional `httpx2.AsyncClient` instance to use for the connection. If not provided, a default client will be created.

![3](assets/3.png)  
Create a default client if one is not provided.

The client signature is a necessary departure from the stdio client’s: it takes a required `url` parameter to direct the client to the server. It also takes an optional `http_client`, which would be an instance of `httpx2.AsyncClient`. This allows the MCP client developer to instantiate their own HTTP client with their desired settings, such as timeout length, authentication, headers, and more. In addition, an optional `terminate_on_close` flag defaults to `True` and sends a `DELETE` request to the server to terminate the session on context manager exit for legacy connections with a session ID; on modern connections, a 405 error is returned, which is skipped in the `finally` block of Example 8-23. The 405 is ignored because post-2026-07-28 Streamable HTTP connections are stateless: they have no session to terminate, so nothing needs to happen.

Next, we see the familiar creation of the read stream and its writer, and the write stream and its reader. These are the memory object streams that will be yielded by this client to the `ClientSession` object. Then, if a preconfigured HTTP client is not provided, a default one is created with the recommended MCP timeouts via the `create_mcp_http_client()` function. The next part of the function sets up a `StreamableHTTPTransport` instance, which encapsulates mutable transport state like the session ID, as well as handlers for the processing requests and responses, reconnections, and more. We will visit the various functions in this class throughout this section. In Example 8-23, we see the instantiation of the transport class, then the familiar `create_task_group()` context manager used to start background tasks for the transport connection.

##### Example 8-23. Instantiating the transport class, starting tasks and yielding the read and write streams

```
transport = StreamableHTTPTransport(url) 

async with contextlib.AsyncExitStack() as stack:
    if not client_provided: 
        await stack.enter_async_context(client)

    read_stream_writer, read_stream = create_context_streams[
        SessionMessage | Exception
    ](0)
    write_stream, write_stream_reader = create_context_streams[
        SessionMessage
    ](0)

    async with (
        read_stream_writer,
        read_stream,
        write_stream,
        write_stream_reader,
        anyio.create_task_group() as tg,
    ):

        def start_get_stream() -> None: 
            tg.start_soon(
                transport.handle_get_stream, client, read_stream_writer
            )

        tg.start_soon( 
            transport.post_writer,
            client,
            write_stream_reader,
            read_stream_writer,
            write_stream,
            start_get_stream,
            tg,
        )

        try:
            yield read_stream, write_stream 
        finally:
            if transport.session_id and terminate_on_close:
                await transport.terminate_session(client)
            tg.cancel_scope.cancel()
```

![1](assets/1.png)  
Instantiate the transport class with the URL of the server.

![2](assets/2.png)  
If a preconfigured HTTP client is not provided, enter the context of the client into the `AsyncExitStack`. Otherwise, do not manage the client’s lifecycle.

![3](assets/3.png)  
Define but do not start the `GET`-stream task. This gets invoked only when a legacy `initialized` notification passes through it. On modern connections, this never runs.

![4](assets/4.png)  
Schedule the transport’s `post_writer` task. The remaining arguments are passed into the `post_writer`.

![5](assets/5.png)  
Yield back the read and write streams.

This can be pretty complex, but if we break it down, this becomes tractable. First, let’s zoom out to get a better idea of how this fits in to the larger connection initiation process. In Figure 8-4, we break down the connection initiation process into its various stages.

We begin the code from Example 8-23, which creates the read and write streams along with the transport object, and then schedules the transport’s `post_writer` task. Then the `yield` suspends, returning control to the caller (the MCP client), which instantiates a `ClientSession` with the yielded streams and starts making `POST` requests. When the session writes the first request to the write stream, the `post_writer` wakes and spawns an ephemeral per-request task that `POST`s the message to the server, including metadata like the protocol version, the client’s identity, and supported capabilities in the request’s `_meta` field. The server answers that `POST` with a single JSON object or an SSE stream scoped to that single request, and the response is sent back via the read stream.

![Diagram illustrating the connection initiation process for the Streamable HTTP transport, showing step-by-step interaction between the MCP client, transport, server, and ephemeral tasks.](assets/aiam_0804.png)

###### Figure 8-4. The connection initiation process for the Streamable HTTP transport

That’s the entire modern Streamable HTTP lifecycle, which sheds the handshake, the session, and any persistence between requests. State is now appropriately managed by the host application and client, if any is to be maintained, and is no longer a responsibility of the server or protocol. The `finally` block holds some backward compatibility: a `DELETE` is sent out at teardown only if a session ID is present. Prior to the 2026-07-28 revision, initiating a connection took many steps: an `initialize()` request, then an `InitializeResult` holding a session ID, and the `initialized` notification would trigger `start_get_stream()`, opening a long-lived `GET` stream for server-sent messages.

The v2 SDK may still do this to maintain backward compatibility with older servers, since the high-level `Client` defaults its `mode` parameter to `"auto"` and starts a connection by checking `server/discover` and falling back to the original process only if that didn’t work.

###### Note

This will become clearer, but now is a good time to point out the distinction between the various streams mentioned here. The read and write streams are the familiar memory object streams that you first encountered in “The Session Objects”. These represent the bidirectional communication channel between the session object and the transport itself, preventing sessions and transports from being entangled and allowing users to drop in any transport they wish without having to change their client code. On legacy connections only, a challenger appears: a single long-lived `GET` stream used by the server to deliver unsolicited messages to the client.

This connection initiation starts a single long-lived task: the `post_writer` loop, which listens on the `write_stream_reader` for outbound messages from the session. It can be thought of as a dispatcher: it never calls the server itself but gives the request to an ephemeral per-request task. On legacy connections, a second long-lived task joins it: Streamable HTTP’s `handle_get_stream()`, which gets started when the legacy initialization completes.

On the server side, nothing is initiated: remember that clients *always* initiate connections. With Streamable HTTP, the server’s transport is an ASGI application, allowing for high-performance asynchronous connections between the server and any number of clients. When the server is started, it creates a task group and yields, which allows for tasks to be spawned when it receives an HTTP request.

### Sending messages

In the previous section, you learned about the client-side Streamable HTTP transport’s `post_writer` task, which handles sending messages from the client to the server. In this section, we will dive deeper into what this task looks like and how it works, building an intuition for how clients send messages to servers before moving to the server side of things and seeing how servers send messages back to clients, whether they’re responses to requests or one-way notifications.

#### From the client

When a message is sent from the client to the server, frequently a request, the transport object’s `post_writer()` function is used. It’s the equivalent of the stdio client’s `stdin_writer()` function, in that it listens to the `write_stream_reader` for messages sent by the `ClientSession`, processes them, and sends them on their way to the server. Example 8-24 shows the full code for `post_writer()`, which can be found in `mcp.client.streamable_http​.Streama⁠ble​HTTPTransport`.

##### Example 8-24. The `post_writer()` function in the `StreamableHTTPTransport` class, which listens to the write stream via the `write_stream_reader`

```
async def post_writer(
    self,
    client: httpx2.AsyncClient,
    write_stream_reader: StreamReader,
    read_stream_writer: StreamWriter,
    write_stream: ContextSendStream[SessionMessage],
    start_get_stream: Callable[[], None],
    tg: TaskGroup,
) -> None:
    """Handle writing requests to the server."""
    try:
        async with write_stream_reader, read_stream_writer, write_stream:

            async def _handle_message(
                session_message: SessionMessage,
            ) -> None:
                message = session_message.message
                if self._consume_modern_cancellation(session_message): 
                    return
                metadata = (
                    session_message.metadata
                    if isinstance(
                        session_message.metadata, ClientMessageMetadata
                    )
                    else None
                )

                is_resumption = bool(metadata and metadata.resumption_token)

                if self._is_initialized_notification(message): 
                    start_get_stream()
                ...
                ctx = RequestContext( 
                    client=client,
                    session_id=self.session_id,
                    session_message=session_message,
                    metadata=metadata,
                    read_stream_writer=read_stream_writer,
                )

                async def handle_request_async():
                    if is_resumption:
                        await self._handle_resumption_request(ctx)
                    else:
                        await self._handle_post_request(ctx)

                if isinstance(message, JSONRPCRequest): 
                    post = _InFlightPost(
                        scope=anyio.CancelScope(),
                        modern=self._protocol_version_header
                        in MODERN_PROTOCOL_VERSIONS,
                    )
                    ...
                    self._in_flight_posts[message.id] = post
                    tg.start_soon(
                        self._run_request_post,
                        handle_request_async,
                        post,
                        message.id,
                    ) 
                else:
                    await handle_request_async()

            async for session_message in write_stream_reader: 
                ...
    ...
```

![1](assets/1.png)  
On a modern (2026-07-28) connection, a cancellation notification is never sent to the server. Instead, this consumes it and aborts the matching in-flight `POST`.

![2](assets/2.png)  
Legacy connections only: an `initialized` notification starts the `GET` stream listener. Modern clients never send this notification.

![3](assets/3.png)  
Create a `RequestContext` object to be injected into the request handlers.

![4](assets/4.png)  
Requests are tracked in `_in_flight_posts` with their own cancel scope and a flag recording whether the connection is modern.

![5](assets/5.png)  
Start a new task to handle the request if it is a request; notifications and responses (the `else` branch) are handled synchronously.

![6](assets/6.png)  
Listen to the write stream via the `write_stream_reader`.

The `post_writer()` function is a long-lived task that runs as a loop. This general message handler has a few branches that handle the various kinds of messages that it may receive from the session, which it will then send on to the server. However, `post_writer()` has the same general structure as the stdio client’s `stdin_writer()` function. While it iterates through the messages in the `write_stream_reader`, it checks to see whether the message is a connection resumption request, an initialized notification, or a request, and delegates to the appropriate handler. The key handler for sending messages is `_handle_post_request()`, which is called for all messages. The difference between the message types is that requests are called in their own background task, while notifications and responses are handled synchronously because they don’t expect a response. The same function is used for all outgoing messages, however.

The `_handle_post_request()` function begins by setting up headers for the message, extracting the message from the `ctx` context object, and then opening a streaming HTTP response with a context manager. Doing this allows the underlying connection to remain open since a server may respond with either a complete JSON response or an SSE stream that stays open to send subsequent events. This allows the client to find out what kind of response it is getting from the server without blocking other connections, and then it can decide how to handle the response. Example 8-25 shows the beginning of the `_handle_post_request()` function, which sets up message headers and opens a `POST` stream.

##### Example 8-25. Opening a streaming HTTP response for incoming request messages

```
async def _handle_post_request(self, ctx: RequestContext) -> None:
    """Handle a POST request with response processing."""
    message = ctx.session_message.message
    headers = self._prepare_headers() 
    if ctx.metadata is not None and ctx.metadata.headers is not None: 
        headers.update(ctx.metadata.headers)

    async with ctx.client.stream( 
        "POST",
        self.url,
        json=message.model_dump(
            by_alias=True, mode="json", exclude_unset=True
        ), 
        headers=headers,
    ) as response: 
      ...
```

![1](assets/1.png)  
Prepare the headers for the outgoing message.

![2](assets/2.png)  
Merge in any headers supplied via the request’s metadata, such as the stamped `MCP-Protocol-Version` header.

![3](assets/3.png)  
Open a streaming HTTP response with the `POST` method, the URL, the message serialized to JSON, and the prepared headers.

![4](assets/4.png)  
Serialize the incoming message to JSON via the `model_dump()` function.

![5](assets/5.png)  
Creating the context manager stream sends the `POST` request to the server.

This is where things get a bit hairy, since we’re preparing an HTTP request to send an MCP request inside of. Outgoing messages from the client are always sent via a `POST` HTTP request using an ephemeral channel. This function adds MCP-specific headers like the session ID to the standard `httpx2` headers, extracts the incoming message from the context object, and then opens a streaming HTTP response channel for the response. After doing some error checks and handling, the response from the server is then handled based on the content type of the response (not shown in this snippet). The connection is closed when we leave the scope of the context manager.

#### From the server

On the server side, message sending begins when the server session writes a message to the write stream, which is then picked up by the server-side transport code. Specifically, the message is picked up by the `message_router()` function defined in `StreamableHTTPServerTransport.connect()` as a long-running background task. This task listens to the write stream and routes messages to the appropriate open request stream based on the message’s session ID. For the majority of server-sent messages, the destination is `_handle_post_request()`: not only are direct request responses handled here, but also progress notifications and log messages associated with a particular request. With Streamable HTTP, there are two modes: JSON and SSE. In JSON mode, the response is simply sent in a JSON body, as shown in Example 8-26.

##### Example 8-26. Sending a JSON response from the server

```
if self.is_json_response_enabled:
    ...
    try:
        response_message = None
        async for event_message in request_stream_reader: 
            if isinstance(
                event_message.message, JSONRPCResponse | JSONRPCError
            ):
                response_message = event_message.message 
                break
            else:
                logger.debug(f"received: {event_message.message.method}")

        if response_message:
            response = self._create_json_response(response_message) 
            await response(scope, receive, send) 
        else:
            logger.error("No response message received before stream closed")
            response = self._create_error_response( 
                "Error processing request: No response received",
                HTTPStatus.INTERNAL_SERVER_ERROR,
            )
```

![1](assets/1.png)  
Listen to the request-specific stream for messages.

![2](assets/2.png)  
If the message is a response or error, break out of the loop.

![3](assets/3.png)  
Create a JSON response from the response message with Starlette’s `Response` class.

![4](assets/4.png)  
Send the response to the client.

![5](assets/5.png)  
If the stream closes without receiving any response, create an error response and send it to the client.

This is a snippet from `_handle_post_request()` that handles building JSON responses in JSON mode. First, the `is_json_response_enabled` flag is checked to see whether JSON mode is enabled. If it is, the function enters a loop to listen to the request stream for response messages from the server session. When the code detects a response or error in the request stream, it breaks out of the loop and calls `_create_json_response()`, which sets up the response headers, adds the message to the response body, and then returns the created object.

###### Note

Messages sent by the server over Streamable HTTP are *always* HTTP responses to existing `POST` requests. Prior to the 2026-07-28 protocol revision, servers could send unsolicited messages on their own over a long-lived `GET` stream.

Streaming, or SSE, mode is more complex. A server operating in this mode sets up two memory object streams: `sse_stream_writer` and `request_stream_reader`. Then it calls the asynchronous method `_run_sse_writer()`. Example 8-27 shows the basic outline for sending responses from `_handle_post_request()` in SSE mode: a priming event is sent for resumability, then for each message in the stream, an event data dictionary is created that holds the event type (`message`) and the data as a JSON object, as well as an optional ID. This is sent to the stream, but if the message is a response or error, the loop is broken out of, and the error is logged. After the stream is closed or errored, the writer is closed.

###### Note

This code still exists in the SDK, but it’s now a legacy path for connections on older protocol versions, as there is no session-based resumability in the new stateless protocol.

##### Example 8-27. The `_run_sse_writer()` method in the `StreamableHTTPServer​Tran⁠s​port` class, which sends messages to the SSE stream

```
async def _run_sse_writer(
    self,
    request_id: RequestId,
    sse_stream_writer: MemoryObjectSendStream[SSEEvent],
    request_stream_reader: MemoryObjectReceiveStream[EventMessage],
    priming_event: SSEEvent | None,
) -> None:
    """Forward `_request_streams[request_id]` onto the SSE wire for one POST."""
    try:
        async with sse_stream_writer, request_stream_reader:
            if priming_event is not None:
                await sse_stream_writer.send(priming_event) 
            async for event_message in request_stream_reader:
                event_data = self._create_event_data(event_message) 
                await sse_stream_writer.send(event_data) 
                if isinstance(
                    event_message.message,
                    JSONRPCResponse | JSONRPCError,
                ):
                    break 
    except anyio.ClosedResourceError:
        logger.debug("SSE stream closed by close_sse_stream()")
    except Exception:
        logger.exception("Error in SSE writer")
    finally:
        logger.debug("Closing SSE writer")
        self._sse_stream_writers.pop(request_id, None)
        await self._clean_up_memory_streams(request_id) 
```

![1](assets/1.png)  
Create and send an empty event with an event ID if the protocol version is equal to or greater than `2025-11-25`.

![2](assets/2.png)  
For each message in the request stream, create the event dictionary.

![3](assets/3.png)  
Send the event dictionary to the SSE stream.

![4](assets/4.png)  
If the message is a response or error, break out of the loop, just as in the JSON mode handler.

![5](assets/5.png)  
Clean up the memory streams and remove the writer from the dictionary.

Functionally, the SSE writer has the same order of operations as the JSON mode handler: it translates a session-sent message into the proper format and sends it to the requestor. In JSON mode, this is a JSON response sent via Starlette’s `Response` class, while in SSE mode, this is an event dictionary that is sent to the SSE stream via the stream writer’s `send()` function. The differences arise from the different transport protocols being used. The JSON response can be sent directly, while the streaming response requires additional overhead, like stream reader and writer management and a priming event.

When the stream is exhausted, the process errors out, or the stream for a specific request is closed externally, the stream writer is closed and the memory streams are cleaned up. While the `_handle_post_request()` function is larger than these two snippets, these are the core operations that are performed for both modes using the streaming HTTP transport.

Next, let’s look at how messages are received via the Streamable HTTP transport, again beginning with looking at the client and then the server.

### Receiving messages

When a client sends a message to a server, it does so by opening a `POST` request to the server’s endpoint. The server then responds with its message in the body of its response to the client. This response is received by the already-open `POST` stream that you saw in Example 8-25 and is parsed by specific handlers based on the content type of the response. In JSON mode, the response is parsed as a JSON object and handled by the `_handle_json_response()` function, while in SSE mode, the response body is wrapped in an `EventSource` and handled by `_handle_sse_response()`, which iterates over the events as they arrive. Example 8-28 shows how `_handle_post_request()` handles both JSON and SSE modes.

##### Example 8-28. Handling a `POST` response from the server

```
async def _handle_post_request(self, ctx: RequestContext) -> None:
    """Handle a POST request with response processing."""
    ...
    async with ctx.client.stream(
        "POST",
        self.url,
        json=message.model_dump(
            by_alias=True, mode="json", exclude_unset=True
        ),
        headers=headers,
    ) as response: 
        if response.status_code == 202:
            logger.debug("Received 202 Accepted")
            if isinstance(message, JSONRPCRequest):
                await self._resolve_abandoned_request( 
                    ctx.read_stream_writer,
                    message.id,
                    "server answered a request with 202 Accepted",
                    code=INVALID_REQUEST,
                )
            return
        ...
        if self._is_initialization_request(message):
            self._maybe_extract_session_id_from_response(response)

        if isinstance(message, JSONRPCRequest):
            content_type = (
                response.headers.get("content-type", "").lower()
            )
            if content_type.startswith("application/json"):
                await self._handle_json_response( 
                    response,
                    ctx.read_stream_writer,
                    request_id=message.id,
                )
            elif content_type.startswith("text/event-stream"):
                await self._handle_sse_response(response, ctx) 
            else:
                logger.error(
                    f"Unexpected content type: {content_type}"
                ) 
                ...
```

![1](assets/1.png)  
As seen in Example 8-25, the initial `POST` stream is set up here, and the message is sent to the server.

![2](assets/2.png)  
A `202 Accepted response` is valid only as an answer to a notification, and it ends the HTTP exchange. If this comes with a request, the server would stay waiting for a message that will never come, so we resolve the request with an error instead.

![3](assets/3.png)  
If the received message’s `content-type` is JSON, call the JSON handler.

![4](assets/4.png)  
If the received message’s `content-type` is SSE, call the SSE handler.

![5](assets/5.png)  
If the received message’s `content-type` is unexpected, call the unexpected content type handler.

This snippet of `_handle_post_request()` shows the part of the code that handles the incoming server response on the open `POST` stream. First, it checks whether the response has a 202 status code. This signifies the receipt of a client-sent notification, and since no response is expected from the server, the function returns, closing the stream. The exception to this is when a `202` arrives in answer to a request rather than a notification. The `202` in MCP is a notification response and implies that no more responses are expected, so `_resolve_abandoned_request()` resolves the request with an `INVALID_REQUEST` error rather than waiting for a response that won’t ever arrive.

If the incoming message’s root (the originating message) is a `JSONRPCRequest`, the `content-type` is checked and the appropriate handler is called. If the `content-type` is JSON, `_handle_json_response()` reads the response body as a JSON object, validates it, creates a `SessionMessage` object out of it, and sends it to the session’s read stream. Handling the SSE response is similar, but it iterates through an `httpx2.EventSource` object to read the response body as a stream of events in `_handle_sse_response()`. For each event, `_handle_sse_event()` is called, which writes the original ID to the event itself, creates a `SessionMessage` object from it, and sends it to the session’s read stream with the read stream writer to be processed by the session. Once the stream is exhausted, it is closed because the `POST` streams are ephemeral.

###### Note

This has been a long and dense chapter. Consider reviewing what happens at the level of the session objects in “The Session Objects”.

As of version 2026-07-28, messages from the server are always HTTP responses to a client’s `POST`. If the server needs something from the client mid-operation, it says so in the result it returns by setting `resultType` to `input_required`, and the client follows up with a new request. The one long-lived stream that remains is opt-in: a client that wants change notifications can call `subscriptions/listen`, and the server keeps that request’s `POST` SSE response stream open to deliver change notifications for as long as the client cares to listen.

Earlier versions handled this differently. The client opened a dedicated long-lived `GET` stream after initialization, and the server pushed unsolicited messages (like `list_changed` notifications) onto it via `_handle_get_request()`. The SDK retains that path for legacy connections; a modern server answers `GET` with a 405.

<aside data-type="sidebar" epub:type="sidebar">

# Server-Sent Events

Before the introduction of Streamable HTTP, the go-to transport for remote MCP connections was HTTP server-sent events (SSE). SSE is a protocol that allows for a long-lived connection to be established between a client and a server, and for messages to be sent back and forth over that connection. However, as it began to be adopted, it became clear that SSE had fundamental problems that made it unsuitable for production use:

Two endpoints increased complexity  
SSE required two endpoints: an HTTP `POST` endpoint for requests, and a long-lived SSE stream endpoint for responses from the server, making implementation complex without any real benefit. This also made correlating requests and responses difficult for builders.

Long-lived SSE connections  
Maintaining long-lived SSE connections made serverless MCP difficult and expensive, preventing scaling to zero on such platforms. Additionally, these connections were not resumable and allowed for the validation of credentials only when the connection was initially established, not on any later messages, potentially leading to security vulnerabilities.

Lack of resumability  
SSE connections were not resumable, so in-flight responses could be lost with a dropped connection.

SSE was deprecated in favor of Streamable HTTP because of these problems with the 2025-03-26 protocol version, and [SEP-2596](https://oreil.ly/vGaaO) formalized that deprecation. SDKs still support SSE for backward compatibility with older servers, but it will be a candidate for removal soon.

</aside>

### Disconnecting

Because the Streamable HTTP transport is stateless, there is nothing to terminate: no subprocess as in stdio connections, and no long-lived session-scoped stream like Streamable HTTP had in older protocol versions because the *connection* is just a series of `POST`s. Disconnecting from the client side means just cancelling the active task group with `tg.cancel_scope.cancel()`. This aborts any in-flight `POST`s and then closes the memory stream endpoints with `aclose()`. On legacy connections, the client first calls `terminate_session()`, which sends a `DELETE` request so the server can clean up its session state; a modern server answers with a `405`, which the client ignores. On the server side, disconnection happens when the `connect()` context manager exits at server shutdown. With no session state to tear down, cleanup amounts to closing any open request streams and the memory stream endpoints.

## The Transport Contract

The architecture of MCP allows for the implementation of custom transports, which can be used to support unique use cases that the standard transports do not cover. These cases could be based on performance (gRPC or WebSocket could allow for faster communication or larger file transfer), security compliance, or interactions with unique network topologies.

While the implementation details will vary greatly depending on the transport you are building support for, the Python SDK provides an implicit contract that a custom transport must fulfill (contrast this with the TypeScript SDK, which has an explicit interface for transports). Regardless of the transport being used, the session object will read from a pair of zero-sized memory object streams: one receive stream and one send stream. Your transport must be able to write to and read from these streams. For it to do so, you should follow these steps:

1.  Create two memory stream pairs with `anyio`. In the official transports, these are conventionally called `read_stream_writer` and `read_stream` for the read (receive) stream, and `write_stream` and `write_stream_reader` for the write (send) stream. The `read_stream_writer` and `write_stream_reader` endpoints belong to the transport, and the other *ends* belong to the session object.

2.  Establish the connection between client and server. This is dependent on your transport: e.g., this is done in stdio by spawning a subprocess.

3.  Start a read task. This task will read from the wire in a loop, deframe any messages (depending on how your transport frames messages), deserialize them, wrap them in a `SessionMessage` object, and then push it (or any errors that come up during this process) into `read_stream_writer`.

4.  Start a write task. This task works like the read task, but in reverse. In a loop, it will read `SessionMessage` objects from the `write_stream_reader`, serialize them to JSON, frame them according to the details of your transport, and send them, also according to the details of your transport.

5.  Yield the `read_stream` and `write_stream` objects back to the session object. When this is done, the transport is ready to be used.

6.  Clean up on exit. The caller of your transport (whatever is using your transport, such as an MCP client in a host application) will often access your transport as a context manager, so when the context manager exits, your transport regains control. Your transport is then responsible for cleanup: doing any cleanup required at the wire level (such as terminating the subprocess in stdio), cancelling the task group (which terminates the read and write tasks from steps 3 and 4), and then closing the memory stream endpoints. These steps are best handled in a `finally` block so that they will always be executed on exit, with the paired `try` block used for yielding the streams to the session object.

This is the generic pattern for any transport implementation, custom or otherwise. The official transports follow this pattern, and the Python SDK’s `ClientSession` and `ServerSession` classes are designed to work with any transport that fulfills this contract.

## Transport-Level Security Considerations

Each transport carries its own threat model, shaped by where the connection lives. With stdio, the client spawns the server as a subprocess, so the risks are local ones: a malicious or compromised server binary executes arbitrary code with the client’s privileges the moment it starts, and it inherits whatever the host process exposes, including environment variables, a common hiding place for API keys. The mitigations follow from that: install servers only from sources you trust and pin their versions, run them with the least privilege you can (sandboxed or containerized where possible), and pass secrets explicitly rather than handing over the full environment. Chapter 7 covers the practical side of vetting and configuring servers.

Streamable HTTP moves the threat model onto the network. Anything between the client and server can read or alter plain-text traffic, so Transport Layer Security (TLS) is not optional in production, and because each request stands alone, every request must be authenticated; there is no session for trust to ride on. That statelessness also sunsets a whole class of attacks: with no session IDs, there is nothing to hijack or fixate, though a server that still accepts legacy connections keeps those risks and must generate unpredictable session IDs. Finally, a “local” server exposed over HTTP is still a network server: bind it to 127.0.0.1 rather than 0.0.0.0 and validate Origin headers, or a malicious web page can reach it through DNS rebinding.

###### Tip

MCP has an excellent [Security Best Practices page](https://oreil.ly/FhqV_) covering attacks and mitigations at all levels.

## The Right Transport for Your Use Case

You should consider several factors when picking the right transport for your use case. If you’re a client developer, you may want to support both stdio and Streamable HTTP transports, especially if your host application supports user-installed servers. If you are building servers, you have a few questions to answer to help guide your choice; see Table 8-3.

<table id="transport_decision_table" class="pagebreak-before less_space">
<caption>Table 8-3. Choosing between the standard transports</caption>
<thead>
<tr>
<th>Consideration</th>
<th>stdio</th>
<th>Streamable HTTP</th>
</tr>
</thead>
<tbody>
<tr>
<td><p>Server runs local to the client</p></td>
<td><p>Yes</p></td>
<td><p>Yes</p></td>
</tr>
<tr>
<td><p>Server runs remotely or needs network exposure (such as from a Docker container)</p></td>
<td><p>No</p></td>
<td><p>Yes</p></td>
</tr>
<tr>
<td><p>Authentication</p></td>
<td><p>None—trust comes from the local process boundary</p></td>
<td><p>OAuth 2.1 or API keys</p></td>
</tr>
<tr>
<td><p>Latency</p></td>
<td><p>Lowest—local pipes, suitable when &lt; 1 ms is critical</p></td>
<td><p>Network dependent</p></td>
</tr>
<tr>
<td><p>Horizontal scalability</p></td>
<td><p>No—one server process per client</p></td>
<td><p>Yes—stateless requests sit naturally behind a load balancer.<sup>a</sup></p></td>
</tr>
<tr>
<td><p>Best suited for</p></td>
<td><p>Development, personal projects, local tooling</p></td>
<td><p>Production and enterprise deployments</p></td>
</tr>
</tbody>
<tbody>
<tr class="footnotes">
<td colspan="3"><p><sup>a</sup> Streamable HTTP is stateless by default, but you can optionally set <code translate="no">stateless_http</code> to <code translate="no">True</code> in <code translate="no">run()</code>, forcing older connections to be stateless. See “Sharing Your Server”.</p></td>
</tr>
</tbody>
</table>

These questions will help you guide your choice of transport and think through the trade-offs involved in each choice. Overall, the production versus development question is the most important. If you’re building anything for production, there is no other choice (besides potentially a custom transport) but Streamable HTTP.

# Summary

In sum, transports are a key part of the MCP architecture whose details are largely hidden from the developer. In this chapter, you saw more of these details than even many MCP maintainers do. We took a layered approach, starting with understanding the role messages play in MCP and their various types, such as request and response messages. We then moved on to session objects, which are collectively the core interaction layer between client and server code and the transport itself, abstracting away the details of how messages are sent and received over the wire by the transport. After that, we went into the next layer, examining transports themselves: stdio, Streamable HTTP, and a brief detour into SSE. We also made explicit the contract that a transport must fulfill to be compatible with the session objects to help you design your own transports. Finally, we touched on a decision-making framework for picking the right transport for your use case.

# Chapter 9. Wrapping Up: Tools to Help You Build, MCP Extensions, and Contributing to MCP

What a ride. In this book, you’ve learned the following:

- What MCP is and how it is designed

- How to make LLM applications that can act, plan, and use tools on their own with MCP clients

- How to provide tools, prompts, resources, and more to agents with MCP servers

- How to defend and test your MCP servers

- How transports carry messages between clients and servers, and how it’s done without maintaining state

Now that you’ve learned all about the core of MCP, let’s wrap up by exploring some tools to help you build and effectively use MCP servers and clients. You’ll also learn about MCP extensions and how to contribute to the MCP community.

# Tools to Help You Build

With the explosion of MCP’s popularity, tools were created (and are being created) to help you better build and use MCP servers and clients. They tend to solve common problems that either are unaddressed by MCP itself, or make the experience of deploying and operating MCP-powered agents easier and more compliant for builders.

While many third-party tools have been released, they’ve really coalesced around *governance* (how we deploy, maintain, authorize use of, and serve MCP servers) and *context management* (how we effectively use context to keep token usage low but response quality high). In this section, we will look at the landscape of these two broad areas while also digging into specific tools, like the MCP registry for improving server discovery, Code Mode for more efficient tool calling, alternative MCP frameworks for better developer experience, and testing tools.

## MCP Registry

The [MCP registry](https://oreil.ly/hpA4N) is the first attempt at providing a programmable, centralized repository of all MCP servers. Before the registry, you had to dig through the internet, and more often GitHub, to find MCP servers that could be used for a given task. Even though MCP is all about discoverability internally, it wasn’t initially built to enable discovery of entire servers. This became a problem as the community formed and began building exponentially increasing numbers of MCP servers: most had only a repo on GitHub, which can make it hard for humans and agents to sift through the noise for the perfect server.

The MCP registry solves this by acting as a browsable, centralized *metaregistry* for data about MCP servers that references the MCP server code or binaries that live in other package registries, such as PyPI or npm. This registry also has a robust API so that developers can easily programmatically submit their server to the registry, and agents can easily pull and browse registry data in a standardized format.

However, having a repository of MCP server metadata isn’t really the most interesting aspect of this project. The API for submitting servers and querying servers on the registry is a useful part of the architecture, but the really exciting part of the registry as it’s proposed is that it is built to be *the* source for more heavily curated subregistries. A *subregistry* is an MCP registry that consumes data from the canonical registry and implements the [MCP Registry OpenAPI specification](https://oreil.ly/0F5EL), allowing the maintainer to build a web frontend or for users to programmatically connect to the registry.

The vision is that subregistries are hosted both by large, trusted organizations like Anthropic and GitHub as well as smaller organizations, community groups, and community members, and reflect the curation of those maintainers. The OpenAPI spec even provides a `_meta` field where maintainers can provide their own additional metadata, such as user comments, ratings, status labels, or anything else that they want. Subregistry maintainers are limited only by their imaginations: one could easily imagine an internal subregistry for a large organization that contains only servers that the organization’s security team has vetted.

The architecture of the MCP registry is shown in Figure 9-1.

![Diagram illustrating the MCP registry ecosystem, showing the flow of server information from developers to the official MCP registry and various interlinked subregistries, which connect to clients like Claude Code, VS Code, and custom clients.](assets/aiam_0901.png)

###### Figure 9-1. The architecture of the MCP registry ecosystem, showing public and private subregistries and their connections to the official MCP registry and one another

At the top of this architecture is the official MCP registry. This is where MCP server developers submit their server’s metadata, including where the actual packaged code lives. Subregistries can pull data from the official MCP registry *and* from other subregistries, and even have their own server entries, such as for servers that are internal to an enterprise with its own MCP registry. Subregistries can curate the data they pull from the official registry, add additional metadata and annotations, and serve more specific communities. Downstream of that, users can pull from the official registry or any subregistry by using the same API with the tool of their choice.

The basic server metadata that gets added to the official MCP registry is minimal, but flexible enough to allow subregistries to be creative with the way they annotate and display server information. The basic fields include the server’s name, description, title, the repository where the server’s code is hosted, as well as a list of packages that point to whatever package registry hosts the server, such as npm or PyPI. The full schema is available at the [MCP registry GitHub repository](https://oreil.ly/flhgQ). This specification includes a `_meta` field that can be used by both the publisher to provide server metadata and the registry provider to add registry-specific metadata for users of the registry. This is where a subregistry would store its specific data, such as user ratings for a server, allowing humans, traditional software, and agents to get all the data used by a given subregistry to enrich its server listings.

## Governance

For enterprises, building an MCP server and hosting it somewhere really isn’t enough. Many organizations may want to deploy multiple servers behind a unified authentication experience, or a single API endpoint allowing for server proxying, or just have an easier time deploying agents at all. These features (and many more) are offered by the class of tools and platforms I’m calling *all-in-one governance tools*. These tools are as diverse as their users’ needs, but the common thread is that they provide a way for providers to secure, deploy, and host MCP servers. Some are truly all-in-one, like [MintMCP](https://mintmcp.com), [Arcade Cloud](https://arcade.dev), and [Prefect Horizon](https://prefect.io/horizon), providing deployment tooling, *MCP gateways* (a single, secure entrypoint to all MCP servers an organization provides), ready-to-use MCP subregistries, authentication, observability tooling, and often much of the same tooling for agents as well.

Others are more focused. [Cloudflare MCP portals](https://oreil.ly/8fQKz) are pure MCP server gateways for Cloudflare users, allowing them to put multiple unsecured and secured MCP servers behind a single endpoint. Beyond that, MCP portal administrators can selectively provide tools from the pool of servers managed by a portal. The portal endpoints themselves come with query parameters that provide options for users calling the servers within that portal. The `minimize_tools` option, for example, allows agents to get a tool’s full definition on demand, rather than up front, and `search_and_execute` limits the total number of tools available to the connected host application to two: `query` for finding tool definitions and `execute` for calling said tools.

Some gateways are extremely broad. IBM’s open source [ContextForge](https://oreil.ly/KMdvY) is another all-in-one governance tool, but it casts a much wider net than the tools we’ve discussed so far. It’s a gateway and registry that federates MCP servers, A2A agents, and even plain REST and gRPC APIs all behind a single governed endpoint, bringing discovery, OpenTelemetry-based observability, and an admin dashboard for authorization and configuration.

Anthropic has also released a related feature called *MCP tunnels*. Traditionally, if you are hosting an MCP server on your own infrastructure, you have to open an inbound port to your network so that clients can open a connection, creating a new attack surface. MCP tunnels flip that, allowing a service internal to your network to establish a connection to an Anthropic-controlled edge proxy, which clients wanting to use your servers will connect to and communicate with via the open session. This is done using two components: `cloudflared`, the tunnel daemon that opens the outbound connection, and Anthropic’s proxy, which clients will connect to when requesting a connection to your MCP server. Figure 9-2 demonstrates the relationship of the MCP server, the host application, and the local network with and without MCP tunnels.

The main advantage of using MCP tunnels is closing off the inbound attack surface to your network, since you are no longer required to open a port to the public internet and invite potentially malicious connections. Tunnels also provide IP validation for requested connections as well as TLS encryption between yourself and your client, preventing Anthropic and providers like Cloudflare from reading the traffic between clients and your servers.

![Diagram comparing network security: a direct inbound connection exposing the MCP server to open ports versus using MCP Tunnels to shield the network with an outbound connection to an Anthropic edge proxy.](assets/aiam_0902.png)

###### Figure 9-2. The security posture and attack surfaces with and without MCP tunnels

## Code Mode

To power its MCP portals, Cloudflare also developed [Code Mode](https://oreil.ly/SQF9S), inspired in part by Anthropic’s [code execution research](https://oreil.ly/Ct0pi). Code Mode was developed as a way for Cloudflare to reduce token use for its own agents while also increasing performance when its agents were overloaded with tools.

With Code Mode, instead of loading the full tool schema from one or more MCP servers into the agent’s context window, Cloudflare’s agent SDK will convert the tool spec into a more compact TypeScript API. This is then sent to the LLM to write code against, depending on what the user requests, and that code is executed in an isolated sandbox. When a tool needs to be called, instead of the model requesting it and the client sending the `CallTool` message to the MCP server for each successive call, that is all done at once by the generated code in the sandbox, which will emit the proper JSON-RPC messages to the server. The sandbox acts as a second client, credentials and all, preventing any credentials from being exposed to the model.

###### Note

You might see a pattern here if you squint hard enough. Code Mode and code execution both try to shove as much deterministic code as possible into a single tool call. When we talked about tool design in Chapter 5, I recommended something similar: build tools that encode full behaviors rather than composable atoms of behavior. When we build in this way, we are also shoving as much deterministic code as possible into a single tool call. This reduces the number of tools used, the context used, and the amount of confusion your model will experience at its choice of tools to use.

Another form of this is available as well, in which the sandboxed code execution is a part of the MCP server, rather than the host application holding the MCP client. Cloudflare’s Code Mode MCP server takes this approach to tame its enormous API. Rather than expose each of its 2,500+ endpoints as individual tools, Cloudflare decided to expose just two tools on its MCP server: `search()` and `execute()`. The agent writes JavaScript that gets fed to `search()` to find the endpoints it needs (the OpenAPI spec never enters the model’s context, only the results), then writes JavaScript against `execute()` to make the authenticated calls, chaining requests, and pagination handling in a single run. The code executes in a server-side isolated worker with no filesystem, no environment variables, and outbound network access shut off. This gets Cloudflare access to its entire API [for around 1,000 tokens](https://oreil.ly/JSwgk). This is similar to `search_and_execute` portal mode described earlier; the difference from client-side Code Mode is just where the sandbox runs and who knows about the API.

So why isn’t this used universally? There are a few reasons. First, Code Mode is not a universal win for every call. If you have only a small number of purpose-built tools that don’t require much, if any, training at all, you won’t see much of a win with Code Mode. Second, if you do need to chain tools intelligently, but the structure of that chain itself depends on the *meaning* of the output of previous tool calls, then Code Mode won’t be as helpful. This is because the output of each tool needs to go to the LLM rather than being consumed as input by the next tool, requiring a round trip to the model for each tool call, compounding error and slowing responses. This can also cause security risks, since untrusted tool output is being fed directly back into the model.

## Alternative MCP Frameworks

As you’ve now learned, the MCP SDKs are powerful but sometimes confusing. This has led to some organizations deciding to roll their own frameworks using the canonical SDKs to add their design philosophy and attempt to improve the developer experience. Early on, several alternative frameworks sprung up to address issues that some of the official SDKs had—like not fully implementing the MCP spec or slow development times. These have largely been addressed, and so many of these projects have been abandoned. Two major ones remain, however.

Prefect, the creators of Horizon, also created [FastMCP](https://oreil.ly/8FMLt). Currently on v3, some of the design choices from v1 were useful enough to eventually be incorporated into the MCP Python SDK and have become the standard way of building MCP servers in Python (the SDK’s class has since been renamed `MCPServer`, while Prefect’s FastMCP keeps the original name). Even in v3, the patterns for building servers remain the same, so moving your server logic to FastMCP is typically just a matter of changing the imports. The full framework now includes support for building clients with full protocol support and MCP Apps, which we will visit in “MCP Extensions”. While FastMCP really shines for its developer experience, the major value add is support for proxy servers, middleware, authentication, and other features that are a major part of productionizing your servers.

The other major alternative framework is Arcade’s [arcade-mcp](https://arcade.dev/mcp). This one focuses solely on building MCP servers rather than being an all-in-one framework like FastMCP or the Python SDK. However, arcade-mcp doesn’t just make building MCP servers and tools easier, but integrates with the Arcade Cloud platform for simplified deployment and authorization. As a bonus, it also includes a small evaluation library to help you test your server’s tool-calling accuracy against any LLM that you have access to. Once you’ve mastered the official SDK and are ready to deploy a production-ready server, both FastMCP and arcade-mcp can help you avoid many of the deployment headaches you might encounter.

## Testing

If you’ve read through this book, you’re already familiar with some tools and techniques for testing, especially for servers. You used MCP Inspector heavily in Chapters 5 and 7, so this section won’t go deep into the weeds on how to use it. But let’s talk a little bit about what it is. MCP Inspector is a visual debugger for MCP servers. Under the hood, this means that it is a fully featured MCP client that powers a UI built to test and debug any MCP server that it can connect to. MCP Inspector supports every client and server feature in the MCP spec, allowing you to test any MCP server that you have access to. It works by connecting to your local server and providing a UI that can display the results of the various MCP messages, like `tools/list`, `tools/call`, `prompts/list`, etc.

This means that you can do anything with the server that you’re inspecting that a connected agent or host application would be able to do, allowing you to test auth flows, load prompts and view them, inspect notifications as they arrive from the server, debug OAuth flows, and more. However, it’s narrowly focused on testing a server directly to ensure that it does its own work correctly. If you want something that allows you to test MCP servers in a more end-to-end fashion, including against various LLMs, you’ll need a tool that is more broad-based. [MCPJam](https://mcpjam.com) is one of those tools.

MCPJam’s approach is a bit different: while it contains a standalone inspector that works much like MCP Inspector, it focuses on connecting the server you’re testing to one or more models at once so that you can interact with actual models connected to your MCP server and thus test your server in a more realistic setting. The UI can show the chat itself, traces of the messages sent between the model and user as well as any connected servers, or full JSON payloads. Figure 9-3 shows the tracing interface within MCPJam’s playground interface.

![Screenshot of MCPJam Playground UI displaying a trace of a tool request, showing interactions between the user, agent, and tool with corresponding latency times.](assets/aiam_0903.png)

###### Figure 9-3. The MCPJam playground UI, showing a trace of a request that uses a tool call

Of course, because of the built-in inspector interface, you can also trigger tools, prompts, and more manually. While this is a major help for debugging, the ability to compare performance across models side by side transforms it. MCPJam also contains an OAuth debugger that can test for conformance with OAuth as it is supported in different protocol versions and walk through all the OAuth steps with you.

In addition to its UI, MCPJam also has a CLI tool that your agent of choice can use. This tool has the same features of the UI, just optimized for interaction with agents.

# MCP Extensions

MCP extensions began with the introduction of MCP Apps and MCP Auth Extensions in the 2025-11-25 MCP specification release, with a formalized framework for extensions arriving with the 2026-07-28 release candidate. *MCP extensions* are a way to extend the protocol with new features that are not part of the core protocol, but may still be useful to developers and are developed independently of the core protocol. These get a special identifier in the protocol of the form *`vendor ID`*`/`*`extension name`*, where the vendor ID is a string that identifies the vendor of the extension (and is strongly suggested to be a reverse domain name), and the extension name is a string that identifies the extension, such as `io.modelcontextprotocol/ui` for MCP Apps.

MCP currently has four official extensions: MCP Apps, MCP OAuth Client Credentials and Enterprise-Managed Authorization (these two are grouped under the umbrella of MCP Auth Extensions), and MCP Tasks.

## MCP Apps

*MCP Apps* began as an independent project called MCP-UI, which was built to deliver UI components to clients over MCP. MCP-UI was integrated into MCP as an extension to the specification that helps server-based tools define their own UIs, allowing users to interact with the server in a more visual way than just the command line. MCP Apps combine the tool and resource primitives, with the tool description taking a new field, `_meta.ui.resourceUri`, that points to a resource that contains the UI itself. This is typically a bundle of HTML, CSS, and JavaScript that can be rendered in a web browser, but tools can also define external resources in the `_meta.ui.csp` field. MCP Apps were integrated as an extension to the protocol because they sit outside the scope of the core protocol and use a slightly modified JSON-RPC protocol for client/server communication.

Because the extension is built on top of tools and resources, it uses existing MCP messages and capabilities, such as `tools/call` to interact with the server as well as new message types, prefixed with `ui/`. The actual apps run in a sandboxed iframe, preventing a rogue app from accessing host application or user data. MCP Apps have many use cases, like visualizing data exposed by an MCP server, displaying video via MCP resources, or building reports from locally available data. You can find more details in the full [MCP Apps documentation](https://oreil.ly/bgBAc).

## MCP Auth Extensions

MCP groups its authorization extension specifications in a single repository: [ext-auth](https://oreil.ly/hKPIC). Here, you can find governance rules for authorization extensions as a whole as well as the specifications for the existing extensions: OAuth Client Credentials and Enterprise-Managed Authorization. If you have a server that is doing typical interactive OAuth user authorization, you won’t need to use these extensions. Instead, they exist to cover less common authorization use cases, such as machine-to-machine auth (OAuth Client Credentials) or internal enterprise-wide auth (Enterprise-Managed Authorization).

###### Warning

As of this writing, none of the major MCP clients support any of the auth extensions except for [Archestra](https://archestra.ai) which supports Enterprise-Managed Authorization.

Supporting OAuth Client Credentials is useful when you need to provide authorization between machines, where the traditional interactive OAuth flow would not work. A client can use application credentials (like a client ID and secret) to authorize directly to an authorization server, which can then directly give the client an access token. The client makes an MCP request to the server with that bearer token, showing that it is authorized to access that server. The Python SDK provides an implementation of the OAuth Client Credentials extension, `ClientCredentialsOAuthProvider`, that you can use directly. Because it’s an `httpx2.Auth` object, you attach it to an `httpx2.AsyncClient(auth=...)`, then hand that HTTP client to the transport through its `http_client` parameter.

Enterprise-Managed Authorization, on the other hand, allows enterprises to use their preferred identity provider (such as Microsoft Entra ID, Okta, or Amazon Cognito) as a stand-in between MCP clients used by employees and MCP servers requiring authorization. This prevents client software users from having to authorize to each and every MCP server they happen to be using. This requires that the clients being used in the organization declare their support for the extension in the `extensions` field of the `capabilities` object, support SSO so that users can log in to their identity provider (and save the resulting identity assertion), be able to use the saved identity assertion to retrieve an ID-JAG token from the identity provider, allow organizations to set configurations for all users (overriding per-user settings), and of course, handle token scopes and scope errors gracefully.

## MCP Tasks

[The MCP Tasks extension](https://oreil.ly/QMy21) supports asynchronous tool execution for MCP servers. Instead of a tool call blocking further execution, with MCP Tasks a server can choose to return a `CreateTaskResult` object with a `taskId` that the client can then use to poll the server for the task’s status. MCP Tasks exists because a stateless transport can’t hold a request open and block execution on the host application while a slow job runs, so the client can call a tool and (currently, only `tools/call`) immediately get the `CreateTaskResult` placeholder result with the task’s `taskId`. While the task is being worked on, the client can continue on with its other work while periodically polling the server by sending a `tasks/get` message with the task’s `taskId`. This will return a `GetTaskResult` object with the task’s status.

This asynchronous task kickoff workflow maps really well onto the typical design of external job APIs, which makes MCP Tasks well suited for that exact kind of operation: kicking off a CI/CD run, a large data download, a model training run, or a batch computation job, for a few examples.

A task is a durable state machine. It begins `working` and may end in one of three states: `completed`, `failed`, or `cancelled`. While working, it may pass in and out of `input_required`, which will pause the task’s execution until the client returns the information to the server that it needs to go back into a `working` state. When a task is `completed`, the `GetTaskResult` will have a `result` field with the final result.

The valid statuses for a task are as follows:

`working`  
The task is still executing.

`input_required`  
The server needs user input and can’t continue until it gets it.

`completed`  
The task has completed successfully.

`failed`  
The task has completed unsuccessfully.

`cancelled`  
The task was cancelled by the client.

###### Note

As of this writing, the Python SDK does not support the Tasks extension, but it is part of the roadmap, so this overview remains at the protocol level.

Because the task state lives on the server keyed by `taskId`, none of it depends on a single connection staying open. A client, as long as it stores its task IDs somewhere durable (to a database, an append-only log, to disk, etc.), won’t get its task interrupted if it reboots, crashes, moves to a new network, or otherwise has its connection to the wider internet disrupted, since there is no specific connection to maintain. When the client recovers, it can just continue right on polling for results.

# Contributing to MCP

Contributing to MCP has become more straightforward over the years. First coming on the scene as an Anthropic side project in late 2024 with little governance guidance, MCP today is part of the Agentic AI Foundation and has a clear specification contribution pipeline and process. The main vehicle for proposing a change to the protocol is by submitting a *Specification Enhancement Proposal (SEP)* to the [MCP GitHub repository](https://oreil.ly/vGaaO) as a pull request. A good SEP is well researched, ideally has been discussed with related working groups in the [MCP Contributor Discord](https://oreil.ly/5N6Iz), addresses an issue that other MCP users also experience, and aligns with the [MCP design principles](https://oreil.ly/9L07O).

###### Note

Drafting an SEP for small changes, such as documentation changes or bug fixes is unnecessary. Instead, SEPs should address adding, changing, or removing existing protocol features; breaking changes to the protocol (e.g., the deprecation of sampling); or changes to governance-related items like contribution guidelines. SEPs are restricted to the protocol spec itself and aren’t used in any implementations like SDKs and extensions.

Once you’ve validated your idea, you may begin writing your SEP. You should also consider which *track* your SEP will be a part of:

Standards  
This track is used for new MCP features or changes to the MCP feature set. This is the track most SEPs will fall under. [SEP-2575](https://oreil.ly/4_Ktv), the SEP that makes MCP stateless by default, is a good example.

Informational  
This track is intended for SEPs that provide guidelines for users and maintainers that aren’t requirements. These are rare; in fact, I was unable to find an accepted SEP on this track at the time of writing.

Process  
Use this track for proposed changes to governance or any other processes around MCP, as well as describing existing processes. See [SEP-2149](https://oreil.ly/86HNi) for an example.

Extensions  
SEPs that propose new extensions or changes to existing extensions belong on this track.

Knowing which track your SEP falls under is important because it will influence the journey your SEP takes. Notably, SEPs on the Standards and Extensions tracks are required to undergo conformance testing and have a prototype implementation built before approval of the SEP.

Regardless of the track, however, SEPs do follow a standard format. First, a proposed SEP should be written in the MCP repository’s `sep` directory as a Markdown file and prefixed with *0000*. The file itself must have the following sections: a preamble with metadata about the SEP (title, authors, SEP type, etc.), an abstract describing what the SEP addresses, a motivation explaining the shortcomings of the current protocol, the specification describing the new feature in detail, a rationale describing why this approach was taken and what other approaches were considered, a backward-compatibility section explaining any introduced backward incompatibilities and how to deal with them, a reference implementation, and a section on security implications for the SEP. Luckily, an [SEP template](https://oreil.ly/wuKNA) in the repository can help you write your own.

You’ve done your research, written your SEP, and submitted a pull request to the MCP repository. Your SEP’s journey has just begun. Now that you’ve made a PR, you can update the placeholder prefix number of your SEP file with the PR number, and then find a sponsor to shepherd your SEP through the process. This should be a [maintainer](https://oreil.ly/Rih3G) under whose area of responsibility your SEP falls or at least relates to. You can tag them in your PR or ask for a sponsor in Discord. Once a sponsor assigns themselves to the PR in GitHub, they will update the SEP status to `draft`, and several rounds of review of the SEP will happen.

The initial round is informal, run by the sponsor, and takes place in the PR itself. In the formal review round, the SEP status will be updated to `in-review` by the sponsor, and the core maintainers will discuss it at their regular meetings. After this, the SEP is either put into `accepted` or `rejected` status or sent back for more revisions. When the SEP is accepted, you must take over by building the reference implementation and, if completing a standards or extension track SEP, a conformance test has to be added to the [MCP conformance repository](https://oreil.ly/6LB5C). This allows SDK, server, and client developers to test their code against the spec in a repeatable way. Once this is done, the sponsor will update the SEP’s status to `final`, and it will be scheduled to appear in a future release.

Of course, this isn’t the only way to contribute to MCP. The official SDKs take issue reports and PRs like other Git-based open source projects, as does the official documentation. If you wish to contribute in any way to the MCP project, the [developer’s Discord](https://oreil.ly/5N6Iz) is an excellent place to start, and the [Working and Interest Groups page](https://oreil.ly/jtpax) can help you find areas of focus that line up with your interests.

# What Comes Next For MCP?

MCP is moving fast. Over the course of writing this book, I’ve seen three specification releases, numerous SDK updates, and at least one (as yet incomplete) major update to the Python SDK. Keeping up can be overwhelming, so knowing what is on the horizon can help you skate to where the puck is going.

One experimental effort worth keeping an eye on is Skills Over MCP ([SEP-2640](https://oreil.ly/o1q4d), [working group charter](https://oreil.ly/0MWog)), which envisions going beyond tool delivery to have servers share the know-how to use and orchestrate tools, combining them to one goal. Agent skills have taken the software world by storm for their simplicity and power; it only makes sense that they should be distributable by MCP servers. The proposal explores ways to serve skills over MCP’s existing resource primitive, giving them the benefit of dynamic discovery and updates.

The [MCP roadmap page](https://oreil.ly/9z6pp) is a great way to get an idea of where the maintainers want to push things. It lists several priority areas and the goals within those areas. Currently, they are as follows:

- Transport evolution and security

- Agent communication

- Governance maturation

- Enterprise readiness

SEPs relating to these areas can expect to get prioritized review, and accepted SEPs can expect faster implementation in SDKs and even third-party software. Additionally, these areas generally have one to two working groups that are developing improvements. Lower-priority areas that nevertheless have shown widespread interest include providing event-driven updates, improving results such that streaming them or allowing clients to decide whether to load them into context are possible actions, making authorization improvements, and maturing the nascent ecosystem. These could get working groups built for them if enough time and interest are shown. Maybe you can be one of the founding working group members for one of these areas!

And with that, our journey into MCP is complete yet also just starting. You have built a strong foundation in the protocol itself and especially its implementation in Python. You have more than everything you need to start writing your own clients, servers, and even transports. Not only that, you have gained some hard-won knowledge that will help you immensely should you choose to contribute to the protocol or the Python SDK. Now go forth and build!

# Appendix. A Refresher on Decorators

Decorators are a bit of syntactic sugar in Python that allow you to modify the behavior of a function without changing the code of the function itself. They work because functions are first-class objects in Python, which means, among other things, that you can pass functions as arguments to other functions. So when you decorate a function, the decorated function is passed as an argument to the decorator function, which then will call the decorated function at some point during the execution of the rest of its logic.

This is done by defining a `wrapper()` or `handler()` function within the body of the decorator function definition that does its logic and calls the function that it was passed, and that inner function is returned by the outer (decorator) function. (The name of the inner function doesn’t matter; `wrapper()` and `handler()` are just common conventions.)

In the MCP Python SDK, the `MCPServer` API’s `tool()` decorator is a great example of this. Prior to v2, the low-level server also used decorators like `@server.call_tool()` to wrap your tool functions in nested handler functions and add them to a handler dictionary. Now, the low-level server constructor takes handler functions directly as parameters.

Since the v2 SDK update, the high-level server API’s tool decorator has only a single inner function called `decorator()`. All it does is take a function as an argument and then call `add_tool()` on the server instance, which adds the tool definition (as a `Tool` object) to the server’s internal cache, implemented in a separate class called `ToolManager`. If a tool needs to be called, the tool manager’s internal `call_tool()` method is called. This method gets the tool from the registry and then calls the `Tool` object’s `run()` method, which, like the low-level API’s `handler()`, does optional argument validation along with output validation and conversion to the appropriate output type.

Decorators are often difficult to wrap your head around. When writing my own, I frequently find myself referring to several tutorials to help refresh myself on the concept and write them appropriately. One of my favorite resources for this is [“Primer on Python Decorators”](https://realpython.com/primer-on-python-decorators) by Geir Arne Hjelle on [Real Python](https://realpython.com).

# Index

### A

- A2A (Agent2Agent), Other Protocols in Agentic AI
- access control
  - architectural approach to security, Layer 2: Access control-Layer 2: Access control
    - chart summarizing, Layer 3: Operational controls
    - MCP gateways, Layer 2: Access control
  - security vulnerabilities, Access control vulnerabilities
    - (see also authorization)
- AccessToken object, Layer 2: Access control
- ACP (Agent Communication Protocol), Other Protocols in Agentic AI
- action-feedback loop (AF loop), What Is an Agent, Anyway?-What Is an Agent, Anyway?, What Is an Agent, Anyway?
  - agentic workflow versus, What Is an Agent, Anyway?
- add_tool() in tool decorator, A Refresher on Decorators
- AF loop (action-feedback loop), What Is an Agent, Anyway?-What Is an Agent, Anyway?, What Is an Agent, Anyway?
  - agentic workflow versus, What Is an Agent, Anyway?
- agency, What Is an Agent, Anyway?
  - tools providing agency, Designing Your First Client, Understanding how tools are used
- Agent class
  - creating for prompt selection, Prompts
    - helper function injecting selected prompt, Prompts
    - helper function prompting for arguments, Prompts
    - public function, Prompts
    - run(), Prompts
  - creating for resources, Resources-Resources
    - discovering available resources, Resources-Resources
    - loading resources, Resources-Resources
    - prompt caching, Resources
    - run(), Resources-Resources
- Agent Communication Protocol (ACP), Other Protocols in Agentic AI
- Agent Network Protocol, Other Protocols in Agentic AI
- agent stories/user stories
  - building a server, Building Servers with the Python SDK
  - designing tools, Designing tools
- Agent2Agent (A2A), Other Protocols in Agentic AI
- Agentic AI Foundation (Linux Foundation), The Genesis of MCP
- “Agentic Web: Weaving the Next Web with AI Agents” (Yang et al.), What Do Agents Enable in Generative AI?
- agents
  - A2A protocol, Other Protocols in Agentic AI
  - about Anthropic release of MCP, Agentic AI and MCP
  - action-feedback loop, What Is an Agent, Anyway?-What Is an Agent, Anyway?, What Is an Agent, Anyway?
  - agent skills, Real-World Examples of MCP
    - progressive disclosure, Real-World Examples of MCP
  - agentic workflows, What Is an Agent, Anyway?
    - evaluator-optimizer, What Is an Agent, Anyway?
    - orchestrator-worker, What Is an Agent, Anyway?
    - parallelization, What Is an Agent, Anyway?
    - prompt chaining, What Is an Agent, Anyway?
    - routing, What Is an Agent, Anyway?
  - definition, What Is an Agent, Anyway?
  - description of, What Is an Agent, Anyway?-What Is an Agent, Anyway?
    - advances enabled by agents, What Do Agents Enable in Generative AI?
    - generative AI using, How Are Agents Used in Generative AI?
    - tools, resources, prompts, collaboration, How Are Agents Used in Generative AI?
  - examples and use cases, Examples and Use Cases for Agents
  - history of, Agentic AI and MCP-Agentic AI and MCP
  - MCP role, The Model Context Protocol’s Role in Agentic AI-The Model Context Protocol’s Role in Agentic AI
- Amazon Web Services (see AWS)
- anchoring by model, Designing prompts
- Anthropic
  - “Building Effective Agents” online, Agentic AI and MCP
    - definition of an agent, What Is an Agent, Anyway?
  - Claude API tools parameter, Tools
  - Claude Code, Examples and Use Cases for Agents
  - code execution with MCP, Code Mode
  - genesis of MCP, The Genesis of MCP-The Genesis of MCP
  - MCP connector (beta version), Designing Your First Client
  - MCP tunnels, Governance
  - prompts marked with XML tags, Designing prompts
  - release of MCP, Agentic AI and MCP
    - donated to Agentic AI Foundation, The Genesis of MCP
    - ecosystem growth, The Genesis of MCP, Real-World Examples of MCP
  - Research agent, Examples and Use Cases for Agents
- anyio memory streams, Transports: Built-in and Custom, Opening an stdio connection
  - transport contract, The Transport Contract
- API keys exposed via .env files, Introducing the Host Application
- Arcade arcade-mcp, Alternative MCP Frameworks
- Arcade Cloud, Governance
- Arcade MCP gateway, Layer 2: Access control
- Archestra, MCP Auth Extensions
- architectural approaches to security, Architectural Approaches to Security-Layer 3: Operational controls
  - chart summarizing, Layer 3: Operational controls
  - layer 1: infrastructure foundations, Layer 1: Infrastructure foundations-Layer 1: Infrastructure foundations
  - layer 2: access control, Layer 2: Access control-Layer 2: Access control
  - layer 3: operational controls, Layer 3: Operational controls-Layer 3: Operational controls
  - MCP gateways, Layer 2: Access control
- architecture of MCP, The Architecture of MCP-The MCP Transport
  - client/server, The Architecture of MCP
  - LSP to MCP, From LSP to MCP-From LSP to MCP
  - MCP client and host application, The Host Application and MCP Client
  - MCP server, The MCP Server
  - transports, The MCP Transport
    - MCP connection lifecycle, The MCP Connection Lifecycle
- AS (authorization server; OAuth 2.1), Authorizing to Remote Servers with OAuth
- ASGI (Asynchronous Server Gateway Interface), Sharing Your Server
- assistant prompts, Serving Prompts, Designing prompts
  - AssistantMessage, Serving Prompts, Designing prompts
- async context manager, Connecting with Streamable HTTP
- Asynchronous Server Gateway Interface (ASGI), Sharing Your Server
- attack vectors, Token pass-through
  - confused deputy problem, Confused deputy
  - token pass-through, Token pass-through
- AudioContent tool result, Tools
  - Audio output type, Designing tools
- augmented LLMs, Agentic AI and MCP-Agentic AI and MCP, What Is an Agent, Anyway?
- authentication
  - governance, Governance-Governance
    - all-in-one governance tools, Governance
  - Streamable HTTP requests all authenticated, Transport-Level Security Considerations
  - testing, Debugging During Development with MCP Inspector
  - transport mechanism security, Initializing the Client and Connecting to a Server
- authorization
  - access control vulnerabilities, Access control vulnerabilities
  - flow between client application, AS, and RS, Authorizing to Remote Servers with OAuth
  - MCP auth extensions, MCP Auth Extensions
  - OAuth 2.1 support, The MCP Connection Lifecycle, Authorizing to Remote Servers with OAuth
    - OAuth 2.1 for security, Layer 2: Access control-Layer 2: Access control
  - remote servers with OAuth, Authorizing to Remote Servers with OAuth-Authorizing to Remote Servers with OAuth
    - authorization required, Connecting Servers to Applications via Transports
  - SSO, Authorizing to Remote Servers with OAuth
- authorization server (AS; OAuth 2.1), Authorizing to Remote Servers with OAuth
- autocompletion of prompts or resource templates, Completions-Completions
- automated testing of your server, Testing Your MCP Server, Automated
  - importance of mocking dependencies, Testing Your MCP Server, Automated
- AWS (Amazon Web Services)
  - developer MCP use case, A Developer’s MCP Use Case
    - AWS documentation MCP server, A Developer’s MCP Use Case
    - CDK MCP server, A Developer’s MCP Use Case
  - Identity and Access Management, Layer 2: Access control
  - MCP servers, Real-World Examples of MCP

### B

- Bailey, Christopher, Serving Tools
- Berryman, John, Designing prompts
- best practices
  - completions, Completions
  - connection management, Connection Management-Connection Management
  - error handling, User Experience
  - pagination, User Experience
  - responsiveness, User Experience
  - security, Security
    - information online, MCP Colors, Transport-Level Security Considerations
  - testing best practices documentation, Debugging During Development with MCP Inspector
  - user experience, User Experience
- binary data, Data Types
- Blender agents assisting 3D model builders, Real-World Examples of MCP
- book supplemental material online, Using Code Examples
- book web page, How to Contact Us
- Boyd, Ryan, Authorizing to Remote Servers with OAuth
- building an MCP server with Python SDK, Building Servers with the Python SDK-Why MCPServer?
  - antipattern of creating from REST APIs, Building Servers with the Python SDK
  - FastMCP or API, Building Servers with the Python SDK
    - book using MCPServer, Why MCPServer?
    - FastMCP renamed MCPServer, Building Servers with the Python SDK
  - high-level MCPServer, High-Level Server Development with MCPServer
    - behind the scenes, Low-Level Server API
    - book using MCPServer, Why MCPServer?
    - Context object, High-Level Server Development with MCPServer
    - input and output schemas inferred, Low-Level Server API, Designing tools
    - instantiating an MCPServer, High-Level Server Development with MCPServer
    - mcp.run(), High-Level Server Development with MCPServer
    - running in development mode, High-Level Server Development with MCPServer
    - tool list inferred, Low-Level Server API
    - tools validated, Understanding how tools are used
  - low-level API for control, Low-Level Server API-Low-Level Server API
    - book using MCPServer, Why MCPServer?
    - instantiating a server, Low-Level Server API
    - lifespan API, Low-Level Server API-Low-Level Server API
    - server capabilities, Low-Level Server API
    - ServerRequestContext object, Low-Level Server API
    - tools handler, Low-Level Server API-Low-Level Server API
    - tools input schema, Low-Level Server API
    - tools list and add functions, Low-Level Server API
    - tools output schema for validation, Low-Level Server API-Low-Level Server API
    - tools require validation, Understanding how tools are used
    - tools with multiple handlers, Low-Level Server API
  - serving tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources-Understanding how resources are used
    - about tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources
    - creating and starting an MCP server, Using Server Primitives: Tools, Prompts, and Resources-Using Server Primitives: Tools, Prompts, and Resources
    - MCP Inspector command-line flags, Using Server Primitives: Tools, Prompts, and Resources
    - serving prompts, Serving Prompts-Understanding how prompts are used
    - serving resources, Serving Resources-Understanding how resources are used
    - serving tools, Serving Tools-Handling tool errors
  - sharing your server, Sharing Your Server-Sharing Your Server
  - testing (see testing your server)
- “Building Effective Agents” (Anthropic), Agentic AI and MCP
  - definition of an agent, What Is an Agent, Anyway?

### C

- cache hints, Designing tools
- cacheScope, Designing tools
- callback functions of MCP clients, Providing MCP Client Capabilities-Supporting Elicitations
  - about sampling, roots, and elicitations, Providing MCP Client Capabilities
  - elicitations, The Host Application and MCP Client, Supporting Elicitations-Supporting Elicitations
  - roots, The Host Application and MCP Client, Designing Your First Client, Supporting Roots-Supporting Roots
  - sampling, The Host Application and MCP Client, Supporting Sampling-Supporting Sampling
- call_tool()
  - how tools are used, Understanding how tools are used
  - MCP Client object tool use, Tools-Tools
    - CallToolResult, Tools
    - CallToolResult is_error True, Handling tool errors
    - progress_callback argument, Tools
    - read_timeout_seconds argument, Tools
  - optimizing tool list before, Optimizing Your Tool List with Context Engineering-Tool Search
  - tool decorator, A Refresher on Decorators
  - using multiple servers, Using Multiple Servers, Using Multiple Servers
- cancellation notifications, Cancellation notifications
  - Streamable HTTP not using, Cancellation notifications
- cancellation utility, Protocol Utilities and Other Developer Tools
- Canva agents helping designers, Real-World Examples of MCP
- chatbot app hosting custom MCP client, Connecting with Streamable HTTP-Connecting with Streamable HTTP
- ChatGPT prompt context and instruction portions separated, Designing prompts
- CIMD (Client ID Metadata Document), Authorizing to Remote Servers with OAuth
- Claude (Anthropic)
  - Claude Code
    - adding a server to mcp.json file, Sharing Your Server
    - as coding agent, Examples and Use Cases for Agents
  - Claude Desktop command for MCP server, Sharing Your Server
  - integration testing with Claude Desktop, Debugging During Development with MCP Inspector
  - prompts marked with XML tags, Designing prompts
  - tools parameter to API, Tools
- Client ID Metadata Document (CIMD), Authorizing to Remote Servers with OAuth
- client/server architecture of MCP, The Architecture of MCP
- clients (see MCP clients)
- ClientSession, Using Multiple Servers
  - living for duration of host application, Connecting Clients and Servers: MCP Transports
- ClientSessionGroup, Using Multiple Servers-Using Multiple Servers
- Code Mode (Cloudflare), Tool Search, Code Mode
- Codex (OpenAI), Examples and Use Cases for Agents
- coding agents, Examples and Use Cases for Agents, Code Mode
- command injection, Injection vulnerabilities
- communication
  - Agent Communication Protocol, Other Protocols in Agentic AI
  - Agent Network Protocol, Other Protocols in Agentic AI
  - Agent2Agent protocol, Other Protocols in Agentic AI
  - cancellation utility, Protocol Utilities and Other Developer Tools
  - completion message lifecycle, Completions
  - JSON-RPC, Connecting Servers to Applications via Transports
    - (see also JSON-RPC)
  - MCP clients providing to servers, The Host Application and MCP Client
    - designing first client, Designing Your First Client
    - elicitations, The Host Application and MCP Client
    - sampling, The Host Application and MCP Client
  - MCP two-way communication, Two-Way Communication
    - communicating with a model, Introducing the Host Application
    - connection lifecycle, The MCP Connection Lifecycle
    - documentation on Anthropic website, Introducing the Host Application
    - transports, The MCP Transport
  - prompt client/server message flow, Understanding how prompts are used
  - stateless connections of 2026-07-28 version
    - connection initialization, Transports: Built-in and Custom
    - connection lifecycle, The MCP Connection Lifecycle
    - connection management best practices, Connection Management-Connection Management
    - ping no longer supported, Protocol Utilities and Other Developer Tools
    - server/discover messages, Protocol Utilities and Other Developer Tools
    - Streamable HTTP, Connecting with Streamable HTTP, Streamable HTTP
    - Streamable HTTP disconnecting, Disconnecting
    - Streamable HTTP flow of connections, Connecting Servers to Applications via Transports
    - Streamable HTTP stateless_http parameter, Using Server Primitives: Tools, Prompts, and Resources
  - tool use communication flow, Understanding how tools are used
  - transports for servers talking to applications, Connecting Servers to Applications via Transports, The Foundation of MCP Transports: Messaging with JSON-RPC-Data Types
    - (see also transports)
- completions, Completions-Completions
  - best practices, Completions
  - completion message lifecycle, Completions
  - Completion object, Completions
  - CompletionContext, Completions
  - decorator, Completions
- confused deputy problem, Confused deputy
  - mitigation, Confused deputy
- connect() method
  - stdio client, Connecting with stdio-Connecting with stdio
    - disconnect() method, Connecting with stdio
  - Streamable HTTP, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - disconnect() method, Connecting with Streamable HTTP-Connecting with Streamable HTTP
- connecting clients and servers (see transports)
- connection management best practices, Connection Management-Connection Management
- containerizing servers with MCP Toolkit, Layer 1: Infrastructure foundations
- content types
  - resources, Prompts
  - tools, Tools
- context engineering, An Introduction to the Model Context Protocol
  - adding context to user prompt, Resources
  - optimizing tool list, Optimizing Your Tool List with Context Engineering-Tool Search
    - only tools matching query, Tool Search-Tool Search
    - refreshing list with every message, Tools, Assemble!
- context object, The Context Object-The Context Object
  - accessing server information, The Context Object-The Context Object
  - accessing session information, The Context Object-The Context Object
- Context object
  - logging, Logging-Logging
  - report_progress(), Progress Notifications-Progress Notifications
- context of Model Context Protocol, An Introduction to the Model Context Protocol
- context window, An Introduction to the Model Context Protocol
  - context engineering, An Introduction to the Model Context Protocol
- ContextForge (IBM), Governance
- costs
  - HITL approval of server requests, Supporting Sampling
  - REST API autogenerated servers, Building Servers with the Python SDK
  - sandboxed execution mode, Tool Search
  - system prompt considerations, Serving Prompts
  - tools list passed to a model, Optimizing Your Tool List with Context Engineering
- CreateMessageRequestParams object
  - class definition online, Supporting Sampling
  - sampling, Supporting Sampling
- CreateMessageResult, Supporting Sampling, Supporting Sampling
- cross-site scripting (XSS), Confused deputy
- CSRF (cross-site request forgery), Confused deputy
- Cursor
  - action-feedback loops, What Is an Agent, Anyway?
  - coding agent example, Examples and Use Cases for Agents
  - developer MCP use case, A Developer’s MCP Use Case
  - MCP client example, Real-World Examples of MCP
- cursor in pagination, Pagination
- customer service agents, Examples and Use Cases for Agents

### D

- data blobs, Data Types
- data types stored in JSON-RPC messages, Data Types
- DDoS (distributed-denial-of-service), DoS/DDoS vulnerabilities
- debugging during development, Debugging During Development with MCP Inspector-Debugging During Development with MCP Inspector
  - Claude Desktop for integration testing, Debugging During Development with MCP Inspector
  - MCP Inspector workflow, Debugging During Development with MCP Inspector, Debugging During Development with MCP Inspector
    - elicitations, Debugging During Development with MCP Inspector
    - roots, Debugging During Development with MCP Inspector
    - sampling, Debugging During Development with MCP Inspector
- decorators (Python), A Refresher on Decorators
  - completions, Completions
  - MCPServer behind the scenes, Low-Level Server API
  - prompts, Serving Prompts, Designing prompts
  - resources, Serving Resources
    - exposing resources, Exposing resources
    - icons parameter, Exposing resources, Exposing resources
    - MCPServer Resource objects instead, Exposing resources
    - prompt containing resource URI, Designing prompts
  - tool decorator, A Refresher on Decorators
    - passing parameters to, Understanding how tools are used
  - tutorial online, A Refresher on Decorators
- denial-of-service (DoS), DoS/DDoS vulnerabilities
- deprecation of sampling, roots, and logging, The Host Application and MCP Client, The MCP Server, Designing Your First Client, Providing MCP Client Capabilities, Sampling
  - MCPDeprecationWarning, Logging
  - protocol-level logging replaced by Python logging module, Logging
- developer tools and utilities, Protocol Utilities and Other Developer Tools-Protocol Utilities and Other Developer Tools
  - (see also tools to help you build)
- Devin Desktop
  - action-feedback loops, What Is an Agent, Anyway?
  - coding agent example, Examples and Use Cases for Agents
  - MCP client example, Real-World Examples of MCP
- disconnect() method
  - stdio client, Connecting with stdio
    - connect() method, Connecting with stdio-Connecting with stdio
  - Streamable HTTP, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - connect() method, Connecting with Streamable HTTP-Connecting with Streamable HTTP
- disconnects when Client calling server, Error Handling and Disconnects
- Discord server for MCP, The Genesis of MCP, Real-World Examples of MCP
  - MCP Contributor Discord, Contributing to MCP
- discovering servers via MCP Registry, Discovering Servers with MCP Registry-Discovering Servers with MCP Registry, MCP Registry-MCP Registry
  - code for resolving server, Discovering Servers with MCP Registry
  - server.json, Discovering Servers with MCP Registry
- discovery of tools, Tools-Tools
  - tools/list_changed notifications, Tools
- distributed-denial-of-service (DDoS), DoS/DDoS vulnerabilities
- distribution of tools and connectors via servers, Distribution, Servers, What Are They Good For?
- DNS rebinding, Transport-Level Security Considerations
- Docker for sandboxing your server, Layer 1: Infrastructure foundations-Layer 1: Infrastructure foundations
  - Dockerfile, Layer 1: Infrastructure foundations
  - MCP Toolkit for containerizing servers, Layer 1: Infrastructure foundations
  - Streamable HTTP, Layer 1: Infrastructure foundations
- Docker MCP Gateway, Layer 2: Access control
  - GitHub MCP server attack mitigation, The Lethal Trifecta
- documentation
  - Anthropic .messages.create(), Introducing the Host Application
  - AWS documentation server, A Developer’s MCP Use Case
  - developer MCP use case, A Developer’s MCP Use Case
  - error-handling in MCP Python SDK, Handling tool errors
  - governance, MCP Colors
  - host application communication, Introducing the Host Application
  - MCP schema, Connecting Clients and Servers: MCP Transports
  - OAuth
    - framework documentation, Authorizing to Remote Servers with OAuth
    - specification, Authorizing to Remote Servers with OAuth
  - pagination, Pagination
  - prompt design, Understanding how prompts are used
  - README
    - command for stdio call, Connecting Servers to Applications via Transports
    - MCP server ownership verification, Sharing Your Server
    - prompts, Understanding how prompts are used
    - Python SDK output types, Designing tools
  - security best practices, MCP Colors, Transport-Level Security Considerations
  - testing best practices, Debugging During Development with MCP Inspector
- DoS (denial-of-service), DoS/DDoS vulnerabilities
- dynamic prompts, Prompts
  - example with variables, Prompts

### E

- elicitations, The Host Application and MCP Client
  - client capabilities, Supporting Elicitations-Supporting Elicitations
  - ElicitResult, Supporting Elicitations
  - ErrorData, Supporting Elicitations
  - form and URL modes, Elicitations
  - resolvers, Elicitations
  - security, Supporting Elicitations
  - servers using, Elicitations-Elicitations
  - testing, Debugging During Development with MCP Inspector
  - user declining or cancelling, Elicitations
- EmbeddedResource tool result, Tools
- Enterprise-Managed Authorization, MCP Auth Extensions
- entity discovery, Understanding how resources are used
- .env files not committed to version control, Introducing the Host Application
- error analysis, Evaluations in Practice
- error handling
  - as best practice, User Experience
  - connection management best practices, Connection Management-Connection Management
  - ErrorData for elicitations, Supporting Elicitations
  - ErrorData for JSON-RPC error data, Supporting Roots, Supporting Roots
  - ListenNotSupportedError on older servers, Connection Management-Connection Management
  - MCP client calls to server, Error Handling and Disconnects
  - MCP Python SDK documentation online, Handling tool errors
  - MCPError
    - MCP client calls to server, Error Handling and Disconnects
    - tool errors, Handling tool errors
    - ValueError alongside in code, Handling tool errors
  - timeout threshold for tool calls, Tools
  - tool errors, Handling tool errors
  - transport error response messages, Error Response Messages-Error Response Messages
    - chart of error codes, Error Response Messages
    - error handling at each layer of MCP, Error Response Messages
    - error response example, Error Response Messages
  - transport sending errors, Sending Messages
- error response messages, Error Response Messages-Error Response Messages
- ErrorData
  - elicitations, Supporting Elicitations
  - JSON-RPC, Supporting Roots, Supporting Roots
  - roots, Supporting Roots
- Evals for AI Engineers (Husain and Shankar), Testing, Securing, and Sharing Your MCP Server
- evaluations, Performing Evaluations-Evaluations in Practice
  - about evaluations, Testing, Securing, and Sharing Your MCP Server, Performing Evaluations
  - checklist for evaluating servers, Evaluations in the Context of MCP Servers
  - error analysis, Evaluations in Practice
  - evaluation frameworks, Evaluations in Practice
  - LLM evaluation course online, Testing, Securing, and Sharing Your MCP Server
  - MCP server context, Evaluations in the Context of MCP Servers
  - in practice, Evaluations in Practice-Evaluations in Practice
    - prompts, Evaluations in Practice
    - script for tool evaluation, Evaluations in Practice
    - script for tool evaluation online in full, Evaluations in Practice
    - tools, Evaluations in Practice
  - prompt design, Designing prompts
  - Promptfoo evaluation tool, Evaluations in the Context of MCP Servers
- evaluator-optimizer workflow, What Is an Agent, Anyway?

### F

- f-strings (Python) in prompt template building, Designing prompts
- failures
  - connection management best practices, Connection Management-Connection Management
  - MCP client calls to server, Error Handling and Disconnects
  - MCP Inspector, Protocol Utilities and Other Developer Tools
  - timeout threshold for tool calls, Tools
  - tool calling, A Developer’s MCP Use Case
- FastMCP, Real-World Examples of MCP, Building Servers with the Python SDK, Alternative MCP Frameworks
  - 1.0 versus 2.0+ and MCPServer, Building Servers with the Python SDK
  - building a server with MCPServer, High-Level Server Development with MCPServer
- feedback loop of agent action, What Is an Agent, Anyway?-What Is an Agent, Anyway?, What Is an Agent, Anyway?
- “A Field Guide to Rapidly Improving AI Products” (Husain), Evaluations in Practice
- FileResource objects, Exposing resources
  - add_resource() to resource manager cache, Exposing resources
- filesystem server example online, Roots
- fine-tuning models, What Do Agents Enable in Generative AI?
- function calling in ChatGPT, Agentic AI and MCP
- future directions for MCP, What Comes Next For MCP?
  - MCP roadmap page, What Comes Next For MCP?

### G

- generative AI enabled by agents, How Are Agents Used in Generative AI?-What Do Agents Enable in Generative AI?
- Getting Started with OAuth 2.0 (Boyd), Authorizing to Remote Servers with OAuth
- get_prompt(), Prompts-Prompts
- GitHub
  - gh more efficient than MCP servers, Real-World Examples of MCP
  - MCP
    - book examples, Supporting Roots
    - client class code, Designing Your First Client, Tools, Resources
    - elicitations, Supporting Elicitations
    - filesystem server example, Roots
    - Resource-derived classes, Exposing resources
    - specification repository, Real-World Examples of MCP
  - MCP server managing GitHub repositories, Real-World Examples of MCP
    - 2025 attack on, The Lethal Trifecta
- GitHub Copilot as a coding agent, Examples and Use Cases for Agents
  - MCP client example, Real-World Examples of MCP
- governance, Governance-Governance
  - governance document online, MCP Colors
- Granola tools for meetings, Real-World Examples of MCP

### H

- history of agents, Agentic AI and MCP-Agentic AI and MCP
- HITL (human-in-the loop)
  - approval of server requests to LLMs, Supporting Sampling
  - elicitations, Supporting Elicitations
  - roots security implications, Supporting Roots
  - sampling MRTR pattern, Supporting Sampling, Supporting Sampling, Supporting Sampling, Sampling
  - security risk mitigation, Security, Layer 3: Operational controls
    - chart summarizing, Layer 3: Operational controls
- Hjelle, Geir Arne, A Refresher on Decorators
- host applications
  - as clients, Building MCP Servers: Providing Tools, Prompts, and Resources to Applications
    - (see also MCP clients)
  - introduction, Introducing the Host Application-Introducing the Host Application
    - code for basic host application, Introducing the Host Application
    - communicating with a model, Introducing the Host Application
    - communication documentation online, Introducing the Host Application
- human-in-the-loop (see HITL (human-in-the loop))
- Husain, Hamel, Testing, Securing, and Sharing Your MCP Server, Evaluations in Practice

### I

- IAM (Identity and Access Management; AWS), Layer 2: Access control
- IBM ContextForge, Governance
- IDEs
  - Cursor or Devin Desktop, What Is an Agent, Anyway?
  - LSP for language knowledge, The Genesis of MCP, From LSP to MCP
  - MCP integrating LLMs with, The Problems MCP Addresses
    - MCP client integration examples, Real-World Examples of MCP
- ImageContent tool result, Tools
  - Image output type, Designing tools
    - example of tool that returns, Designing tools-Designing tools
- information online
  - Anthropic
    - documentation for .messages.create(), Introducing the Host Application
    - Research agent information, Examples and Use Cases for Agents
  - book supplemental material, Using Code Examples
  - book web page, How to Contact Us
  - “Building Effective Agents” (Anthropic), Agentic AI and MCP
    - definition of an agent, What Is an Agent, Anyway?
  - CreateMessageRequestParams class definition, Supporting Sampling
  - data types in JSON-RPC messages, Data Types
  - decorators tutorial, A Refresher on Decorators
  - GitHub MCP server attack demonstration, The Lethal Trifecta
  - LLM evaluation course, Testing, Securing, and Sharing Your MCP Server
  - LSP language servers and SDKs, The Genesis of MCP
  - MCP
    - book examples, Supporting Roots
    - client class code, Designing Your First Client, Tools, Resources
    - client class code examples, Designing Your First Client
    - communities, The Genesis of MCP, Real-World Examples of MCP, Contributing to MCP
    - conformance repository, Contributing to MCP
    - ecosystem, The Genesis of MCP, Real-World Examples of MCP
    - elicitations example code, Supporting Elicitations
    - filesystem server example, Roots
    - pagination, Pagination
    - Resource-derived classes, Exposing resources
    - roadmap, What Comes Next For MCP?
    - roots security in MCP specifications, Supporting Roots
    - schema, Connecting Clients and Servers: MCP Transports
    - security best practices, MCP Colors, Transport-Level Security Considerations
    - server registry, Real-World Examples of MCP, MCP Registry
    - specification repository on GitHub, Real-World Examples of MCP
    - tool evaluation script, Evaluations in Practice
  - MCPServer output types, Designing tools
  - OAuth
    - framework documentation, Authorizing to Remote Servers with OAuth
    - specification, Authorizing to Remote Servers with OAuth
  - podcast with Soria Parra and Spahr-Summers, The Genesis of MCP
  - protocols, Supporting Roots
  - Python SDK error handling documentation, Handling tool errors
- integrations via MCP, The Problems MCP Addresses
  - definition of integrations, Integrations
  - examples, Real-World Examples of MCP

### J

- jailbreaking versus prompt injection, Injection vulnerabilities
- JSON object truncation in MCP Inspector, Debugging During Development with MCP Inspector
- JSON-RPC
  - error codes for MCP, Error Response Messages
    - chart of error codes, Error Response Messages
    - error handling at each layer of MCP, Error Response Messages
    - error response example, Error Response Messages
  - ErrorData, Supporting Roots, Supporting Roots
  - LSP, The Genesis of MCP, From LSP to MCP
  - tool errors, Handling tool errors
  - transports messaging, Connecting Servers to Applications via Transports, The Foundation of MCP Transports: Messaging with JSON-RPC-Data Types
    - data types stored within, Data Types
    - data types stored within list online, Data Types
    - deviations from protocol, The Foundation of MCP Transports: Messaging with JSON-RPC
    - error response messages, Error Response Messages-Error Response Messages
    - notification messages, Notifications-Cancellation notifications
    - receiving messages, Receiving Messages-Receiving Messages
    - request messages, Request Messages-Request Messages
    - response messages, Response Messages-Response Messages
    - sending messages, Sending Messages
    - session objects passing messages, The Session Objects
    - size of messages, Data Types
- JSONRPCDispatcher, Handling Errors and Closing the Connection
- JSONRPCError, Sending Messages

### K

- Karpathy, Andrej, An Introduction to the Model Context Protocol
- Kellogg, Tim, Resources, MCP Colors
- Kubernetes access management, Layer 2: Access control

### L

- Langfuse, Layer 3: Operational controls
- Language Server Protocol (see LSP)
- Latent Space Podcast with Soria Parra and Spahr-Summers, The Genesis of MCP
- least privilege principle, Layer 2: Access control
- Lethal Trifecta, The Lethal Trifecta
  - GitHub MCP server attack, The Lethal Trifecta
- lifespan API, Low-Level Server API
- Linear project and ticket MCP servers, Real-World Examples of MCP
- Linux Foundation’s Agentic AI Foundation, The Genesis of MCP
- list functions and pagination, Pagination
- list result cache hints, Designing tools
- ListChanged notifications in roots, Supporting Roots
- listen() (Client class), Interacting with MCP Server Capabilities
  - ListenNotSupportedError on older servers, Connection Management-Connection Management
  - resource changes, Resources, Resources
  - SubscriptionBus fanning events out, Understanding how tools are used
  - SubscriptionLost exception, Connection Management
  - tools/list_changed notifications, Tools
- ListenNotSupportedError on older servers, Connection Management-Connection Management
- ListRoots(), Roots-Roots
- list_changed notifications, Understanding how tools are used
- list_prompts(), Interacting with MCP Server Capabilities, Prompts
  - modifications for multiple servers, Using Multiple Servers
- list_resources(), Interacting with MCP Server Capabilities, Resources, Exposing resources
  - modifications for multiple servers, Using Multiple Servers
- list_resource_templates(), Resources, Exposing resources
- list_tools(), Interacting with MCP Server Capabilities, Tools-Tools
  - cache hints, Designing tools
  - how tools are used, Understanding how tools are used
  - ListToolsResult, Tools
  - modifications for multiple models, Supporting Multiple Models-Supporting Multiple Models
  - modifications for multiple servers, Using Multiple Servers
  - optimizing tool list with context engineering, Optimizing Your Tool List with Context Engineering-Tool Search
- LLM-as-a-judge, Evaluations in the Context of MCP Servers
- LLMs (large language models), What Do Agents Enable in Generative AI?
  - augmented LLMs, Agentic AI and MCP-Agentic AI and MCP, What Is an Agent, Anyway?
  - code for call pattern, Introducing the Host Application
  - context of Model Context Protocol, An Introduction to the Model Context Protocol
  - definition of an agent, What Is an Agent, Anyway?
  - evaluations, Performing Evaluations-Evaluations in Practice
    - about evaluations, Testing, Securing, and Sharing Your MCP Server
    - checklist for evaluating servers, Evaluations in the Context of MCP Servers
    - evaluation frameworks, Evaluations in Practice
    - LLM evaluation course online, Testing, Securing, and Sharing Your MCP Server
    - in practice, Evaluations in Practice-Evaluations in Practice
    - Promptfoo evaluation tool, Evaluations in the Context of MCP Servers
  - history of agents, Agentic AI and MCP-Agentic AI and MCP
  - HITL approval of server requests, Supporting Sampling
  - number of tools they can handle choosing from, Designing tools
  - supporting multiple models, Supporting Multiple Models-Supporting Multiple Models
  - tools parameter for tool calling, Tools
- logging, Logging-Logging
  - deprecation, The MCP Server, Providing MCP Client Capabilities, Logging
    - Python logging module replacement, Logging
  - request cancellations, Request Cancellation
- Lowin, Jeremiah, A Service Provider’s MCP Use Case, Building Servers with the Python SDK, Designing tools
- LSP (Language Server Protocol), The Genesis of MCP
  - architecture of MCP, From LSP to MCP-From LSP to MCP
    - MCP inspired by LSP, The Model Context Protocol’s Role in Agentic AI, From LSP to MCP
  - JSON-RPC, The Genesis of MCP, From LSP to MCP
  - list of language servers and SDKs online, The Genesis of MCP

### M

- MCP (Model Context Protocol)
  - about 2026-07-28 protocol version, Preface
    - book written against, Preface
  - Anthropic releasing, Agentic AI and MCP
  - architecture, The Architecture of MCP-The MCP Transport
    - client/server, The Architecture of MCP
    - LSP to MCP, The Model Context Protocol’s Role in Agentic AI, From LSP to MCP-From LSP to MCP
    - MCP client and host application, The Host Application and MCP Client
    - MCP connection lifecycle, The MCP Connection Lifecycle
    - MCP server, The MCP Server
    - transports, The MCP Transport
  - best practices
    - completions, Completions
    - connection management, Connection Management-Connection Management
    - error handling, User Experience
    - pagination, User Experience
    - responsiveness, User Experience
    - security, Security
    - security best practices information online, MCP Colors, Transport-Level Security Considerations
    - testing best practices documentation, Debugging During Development with MCP Inspector
    - user experience, User Experience
  - cache hints, Designing tools
  - communities online, The Genesis of MCP, Real-World Examples of MCP
    - MCP Contributor Discord, Contributing to MCP
  - context of Model Context Protocol, An Introduction to the Model Context Protocol
  - contributing to MCP, Contributing to MCP
  - death reports exaggerated, Real-World Examples of MCP
    - CLI versus agent skills versus MCP, Real-World Examples of MCP
  - description of, The Model Context Protocol’s Role in Agentic AI-The Model Context Protocol’s Role in Agentic AI, The Genesis of MCP
    - main components, The Model Context Protocol’s Role in Agentic AI
    - tools, resources, prompts, The Model Context Protocol’s Role in Agentic AI, The Model Context Protocol’s Role in Agentic AI
    - tools, resources, prompts shared, Distribution
  - ecosystem growth, The Genesis of MCP, Real-World Examples of MCP
  - future directions, What Comes Next For MCP?
  - genesis of, The Genesis of MCP-The Genesis of MCP
  - integrating LLMs and applications, The Problems MCP Addresses
    - definition of integrating, Integrations
    - examples, Real-World Examples of MCP
  - problems addressed by, The Problems MCP Addresses-Two-Way Communication
    - applications given superpowers, The Problems MCP Addresses
    - distribution of tools and connectors, Distribution
    - integrations via MCP, The Problems MCP Addresses
    - two-way communication, Two-Way Communication
  - stack illustration, Connecting Clients and Servers: MCP Transports
  - supporting multiple models, Supporting Multiple Models-Supporting Multiple Models
  - use cases
    - developers, A Developer’s MCP Use Case
    - service providers, A Service Provider’s MCP Use Case
    - team leads, A Team Lead’s MCP Use Case
- MCP Apps, MCP Apps
- MCP clients, The Model Context Protocol’s Role in Agentic AI
  - architecture of MCP, The Host Application and MCP Client
  - client class, Designing Your First Client-Prompts
    - Agent class created for prompt selection, Prompts
    - Agent class created for resources, Resources-Resources
    - Agent class discovering resources, Resources-Resources
    - Agent class loading resources, Resources-Resources
    - Agent class prompt selector as public function, Prompts
    - Agent class run() for resources, Resources-Resources
    - Agent class run() prompt selector, Prompts
    - async context manager, Connecting with Streamable HTTP
    - code online, Designing Your First Client, Tools, Resources
    - code skeleton, Designing Your First Client
    - communication and connections, Designing Your First Client
    - connecting to server, Initializing the Client and Connecting to a Server
    - connecting with stdio, Connecting with stdio-Connecting with stdio
    - connecting with Streamable HTTP, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - helper function injecting selected prompt, Prompts
    - helper function prompting for arguments, Prompts
    - integrating into host chatbot app, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - interacting with MCP servers, Interacting with MCP Server Capabilities-Prompts
    - overview, Designing Your First Client
  - Client object interactions with MCP servers, Interacting with MCP Server Capabilities-Prompts
    - about instantiated Client object interactions, Interacting with MCP Server Capabilities
    - code online, Tools, Resources
    - error handling and disconnects, Error Handling and Disconnects
    - notification messages, Interacting with MCP Server Capabilities
    - prompts, Prompts-Prompts
    - resources, Resources-Resources
    - tool choice, Tools
    - tools, Tools-Tools
    - tools discovered, Tools-Tools
    - tools too numerous, Designing tools
    - tools used, Tools-Tools
    - tools used in agent loop, Tools-Tools
    - tools/list_changed notifications, Tools
  - designing first client, Designing Your First Client-Designing Your First Client
    - client class, Designing Your First Client-Prompts
    - features for servers, Designing Your First Client
    - features from servers, Designing Your First Client
    - tools to help you build (see tools to help you build)
    - transport mechanisms, Designing Your First Client
    - transport mechanisms security, Initializing the Client and Connecting to a Server
  - examples, Real-World Examples of MCP
  - features provided to servers, Providing MCP Client Capabilities-Supporting Elicitations
    - about sampling, roots, and elicitations, Providing MCP Client Capabilities
    - clients initiate requests to servers, Detection of Client Capabilities
    - deprecation of sampling and roots, The Host Application and MCP Client, The MCP Server, Designing Your First Client, Providing MCP Client Capabilities
    - elicitations, The Host Application and MCP Client, Supporting Elicitations-Supporting Elicitations, Elicitations-Elicitations
    - \_meta field of requests, Providing MCP Client Capabilities, Detection of Client Capabilities
    - Multi Round-Trip Requests, Providing MCP Client Capabilities
    - request cancellation, Request Cancellation-Request Cancellation
    - roots, The Host Application and MCP Client, Designing Your First Client, Supporting Roots-Supporting Roots, Roots-Roots
    - sampling, The Host Application and MCP Client, Supporting Sampling-Supporting Sampling, Sampling-Sampling
    - workflow, Providing MCP Client Capabilities
  - host application introduction, Introducing the Host Application-Introducing the Host Application
    - code for basic host application, Introducing the Host Application
    - communicating with a model, Introducing the Host Application
    - communication documentation online, Introducing the Host Application
  - MCP connector reducing need for custom clients, Designing Your First Client
  - OAuth 2.1, Authorizing to Remote Servers with OAuth
    - Client ID Metadata Document, Authorizing to Remote Servers with OAuth
  - transports connecting servers to applications, Connecting Servers to Applications via Transports-Connecting Servers to Applications via Transports
- MCP Colors framework (Kellogg), MCP Colors
  - analysis of risks from tools, MCP Colors
- MCP conformance repository, Contributing to MCP
- MCP connector (beta version), Designing Your First Client
- MCP Contributor Discord, Contributing to MCP
- MCP extensions, MCP Extensions-MCP Tasks
  - about MCP extensions, MCP Extensions
  - MCP Apps, MCP Apps
  - MCP auth extensions, MCP Auth Extensions
  - MCP Tasks extension, MCP Tasks
- MCP gateways, Layer 2: Access control
  - all-in-one governance tools, Governance
  - chart summarizing, Layer 3: Operational controls
  - Cloudflare MCP portals, Governance
  - ContextForge, Governance
- MCP Inspector
  - about MCP Inspector, Protocol Utilities and Other Developer Tools, Debugging During Development with MCP Inspector, Testing
  - command-line flags, Using Server Primitives: Tools, Prompts, and Resources
  - debugging during development, Debugging During Development with MCP Inspector-Debugging During Development with MCP Inspector
    - elicitations, Debugging During Development with MCP Inspector
    - roots, Debugging During Development with MCP Inspector
    - sampling, Debugging During Development with MCP Inspector
    - workflow, Debugging During Development with MCP Inspector
  - JSON object truncation, Debugging During Development with MCP Inspector
  - resource loaded into, Exposing resources
  - running MCP server in development mode, High-Level Server Development with MCPServer
  - server examples should be run using, Servers, What Are They Good For?
- MCP Python SDK (see Python SDK)
- MCP Registry of servers, Real-World Examples of MCP, Discovering Servers with MCP Registry-Discovering Servers with MCP Registry, MCP Registry-MCP Registry
  - architecture, MCP Registry
  - code for resolving server, Discovering Servers with MCP Registry
  - \_meta field for server metadata, MCP Registry
  - server.json, Discovering Servers with MCP Registry
- MCP schema
  - data types in JSON-RPC messages online, Data Types
  - schema online, Connecting Clients and Servers: MCP Transports
  - transport and data layers of MCP, Connecting Clients and Servers: MCP Transports
- MCP SDKs (see Python SDK; TypeScript SDK)
- MCP servers, The Model Context Protocol’s Role in Agentic AI, Integrations
  - about servers, Servers, What Are They Good For?-Servers, What Are They Good For?
  - adding a local server to host application, From LSP to MCP
  - architecture of MCP, The MCP Server
    - tools, resources, prompts, The Model Context Protocol’s Role in Agentic AI, The MCP Server
    - tools, resources, prompts access, Servers, What Are They Good For?-Servers, What Are They Good For?
    - tools, resources, prompts shared, Real-World Examples of MCP
  - building with Python SDK, Building Servers with the Python SDK-Why MCPServer?
    - antipattern of creating from REST APIs, Building Servers with the Python SDK
    - book using MCPServer, Why MCPServer?
    - FastMCP or API, Building Servers with the Python SDK
    - FastMCP renamed MCPServer, Building Servers with the Python SDK
    - high-level MCPServer, High-Level Server Development with MCPServer
    - low-level API for control, Low-Level Server API-Low-Level Server API
    - testing (see testing your server)
    - tools to help you build (see tools to help you build)
  - client class interactions, Interacting with MCP Server Capabilities-Prompts
    - about instantiated Client object interactions, Interacting with MCP Server Capabilities
    - clients initiate requests to servers, Detection of Client Capabilities
    - error handling and disconnects, Error Handling and Disconnects
    - notification messages, Interacting with MCP Server Capabilities
    - prompts, Prompts-Prompts
    - resources, Resources-Resources
    - tools, Tools-Tools
    - tools too numerous, Designing tools
  - client-provided capabilities
    - about client-provided capabilities, Using Client-Provided Capabilities
    - detection of client capabilities, Detection of Client Capabilities
    - elicitations, Elicitations-Elicitations
    - request cancellation, Request Cancellation-Request Cancellation
    - roots, Roots-Roots
    - sampling, Sampling-Sampling
  - CreateMessageRequestParams object, Supporting Sampling
  - discovering via MCP Registry, Real-World Examples of MCP, Discovering Servers with MCP Registry-Discovering Servers with MCP Registry, MCP Registry-MCP Registry
    - code for resolving server, Discovering Servers with MCP Registry
    - server.json, Discovering Servers with MCP Registry
  - distribution of tools and connectors, Distribution, Servers, What Are They Good For?
  - example code run using MCP Inspector, Servers, What Are They Good For?
  - examples
    - Amazon Web Services, Real-World Examples of MCP
    - Blender agents assisting 3D model builders, Real-World Examples of MCP
    - Canva agents helping designers, Real-World Examples of MCP
    - GitHub repository management, Real-World Examples of MCP
    - Granola tools for meetings, Real-World Examples of MCP
    - Linear project and ticket interactions, Real-World Examples of MCP
  - features available to clients, Designing Your First Client, Servers, What Are They Good For?
    - roots and sampling from clients, Designing Your First Client
  - filesystem server example online, Roots
  - GitHub gh more efficient on fewer tokens, Real-World Examples of MCP
  - MCP Inspector for visibility, Protocol Utilities and Other Developer Tools
  - README
    - command for stdio call, Connecting Servers to Applications via Transports
  - registry online, Real-World Examples of MCP, Discovering Servers with MCP Registry-Discovering Servers with MCP Registry, MCP Registry-MCP Registry
    - code for resolving server, Discovering Servers with MCP Registry
    - server.json, Discovering Servers with MCP Registry
  - remote servers, From LSP to MCP
    - (see also remote servers)
  - REST API wrapped with agent tools, A Service Provider’s MCP Use Case
  - server utilities, Using Server Utilities-Pagination
    - about the utilities, Using Server Utilities
    - completions, Completions-Completions
    - context object, The Context Object-The Context Object
    - logging, Logging-Logging
    - manual primitive notifications, Manual Primitive Notifications-Manual Primitive Notifications
    - pagination, Pagination-Pagination
    - progress notifications, Progress Notifications-Progress Notifications
    - server icons, Server Icons
  - serving tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources-Understanding how resources are used
    - about tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources
    - creating and starting an MCP server, Using Server Primitives: Tools, Prompts, and Resources-Using Server Primitives: Tools, Prompts, and Resources
    - MCP Inspector command-line flags, Using Server Primitives: Tools, Prompts, and Resources
    - serving prompts, Serving Prompts-Understanding how prompts are used
    - serving resources, Serving Resources-Understanding how resources are used
    - serving tools, Serving Tools-Handling tool errors
  - sharing your server, Sharing Your Server-Sharing Your Server
  - testing (see testing your server)
  - transports connecting servers to applications, Connecting Servers to Applications via Transports-Connecting Servers to Applications via Transports
    - JSON-RPC communication protocol, Connecting Servers to Applications via Transports
  - using multiple servers, Using Multiple Servers-Using Multiple Servers
    - ClientSessionGroup, Using Multiple Servers-Using Multiple Servers
    - disconnect_from_server(), Using Multiple Servers
- MCP stack illustration, Connecting Clients and Servers: MCP Transports
- MCP Toolkit for containerizing servers, Layer 1: Infrastructure foundations
- MCP transports (see transports)
- MCP tunnels (Anthropic), Governance
  - security, Governance
- MCP TypeScript SDK (see TypeScript SDK)
- mcp-eval (Python), Evaluations in Practice
- mcp-evals (Node), Evaluations in Practice
- mcp.json file, Sharing Your Server
- MCPB (MCP Bundle), Sharing Your Server
- MCPDeprecationWarning, Logging
- MCPError
  - MCP client calls to server, Error Handling and Disconnects
  - MISSING_REQUIRED_CLIENT_CAPABILITY, Elicitations
  - tool errors, Handling tool errors
  - transport sending errors, Sending Messages
- MCPJam, Testing
- MCPServer, Building Servers with the Python SDK
  - behind the scenes, Low-Level Server API
  - book using MCPServer, Why MCPServer?
  - building a server, High-Level Server Development with MCPServer
    - Context object, High-Level Server Development with MCPServer
    - instantiating an MCPServer, High-Level Server Development with MCPServer
    - mcp.run(), High-Level Server Development with MCPServer
    - running in development mode, High-Level Server Development with MCPServer
  - creating and starting a minimal stdio server, Using Server Primitives: Tools, Prompts, and Resources
    - Streamable HTTP support, Using Server Primitives: Tools, Prompts, and Resources
  - FileResource objects to resource manager cache, Exposing resources
  - list functions lacking pagination, Pagination
  - log_level, Logging
  - Resource objects, Exposing resources
    - FileResource, HttpResource, FunctionResource, and more, Exposing resources
  - tools validated, Understanding how tools are used
- message framing, Transports: Built-in and Custom
- \_meta field of client requests
  - client capabilities, Providing MCP Client Capabilities, Detection of Client Capabilities, Transports: Built-in and Custom
  - progress notification progress token, Receiving Messages
- Microsoft MCP Gateway, Layer 2: Access control
- MintMCP, Governance
- MISSING_REQUIRED_CLIENT_CAPABILITY, Elicitations
- MITRE ATLAS, MCP Colors
- Model Context Protocol (see MCP)
- MRTR (Multi Round-Trip Requests), Providing MCP Client Capabilities
  - sampling, Supporting Sampling
- multi-turn prompts, Designing prompts
  - prefilling, Designing prompts
- multiagent systems information online, Designing tools
- multiple models supported, Supporting Multiple Models-Supporting Multiple Models
- multiple servers used, Using Multiple Servers-Using Multiple Servers
  - ClientSessionGroup, Using Multiple Servers-Using Multiple Servers
  - disconnect_from_server(), Using Multiple Servers

### N

- namespaces for tools, Designing tools
- NIST AI Risk Management Framework, MCP Colors
- notification messages, Notifications
  - cancellation notifications, Cancellation notifications
    - Streamable HTTP not using, Cancellation notifications
  - progress notifications, Progress notifications-Progress notifications
    - progress token in \_meta, Receiving Messages
  - request messages versus, Notifications

### O

- OAuth 2.1
  - access control for security, Layer 2: Access control-Layer 2: Access control
    - chart summarizing, Layer 3: Operational controls
    - short-lived, fine-grained token scopes, The Lethal Trifecta
  - AccessToken object, Layer 2: Access control
  - client side steps, Authorizing to Remote Servers with OAuth
  - information online
    - framework documentation, Authorizing to Remote Servers with OAuth
    - specification, Authorizing to Remote Servers with OAuth
  - main steps to follow, Authorizing to Remote Servers with OAuth
    - OAuthClientMetadata object, Authorizing to Remote Servers with OAuth
    - OAuthClientProvider, Authorizing to Remote Servers with OAuth
  - MCP equivalents, Authorizing to Remote Servers with OAuth
  - remote server authorization, Authorizing to Remote Servers with OAuth-Authorizing to Remote Servers with OAuth
    - authorization required for remote connections, Connecting Servers to Applications via Transports
  - resource and authorization servers, Authorizing to Remote Servers with OAuth
  - standard supported, The MCP Connection Lifecycle, Authorizing to Remote Servers with OAuth
  - TokenVerifier protocol, Layer 2: Access control
- OAuth Client Credentials, MCP Auth Extensions
- OAuthClientProvider object, Authorizing to Remote Servers with OAuth
- observability, Layer 3: Operational controls
  - all-in-one governance tools, Governance
  - chart summarizing, Layer 3: Operational controls
- online information (see information online)
- OpenAI
  - ChatGPT plug-ins introduced, Agentic AI and MCP
  - Codex, Examples and Use Cases for Agents
  - directly calling remote MCP servers, Supporting Multiple Models
  - function calling introduced, Agentic AI and MCP
  - prompt context and instruction portions separated, Designing prompts
- OpenTelemetry, Layer 3: Operational controls
  - Langfuse, Layer 3: Operational controls
- operational controls for security, Layer 3: Operational controls-Layer 3: Operational controls
  - chart summarizing, Layer 3: Operational controls
- orchestrator-worker workflow, What Is an Agent, Anyway?
- output types of MCPServer, Designing tools
  - validated structured output, Designing tools
- OWASP GenAI Security Project, MCP Colors

### P

- pagination, Pagination-Pagination
  - cursor, Pagination
  - documentation online, Pagination
  - improving user experience, User Experience
  - MCPServer-generated list functions, Pagination
  - operations that support, Pagination
  - page, Pagination
- parallelization, What Is an Agent, Anyway?
- path traversal attacks, Supporting Roots, Injection vulnerabilities
- Perfect Horizon, Governance
- personality via fine-tuning, What Do Agents Enable in Generative AI?
- Phoenix, James, Designing prompts, Designing prompts
- Pillow, Designing tools
- ping no longer supported, Protocol Utilities and Other Developer Tools
- Prefect, Alternative MCP Frameworks
- prefilling in multi-turn prompts, Designing prompts
- “Primer on Python Decorators” (Hjelle), A Refresher on Decorators
- principle of least privilege, Layer 2: Access control
- progress bar for Client call_tool(), Tools
- progress notifications, Progress notifications-Progress notifications
  - progress token in \_meta, Receiving Messages
- progress notifications server utility, Progress Notifications-Progress Notifications
  - RequestContext object, Progress Notifications
- progressive disclosure, Real-World Examples of MCP
- Prometheus, Layer 3: Operational controls
- prompt caching, Resources
- prompt chaining, What Is an Agent, Anyway?
- prompt engineering, Designing prompts-Designing prompts
  - context and instruction portions separated, Designing prompts
- Prompt Engineering for Generative AI (Phoenix and Taylor), Designing prompts, Designing prompts
- Prompt Engineering for LLMs (Berryman and Ziegler), Designing prompts
- prompt injection, Injection vulnerabilities
  - jailbreaking versus, Injection vulnerabilities
  - Lethal Trifecta of capabilities, The Lethal Trifecta
  - malicious code on a website, Injection vulnerabilities
  - parametrized prompts, Sampling
  - tool results, Security
- Promptfoo, A Developer’s MCP Use Case
  - evaluation tool, Evaluations in the Context of MCP Servers
- PromptMessage objects, Prompts, Prompts
- prompts
  - Agent class created for interaction, Prompts
    - helper function injecting selected prompt, Prompts
    - helper function prompting for arguments, Prompts
    - public function, Prompts
    - run(), Prompts
  - anchoring by model, Designing prompts
  - assistant prompts, Serving Prompts, Designing prompts
  - AssistantMessage, Serving Prompts, Designing prompts
  - completions, Completions-Completions
  - decorator, Serving Prompts, Designing prompts
  - definition of prompts, Serving Prompts
    - MCP server prompts as LLM prompts, The MCP Server
  - description of, Prompts
  - designing prompts, Designing prompts-Designing prompts
    - anchoring side effect, Designing prompts
    - different models having different preferred formats, Designing prompts
    - dividing labor, Designing prompts
    - evaluating quality, Designing prompts
    - Five Principles of Prompting, Designing prompts-Designing prompts
    - giving direction, Designing prompts
    - providing examples, Designing prompts
    - specifying format, Designing prompts
  - dynamic prompts, Prompts
    - example with variables, Prompts
  - evaluation, Evaluations in Practice
  - get_prompt(), Prompts-Prompts
  - list_prompts(), Interacting with MCP Server Capabilities, Prompts
    - modifications for multiple servers, Using Multiple Servers
  - MCP Client interactions with servers, Prompts-Prompts
  - MCP Inspector for visibility, Protocol Utilities and Other Developer Tools
  - notification of prompt changes, Manual Primitive Notifications-Manual Primitive Notifications
  - prompt injection, Injection vulnerabilities
    - jailbreaking versus, Injection vulnerabilities
    - Lethal Trifecta of capabilities, The Lethal Trifecta
    - malicious code on a website, Injection vulnerabilities
    - parametrized prompts, Sampling
    - tool results, Security
  - PromptMessage objects, Prompts, Prompts
  - role “assistant”, Prompts
  - serving prompts, Serving Prompts-Understanding how prompts are used
    - client/server message flow, Understanding how prompts are used
    - designing prompts, Designing prompts-Designing prompts
    - how prompts are used, Understanding how prompts are used
    - using prompts in the MCP server, Designing prompts-Designing prompts
  - system prompts, Serving Prompts, Designing prompts
  - SystemMessage missing, Designing prompts
  - used in unexpected ways, Serving Prompts, Understanding how prompts are used
    - README documentation, Understanding how prompts are used
  - user controlled, Understanding how prompts are used
  - user prompts, Serving Prompts, Designing prompts
    - adding context to user prompt, Resources
    - context and instruction portions separated, Designing prompts
  - UserMessage, Serving Prompts, Designing prompts
    - list of UserMessages returned, Designing prompts
  - using prompts in the MCP server, Designing prompts-Designing prompts
    - decorator, Designing prompts
    - multi-turn prompts, Designing prompts
    - prioritizing a tool, Designing prompts
    - resource URI in prompt, Designing prompts
    - returning a prompt in different ways, Designing prompts
- “protocols” covering both MCP and Python, Supporting Roots
  - information on protocols online, Supporting Roots
- public prompt selection function, Prompts
- Pydantic models, Supporting Elicitations
  - access to Pydantic library without installing, Using Server Primitives: Tools, Prompts, and Resources
  - elicitations, Elicitations
  - example of tool that returns, Designing tools
- Python
  - decorators, A Refresher on Decorators
    - (see also decorators (Python))
  - f-strings for building prompt templates, Designing prompts
  - logging module replacing protocol-level, Logging
  - MCP client class examples online, Designing Your First Client
  - MCP SDK (see Python SDK; TypeScript SDK)
- Python SDK
  - building servers, Building Servers with the Python SDK-Why MCPServer?
    - antipattern of creating from REST APIs, Building Servers with the Python SDK
    - book using MCPServer, Why MCPServer?
    - FastMCP or API, Building Servers with the Python SDK
    - FastMCP renamed MCPServer, Building Servers with the Python SDK
    - high-level MCPServer, High-Level Server Development with MCPServer
    - low-level API for control, Low-Level Server API-Low-Level Server API
  - error-handling documentation online, Handling tool errors
    - handling tool errors, Handling tool errors
  - MCP Tasks extension not supported, MCP Tasks
  - Pydantic models, Supporting Elicitations
  - README for output types, Designing tools
  - request cancellation, Request Cancellation
  - Resource-derived classes, Exposing resources
  - resources decorator icons parameter, Exposing resources
  - Root class, Supporting Roots
  - server icons, Server Icons
  - serving tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources-Understanding how resources are used
    - about tools, prompts, and resources, Using Server Primitives: Tools, Prompts, and Resources
    - creating and starting an MCP server, Using Server Primitives: Tools, Prompts, and Resources-Using Server Primitives: Tools, Prompts, and Resources
    - MCP Inspector command-line flags, Using Server Primitives: Tools, Prompts, and Resources
    - serving prompts, Serving Prompts-Understanding how prompts are used
    - serving resources, Serving Resources-Understanding how resources are used
    - serving tools, Serving Tools-Handling tool errors
  - Streamable HTTP modules, Streamable HTTP
  - tool decorator, Serving Tools, A Refresher on Decorators
  - transport and data layers SDK agnostic, Connecting Clients and Servers: MCP Transports
  - transport anyio memory streams, Transports: Built-in and Custom
  - transport contract, The Transport Contract
  - v2 in book, Preface
  - verb_primitive() calls, Interacting with MCP Server Capabilities

### R

- RAG (retrieval-augmented generation), Agentic AI and MCP, What Do Agents Enable in Generative AI?
- RBAC (role-based access control), Layer 2: Access control
  - chart summarizing, Layer 3: Operational controls
- ReAct (REasoning + ACTing), Agentic AI and MCP
- read result cache hints, Designing tools
- README for MCP servers
  - command for stdio call, Connecting Servers to Applications via Transports
  - ownership verification, Sharing Your Server
  - prompt documentation, Understanding how prompts are used
- read_resource(), Resources, Resources
- Real Python site
  - protocols information, Supporting Roots
  - tutorial on decorators, A Refresher on Decorators
- Reddit MCP subreddits, The Genesis of MCP, Real-World Examples of MCP
- remote procedure call protocol, The Foundation of MCP Transports: Messaging with JSON-RPC
- remote servers
  - architecture of MCP, From LSP to MCP
  - authorization with OAuth, Authorizing to Remote Servers with OAuth-Authorizing to Remote Servers with OAuth
    - required, Connecting Servers to Applications via Transports
  - deploying, Sharing Your Server
  - discovering via MCP Registry, Discovering Servers with MCP Registry-Discovering Servers with MCP Registry, MCP Registry-MCP Registry
    - code for resolving server, Discovering Servers with MCP Registry
    - server.json, Discovering Servers with MCP Registry
  - OpenAI directly calling, Supporting Multiple Models
  - Streamable HTTP, Connecting Servers to Applications via Transports
    - (see also Streamable HTTP)
    - architecture of MCP, From LSP to MCP
    - building your own transports, The MCP Transport
    - MCP client class, Initializing the Client and Connecting to a Server, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - security, Initializing the Client and Connecting to a Server
    - stateless, Connecting with Streamable HTTP
  - testing (see testing your server)
  - using multiple servers, Using Multiple Servers-Using Multiple Servers
    - ClientSessionGroup, Using Multiple Servers-Using Multiple Servers
    - disconnect_from_server(), Using Multiple Servers
- report_progress(), Progress Notifications-Progress Notifications
- request cancellation, Request Cancellation-Request Cancellation
  - logging, Request Cancellation
- request messages, Request Messages-Request Messages
  - notification messages versus, Notifications
- RequestContext object, Progress Notifications
- Research agent (Anthropic), Examples and Use Cases for Agents
- research agents, Examples and Use Cases for Agents
- resolvers, Elicitations
- resolve_server(), Discovering Servers with MCP Registry
- resource server (RS; OAuth 2.1), Authorizing to Remote Servers with OAuth
- resource templates, Serving Resources
  - annotation accepted keys, Exposing resources
  - chunking large files, Exposing resources
  - completions, Completions-Completions
  - dynamic resource URIs, Exposing resources-Exposing resources
  - FileResource objects, Exposing resources
  - list_resource_templates(), Resources, Exposing resources
  - Resource objects in MCPServer, Exposing resources
  - resources versus, Resources
- resources
  - Agent class created for interaction, Resources-Resources
    - discovering available resources, Resources-Resources
    - loading resources, Resources-Resources
    - prompt caching, Resources
    - run(), Resources-Resources
  - annotations, Serving Resources
    - accepted keys, Exposing resources
  - antipatterns, Exposing resources
  - content types, Prompts
  - decorator, Serving Resources
    - exposing resources, Exposing resources
    - icons parameter, Exposing resources, Exposing resources
    - MCPServer Resource objects instead, Exposing resources
    - prompt containing resource URI, Designing prompts
  - definition of resources, The MCP Server, Designing Your First Client
  - description of resources, Resources, Serving Resources
  - large files served, Exposing resources
    - chunking via resource templates, Exposing resources
    - unstable identifier URLs, Exposing resources
    - URL indirection, Exposing resources
  - list_resources(), Interacting with MCP Server Capabilities, Resources, Exposing resources
    - modifications for multiple servers, Using Multiple Servers
  - MCP Client interactions with servers, Resources-Resources
  - MCP Inspector for visibility, Protocol Utilities and Other Developer Tools
  - notifications of changes or updates, Manual Primitive Notifications-Manual Primitive Notifications
  - prompt containing resource URI, Designing prompts
  - read_resource(), Resources, Resources
  - resource templates versus, Resources
  - serving resources, Serving Resources-Understanding how resources are used
    - code to read file and return contents as string, Exposing resources
    - content types returned, Exposing resources
    - description of resources, Serving Resources
    - exposing resources, Exposing resources-Exposing resources
    - how resources are used, Understanding how resources are used
    - large files, Exposing resources
    - listing resources, Exposing resources
    - resource loaded into MCP Inspector, Exposing resources
    - Resource objects in MCPServer, Exposing resources
    - resource templates for dynamic URIs, Exposing resources-Exposing resources
  - subscription workflows, Understanding how resources are used
  - URI requirements, Exposing resources
- resources online (see information online)
- response messages, Response Messages-Response Messages
- responsiveness improving user experience, User Experience
- REST API endpoints, A Service Provider’s MCP Use Case, Building Servers with the Python SDK
  - REST API antipattern for server building, Building Servers with the Python SDK
- retrieval-augmented generation (RAG), Agentic AI and MCP, What Do Agents Enable in Generative AI?
- roadmap for MCP, What Comes Next For MCP?
- role-based access control (RBAC), Layer 2: Access control
  - chart summarizing, Layer 3: Operational controls
- roots, The Host Application and MCP Client, Designing Your First Client
  - client capabilities, Supporting Roots-Supporting Roots
  - deprecation in process, The Host Application and MCP Client, Designing Your First Client, Providing MCP Client Capabilities, Roots
    - alternatives instead of roots, Roots
  - ErrorData for JSON-RPC error data, Supporting Roots, Supporting Roots
  - ListChanged notifications, Supporting Roots
  - ListRoots(), Roots-Roots
  - ListRootsResult, Supporting Roots, Roots
  - \_meta property, Supporting Roots
  - name property, Supporting Roots
  - security implications, Supporting Roots
    - information in MCP specification online, Supporting Roots
    - roots not a security measure, Supporting Roots, Roots
  - servers using, Roots-Roots
    - actions servers need to handle, Roots
    - unique URI provided by roots, Roots
  - testing, Debugging During Development with MCP Inspector
  - uri property, Supporting Roots
- routing agentic workflows, What Is an Agent, Anyway?
- RS (resource server; OAuth 2.1), Authorizing to Remote Servers with OAuth

### S

- sampling, The Host Application and MCP Client
  - capability priorities, Sampling
  - client capabilities, Supporting Sampling-Supporting Sampling
  - CreateMessageRequestParams object, Supporting Sampling
  - CreateMessageResult, Supporting Sampling, Supporting Sampling
  - debugging during development, Debugging During Development with MCP Inspector
  - deprecation in process, The Host Application and MCP Client, Designing Your First Client, Providing MCP Client Capabilities, Sampling
    - servers integrating with LLM provider, Sampling
  - HITL workflow, Supporting Sampling, Supporting Sampling, Supporting Sampling, Sampling
  - model hints, Sampling
    - client not required to respect, Sampling
    - ModelHint objects, Sampling
  - ModelPreferences class, Sampling
  - MRTR pattern, Supporting Sampling
  - servers using, Sampling-Sampling
- sandboxed execution environment, Tool Search
  - sandboxing your server, Layer 1: Infrastructure foundations-Layer 1: Infrastructure foundations
    - chart summarizing, Layer 3: Operational controls
    - Dockerfile, Layer 1: Infrastructure foundations
    - Streamable HTTP, Layer 1: Infrastructure foundations
- search_tools(), Tool Search-Tool Search
- security
  - architectural approaches, Architectural Approaches to Security-Layer 3: Operational controls
    - chart summarizing, Layer 3: Operational controls
    - layer 1: infrastructure foundations, Layer 1: Infrastructure foundations-Layer 1: Infrastructure foundations
    - layer 2: access control, Layer 2: Access control-Layer 2: Access control
    - layer 3: operational controls, Layer 3: Operational controls-Layer 3: Operational controls
  - best practices, Security
  - best practices online, MCP Colors, Transport-Level Security Considerations
  - command injection, Injection vulnerabilities
  - common vulnerabilities, A Taxonomy of Vulnerabilities-Confused deputy
    - access control, Access control vulnerabilities
    - confused deputy problem, Confused deputy
    - DoS/DDoS, DoS/DDoS vulnerabilities
    - injection vulnerabilities, Injection vulnerabilities
    - injection vulnerability defenses, Injection vulnerabilities
    - token pass-through, Token pass-through
  - developer responsibilities in tool development, Designing tools
  - elicitations, Supporting Elicitations
  - .env files and version control, Introducing the Host Application
  - frameworks, Security Frameworks-MCP Colors
    - Lethal Trifecta, The Lethal Trifecta
    - MCP Colors, MCP Colors
  - HITL mitigating risks, Security, Layer 3: Operational controls
  - “local” server exposed over HTTP, Transport-Level Security Considerations
  - MCP connector risk, Designing Your First Client
    - authorization required for remote connections, Connecting Servers to Applications via Transports
  - MCP gateways, Layer 2: Access control
  - MCP tunnels, Governance
  - path traversal attacks, Supporting Roots, Injection vulnerabilities
  - prompt injection, Injection vulnerabilities
    - jailbreaking versus, Injection vulnerabilities
    - Lethal Trifecta, The Lethal Trifecta
    - malicious code on a website, Injection vulnerabilities
    - parametrized prompts, Sampling
    - tool results, Security
  - roots not a security measure, Supporting Roots, Roots
    - security implications of roots support, Supporting Roots
  - SQL injection, Injection vulnerabilities
  - transport mechanisms, Initializing the Client and Connecting to a Server
  - transports, Transport-Level Security Considerations
- Semgrep, Layer 3: Operational controls
- SEP (Specification Enhancement Proposal), Contributing to MCP
- server icons, Server Icons
  - Icon objects, Server Icons
- server utilities, Using Server Utilities-Pagination
  - about the utilities, Using Server Utilities
  - completions, Completions-Completions
    - best practices, Completions
    - completion message lifecycle, Completions
    - Completion object, Completions
    - CompletionContext, Completions
    - decorator, Completions
  - context object, The Context Object-The Context Object
    - accessing server information, The Context Object-The Context Object
    - accessing session information, The Context Object-The Context Object
  - logging, Logging-Logging
    - deprecation, The MCP Server, Providing MCP Client Capabilities, Logging
    - Python logging module, Logging
  - manual primitive notifications, Manual Primitive Notifications-Manual Primitive Notifications
  - pagination, Pagination-Pagination
    - cursor, Pagination
    - documentation online, Pagination
    - operations that support, Pagination
    - page, Pagination
  - progress notifications, Progress Notifications-Progress Notifications
    - RequestContext object, Progress Notifications
  - server icons, Server Icons
    - Icon objects, Server Icons
- server-sent events (SSE), Receiving messages
  - deprecation, Receiving messages
  - Streamable HTTP progress updates, Connecting Servers to Applications via Transports
- server.json, Discovering Servers with MCP Registry
- servers (see MCP servers; remote servers)
- ServerSession object
  - living and dying with individual requests, Connecting Clients and Servers: MCP Transports
  - primitive notifications, Manual Primitive Notifications
- session objects of transports, The Session Objects-Handling Errors and Closing the Connection
  - handling errors and closing connection, Handling Errors and Closing the Connection
  - messages passed by, The Session Objects
    - ClientSession and ServerSession, The Session Objects
    - flow of messages illustrated, The Session Objects
  - receiving messages, Receiving Messages-Receiving Messages
  - sending messages, Sending Messages
  - transport contract, The Transport Contract
- Shankar, Shreya, Testing, Securing, and Sharing Your MCP Server
- sharing your server, Sharing Your Server-Sharing Your Server
  - mcp.json file, Sharing Your Server
  - MCPB, Sharing Your Server
  - remote deployments, Sharing Your Server
    - hosting on the cloud, Sharing Your Server
- Skills Over MCP, What Comes Next For MCP?
- Soria Parra, David, The Genesis of MCP
  - interview podcast online, The Genesis of MCP
- Spahr-Summers, Justin, The Genesis of MCP
  - interview podcast online, The Genesis of MCP
- Specification Enhancement Proposal (SEP), Contributing to MCP
- Spengler, Egon, Connecting Servers to Applications via Transports
- SQL injection, Injection vulnerabilities
- SSE (server-sent events), Receiving messages
  - deprecation, Receiving messages
  - Streamable HTTP progress updates, Connecting Servers to Applications via Transports
- SSO, Authorizing to Remote Servers with OAuth
- stack illustrated (MCP), Connecting Clients and Servers: MCP Transports
- stateless connections of 2026-07-28 version
  - connection initialization, Transports: Built-in and Custom
  - MCP connection lifecycle, The MCP Connection Lifecycle
    - connection management best practices, Connection Management-Connection Management
  - ping no longer supported, Protocol Utilities and Other Developer Tools
  - server/discover messages, Protocol Utilities and Other Developer Tools
  - Streamable HTTP to remote server, Connecting with Streamable HTTP, Streamable HTTP
    - disconnecting, Disconnecting
    - flow of connections, Connecting Servers to Applications via Transports
    - stateless_http parameter, Using Server Primitives: Tools, Prompts, and Resources
- stderr at MCPServer log_level, Logging
- stdio
  - building your own transports, The MCP Transport
  - disconnections, Connection Management
  - MCP clients class connecting to server, Connecting with stdio-Connecting with stdio
  - request cancellation, Request Cancellation
  - transport for local connections, Two-Way Communication, Connecting Servers to Applications via Transports, stdio-Disconnecting
    - client-to-server message flow, Client-to-server message flow
    - disconnecting, Disconnecting-Disconnecting
    - flow of stdio connection, Connecting Servers to Applications via Transports
    - messages over local transport layer, From LSP to MCP
    - newline for message framing, stdio
    - opening a connection, Opening an stdio connection-Opening an stdio connection
    - receiving messages, Receiving messages
    - sending messages, Sending messages-Sending messages
    - server-to-client message flow, Server-to-client message flow
- “Stop Converting Your REST APIs to MCP” (Lowin), A Service Provider’s MCP Use Case
- “Stop Generating MCP Servers from REST APIs!” (Stratis), A Service Provider’s MCP Use Case
- Stratis, Kyle, A Service Provider’s MCP Use Case
- Streamable HTTP
  - about Streamable HTTP, Streamable HTTP
  - cancellation notifications not used, Cancellation notifications
  - configuring, Using Server Primitives: Tools, Prompts, and Resources
    - stateless_http, Using Server Primitives: Tools, Prompts, and Resources
  - failed POSTs simply resent, Connection Management
  - local use for debugging and testing, Connecting Servers to Applications via Transports
    - sandboxing your server, Layer 1: Infrastructure foundations
  - MCP client class, Connecting with Streamable HTTP-Connecting with Streamable HTTP
  - request cancellation, Request Cancellation
  - sandboxing your server, Layer 1: Infrastructure foundations
  - SSE streaming of request“s response, Connecting Servers to Applications via Transports
  - stateless, Connecting with Streamable HTTP
    - error handling and disconnects, Error Handling and Disconnects
  - transport for remote connections, Two-Way Communication, Connecting Servers to Applications via Transports, Streamable HTTP-Disconnecting
    - disconnecting, Disconnecting
    - flow of connections, Connecting Servers to Applications via Transports
    - MCP endpoint, Connecting Servers to Applications via Transports
    - opening a connection, Opening a Streamable HTTP connection-Opening a Streamable HTTP connection
    - Python SDK code modules, Streamable HTTP
    - receiving messages, Receiving messages-Receiving messages
    - remote servers, From LSP to MCP
    - security, Transport-Level Security Considerations
    - sending messages, Sending messages-From the server
    - sending messages from the client, From the client-From the client
    - sending messages from the server, From the server-From the server
- subscriptions
  - notifications by primitives, Manual Primitive Notifications-Manual Primitive Notifications
  - resource subscription workflows, Understanding how resources are used
- supply-chain management, Layer 3: Operational controls
  - chart summarizing, Layer 3: Operational controls
- system prompts, Serving Prompts, Designing prompts
  - SystemMessage missing, Designing prompts

### T

- Taylor, Mike, Designing prompts, Designing prompts
- testing your server
  - about testing, Testing, Securing, and Sharing Your MCP Server
  - automated testing, Testing Your MCP Server, Automated
    - importance of mocking dependencies, Testing Your MCP Server, Automated
  - code correctness
    - about testing, Testing Your Server
    - Claude Desktop for integration testing, Debugging During Development with MCP Inspector
    - debugging during development, Debugging During Development with MCP Inspector-Debugging During Development with MCP Inspector
    - what needs to be tested, Testing Your Server
  - error analysis, Evaluations in Practice
  - evaluations, Performing Evaluations-Evaluations in Practice
    - checklist for evaluating servers, Evaluations in the Context of MCP Servers
    - evaluation frameworks, Evaluations in Practice
    - MCP server context, Evaluations in the Context of MCP Servers
    - in practice, Evaluations in Practice-Evaluations in Practice
    - Promptfoo evaluation tool, Evaluations in the Context of MCP Servers
  - MCP documentation for best practices, Debugging During Development with MCP Inspector
  - powerful testing tool in MCP Inspector, Debugging During Development with MCP Inspector
    - (see also MCP Inspector)
  - tools to help you, Testing
- TextContent tool result, Tools
- TLS (Transport Layer Security), Transport-Level Security Considerations
  - MCP tunnels providing TLS encryption, Governance
- token pass-through, Token pass-through
- tokens (see costs)
- TokenVerifier protocol, Layer 2: Access control
- Tool object of decorator add_tool(), A Refresher on Decorators
- ToolManager of tool decorator, A Refresher on Decorators
- tools
  - action-feedback loop, What Is an Agent, Anyway?-What Is an Agent, Anyway?
  - add_tool() in tool decorator, A Refresher on Decorators
  - agency from tools, Designing Your First Client, Understanding how tools are used
  - augmented LLMs, Agentic AI and MCP-Agentic AI and MCP, What Is an Agent, Anyway?
  - call_tool()
    - CallToolResult, Tools
    - CallToolResult is_error True, Handling tool errors
    - how tools are used, Understanding how tools are used
    - MCP Client object tool use, Tools-Tools
    - optimizing tool list before, Optimizing Your Tool List with Context Engineering-Tool Search
    - progress_callback argument, Tools
    - read_timeout_seconds argument, Tools
    - request cancellation, Request Cancellation-Request Cancellation
    - tool decorator, A Refresher on Decorators
    - using multiple servers, Using Multiple Servers, Using Multiple Servers
  - content types, Tools
  - context engineering optimizing tool list, Optimizing Your Tool List with Context Engineering-Tool Search
    - only tools matching query, Tool Search-Tool Search
    - refreshing list with every message, Tools, Assemble!
  - definition of a tool, What Is an Agent, Anyway?, Integrations
    - definition of an agent, What Is an Agent, Anyway?
    - description from MCP specification, Servers, What Are They Good For?
    - MCP server tools as actions, The MCP Server, Designing Your First Client
  - designing tools, Designing tools-Designing tools
    - cache hints, Designing tools
    - descriptions, Designing tools
    - developer security responsibilities, Designing tools
    - end-to-end actions, Designing tools
    - input and output schemas inferred, Low-Level Server API, Designing tools
    - names, Designing tools
    - number of tools exposed, Designing tools
    - output types, Designing tools
    - output types information online, Designing tools
    - tools list returned in deterministic order, Designing tools
    - user stories/agent stories, Building Servers with the Python SDK, Designing tools
  - distribution via servers, Distribution, Servers, What Are They Good For?
  - evaluations, Evaluations in the Context of MCP Servers, Evaluations in Practice
    - script for tool evaluation, Evaluations in Practice
    - script for tool evaluation online in full, Evaluations in Practice
  - function calling in ChatGPT, Agentic AI and MCP
  - lifecycle of tool use, Understanding how tools are used
  - list_tools(), Interacting with MCP Server Capabilities, Tools-Tools
    - cache hints, Designing tools
    - how tools are used, Understanding how tools are used
    - ListToolsResult, Tools
    - modifications for multiple models, Supporting Multiple Models-Supporting Multiple Models
    - modifications for multiple servers, Using Multiple Servers
    - optimizing tool list with context engineering, Optimizing Your Tool List with Context Engineering-Tool Search
  - LLM tools parameter, Tools
  - MCP Client interactions with servers, Tools-Tools
    - code online, Tools
    - discovery of tools, Tools-Tools
    - tool choice, Tools
    - tools/list_changed notifications, Tools
    - use of tools, Tools-Tools
    - use of tools in agent loop, Tools-Tools
  - MCP Inspector for visibility, Protocol Utilities and Other Developer Tools
  - MCP Tasks extension, MCP Tasks
  - notification of tool changes, Manual Primitive Notifications-Manual Primitive Notifications
  - optimizing tool list
    - context engineering, Optimizing Your Tool List with Context Engineering-Tool Search
    - sandboxed execution, Tool Search
  - prompt injection by, Security
  - search_tools(), Tool Search-Tool Search
  - security risk analysis tool, MCP Colors
  - serving tools, Serving Tools-Handling tool errors
    - code for full tool implementation, Understanding how tools are used
    - designing tools, Designing tools-Designing tools
    - handling tool errors, Handling tool errors
    - namespaces, Designing tools
    - tool decorator, Serving Tools, A Refresher on Decorators
    - tool decorator parameters, Understanding how tools are used
    - understanding how tools are used, Understanding how tools are used-Understanding how tools are used
  - tool choice
    - accuracy affected by number of tools, A Developer’s MCP Use Case, Designing tools
    - accuracy evaluation by Promptfoo, A Developer’s MCP Use Case
    - MCP Client object, Tools
    - prompt used to prioritize a tool, Designing prompts
    - REST API autogenerated servers, Building Servers with the Python SDK
  - tool decorator, Serving Tools, A Refresher on Decorators
    - passing parameters to, Understanding how tools are used
  - use_tool()
    - example of “universal connectors”, Integrations
    - MCP Client tool use, Tools-Tools
    - MCP Client tool use by agent, Tools-Tools
    - progress bar for call_tool(), Tools
- tools to help you build
  - alternative MCP frameworks, Alternative MCP Frameworks
  - Code Mode, Code Mode
  - governance, Governance-Governance
  - MCP registry, MCP Registry-MCP Registry
  - testing, Testing
  - utilities and developer tools, Protocol Utilities and Other Developer Tools-Protocol Utilities and Other Developer Tools
- Transport Layer Security (TLS), Transport-Level Security Considerations
- transports, The Model Context Protocol’s Role in Agentic AI, Two-Way Communication
  - architecture of MCP, The MCP Transport
    - requests, responses, notifications, The MCP Transport
  - choosing the right transport, The Right Transport for Your Use Case
  - connecting servers to applications, Connecting Servers to Applications via Transports-Connecting Servers to Applications via Transports, Connecting Clients and Servers: MCP Transports
    - agnostic to underlying transports used, Connecting Clients and Servers: MCP Transports
    - establishing the connection, Transports: Built-in and Custom
    - initialization, Transports: Built-in and Custom
    - JSON-RPC communication protocol, Connecting Servers to Applications via Transports, Connecting Clients and Servers: MCP Transports
  - connection lifecycle, The MCP Connection Lifecycle
    - transport contract, The Transport Contract
  - custom transports, Transports: Built-in and Custom, The Transport Contract
  - error codes from JSON-RPC, Error Response Messages
    - chart of error codes, Error Response Messages
    - error handling at each layer of MCP, Error Response Messages
    - error response example, Error Response Messages
  - messaging with JSON-RPC, The Foundation of MCP Transports: Messaging with JSON-RPC-Data Types
    - data types stored within, Data Types
    - data types stored within list online, Data Types
    - deviations from protocol, The Foundation of MCP Transports: Messaging with JSON-RPC
    - error response messages, Error Response Messages-Error Response Messages
    - notification messages, Notifications-Cancellation notifications
    - request messages, Request Messages-Request Messages
    - response messages, Response Messages-Response Messages
    - session objects passing messages, The Session Objects
    - size of messages, Data Types
  - request cancellation, Request Cancellation
  - security, Transport-Level Security Considerations
  - session objects, The Session Objects-Handling Errors and Closing the Connection
    - ClientSession and ServerSession, The Session Objects
    - flow of messages illustrated, The Session Objects
    - handling errors and closing connection, Handling Errors and Closing the Connection
    - messages passed by, The Session Objects
    - receiving messages, Receiving Messages-Receiving Messages
    - sending messages, Sending Messages
  - stdio for local connections, Two-Way Communication, Designing Your First Client, Connecting Servers to Applications via Transports, stdio-Disconnecting
    - (see also stdio)
    - building your own transports, The MCP Transport
    - client-to-server message flow, Client-to-server message flow
    - disconnecting, Disconnecting-Disconnecting
    - MCP client class, Connecting with stdio
    - newline for message framing, stdio
    - opening a connection, Opening an stdio connection-Opening an stdio connection
    - receiving messages, Receiving messages
    - sending messages, Sending messages-Sending messages
    - server-to-client message flow, Server-to-client message flow
  - Streamable HTTP, Two-Way Communication, Designing Your First Client, Connecting Servers to Applications via Transports, Streamable HTTP-Disconnecting
    - (see also Streamable HTTP)
    - about Streamable HTTP, Streamable HTTP
    - disconnecting, Disconnecting
    - MCP client class, Connecting with Streamable HTTP-Connecting with Streamable HTTP
    - opening a connection, Opening a Streamable HTTP connection-Opening a Streamable HTTP connection
    - Python SDK code modules, Streamable HTTP
    - receiving messages, Receiving messages-Receiving messages
    - remote servers, From LSP to MCP
    - security, Transport-Level Security Considerations
    - sending messages, Sending messages-From the server
    - sending messages from the client, From the client-From the client
    - sending messages from the server, From the server-From the server
  - transport contract, The Transport Contract
    - Python SDK, Transports: Built-in and Custom
    - TypeScript SDK, Transports: Built-in and Custom
  - transport layer in MCP stack, Connecting Clients and Servers: MCP Transports, Transports: Built-in and Custom
- Trivy, Layer 3: Operational controls
- troubleshooting
  - connection management best practices, Connection Management-Connection Management
  - MCP client calls to server, Error Handling and Disconnects
  - MCP Inspector, Protocol Utilities and Other Developer Tools
  - REST API wrapped with agent tools in MCP server, A Service Provider’s MCP Use Case
  - Streamable HTTP used locally, Connecting Servers to Applications via Transports
  - timeout threshold for tool calls, Tools
  - tool calling, A Developer’s MCP Use Case
- tupac project (Kellogg), Resources
  - caching resources in prompt context, Understanding how resources are used
- TypeScript SDK
  - transport and data layers of MCP, Connecting Clients and Servers: MCP Transports
  - Transport interface, Transports: Built-in and Custom
    - transport contract of Python SDK, The Transport Contract

### U

- unstable identifiers, Exposing resources
- URI validation, Supporting Roots
- URL indirection, Exposing resources
- URLs that are unstable identifiers, Exposing resources
- use cases
  - agent examples, Examples and Use Cases for Agents
  - developers, A Developer’s MCP Use Case
  - service providers, A Service Provider’s MCP Use Case
  - team leads, A Team Lead’s MCP Use Case
- user experience best practices, User Experience
- user prompts, Serving Prompts, Designing prompts
  - context and instruction portions separated, Designing prompts
  - UserMessage, Serving Prompts, Designing prompts
    - list of UserMessages returned, Designing prompts
- user stories/agent stories
  - building a server, Building Servers with the Python SDK
  - designing tools, Designing tools
- use_tool()
  - example of “universal connectors”, Integrations
  - MCP Client tool use, Tools-Tools
    - agent loop updated, Tools-Tools
    - progress bar for call_tool(), Tools
- utilities and developer tools, Protocol Utilities and Other Developer Tools-Protocol Utilities and Other Developer Tools
  - (see also tools to help you build)

### V

- version control not including .env files, Introducing the Host Application
- version of MCP in book, Preface
- visibility via MCP Inspector, Protocol Utilities and Other Developer Tools

### W

- Windsurf (see Devin Desktop)

### X

- XML tags marking prompt sections, Designing prompts
- XSS (cross-site scripting), Confused deputy

### Y

- Yang, Yingxuan, What Do Agents Enable in Generative AI?

### Z

- Ziegler, Albert, Designing prompts

# About the Author

**Kyle Stratis** is the founder and principal consultant of Stratis Data Labs, where he provides start-ups and large firms alike with his expertise in AI engineering, computer vision, data engineering, and machine learning platform engineering garnered over a decade as a software engineer. In addition to designing data architecture, building AI platforms and agents, and migrating analytics workflows to the cloud for his clients, he writes about Python, LLMs, and personal knowledge management at *https://kylestratis.com*.

# Colophon

The animal on the cover of *AI Agents with MCP* is a cacomistle (*Bassariscus*), a relative of the raccoon also known as a ringtail. The name means “half-cat” or “half-puma” in Nahuatl, a native Mexican language. The cacomistle has six subspecies, which all inhabit tropical and subtropical forests of Central America and southwestern North America.

Cacomistles have large eyes framed with white fur, long black-and-white ringed tails, and grayish brown bodies. Including the tail, they measure 24–40 inches long and weigh about 2–3 pounds. They are solitary nocturnal omnivores, hunting a variety of small animals such as frogs and birds and forage for fruit and other vegetation.

The population of cacomistles has been rated as “least concern” by the IUCN, but their habitat is vulnerable to deforestation. Many of the animals on O’Reilly covers are endangered; all of them are important to the world.

The cover illustration is by José Marzan Jr., based on an antique line engraving from Lydekker’s *Royal Natural History*. The series design is by Edie Freedman, Ellie Volckhausen, and Karen Montgomery. The cover fonts are Gilroy Semibold and Guardian Sans. The text font is Adobe Minion Pro; the heading font is Adobe Myriad Condensed; and the code font is Dalton Maag’s Ubuntu Mono.
