![](images/page_0_image_0.jpg)

## Skills for AI Agents

Building Context with Dynamic Skills for Agentic Systems

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

## Lucas Soares

![](images/page_1_image_4.jpg)

**Skills for AI Agents** by Lucas Soares Copyright © 2027 LUCAS NICOLOSI, UNIPESSOAL LDA. All rights reserved.

Published by O’Reilly Media, Inc., 141 Stony Circle, Suite 195, Santa Rosa, CA 95401. O’Reilly books may be purchased for educational, business, or sales promotional use. Online editions are also available for most titles ([https://oreilly.com](https://oreilly.com/)). For more information, contact our corporate/institutional sales department: 800-998-9938 or

corporate@oreilly.com.

Acquisitions Editor: Nicole Butterfield Development Editor: Rita Fernando Production Editor: Ashley Stussy Cover Designer: Susan Brown Cover Illustrator: Monica Kamsvaag Interior Designer: David Futato Interior Illustrator: Kate Dullea April 2027: First Edition

**Revision History for the Early Release**

2026-06-02: First Release See [https://oreilly.com/catalog/errata.csp?isbn=9798341673991](https://oreilly.com/catalog/errata.csp?isbn=9798341673991) for release details.

The O’Reilly logo is a registered trademark of O’Reilly Media, Inc. Skills for AI Agents, the cover image, and related trade dress are trademarks of O’Reilly Media, Inc.

The views expressed in this work are those of the author and do not represent the publisher’s views. While the publisher and the author have used good faith efforts to ensure that the information and instructions contained in this work are accurate, the publisher and the author disclaim all responsibility for errors or omissions, including without limitation responsibility for damages resulting from the use of or reliance on this work. Use of the information and instructions contained in this work is at your own risk. If any code samples or other technology this work contains or describes is subject to open source licenses or the intellectual property rights of others, it is your responsibility to ensure that your use thereof complies with such licenses and/or rights.

979-8-341-67395-3

[LSI]

## Brief Table of Contents (Not Yet

**Final)**

Part 1: Foundations (unavailable)

Chapter 1: The Closed Gap (available) Chapter 2: Skills: Designing for the Context Window (available)

Chapter 3: Building Skills (unavailable) Chapter 4: Composition and Advanced Patterns (unavailable) Part 2: Applications (unavailable) Chapter 5: General Business Skills (unavailable) Chapter 6: Domain Specific Skills (unavailable) Chapter 7: Skills in the Wild (unavailable) Appendix A: SKILL.md Reference and Schema (unavailable) Appendix B: Skill Templates (Starter, Domain, Workflow, Integration)

(unavailable) Appendix C: Troubleshooting Guide (unavailable)

## Chapter 1. The Closed Gap

## A NOTE FOR EARLY RELEASE READERS

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

This will be the 1st chapter of the final book. Please note that the GitHub repo will be made active later on.

If you’d like to be actively involved in reviewing and commenting on this draft, please reach out to the editor at rfernando@oreilly.com.

The gap between knowing how to do something and getting it done has been the central bottleneck of human productivity for centuries, and it just closed (sort of).<sup>1</sup> Let me explain.

When I started teaching at O’Reilly, updating one of my live courses looked like this: a producer would email me asking for refreshed materials. I’d pull up my notes from the last run of the course. I’d open the post-course feedback sheet — students flagging what worked, what didn’t, what to fix. I’d turn all of that into a task list: update these notebooks, re-render those slides, swap out this asset, rewrite that exercise. Then I’d spend the next week actually doing it — editing files, testing code, re-rendering slides, testing again. Four or five hours a day, five days in a row. Call it twentyfive hours of work.

Today, the same job takes between twenty and forty minutes. The email still arrives. I still open the notes and the feedback sheet. But now I point Claude Code (AI agent tool that runs inside my computer) at them, type one sentence asking it to update the course, and go do something else. Grab a cup of coffee. Check my emails. When I come back, the refreshed course artifacts are waiting for me to review.

What changed? My student ratings haven’t dropped (my average rate has been above 9.5 out of 10 for 3 years), so the quality of my work hasn’t changed.

What changed isn’t that AI got smart enough to teach my course for me. What changed is that the update work stopped being mine to do. What changed is that I wrote down how I prepare and teach my courses — in much more detail than the paragraphs above, but not fundamentally different in kind — and I saved it in a file. The file name?

SKILL.md The agent reads it and does what it says. That’s it. That’s the whole trick. This chapter is about why that trick wouldn’t have worked ten years ago, or five, or even two — and why a folder with a markdown file (type of text file) in it has become, almost accidentally, the most consequential new format for human expertise in a generation.

To understand that, we need to look at two histories that spent the last halfcentury running on parallel tracks: the long human project of writing down what we know, and the long engineering project of teaching machines to read.

# The Oldest Problem: Expertise Doesn’t

## Transfer

For most of recorded history, if you wanted someone to do a job the way you did it, you had to stand next to them and show them. A blacksmith’s apprentice learned by watching the smith, then by holding the tongs, then by ruining his first attempts at a horseshoe. A scribe learned by copying. A midwife learned by attending births. The knowledge lived in the body of the person who had it, and the only way to move it was to stand close enough for it to rub off.

This was slow. It scaled badly. And it meant that when the expert died, a lot of what they knew died with them.

So we invented ways to write expertise down. The apprenticeship became the manual. The manual became the textbook. The textbook became the operating procedure, the field guide, the runbook, the internal wiki, the Notion page, the Confluence space, the README.md at the root of every repository on GitHub.

![](images/page_7_image_2.jpg)

Figure 1-1. Title placeholder

Each format was an attempt to do the same thing: take the knowledge out of a person’s head and put it somewhere it could be reused, shared, versioned, and handed to someone new without requiring the original expert to be in the room.

None of it worked perfectly as far as this intention goes.

The manual always sat a little above or below the real work. Either it was too general to tell you what to do in the specific situation in front of you, or it was so specific that it became obsolete the moment anything changed. The wiki went stale the week after it was written. The runbook assumed you already knew the things it didn’t say. The onboarding doc described the process that used to exist. Every organization on earth has a folder somewhere full of documents that no one reads because no one trusts them, and the institutional knowledge that actually matters still lives in three people’s Slack messages and a senior engineer’s memory.

The reason none of these formats ever fully solved the problem is that they all share a quiet assumption, one so deeply baked in that for five thousand years, nobody thought to name it.

The reader is human. A manual describes how to do the work. It does not do the work. It waits on a shelf or a server or a shared drive, until a person walks up, reads it, interprets it, fills in the gaps, applies judgment, makes choices the document didn’t anticipate, and actually executes. The document is a specification for a process. The human is the processor. Without the human, the document is inert, just a collection of marks on a page describing a thing that isn’t happening.

Every format we’ve invented to package human expertise — apprenticeships, books, standard operating procedures (SOPs), wikis, software documentation — has been a different way of describing work to a human who will then do it.

That assumption just became optional.

For the first time, the thing on the other end of the document can actually execute what the document says. Not interpret, summarize, or explain it — execute it. The manual is no longer waiting for a person to walk up and read it. It’s being read, right now, by something that can act on what it reads. The shelf isn’t a shelf anymore. It’s a queue.

And that changes what it means to write something down.

## The Parallel Track: Teaching Machines to Understand Us

While writing manuals for other humans, we were also teaching machines to read.

Not read the way a person reads — not yet. But each generation of programmers figured out how to write instructions that looked a little less like what a machine wanted and a little more like what a human would naturally say. The history of computing, viewed from a certain angle (suspiciously nudged here to help me make this point), is a history of instructions getting more human. Every layer of abstraction we’ve piled on top of the raw silicon has pulled the language of programming one step closer to ordinary thought.

In the 1950s, to tell a computer what to do, you wrote in machine code — long strings of ones and zeros, or the slightly more tolerable hexadecimal shorthand that mapped directly onto the chip’s instruction set. A line of the program might look like 10110000 01100001. You weren’t describing a task. You were flipping physical switches inside a box, in a language designed entirely around what the hardware could digest. If you made a typo, the machine didn’t misunderstand you, it did exactly what you told it to, which is almost always worse.

By the late 1950s, assembly language arrived as the first real act of translation. Instead of 10110000 01100001, you could write MOV AL, 61h — “move the value 0x61 into register AL”

Still cryptic, still one instruction per line, still deeply aware of the machine underneath. But for the first time, **the instruction had a verb**. A word you could read out loud. Programming stopped being the arrangement of switches and became, just barely, the writing of sentences. The sentences were in a language only a few thousand people on earth could speak, but they were sentences.

Then came the high-level programming languages like FORTRAN in 1957 for scientific computing, COBOL in 1959 for business systems, ALGOL around the same period quietly seeding the syntax that nearly every modern language would inherit, BASIC in 1964 putting programming within reach of students and hobbyists, C in 1972 as the bedrock that operating systems and almost everything beneath them would be written in, and then the wave that defined modern software: C++ in 1985, Python in 1991, Java and JavaScript both in 1995.

For example, a piece of code like print("hello") (which prints the word ‘hello’) doesn’t tell the CPU anything directly. It tells a compiler or interpreter what you meant, and that other program handles the translation down to the bare metal.

A non-programmer reading if age > 18: print("adult") can roughly guess what’s happening. The instructions had stopped being written for the machine. They were being written for another human who happened to also be a programmer, with the machine quietly listening in. APIs (application programming interfaces) took the next step. By the 2000s and 2010s, you rarely wrote software from scratch — you wrote glue between services that other people had already built. POST /users {"name": "Ana", "role": "engineer"} isn’t code the way machine code is code. It’s a request, phrased almost like a note you’d leave on someone’s desk. You’re not telling a CPU what to do. You’re telling another system what you want, and trusting it to figure out how. The instructions had become declarative, closer to stating intent than dictating procedure.

Look at what happened across those four eras. The instructions went from unreadable to readable to roughly understandable to something a non-programmer could squint at and mostly follow. Every generation, the language of programming moved one step away from the machine and one step toward the human.

And every generation, the pool of people who could write working instructions for computers expanded — from a few hundred specialists in the 1950s, to millions of professional programmers by the 2000s, to anyone with a laptop and an afternoon by the 2010s.

But there was still a wall. Even the most human-friendly API call isn’t something you’d ever actually say to another person. No one has ever turned to a colleague and requested POST /users {"name": "Ana", "role": "engineer"} and if they did, you’d know they’ve been sitting at their computer too long, and they need a break.

The instructions were getting more human, but they hadn’t arrived at human, at least not yet.

The final gap between structured code and ordinary language stayed stubbornly in place.

Meanwhile, over on the other track, humans kept writing manuals for other humans. SOPs, wikis, playbooks, onboarding docs, the whole library of expertise we talked about in the last section.

Two formats of written instruction, developing in parallel for half a century. One kind of document, written for machines, that slowly got more human. Another kind of document, written for humans, that had always been human from the start. Two tracks, running alongside each other, never quite touching.

They were about to.

## The Collision: Prompting

On November 30, 2022, the two tracks finally converged (again, sort of). OpenAI released ChatGPT, and for the first time, anyone with an internet connection could write an open-ended instruction in ordinary English — across essentially any domain — and get back something useful without needing to endless scroll through links and webpages. The instruction didn’t have to look like MOV AL, 61h or POST /users or even print("hello"). It could look like “explain the 2008 financial crisis to me like I’m a smart twelve-year-old,” and a response would appear, and it would be, against all odds, pretty good.

The separate tracks of machine code and ordinary language had finally converged, closing a 70-year gap, at least in a narrow sense. The instructions written for machines and the instructions written for humans collapsed into the same format: plain language, stuff you could say to a coworker without them batting an eye.

ChatGPT reached a million users in five days<sup>2</sup>. A hundred million in two months<sup>3</sup>. Google’s global search traffic dropped nearly 8%<sup>4</sup> over the following year as people started asking machines the kinds of questions they used to type into a search bar. The thing you typed into a computer, and the thing the computer could understand and answer directly were suddenly the same thing.

And almost immediately, people discovered that how you typed it mattered.

## Prompting Becomes a Discipline

If you asked (or “prompted”) ChatGPT to “summarize this article,” you got a summary of the given article. It’s fine, nothing special. If you asked it to “act as a senior magazine editor, read the following article and write a three-sentence summary that captures the thesis, the strongest evidence, and the author’s conclusion. Be direct. Don’t hedge,” you got something noticeably better. Same model. Same article. Dramatically different output. The only variable was the framing of the request.

This idea that you could get better outputs from these models by pragmatically crafting better prompts was new. And it spawned a somewhat sketchy discipline — prompt engineering — that dominated the next two years of AI discourse. A cottage industry of techniques emerged all aimed at coming up with a systematic hack to improve the prompt for the AI to get dramatically better responses. A few select techniques: [Few-Shot Learning (Brown et al., 2020)](https://arxiv.org/abs/2005.14165) gives the model examples before asking for your thing. [Chain-of-Thought Prompting (Wei et al., 2022)](https://arxiv.org/abs/2201.11903) tells the model to think step by step. [Self-consistency (Wang et al., 2022)](https://arxiv.org/abs/2203.11171) [samples multiple answers and takes the majority vote. Tree of Thoughts (Yao et al., 2023),](https://arxiv.org/abs/2305.10601) ReAct (Yao et al., 2022)[,](https://arxiv.org/abs/2305.10601) Reflexion[, and](https://arxiv.org/abs/2305.10601) Self-Refine are all clever hacks for squeezing more reliability out of a system that was brilliant but slippery.

Most of those techniques will feel dated by the time you read this, and that’s fine. What mattered wasn’t any specific trick. What mattered is what the whole discipline quietly established — three things that everything else in this book rests on.

## First: The quality of the output is directly correlated with the quality of the input.

**Before prompting became a practice, there was a prevailing assumption that a language model was a kind of oracle — either it could do the thing or it couldn’t. Prompt engineering revealed that the same model, with the same underlying capabilities, could produce wildly different outputs depending on how you framed the request and what you placed inside of it (the context). The quality of the output was a design problem on the input side.**

## Second: These models could follow instructions.

**Not only could you get good responses, but you could also get these models to follow specific instructions like “Summarize this content, then identify the key points, then list them as bullet points”.**

## Third: Improving the quality of an AI system became something a non-engineer could do.

**Before prompting, making an AI model work better for your use case meant training a new one — a process that required specialized hardware, large datasets, and the kind of knowledge you get from a PhD, not a weekend. Prompting**

## turned performance improvement into something you could do at your desk in ten minutes. Write a prompt. Read the output. Notice what’s wrong. Rewrite the prompt. Try again. The feedback loop was crude but accessible. For the first time, the person with domain expertise — the lawyer, the analyst, the PM, the teacher — could improve the AI system without going through an engineer and produce equally powerful workflow automations.

A lot of people realized early that prompting was a skill not a trick. Practitioners discovered that structured, deliberate prompting dramatically [improved output quality, one of the most prominent at the time was Riley Goodside who became famous for tweeting about his experiments with v](https://x.com/goodside)ery structured and deliberate prompts that would automate all sorts of programming work.

A useful way to frame prompt engineering is as a search or navigation process over a space of possibilities. AI Engineer Charles Frye captures this more evocatively in a [well-known lecture](https://fullstackdeeplearning.com/llm-bootcamp/spring-2023/prompt-engineering/), describing a “prompt as a portal.”<sup>5</sup> François Chollet offers a similar definition: “Prompt engineering is the process of searching through program space to find the program that empirically seems to perform best on your target task.”<sup>6</sup>

## The Ceiling

Although prompt engineering transformed the way we interact with AI, it still has a clear ceiling.

No matter how carefully you wrote the prompt, you were still asking the model to describe work, not to do it. You could prompt a model to explain how to process a customer return, draft the apology email, and outline the refund policy. You could not prompt it to actually issue the refund. You could prompt it to describe the SQL query that would pull your Q3 revenue. You could not prompt it to run the query. The model could walk you to the edge of the task with extraordinary eloquence and then stop

because the task required reaching into a system the model had no way of touching.

This is the gap between intelligence and agency. Between knowing and doing. Prompting, for all its sophistication, could never be the mechanism through which we close this gap, because it operates entirely inside the model’s text-generation loop. There was no mechanism for the model to click a button, hit an API, run a script, or send a file. The model was a brain in a jar: Extraordinarily capable inside the jar and yet completely sealed off from everything outside it.

However, the gap between knowing how to do something did get narrower. For the first time in history, a machine could describe almost any task in fluent human language. But describing the task and performing it are not the same thing, and the distance between them — the last mile that has always separated expertise from execution — was still there. To close it, the model would need hands.

## Closing the Gap, Part One: Tool Calling

So, a large language model (or LLM for short) by itself can’t check your calendar, nor query your database or even send a message. All it can do is produce more text. That’s fine if you just want a bad poem about the meaninglessness of life, but not so good if you want to get stuff done. To go beyond this flatland of text-in, text-out, we needed a bridge, something that could take this ability to produce appropriate responses and translate it into real-world action. That bridge arrived in February 2023, not even three months after the release of ChatGPT.

## The Paper That Changed Everything

In February 2023, researchers from Meta AI and Universitat Pompeu Fabra published a paper called “Toolformer: Language Models Can Teach Themselves to Use Tools.”<sup>7</sup> The core finding was striking: you could show a language model a handful of examples of text indicating how to use an external system (e.g: wikipedia, translation..), and the model would learn to produce similar requests on its own whenever it needed help from an outside tool.

What Toolformer demonstrated was that these models, despite having no understanding of what a “tool” actually is, could learn a pattern: when I encounter a problem I can’t solve with text alone (like a math problem, or a question about today’s date, or a fact I’m not sure about), I should produce a specially formatted sentence that signals “go ask an external system for help.”

This simple idea planted the seed for what came next.

## From Research to Product: OpenAI’s Function Calling

On June 13, 2023, OpenAI took this idea — where models could now produce text that would be converted into action (running a specific program) — and developed something called: “function calling”. They released updated versions of GPT-4 and GPT-3.5 Turbo, specifically

trained<sup>8</sup> to recognize situations where a function<sup>9</sup> should be used and then to produce clean organized text outputs that could be used to trigger that function through traditional code.

This capability became known as function calling, and later rebranded into tool calling: you describe available tools as JSON schemas10 (essentially a standardized way of saying “this tool is called X, it takes these inputs, and here’s what each input means”), the model then generates a structured request (meaning: “call this function with these arguments”), your code executes it, and the result feeds back into the model. Simple mechanism with a profound implication: the brain in a jar got its first connection to the outside world.

## FUNCTION CALLING VS TOOL CALLING

If you follow the AI space, you’ll notice that people use “function calling” and “tool calling” interchangeably. There’s a reason for that:

the concept was rebranded. OpenAI’s original June 2023 API used a parameter called “functions” to describe the capabilities you gave the model. By December 2023, they deprecated that parameter and replaced it with a new one called “tools.”

The name change wasn’t cosmetic. “Function” implies a narrow, codecentric capability — you’re calling a programming function. “Tool” is a broader, more accurate metaphor. A tool can be a web search, a code interpreter, a file reader, a database connection, or yes, a function. The shift in language reflected a shift in ambition: models weren’t just calling functions anymore; they were using tools, the way a craftsperson reaches for different instruments depending on what the job requires. Other providers — Anthropic<sup>11</sup>, Google, open-source projects — adopted “tool calling” as the standard term, and that’s what most of the industry uses today.

## Tool calling example

To make tool calling concrete, imagine you’re building a simple travel assistant. You want the AI to be able to check the weather in a destination city when someone asks. Here’s what happens, step by step, also shown in Figure 1-1:

## Step 1: You describe the tool to the model.

**Before the model even sees the user’s question, you give it a description of what tools are available. Think of this like handing someone a menu of capabilities. You’re saying:**

**“Here’s what you can do beyond just talking.” For our travel assistant, you’d describe a tool called “get\_weather” and explain that it takes a city name as input and returns the current weather conditions. This description is written as a JSON schema. The key idea is that you’re writing a menu item with a name and a description of what it needs.**

## Step 2: The user asks a question.

**A user types: “I’m thinking about visiting Lisbon next week. What’s the weather like?”**

## Step 3: The model decides to use a tool.

**Instead of guessing at Lisbon’s weather (which it can’t know, since its training data has a cutoff date), the model recognizes that this is a situation where the “get\_weather” tool would be helpful. So instead of producing a normal text response, it produces a with structured request: call get\_weather with the argument city = “Lisbon”.**

**Here’s the critical part: the model does not actually check the weather. It has no ability to connect to the internet or run code. All it does is produce a structured piece of text that says “I think this tool should be called with these inputs.” It declares intent. It’s like a doctor writing a prescription — the** **doctor doesn’t compound the medication, they write down what should be done, and the pharmacist fulfills it.**

## Step 4: Your code executes the function.

**Your application — the code you’ve written around the model — sees this structured request, calls the actual weather API, and gets back: “Lisbon, 22°C, partly cloudy, 15% chance of rain.”**

## Step 5: The result goes back to the model.

**Your code feeds the weather data back into the model’s context. Now the model has real, current information to work with. It responds to the user: “Lisbon looks great next week — 22°C and mostly sunny with just a small chance of rain. You might want to pack a light layer for evenings.”**

![](images/page_19_image_5.jpg)

Figure 1-2. Five-step tool calling loop

This five-step loop — describe the tools, receive a question, model requests a tool, code executes it, result feeds back — is the beating heart of function calling. It’s the mechanism that finally connected the brain in the jar to the outside world.

## Why Tool Calling Changed Everything

Tool calling was a seismic shift because it turned the model into the decision-maker at the center of your application’s workflow. Previously, in traditional software, every path has always been deterministic: a human programmer decides, in advance, every possible path the application could take. If the user clicks this, do that. If this condition is met, run this code. Every decision was hardwired.

Tool calling introduced a fundamentally different kind of software — one where a non-deterministic system (the model, which reasons and improvises) sits at the center, and deterministic systems (your code, your APIs, your databases) serve as its hands and feet.

With tool calling, the model acts as a non-deterministic co-pilot, interpreting intent and improvising a path. It doesn’t grab the steering wheel —your code still provides the reliable infrastructure—but it decides which “tools” to reach for based on the situation.

This creates a new contract in software: deterministic systems (your APIs and databases) serve as the hands and feet while the model provides the judgment and interpretation. This bridge between describing a task and executing it is the foundation of this book.

## A RELATED UNLOCK: STRUCTURED OUTPUTS

Alongside function calling, another capability matured that’s worth mentioning: structured outputs. Before this, getting a model to return data in a predictable format was a constant battle. You’d ask it to produce a JSON object and sometimes it would wrap it in markdown formatting, or add a conversational preamble, or subtly change the field names.

Structured outputs solved this by allowing you to tell the model: “Your response must conform to this exact schema.” Instead of hoping the model would format things correctly, you could guarantee it. Ask a model to analyze a customer review, and instead of getting a paragraph of text, you’d get back a clean, predictable data structure: sentiment = “positive,” key\_topics = [“shipping speed”, “packaging”], recommendation = “yes.” Every time, in the same format, ready to be consumed by the rest of your application without any parsing guesswork.

Where tool calling lets models take actions through tools, structured outputs let models produce data that other software could reliably consume. Both capabilities share the same underlying insight: models are most powerful when their output can be directly used by other systems, not just read by humans.

## New Capability, New Problems

For all its power, tool calling introduced a new class of headaches. The model doesn’t always pick the right tool, and it doesn’t always use the tool correctly. These failures were often subtle and hard to debug. Consider a concrete example. Say you’ve built a customer support agent with two tools: “lookup\_order” (which takes an order number and returns its status) and “search\_products” (which takes a product name and returns matching items). A customer writes: “Where’s my order for the blue

sneakers?” The model might call search\_products with the argument “blue sneakers” — the wrong tool entirely. The customer wanted to track a shipment, not browse the catalog. Or the model might call lookup\_order but hallucinate an order number that wasn’t in the customer’s message, because the pattern “lookup\_order needs an order number” is strong enough that the model invents one to satisfy it.

These problems sent engineers back to prompt engineering, but now with a twist: instead of crafting prompts to get better text output, they were crafting tool descriptions to get better tool selection.

How do you describe a tool clearly enough that the model picks it at the right time and uses it with the right inputs? What do you call it? How do you explain when it should and shouldn’t be used? A whole new design discipline emerged around writing tool descriptions that were unambiguous enough for a statistical text predictor to use reliably.

This was progress, but it also highlighted a pattern we’d seen before: the gap between what you want the AI to do and what it actually does wasn’t necessarily disappearing. It was just moving. With prompting, the gap was in the instructions. With tool calling, the gap was in the tool descriptions and in the logic of when to use which tool for what and how to use it. The core problem of getting a machine to reliably understand human intent just relocated to a different layer of the system.

## Closing the Gap, Part Two: Agents

Tool calling gave the model hands. But hands alone don’t pursue goals - they execute single actions. To get from “execute one tool call” to “do this whole job for me,” you need a system that can chain actions together, observe what happens, and decide what to do next, all without a human deciding the next step.

That system is an agent.

## ReAct: Reason + Action

In late 2022, researchers formalized an important pattern in a paper called “ReAct: Synergizing Reasoning and Acting in Language Models”. The idea was simple. Instead of forcing the model to either think or act (which means to use a tool), you let it interleave both. The model produces a thought, which is just text that declares an ‘action’, the action gets executed (meaning a tool is used with a rudimentary version of tool calling), the result feeds back in, and the loop continues until the model says it’s done. Ask the model a question it can’t answer from its training data like “Aside from the Apple Remote, what other device can control the program the Apple Remote was originally designed to interact with?” and you’ll see a trajectory like this:

**Thought 1**: I need to search Apple Remote and find what program it was designed to control.

**Act 1**: Search[Apple Remote]

**Obs 1**: ...originally designed to control the Front Row media center program...

**Thought 2**: Now I need to find what else can control Front Row. **Act 2:** Search Front Row (software)

**Obs 2**: ...controlled by an Apple Remote or the keyboard function keys. **Act 3**: Finish[keyboard function keys]

You get the picture. The model produces text in a structured pattern; when an action is required, the surrounding code (or the harness) parses that text, executes the tool indicated (like “Search(...)”), and injects the results back into the context. Strip away the formatting and what you have is something

deceptively small: **an LLM with tools in a loop**.

## The Agent Loop

Beyond all the hype you may find online, this is what an agent actually is: an LLM connected to some tools, running in a loop, doing one thing and then deciding what to do next.

That’s it. That’s the whole thing.

It feels small until you sit with what it changes. With prompt engineering, you got a single response. With tool calling, you got a single action. With an agent, you got a system that could chain together: search → read → synthetize → write/plan → code → test → debug →iterate, all without a human deciding the next step. At this point, LLMs weren’t just answering questions and rather pursuing goals.

The most effective agents in production behave like routers. They receive an intent, classify it, and dispatch the work to specialized tools: a web search module, a code executor, a memory lookup, a database writer. The insight is not to count on the model to know everything, but instead to rely on it for knowing which tool to use for which problem and when to use it.

![](images/page_25_image_0.jpg)

Figure 1-3. The Agent Loop

## The Agent Loop Exposes Another Gap

Let’s take a step back and look at what we just walked through. Each layer in this story solved the previous layer’s problem and immediately exposed the next one.

Prompting solved (sort of) the interface problem. You could finally talk to a machine in ordinary language and get something useful back. But it exposed the action problem: the model could describe any task in fluent English, and then it would just sit there. Tool calling solved the action problem. The model got hands. It could send the email, run the query, hit the API, write to the file. But it exposed a judgment problem: giving the model tools didn’t tell it which tool to pick, when to pick it, or how to use it well. The gap between intent and execution had moved (again) up a level, into the choosing.

Agents solved the judgment problem, more or less. Wrap the model in a loop, give it the ability to think, observe, and try again, and it gets surprisingly good at picking the right tool for the moment. But that, in turn, exposed the next gap - the one we’re going to spend the rest of this book on. That new gap was expertise. That’s where agent skills come in.

# Why a Folder with a Markdown File Is the

## Answer (for now)

We can all agree that the more domain knowledge you bring to a task, the better your outputs within the domain of that task. The same is true for agents.

Take a concrete case from product management.

Ask a generic agent to “write a product requirements document (or PRD for short)<sup>12</sup> for a new onboarding flow.” You will get something that reads like a PRD for any new onboarding flow. Reasonable problem statement. Plausible user stories. The kind of doc a contractor might produce on their first week, before they knew anything about your product — which segment of users actually churns at onboarding, which experiments you ran last quarter and what they told you, which engineer will roll their eyes if “success metrics” don’t have a numerator and denominator, which framework your VP of Product wants the problem framed in, what you tried in 2024 that didn’t work and why nobody wants to hear about it again. The agent is fluent. It is not informed. The output is competent and forgettable, which in a PRD review is roughly the same as wrong.

Now hand the agent a folder. In it: three of your most recent PRDs, a onepage guide your VP of Product wrote about how the team frames problems, a short list of the experiments your team has run in this part of the product and what each one taught you, your team’s definition of “good” success metrics with two examples and one cautionary tale, and a script that pulls last quarter’s funnel numbers from [PostHog](https://posthog.com/).

Now you get a PRD that reads like your team’s PRD. The judgment that took the senior PM on your team maybe 4 years to develop is sitting in the folder, and the agent is using it.

**That folder is a skill**. And **the difference between the first output and the second is what this whole book is about.**

The bottleneck isn’t intelligence anymore. The bottleneck is that intelligence without context-specific expertise produces work that’s competent but forgettable. A capable generalist with no idea how things are done around here.

## The Story So Far

The story so far has been one of relocation. Each layer in this chapter pushed the gap between human intent and machine execution one step further up the stack.

Prompting moved the gap from the model’s capabilities to its interface. The bottleneck was the inability to act.

Tool calling moved the gap from the interface to the actions. The bottleneck became which tool to pick, how to use it, and how to use it multiple times effectively.

Agents moved the gap from the actions to the choices. The bottleneck became expertise — what does good look like in your specific context. We’ve arrived at the last gap on this particular ladder: the one between a general-purpose agent and a useful one. Between intelligence and expertise. The thing we’ve been asking — how do we transfer expertise to an agent? — has the same answer it has had for humans, all along.

Write it down.

## A Folder with Markdown Instructions is All You Need

To transfer expertise, you write it down in a markdown file and put it into a folder. That’s it. The thing humans have been doing for five thousand years to move expertise from one head to another — composing instructions in plain language and putting them somewhere a reader can find them — is the same thing that works for agents. The format hasn’t changed. The intended reader changed.

A SKILL.md is a manual. Structurally, it is the same kind of document a senior PM hands a junior hire on their first day (written as markdown text instead of pdf), the same kind of document a cook tapes to their kitchen wall, the same kind of document a sysadmin writes when they’re tired of being paged at 3am. There’s nothing technically novel about it. You could draft a perfectly good skill in a notebook with a pencil.

The novelty is in who, or what, is reading it.

This is why I keep saying the answer looks comically simple. Because it is. We didn’t need to invent a new format for expertise. We had the format. Markdown, which is just a plain text file with some special features.<sup>13</sup> A text file written in plain language, saved inside a folder, optionally accompanying maybe a script or two (which work as the tools we’ve talked about) and some reference files. That’s it.

Every format we tried before — the wiki, the runbook, the onboarding doc — was already trying to be a skill. They just couldn’t be, because the only available reader was a human who would inevitably get distracted, forget step four, do step seven from memory, and ship the work an hour late. Now there’s a reader that doesn’t get distracted, doesn’t skip steps, and doesn’t half-remember. And the format that always made sense: “here’s how we do this around here”, finally has somewhere useful to land.

## Two Honest Hedges

I’ve been hedging the word “closed” since the first sentence of this chapter, on the one hand regarding the gap between knowledge and execution, and on the other, where skills stand in this saga of instructing machines to perform our intended actions. Let’s make those hedges explicit before we move on.

The first hedge: the gap between knowing and doing has gotten dramatically narrower. It has not vanished. There are still tasks that an agent with a perfectly good skill will get wrong. There are still domains where the judgment can’t be written down at all, or shouldn’t be. There are still cases where a human needs to be in the loop, where the work matters too much to delegate, where the stakes are too high or the situation too novel. Skills don’t make any of that go away. What they do is collapse the distance between “I know how to do this” and “I am doing this” in a startling number of cases that used to require a person.

The second hedge: skills are the current endpoint of this arc, not the final one. Every layer in the story we just told got replaced or absorbed by the next one. Machine code didn’t disappear when assembly arrived; it just retreated to the places it was still needed. Prompting didn’t disappear when tool calling arrived; it became part of how we connect tools to agents. Skills will not be the last word either. Something will come after them — a richer format, a more dynamic one, something we haven’t named yet. That’s fine. The point of this book isn’t that skills are forever. The point is that right now, in the moment we’re in, a folder with a markdown file is the most consequential format for transferring and automating human expertise in a generation. Worth understanding and getting good at. The rest of the book is about that.

## Conclusion

The argument of this chapter converges on a single, almost embarrassingly modest object (I’m not saying comically simple anymore): a folder with a markdown file in it. Modesty is the point. Skills feel inevitable only after you accept three things in sequence: code and language met to form a universal interface for the digital world in the form of agents with skills (for the moment); general capability is not the same as expertise because knowing how to do work the way you or your organization does is a different category of knowledge; and finally that context is a finite resource whose quality directly governs the quality of every decision an agent makes inside its loop.

Easy constraint rules out a different kind of solution. Universal capability rules out bespoke frameworks. The expertise gap rules out trusting the model’s defaults. Finite context rules out loading everything into the system prompt. What survives the elimination is something quite specific: expertise packaged as small, modular artifacts that live on disk and load into context only when relevant. Written out, that description is just a description of files in a folder.

The simplicity is load-bearing rather than naive. Every previous attempt to package expertise — manuals, wikis, runbooks, SOPs — was already trying to be a skill, and failed for the same reason: the reader was always a human who would skim, forget step four, or interpret around the gaps. What really changed wasn’t the form factor but the reader. Once the consumer of a markdown file became something that could actually execute on what it read, the documents we’d been refining for decades became the most powerful way to move expertise into a machine (again, for now). Skills aren’t necessarily a new technology, and rather the moment an old one finally found its second audience.

In Chapter 2, we’ll look at what a skill actually is — its anatomy, the ideas it rests on (context engineering, progressive disclosure, the boundary between what you specify and what you trust the agent to figure out), and why its simplicity works.

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">1 I’ll explain the caveats in the “Two Honest Hedges” section later in this chapter. 2 [https://x.com/gdb/status/1599683104142430208](https://x.com/gdb/status/1599683104142430208)</span></small>

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">3 [Krystal Hu, “ChatGPT Sets Record for Fastest-Growing User Base – Analyst Note,” Reuters, February 1, 2023,](https://www.reuters.com/technology/chatgpt-sets-record-fastest-growing-user-base-analyst-note-2023-02-01/)</span></small>

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">4 [https://www.semrush.com/blog/google-search-statistics/](https://www.semrush.com/blog/google-search-statistics/)</span></small>

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">5 [https://fullstackdeeplearning.com/llm-bootcamp/spring-2023/prompt-engineering/](https://fullstackdeeplearning.com/llm-bootcamp/spring-2023/prompt-engineering/)</span></small>

## 6 [https://fchollet.substack.com/p/how-i-think-about-llm-prompt-engineering](https://fchollet.substack.com/p/how-i-think-about-llm-prompt-engineering)

## 7 [https://arxiv.org/abs/2302.04761](https://arxiv.org/abs/2302.04761)

8 through a process called instruction tuning, where the model is given thousands of examples of the desired behavior until it internalizes the pattern 9 The term “function” here just means: a named action with defined inputs. “Get the current weather” is a function. “Send an email” is a function. “Look up a stock price” is a function.

Any discrete capability you want to make available to the model gets described as a function.

## 10 [https://json-schema.org/learn](https://json-schema.org/learn)

## 11 Company behind the model Claude and the creators of Skills.

12 Product Requirements Document: short document a product manager writes before a feature gets built — defining the problem being solved, the users affected, the proposed solution, and the success metrics that will tell the team whether it worked.

## 13 [https://www.markdownguide.org/getting-started/](https://www.markdownguide.org/getting-started/)

## Chapter 2. Skills: Designing for the Context Window

## A NOTE FOR EARLY RELEASE READERS

With Early Release ebooks, you get books in their earliest form—the author’s raw and unedited content as they write—so you can take advantage of these technologies long before the official release of these titles.

This will be the 2nd chapter of the final book. Please note that the GitHub repo will be made active later on.

If you’d like to be actively involved in reviewing and commenting on this draft, please reach out to the editor at rfernando@oreilly.com.

The reason skills work is not that the [SKILL.md](http://skill.md/) file is made of magic, but because it’s the first agent-native form factor designed from the ground up to operate within the constraints of an agent.

In this chapter, I’ll walk you through the anatomy of a skill, starting with the all-important SKILL.md file — the instructional heart of a skill. From there, you’ll examine the core constraint of the context window and how progressive disclosure allows you to scale expertise without flooding the agent with unnecessary details. Beyond the primary instructions, you’ll look at optional scaffolding, exploring how expertise is further packaged into specialized subfolders. Finally, you’ll look at the hidden tax of context, understanding that there can be too much of a good thing.

## The Anatomy of a Skill: Packaging Expertise

At its core, a skill is a folder that contains a [SKILL.md](http://skill.md/) and three optional folders:

scripts/ for executable code (Python, Bash, etc.); references/ for documentation to be loaded as needed; and assets/ for templates, fonts, icons used in output.

A skeleton directory for a skill called my-skill might look like the following:

/my-skill ├── SKILL.md ├── references/ │ ├── style\_guide.pdf │ └── api\_patterns.md ├── scripts/ │ ├── validate.py │ ├── convert.sh └── assets/ │ ├── template.docx │ ├── brand-logo.png

└── theme.css

It’s a simple structure, but a deliberate one, for reasons that’ll become clear as you continue through the chapter.

Let’s start with the core file: SKILL.md.

## Inside SKILL.md

Every skill needs a SKILL.md file. It’s the document the agent reads when it activates the skill, and it’s the only file that’s strictly required — everything else is optional scaffolding around it. It’s written in markdown, partly because markdown is easy for humans to read and write, and partly because it’s one of the formats models handle best. At the top sits a block of YAML frontmatter<sup>1</sup> — the skill’s name, a description, and whatever metadata helps the agent decide when the skill is relevant — followed by the actual instructions for how to perform the task.

## TIP

Make sure to use all caps for the SKILL.md filename. The reason is that, at the end of the day, it’s a file that needs to be read deterministically and hardcoded into the agent tool. The all-caps convention signals that. So, don’t forget to capitalize the SKILL.md file name!

A good SKILL.md reads like a recipe written by someone who has done the job a hundred times. It tells the agent what inputs to expect, what steps to follow, what outputs to produce, and what pitfalls to watch for. It’s explicit about format requirements, quality standards, and the edge cases that come up often enough to deserve a mention.

Let’s make it concrete with a simple example we are all used to: writing emails.

Suppose you spend an irritating amount of your time at work writing two kinds of email. The first is the internal kind — quick updates to your team, status notes to your manager, the occasional “hey, just looping you in” to a peer in another department. The second is the external kind — replies to clients, intro emails to prospects, the careful follow-ups after a call where something didn’t quite land. You’ve been doing both for years. You have a feel for them. Internal emails are short, lowercase-friendly, and assume context. Client emails are warm but specific, avoid variations of the phrase “circle back,” lead with the answer rather than the apology, and always — always — close with a clear next step rather than “let me know!” None of that is written down anywhere. It lives in your head, and on the bad days when you’re tired and the email goes out a little flatter than you’d like, you can feel the gap between how you’d write it on a good day and how you actually wrote it.

A skill is what you build when you decide to put that “good day” judgment somewhere it can be reused.

You create a folder. You call it email-writing. Inside it, you create a file called SKILL.md. And at the top of that file, in a small block of YAML,

you write a name and a short description:

--- name: email-writing description: Drafts emails in Lucas's voice for both internal team updates and external client correspondence. Use when the user asks to "write an email", "draft a reply", "send an update", or pastes an email thread to respond to. ---

That’s the metadata the agent uses to decide whether the skill is relevant for the task in front of it (the triple dashes represent the area of the text dedicated to YAML).

Below it, you write the actual instructions for your email-writing skill:

\## Instructions

Identify the recipient type before drafting. If the email is to a teammate or internal stakeholder, follow the \*\*Internal\*\* rules. If it is to a client, prospect, or external partner, follow the \*\*External\*\* rules.

\### Step 1 - Determine if email is internal or external

\### Step 2 - Implement rules for appropriate email

\#### Internal emails

\- Lowercase opener, no greeting line.

\- Three sentences maximum unless the topic genuinely needs more.

\- Assume shared context — do not re-explain background the recipient already has.

\#### External emails

\- Open with the answer or update, not "I hope you're doing well." - Warm but specific; avoid the word "circle."

\- Close with a single concrete next step the recipient can act on (not "let me know!").

\### Step 3 #### Bad-news or missed-deadline emails - Name the issue directly in the first sentence — do not bury it. - State what is being done about it before any apology or context.

\### Step 4

\#### Before sending

\- Confirm the email contains exactly one next step. - Confirm tone matches recipient type per Step 2.

That’s the skill. It is, mechanically, a folder with a markdown file in it. You could draft the whole thing in a notebook with a pencil and then transcribe it. There is no compilation step, no

software development kit (SDK), no special editor, no schema you need to memorize beyond the three dashes at the top and bottom of the YAML header. And yet, it just captured everything that lives in your head when writing emails on a good day.

Hand the agent this folder (I’ll discuss how to do that in upcoming chapters) and ask it to draft an email, and the email it drafts is going to sound noticeably more like yours than the one it would have produced without the folder. If you handed the same folder to a colleague who’s covering for you while you’re on vacation, they would write better emails in your voice too. But, if the core of a skill is just a set of instructions, why not just paste them into the agent’s system prompt and be done with it? Why bother with the ceremony of a folder? Why is there some weird YAML notation at the top of the file?

Let’s start with the first question.

# Why Not Just Put It in the System Prompt?

The honest answer to why not just paste the instructions into the system prompt? is that for one skill, in isolation, you basically could. The emailwriting instructions on their own are short. The agent would behave roughly the way you wanted. If skills were a thing you had exactly one of, the folder format would be ceremony for ceremony’s sake.

But you don’t have one skill. You have, or you will have, ten. Fifty. Two hundred. The email-writing skill would be one of many skills written over months and years, leaving you with a collection of skills: meetingnotes, calendar-triage, PRD-drafting, and so on. Every one of them encodes judgment that used to live in someone’s head. Every one of them is short and sensible on its own.

If all of those skills lived in your agent’s system prompt, every conversation, regardless of what the user is actually asking, now starts with eight to ten thousand tokens of instructions for tasks the agent is not being asked to do, as shown in Figure 2-1 .

![](images/page_37_image_2.jpg)

Figure 2-1. Pasting skills into the system prompt bloats the context window before the conversation even starts.

Say the user types “what’s the capital of Portugal?” and the model is reading detailed guidance about how to draft client emails, how to structure a quarterly board update, and how to triage inbound sales calls before it gets to the question.

None of that guidance is relevant. All of it is in the buffer. All of it is shaping what the model pays attention to. There is a limit to that, and the name of that limit is the context window.

## Inside the Context Window: What the Agent Actually Sees

To understand why pasting instructions fails at scale, you have to look at the surface an agent actually thinks on. This surface is the context window –- a finite buffer of text that acts as the agent’s working memory. To break that

down, let’s look at the mechanics of a running agent when you start a session.

When an agent starts a session, its context window is not empty. Before the user types a single character, the buffer is already loaded with several distinct pieces of text:

## The system prompt

**This is the instruction set that defines how the agent should behave in general — its persona, its rules, its defaults, its formatting preferences, its escalation policies. It’s written by whoever built the agent, not by the user, and it sits at the top of the buffer on every turn. Depending on the agent, this can be anywhere from a few hundred tokens to several thousand.**

## The tool descriptions

**As covered in Chapter 1, an agent doesn’t get tools for free — it gets them by being told they exist. For each tool the agent can call, the buffer contains a description of what the tool does, what arguments it takes, what it returns, and when it should be used. A handful of well-described tools is a few hundred tokens. A realistic agent with read-email, sendemail, search-calendar, create-event, search-files, read-file, write-file, search-web, and a half-dozen domain-specific tools is several thousand tokens before anyone has done anything.**

## The user’s message

**Whatever the user actually typed. Usually small.**

That’s the baseline to which we could add optional elements like memory files (to be discussed), domain knowledge and others but let’s focus on the potential effect of the approach this chapter will argue against: pasting your

skills directly into the system prompt.

You have one skill, email-writing. The instructions are maybe 300 tokens. You paste them into the system prompt. The buffer baseline grows by 300 tokens. Fine.

You write a second skill, meeting-notes. 600 tokens. Paste it in. Baseline is now a 1000 tokens heavier than it started.

A third — calendar-triage. 500. A fourth, a fifth, you get the idea. By the time you’ve written ten skills of the kind any working professional would naturally accumulate over a few months (as illustrated in Figure 2-1), you have somewhere between six and ten thousand tokens of skill instructions sitting in the system prompt. By the time you’ve written fifty, which is a perfectly reasonable number for an agent that handles a real job, you have thirty to fifty thousand tokens in use.

And every one of those tokens is in the buffer on every turn, regardless of what the user is asking. All of it is there on the next turn too, and the turn after that, because the system prompt doesn’t get cleared between turns — it’s the floor that every turn is built on top of.

The context window has a fixed cap. Every model has one ranging from 128k tokens to a million, depending on the model — and that cap is the total amount of text the model can read at once.

This is the part that grows the wrong way. One skill is fine. Ten is heavy. Fifty is unworkable. Two hundred — the number a serious team would accumulate over a year of writing things down — is past the point where any current model has room left for the actual conversation.

Whatever the system prompt occupies, the rest of the conversation has to fit in what’s left. If the baseline is fifty thousand tokens of skill instructions before the user says anything, then on a model with a two-hundredthousand-token window you have a hundred and fifty thousand tokens of working room — minus tool descriptions, minus the conversation history and tool results (which the model has to read to answer each question) as

they accumulate. On a smaller model, you may have already used most of the window before the first user message is read.

The baseline rises with every skill you add, the working room shrinks by the same amount, and the curve does not flatten out. That is the problem skills-as-folders are designed to solve, and the next section is about how.

# Progressive Disclosure: Protecting the

## Context Window

To answer the question: Why bother with the ceremony of a folder?. We need to look at circumventing the issue of a limited context window. Skills do it by giving the agent the right thing, at the right moment, in the right amount. For that, we need progressive disclosure.

Progressive disclosure is a pattern borrowed from [interface design](https://en.wikipedia.org/wiki/User_interface_design) where you reveal information only when the user (or in this case, the agent) needs it. At runtime, the agent sees only the metadata (the YAML at the top of the file!) for each available skill: its name and a brief description. That’s just enough for the agent to know the skill exists and roughly what it does. For a hundred skills, this might cost a few thousand tokens—manageable, even in a crowded context window.

When the agent determines that a skill is relevant to the current task, it reads the full SKILL.md. Now the detailed instructions are in context, guiding the agent’s next steps. Those instructions might reference additional files — a style guide, a template, an example output — the agent reads those too, but only as needed. At no point does the entire skill library sit in memory. The context window holds only what’s immediately relevant. Skills use a three-level system<sup>2</sup> of disclosure (see Figure 2-2), ensuring specialized expertise is available without overloading the context window:

## First Level (YAML Frontmatter of [SKILL.md](http://skill.md/))

**This metadata is always loaded in the agent’s system prompt, providing just enough information for the agent to know**

## when the skill is relevant.

## Second Level (Body of SKILL.md)

**The full instructions and guidance are loaded only when the agent determines the skill is relevant to the current task.**

## Third Level (Linked Files)

**The additional files, like scripts, references, or assets, are bundled within the skill directory and are discovered and loaded only as the agent needs them to complete the task.**

![](images/page_41_image_5.jpg)

Figure 2-2. The order of activation for skills.

So, the answer to: “Why do we use this weird YAML notation at the top of the file?” is that it serves the important purpose of informing the agent about what that skill is, what it does, when to use it and its key capabilities, leaving to the agent the decision for when to load the rest of it. This is how you can equip an agent with hundreds of skills without degrading its performance. The skills exist as files on disk, and the agent’s file-reading capability becomes a mechanism for just-in-time knowledge retrieval. It’s not unlike how a human professional works: you don’t memorize every procedure manual in the office, but you know where they are and when to look them up.

So, we can protect the context window by leveraging this idea of progressive disclosure and only loading the skill when necessary, the agent can now know about what skills are available, but it will only load the meat of it if the user’s request requires it.

OK, if the agent pulls what it needs when it needs to, what kinds of files can it pull? That’s what we’re gonna talk about next.

# Skills Scaffold: Scripts, References, and

## Assets

With progressive disclosure, the agent reaches into a skills folder to take what it needs. A [SKILL.md](http://skill.md/) file is the entry point, but to realize the potential of skills performing complex tasks, we need more. The scaffolding around it — the three optional folders sketched at the top of this chapter — is how most skills are able to do their real work.

## BEYOND THE THREE FOLDERS

The three optional folders — scripts/, references/, assets/ — are [conventions, not the full set of what’s allowed. The published Agent Skills standard explicitly leaves room for more.](https://agentskills.io/home)

The reason the same three folders are used isn’t that they’re hardcoded anywhere — it’s because they map cleanly to the three jobs a skill actually has to do: run code, read background material, and use pieces in the final output. Most skills never need a fourth folder, and inventing one before you have a reason just adds shape without function. When you do add one, remember that the agent has no built-in awareness of folder names beyond the conventions; it’ll navigate into a directory because SKILL.md told it to, not because the directory happens to exist. An unreferenced folder is dead weight.

One genuine restriction worth flagging: no README.md inside the skill folder itself.

Documentation belongs in SKILL.md or under references/. A repo-level README sitting outside the skill folder, for human visitors browsing your GitHub, is fine — and recommended.

## Scripts for Reproducible Behavior

Let’s imagine a different skill now that can generate custom pdf handouts for workshops or to share on social media. If the user requests a cheatsheet, guide or action document of any kind, the skill would be activated and generate a branded handout following precise specifications. The agent reads some SKILL.md file, gathers the source material, organizes it into sections, and in order to produce a polished PDF to send out to students or share on overly enthusiastic LinkedIn posts, one might use scripts.

Inside the branded-handout folder, we would add a scripts/ subdirectory. In it, a small Python file — call it create-handout.py — that takes a file in a [.json format](https://www.json.org/) (structured file) the agent produced and turns it into the final artifact. It reads the title, sections, callouts, code blocks, and footer notes. It creates a finished PDF and saves it in the right folder. The SKILL.md does not need to explain every line of that process. It only needs to tell the agent the shape of the content it should prepare and the moment when the script should be used: once the handout content has been organized into the expected JSON structure (the hypothetical input to the script), run the handout generator.

The agent is good at the judgment-heavy work: deciding what belongs in the handout, choosing useful headings, compressing a messy source into a clear teaching artifact, and writing the material in direct instructional language.

The script is good at repeatable production work: applying the same fonts, spacing, borders, accent colors, page size, file naming pattern, and PDF export process every time.

The script gives the skill a reliable handrail whenever the output needs to become a real artifact, not just a block of text. Designing a useful handout is fuzzy while rendering the same brand system into a print-ready PDF is precise.

Skills use both deliberately: prose for judgment, code for the parts that have to behave the same way every single time.

## SCRIPT OR TOOL?

A script lives in scripts/ and runs via bash when the skill calls it. Its code never enters context; only its output does. Cost: zero tokens until invoked.

A tool — including any MCP connection — is advertised in the system prompt on every turn. Cost: context tokens upfront, callable from anywhere.

Rule of thumb: if it talks to the outside world (Gmail, calendar, database), make it a tool. If it’s local deterministic work on data the agent already has (validate, parse, format), make it a script.

## Reference Files to cover the edges of expertise

The SKILL.md for this branded handout example is short on purpose. It contains the rules we’d want the agent to follow in the common case. But real work always has edges: the exceptions, variants, preferences, and “only do this when…” rules that are too important to ignore and too long to keep in the main file.

For example, the style of a document is not only a color palette or a logo. It is the way headings are phrased or the amount of explanation each section should contain. It is the difference between sounding like a generic corporate PDF and sounding like a practical teaching document made by someone who actually cares whether the reader uses it.

Written out properly, that style guidance could easily become a few pages. It might include examples of good and bad section titles, rules for when to use callout boxes, preferred words, banned phrases, examples of how technical concepts should be explained, and reminders about keeping the language direct and instructional.

Putting all of that in SKILL.md would defeat the point. The agent would read those pages every time the skill was activated, even when the user only needed a simple one-page cheat sheet.

Instead, you create a references/ subdirectory inside the skill. In it, you might place a file called style-guide.md with the full guidance for how a “brand X” handout should read and feel. The SKILL.md does not include that whole guide directly. It only points to it with a phrase like: “when creating a branded handout, read references/style-guide.md before structuring and writing the content.”

The agent loads the reference when the situation calls for it. A quick internal draft might only need the basic rules in SKILL.md. A polished PDF meant for students, a workshop, or a public post can load the full style guide before the writing begins.

You can do this for any corner of the skill deep enough to deserve its own treatment. A references/course-handouts.md file could explain how to structure teaching materials for workshops. A references/social-posts.md file could explain how to design a handout that works as a shareable artifact online. A references/technical-explanations.md file could capture how the brand explains code, AI concepts, and workflows without becoming too abstract.

Each one stays out of the way until it is needed. References are the skill’s library or set of templates, not its working memory.

## Asset Files to Be Used in Output

References are what the agent reads to shape its behavior. Assets are what the agent uses in the output itself.

For the branded-handout skill example, the most obvious assets are the visual materials that should not be regenerated from scratch every time: the logo, the footer mark, the accent bar, the small icons, the reusable diagram elements, or a background texture that belongs to the brand.

You do not want the agent inventing a new logo or guessing the visual system each time. You want it to use the actual pieces you have already approved.

So inside the skill, you add an assets/ subdirectory. In it, you might place logo.svg, footer-mark.png, or a set of small icons used across “brand X” materials. The SKILL.md tells the agent when those files should appear in the final document, while the script knows how to place them consistently inside the generated PDF.

None of these files teach the agent how to think. They are the ingredients the agent drops into the output so the result looks like it belongs to the same family of materials. The style guide shapes the writing. The logo ends up in the PDF. While a reference file might influence the work, an asset becomes part of the work.

The distinction matters because the two get used at completely different moments. A reference file is read before the work happens, to shape how the agent behaves. An asset file is opened during the work, to become part of what the skill produces. Keeping them in separate folders is a smart design choice to make the skill easier to reason about, easier to update, and easier to debug when something goes or looks wrong.

If the tone feels off, you inspect the style guide. If the logo is outdated, you replace the asset. If the PDF export fails, you inspect the script. Each folder has a different job, and that separation is what keeps the skill from becoming one giant, fragile prompt.

The organizing principle across all three — scripts, references, assets — is ease of access, not comprehensiveness. A skill should be structured so the agent can find what it needs quickly, not so that it contains every conceivable piece of information that might one day be useful. The file system itself is the organizational layer — folders, filenames, and the links inside SKILL.md do the work that a table of contents or an index would do for a human reader.

## Context Isn’t Free, Even When It Fits

So far we know that the context window has a cap, progressive disclosure keeps you under the cap but that’s not the end of the story. It is only halfright in a way that hides the more important half.

The cap is the part of the problem you can see. There is a quieter part, which is that the quality of what comes out of the model degrades as the buffer fills, long before the buffer is full. A 200K-token window does not mean the model handles 150,000 tokens of context as cleanly as it handles 5,000.

## Context Rot

The clearest (and most famous) evidence I know explaining how context size might degrade the performance of the LLM models behind agents, comes from a 2025 report by Chroma Research<sup>3</sup>.

Across eighteen state-of-the-art models — Claude 4, GPT-4.1, Gemini 2.5, Qwen3 — and across a range of deliberately simple tasks, the same pattern kept showing up: as input length grows, performance becomes increasingly unreliable, even on tasks the same models solve trivially at short lengths.

The lesson we should pay attention to is that whether the relevant information is present in the buffer is not all that matters. What matters more is what sits next to it. Two prompts containing the same answer can produce very different behavior depending on what surrounds the answer. Now let’s bring that back to the agent loop.

## Context Accumulation During the Agent Loop

As said previously, an agent starts a session with the system prompt, the tool descriptions, and the user’s message (maybe a few skill’s names and definitions?) and from that point forward the buffer only grows. Every tool call adds the call and its result. Every file the agent reads adds the file’s contents. Every search, every retrieved chunk, every page pulled in to answer a sub-question — all of it stays in the buffer for the rest of the session. A twenty-step agent loop can easily push a session from a few thousand tokens at the start to fifty or a hundred thousand by the end, without anyone doing anything wrong.

That accumulation is unavoidable. The nature of executing tasks with agents that run in loops producing text and using tools is context heavy by default. The agent has to read its own prior steps to know what it has tried and what it has learned. You cannot do real work in a session and keep the buffer pristine.

What you can do is be deliberate about what enters the buffer to begin with. And here we see a strong case for skills.

## Progressive Disclosure Makes Skills Context Efficient

Progressive disclosure was introduced earlier in this chapter as a way to fit more skills under the cap. That framing is true, but it undersells what is going on. The deeper purpose is to keep the buffer lean throughout the session, because a lean buffer produces better outputs. Skills, structured the way this chapter has described them, are a discipline applied at the system level that biases the agent toward reading what is relevant and leaving the rest alone.

If the email-writing skill, the meeting-notes skill, the calendar-triage skill, and forty-seven others were all pasted into the system prompt (plus tool descriptions and so on..), the agent answering “what’s the capital of Portugal?” would not just be wasting tokens. Going by the Chroma results, it would be measurably worse at answering the question than an agent without any of those skills loaded — because the irrelevant guidance is itself a distractor.

The cost of this is real even when the buffer has room to spare. Skills, as folders the agent reads from rather than instructions baked into the prompt, take the agent’s own reading capability and turn it into a context management mechanism. What gets loaded is decided in flight, by relevance, one skill at a time. The system prompt advertises what is available. The agent reaches for what fits the task. Everything else stays on disk, where it cannot crowd the context.

## Conclusion

The chapter opened with a claim: that skills work because they are the first form factor designed from the ground up around the constraint that governs everything an agent does — its context window. The walk-through of the anatomy and mechanics has been an attempt to show why that’s true rather than just assert it. A skill is a folder because the folder lets pieces stay on disk until they’re needed. Progressive disclosure allows for this to work effectively, protecting the context window through on-demand activation. Scripts keep deterministic work out of the buffer — the agent runs the script and reads the output, but the code itself never enters context. References say on disk until the situation calls for them (as instructed in the main body of the skill). Assets are opened during the work, not before it. Every part of the format exists, in part, to keep the buffer focused on what the current task actually needs.

Now that we understand what the challenge is, how skills work and why, we can start visualizing the picture of what it means to start working with them productively. Writing skills well is, at the system level, the discipline of managing context so an agent can do as much real work as possible. But that’s easier said than done.

Understanding the nuance of writing skills so they work optimally is a skill in its own right (a human one). To become capable of translating our domain knowledge expertise into properly written skills we need a mental framework for what “properly” looks like in practice. A system for how to think about skills and weigh effectively the factors involved.

That will be the focus of the next chapter. We’ll dive into what this discipline looks like up close — how to actually design skills that earn their place in the buffer rather than crowd it.

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">1 [YAML frontmatter is an authoring convention that provides a way to add metadata to documentation pages.](https://docs.github.com/en/contributing/writing-for-github-docs/using-yaml-frontmatter)</span></small>

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">2 [See Anthropic’s official guide for building skills](https://resources.anthropic.com/hubfs/The-Complete-Guide-to-Building-Skill-for-Claude.pdf)</span></small>

3 [Context Rot: How Increasing Input Tokens Impacts LLM Performance](https://www.trychroma.com/research/context-rot)