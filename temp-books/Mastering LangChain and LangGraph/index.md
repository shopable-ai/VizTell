# Mastering LangChain and LangGraph: Build RAG and Agentic AI Applications with LLMs, MCP, and LangChain Agents

Build RAG and Agentic AI Applications with LLMs, MCP, and LangChain Agents Ankur Kulshreshtha

## Mastering LangChain and LangGraph

## Build RAG and Agentic AI Applications with LLMs, MCP, and LangChain Agents

**Ankur Kulshreshtha**

**Mastering LangChain and LangGraph: Build RAG and Agentic AI Applications with LLMs, MCP, and LangChain Agents**

Ankur Kulshreshtha Noida, Uttar Pradesh, India

ISBN-13 (pbk): 979-8-8688-2945-1 [https://doi.org/10.1007/979-8-8688-2946-8](https://doi.org/10.1007/979-8-8688-2946-8)

ISBN-13 (electronic): 979-8-8688-2946-8

Copyright © 2026 by Ankur Kulshreshtha

This work is subject to copyright. All rights are reserved by the Publisher, whether the whole or part of the material is concerned, specifically the rights of translation, reprinting, reuse of illustrations, recitation, broadcasting, reproduction on microfilms or in any other physical way, and transmission or information storage and retrieval, electronic adaptation, computer software, or by similar or dissimilar methodology now known or hereafter developed.

Trademarked names, logos, and images may appear in this book. Rather than use a trademark symbol with every occurrence of a trademarked name, logo, or image we use the names, logos, and images only in an editorial fashion and to the benefit of the trademark owner, with no intention of infringement of the trademark.

The use in this publication of trade names, trademarks, service marks, and similar terms, even if they are not identified as such, is not to be taken as an expression of opinion as to whether or not they are subject to proprietary rights.

While the advice and information in this book are believed to be true and accurate at the date of publication, neither the authors nor the editors nor the publisher can accept any legal responsibility for any errors or omissions that may be made. The publisher makes no warranty, express or implied, with respect to the material contained herein.

Managing Director, Apress Media LLC: Welmoed Spahr

Acquisitions Editor: Celestin Suresh John

Coordinating Editor: Gryffin Winkler

Cover designed by eStudioCalamar

Cover image by Markus Spiske from Pixabay

Distributed to the book trade worldwide by Springer Science+Business Media New York, 1 New York Plaza, New York, NY 10004. Phone 1-800-SPRINGER, fax (201) 348-4505, e-mail [orders-ny@springer-sbm.com](mailto:orders-ny@springer-sbm.com), or visit [www.springeronline.com](https://www.springeronline.com). Apress Media, LLC is a Delaware LLC and the sole member (owner) is Springer Science + Business Media Finance Inc (SSBM Finance Inc). SSBM Finance Inc is a **Delaware** corporation.

For information on translations, please e-mail [booktranslations@springernature.com](mailto:booktranslations@springernature.com); for reprint, paperback, or audio rights, please e-mail [bookpermissions@springernature.com](mailto:bookpermissions@springernature.com).

Apress titles may be purchased in bulk for academic, corporate, or promotional use. eBook versions and licenses are also available for most titles. For more information, reference our Print and eBook Bulk Sales web page at [http://www.apress.com/bulk-sales](http://www.apress.com/bulk-sales).

Any source code or other supplementary material referenced by the author in this book is available to readers on GitHub ([https://github.com/Apress](https://github.com/Apress)). For more detailed information, please visit [https://www.apress.com/gp/services/source-code](https://www.apress.com/gp/services/source-code).

If disposing of this product, please recycle the paper

I dedicate this book to my father, the late Pradeep Kumar Kulshreshtha, and my mother, Kumkum Kulshreshtha, who have always been my source of strength and inspiration.

### Table of Contents

- About the Author � ���xvii
- About the Technical Reviewer ��xix
- Acknowledgments� ������xxi
- Introduction� ����xxiii
- Part I: Introduction ���������������������������
- Chapter 1: Overview of LLMs, RAG, and Agents����� ���������������������������
- Introduction�� 3
- Overview of LLMs ���������� 4
- Features of LLMs��� � 4
- Fundamental Concepts in LLMs
- Landscape of Language Models � ��������������� � 13
- Based on Characteristics� 14
- Based on Size�� 15
- Based on License � 16
- Based on Access
- Based on Modality ���������������������� 18
- Based on Purpose�� ������������������������ 18
- Overview of RAG � ������������������������������������������������������������������������������ 19
- Motivation for RAG���������������������������������������� 19
- Retrieval-Augmented Generation (RAG) � ����������������������������������� � 21
- � 22
- What Is an Agent ��������� ����������������������������������������������������������������������������� � 22
- Understanding LLM Agents�� ��������������������������� ���� 23

- Multi-agent Systems 24
- Real-World Application of LLM Agents 26
- Summary m 26
- hapter 2: Introduction to LangChain **29**
- Introduction 29
- Evolution and Landscape of LangChain 29
- Early Days and Success 30
- JavaScript Version 31
- Criticisms 31
- Turning into a Startup . 32
- LangSmith 32
- LangChain Expression Language (LCEL) 33
- LangServe 33
- LangChain Templates 33
- LangGraph Framework 33
- Architectural Revamp 34
- LangGraph Cloud 34
- LangGraph Templates 35
- LangGraph Platform 35
- Deep Agents Framework 35
- Sunset of the LangChain Community Package 35
- Overall Timeline 36
- Summarizing the Current Landscape 37
- Is LangChain Production-Ready? . 40
- Overview of the LangChain Framework 41
- What Is LangChain 42
- LangChain Package Ecosystem 43
- Getting Started 46
- Setting Up the Python Virtual Environment 46

- Installing LangChain Packages 47
- Managing API Keys 48
- Summary 49
- art II: Integrations and Utilities for LLMs in LangChain **51**
- **Chapter 3:** Chat odels **53**
- Introduction " 53
- Overview of LangChain Chat Models 53
- What Is a Chat Model 53
- Important Terminologies of Chat Models 54
- What Is the LangChain Chat Model Class 57
- Inferencing Chat Models 59
- Non-streaming Method 60
- Streaming Response .. 68
- Batch Processing 77
- Chat Model Settings 81
- Temperature, Timeout, and Max Retries 83
- Stop Sequence 84
- Max Tokens . 84
- Rate Limiter 85
- Other Chat Models (Free Alternatives) 87
- Google Gemini 87
- Mistral Models 89
- GroqCloud ... 90
- Hugging Face Hub .. 91
- Init Chat Model Interface 93
- Multimodality in Chat Models 99
- Examples of Multimodal Input m 99
- Multimodality Example with Free Gemini 103
- Summary 104

- **Chapter 4: Generating Structured Outputs 105**
- Introduction 105
- Introduction to LangChain Structured Outputs 105
- Motivation for Structured Output 105
- Ways to Generate Structured Output in LangChain 106
- LangChain With Structured Output Method 107
- Overview of the with\_structured\_output() Method 107
- Supported Providers 107
- How with\_structured\_output() Works 108
- TypedDict Schema w 109
- Pydantic BaseModel Schema .. 115
- JSON Schema 116
- More Use Cases . 118
- LangChain Output Parsers 122
- Overview of How LangChain Output Parsers Work 122
- JSON Output Parser 124
- XML Output Parser 128
- Comma-Separated List Output Parser 130
- Pydantic Output Parser 132
- Suar 134
- **Chapter 5:** Prompt Templates **135**
- Introduction 135
- Introduction to Prompt Templates m 135
- Motivation for Prompt Templates 135
- LangChain Prompt Templates w 137
- Deep Dive into LangChain Prompt Templates m 139
- PromptTemplate 140
- ChatPromptTemplate 145

- Advanced Topics 149
- MessagesPlaceholder 150
- FewShotPromptTemplate m 153
- Summary 166
- **Part III: Integrations and Utilities for RAG in LangChain 169**
- **Chapter 6:** Documen Loaders **171**
- Introduction 171
- Overview of a LangChain Document Loader 171
- Motivation for a LangChain Document Loader 172
- LangChain Document 172
- LangChain Document Loaders 174
- Landscape of LangChain Document Loaders 182
- Examples of Various Document Loaders 185
- CSV Loader 185
- JSON Loader 186
- Directory Loader 189
- Base HTML Loader ... 192
- Web Base Loader 193
- Wikipedia Loader 194
- Summary w 195
- **Chapter 7:** Text Spliers . **197**
- Introduction 197
- Overview of LangChain Text Splitters 197
- What Are LangChain Text Splitters 197
- How to Use LangChain Text Splitters 199
- Deep Dive into LangChain Text Splitters 202
- Character Text Splitter 202
- Recursive Character Text Splitter 212
- Token Text Splitter 215
- Spacy Text Splitter

- NLTK Text Splitter 220
- Sentence Transformers Token Text Splitter 222
- Recursive JSON Splitter 224
- Markdown Header Text Splitter 230
- HTML Header Text Splitter 235
- HTML Section Splitter 242
- HTML Semantic Preserving Splitter 246
- Split Code 249
- Summary 253
- **Chapter 8: Embeddings and Vector Stores 255**
- Introduction 255
- Overview of Embeddings and Vector Stores m 256
- What Are Embeddings 256
- Motivation for Embeddings 256
- Vector Stores 261
- Use of Embeddings and Vector Stores in RAG 262
- LangChain Embeddings 263
- What Is LangChain Embedding 264
- Embed Query Method 265
- Embed Documents Method 267
- Free Embedding Models 270
- LangChain Fake Embedding 273
- LangChain Vector Stores 274
- What Is LangChain Vector Store 274
- Initializing LangChain Vector Store with Embeddings 278
- Add Documents Method 278
- Add Texts Method 280
- Delete Method 282
- Similarity Search Method 284
- Similarity Search by Vector 285
- Similarity Search with Score 286
- Max Marginal Relevance Search 287

- From Documents Method 289
- From Texts Method 290
- Chroma Vector Database 292
- LangChain Indexing API 296
- What Is the LangChain Indexing API 297
- Examples of the LangChain Indexing API 299
- End-to-End Data Ingestion Pipeline for RAG ... 312
- Example Text File 313
- Simple Data Ingestion Pipeline 313
- Data Ingestion Pipeline with Indexing m. 315
- Revisiting FewShotPromptTemplate Example Selectors 318
- Semantic Similarity Example Selector 319
- Max Marginal Relevance Example Selector 322
- Summary 326
- **Chapter 9:** Retrievers. **329**
- Introduction 329
- Overview of LangChain Retrievers 329
- What Is a Retriever 329
- What Are LangChain Retrievers m 330
- Source-Based LangChain Retrievers 331
- Vector Store As Retrievers 331
- Tavily Search API Retriever (Internet Search) 338
- Wikipedia Retriever 342
- Retrieval Strategy–Based Retrievers 344
- MultiQuery Retriever 344
- Contextual Compression Retriever 349
- Parent Document Retriever 362
- BM25 Search Retriever 370
- TF-IDF Retriever m 373
- Ensemble Retriever 375
- 379

- **Part IV: Build Agents with LangGraph** m **381**
- **Chapter 10: Fundamentals of LangGraph 383**
- Introduction m 383
- Introduction to LangGraph 383
- Motivation for the LangGraph Framework 383
- What Is LangGraph 385
- Getting Started with a LangGraph Example 388
- Core Building Blocks of LangGraph 391
- StateGraph Class 391
- Nodes 392
- Normal Edges 397
- Conditional Edges 399
- State 404
- Built-In Message State .. 424
- Subgraph mmm 429
- Call a Subgraph from a Parent Graph Node mm 430
- Add a Subgraph As a Node in a Parent Graph 435
- 439
- **Chapter 11: Tools and Model Context Protocol (MCP) 441**
- Introduction 441
- Introduction to Tools 441
- Background of Tools 441
- Understanding Fundamentals of Tools 443
- Working with Tools in LangChain and LangGraph 446
- Tool Creation 446
- Tool Calling m 448
- Tool Execution with LangChain ... 454
- Tool Execution with LangGraph 461
- Built-In Tools in LangChain 472
- Model Context Protocol (MCP) 474
- Motivation for MCP 475

- What Is MCP 476
- Advantages of MCP 477
- Understanding Fundamentals of MCP 479
- Working with MCP in LangChain 481
- LangChain MCP Adapter 481
- Creating MCP Servers with FastMCP 482
- Creating an MCP Client with the LangChain MCP Adapter 487
- Using LangGraph in the MCP Architecture 489
- ReACT Agents 493
- Understanding ReACT Agents 493
- Summary 500
- **Chapter 12:** Checkpoiners **503**
- Introducio 503
- LangGraph Checkpointer 503
- Motivation for Checkpointer 503
- Fundamentals of Checkpointer 509
- InMemorySaver Checkpointer 514
- SqliteSaver Checkpointer w 525
- PostgresSaver Checkpointer .. 529
- Summary w 535
- Chapter 13: 537
- Introduction m. 537
- Implementing Memory in Agents 537
- Introduction to Memory 537
- Types of Memory 539
- Implementing Short-Term Memory 542
- Managing Long Message History 548
- LangGraph Store for Long-Term Memory m 566
- Implementing Long-Term Memory 572
- Summary 586

- **Chapter 14: Human-In-The-Loop, Time Travel, and Streaming**
- Introduction **587**
- Implementing Human-In-The-Loop 587
- Motivation for Human-In-The-Loop 587
- Implementing Human-In-The-Loop 588
- Common Use Cases of Human-In-The-Loop .. 592
- 598
- What Is Time Travel 598
- Performing Time Travel m 599
- Streaming 605
- Motivation for Streaming 605
- Streaming Modes in LangGraph 605
- Examples of Streaming Modes .... 606
- Summary 621
- Part V: LangChain Agent 623
- Chapter 15: Fundamentals of LangChain Agents 625
- Introduction m. **625**
- Fundamentals of LangChain Agents 625
- Introduction to LangChain Agents 625
- Fundamentals of the LangChain Agent 627
- Implementing Short-Term Memory w 631
- Runtime and ToolRuntime 634
- Context Schema 635
- State Schema 638
- Structured Output w. 644
- 648
- 654

- **Chapter 16:** Middlewares **655**
- Introduction 655
- Middlewares 655
- What Are Middlewares 655
- Node-Style Hooks 656
- Wrap-Style Hooks 669
- Built-In Middlewares 675
- Human-In-The-Loop Middleware 683
- Summary 692
- **Part VI: Appendixes 693**
- **Chapter 17: Runnables and LCEL 695**
- Introduction m 695
- Overview of Runnables and LCEL 695
- What Are Runnables 695
- LCEL Chain 698
- Example of LCEL w. 700
- Deep Dive into Runnables and LCEL 701
- RunnableLambda 701
- RunnablePassthrough 709
- RunnableSequence 711
- RunnableParallel 714
- RunnableBranch 717
- 719
- **Chapter 18: Python Typing and Pydantic 721**
- Introduction 721
- Motivation for Type Hinting in Python 721
- Python Type Hinting . 722
- Python Typing Library . 723
- TypedDict w. 724
- Annotated 724

- Optional 725
- List 725
- 725
- Literal 726
- Python Pydantic Library 726
- u 727
- Compatibility with the Typing Library 728
- 729
- Summary 731
- **733**

### About the Author

![](images/page_16_image_1.jpg)

**Ankur Kulshreshtha** is a data architect at Infosys with 16 years of experience across Data Engineering, Machine Learning, and Generative AI. He is an expert in designing enterprise solutions for AI and data-driven projects and has worked with leading telecom and media clients from Europe, the United States, Saudi Arabia, and the Asia-Pacific. Ankur is an AI evangelist who creates awareness and consults with various project teams and clients on AI adoption. Ankur holds an MTech in Software Systems with a specialization in

Data from BITS Pilani. He also likes writing blogs and spreading knowledge on AI/ML through his blog website at [https://machinelearningknowledge.com/](https://machinelearningknowledge.com/), which receives thousands of views each month. Visit [https://ankurkulshreshtha.com/](https://ankurkulshreshtha.com/) to explore his detailed portfolio.

### About the Technical Reviewer

![](images/page_17_image_1.jpg)

**Yash Yamsanwar** is a Machine Learning architect with deep expertise in Generative AI, large language models, and cloud infrastructure. At Amazon Web Services, he works on designing and scaling LLM-powered systems, including distributed inference platforms, multi-agent applications, and Retrieval-Augmented Generation solutions. He is passionate about bridging the gap between cutting-edge AI research and reliable, production-grade engineering and enjoys mentoring engineers and sharing knowledge with the broader AI community.

### Acknowledgments

This is my first experience of authoring a book, and I would like to thank Celestin for accepting my proposal and giving me the opportunity to publish with Springer Apress. I would also like to thank him and his team, including Nirmal and Gryffin, for their patience with me amid multiple deadline slips for completing this book due to my hectic office work.

This is a great opportunity to acknowledge my mentors cum bosses at Infosys: Navaz Husain Nazeer (Senior Technology Architect), Vimal Balajee Viswanathan (Senior Principal Technology Architect), and Gnanapriya Chidambaranathan (AVP, Unit Technology Officer, CMT Unit). Under their guidance and leadership, I got the right opportunity to grow in the space of GenAI/LLMs/Agentic AI, which in turn gave me the confidence to author this book. And I would also like to thank the other seniors and team members of the Data Architecture (CATS) group at Infosys for their continued support.

Also, I am thankful to Amada Echeverría (Community Manager, LangChain) and Mason Daugherty (Maintainer of OSS LangChain package) for their quick input to help make this book better and more relevant with the latest LangChain architecture. Yash Yamsanwar, for doing a great technical review that helped me to give finishing touches to the book.

Finally, I am grateful to be surrounded by a beautiful family and some lovely friends who always supported me through thick and thin.

### Introduction

This book primarily focuses on the two open source frameworks LangChain and LangGraph. Although LangChain and LangGraph are available in both Python and JavaScript, this book will exclusively cover the Python version. Throughout the book, the term "LangChain" refers to both the framework and the company, and readers should interpret its meaning in context.

The book is aligned with v1 of both LangChain and LangGraph, released in 2025. The code examples in this book have been tested and verified with LangChain v1.3.10 and LangGraph v1.2.6 versions.

The future version compatibility test details for LangChain and LangGraph will be published on [https://masteringlangchainlanggraph.com/](https://masteringlangchainlanggraph.com/), which is the official website of this book.

### Structure of the Book

The book is primarily divided into six distinct parts as follows:

**Part 1**: It includes introductory chapters on large language models (LLMs), Retrieval-

Augmented Generation (RAG), and agents, along with an introduction to LangChain.

**Part 2**: It covers chapters focused primarily on working with LLMs in LangChain. It includes the Chat Model integration, techniques for generating structured output from LLMs, and prompt templates.

**Part 3**: This part covers chapters on different LangChain components and the utilities required to create RAG solutions. This includes chapters on Document Loaders, Text Splitters, Embeddings, Vector Store, and Retrievers.

**Part 4**: This part includes chapters on the LangGraph framework, covering fundamentals of building agents and advanced topics such as Checkpointers, Memory, Human-In-The-Loop (HITL), and Time Travel. It also includes a LangChain-based chapter on tools and MCP (Model Context Protocol), but it is included here because it’s related to agents.

### Intcti

**Part 5**: It covers chapters on LangChain Agent and its related topic of Middlewares.

**Part 6**: This part (appendixes) includes a chapter on Runnables, the core engine that powers LangChain and LangGraph in the background. It also features a chapter on Typing and Pydantic for a quick understanding, as they are used throughout the book.

### How to Approach This Book

The chapters of this book have been designed around key topics of both LangChain and LangGraph to make them feel relatable. So you can treat this book as a reference and jump directly to the required chapter or part as needed.

Also, the chapters are arranged in a bottom-up, concept-driven manner. So you can also study the book from the first to the last chapter to learn about LangChain and LangGraph comprehensively.

However, if you are still unsure, you can refer to the following learning paths.

### Learning Path for Only LLMs

i) Part 1 (optional/skim through)

ii) Part 2

### Learning Path for RAG

i) Part 1 (optional/skim through)

ii) Part 2

iii) Part 3

### Learning Path for Agents (LangGraph)

i) Part 1 (optional/skim through)

ii) Part 2

iii) Part 4

### Learning Path for Agents (LangChain)

i) Part 1 (optional/skim through)

ii) Part 2

iii) Part 5

iv) Part 4 (to cover only key theoretical concepts as referenced in chapters of Part 5)

**PART I**

### Introduction

## Overview of LLMs, RAG, and Agents

### Introduction

In this chapter, we will give you a quick orientation into the world of LLMs, RAG, and agents.

By the end of this chapter, you will

Understand the basic concepts required to work with LLMs.

• Become familiar with the current landscape of LLMs.

• Understand the shortcomings of LLMs.

• Get a high-level overview of RAG and agents.

**Note** This book is focused on application development using LLMs and not LLM development itself; hence, it will not cover the inner workings of LLMS, that is, the Transformer architecture. Throughout this book, the LLM is considered as a black box that takes the input and gives an output, but we will surely cover various LLM settings, prompt strategies, and other techniques to control the quality of output.

**Tip** Please feel free to skip or just skim through this chapter if you think you are already familiar with these foundational concepts.

### Overview of LLMs

LLM is an initialism for large language model, a Machine Learning model that has been pretrained on a large amount of textual data (such as books, journals, papers, articles, websites, etc.). It is called “large” because it contains billions of parameters that represent the training data in mathematical format.

To give you a perspective, OpenAI’s GPT-3.5 has an estimated 175 billion parameters, and Meta’s Llama 3.1 has a model with 405 billion parameters. Although OpenAI has not officially disclosed it, GPT-5 is estimated to have over 1 trillion parameters, or 1,000 billion parameters.

This insane number of parameters helps an LLM understand the relationships between words, phrases, and concepts present in the training data with great detail. With so much information inside it, an LLM starts to show the following magical behavior:

**Understand:** It can read and interpret what you write as input, whether it’s a question, a story, or even code.

**Answer:** It can give answers to your questions that can be general knowledge, academic, technical, or philosophical in nature.

**Generate:** It can generate new text, like writing essays, generating code, or suggesting ideas.

It might look from the outside as if the LLM has become spookily intelligent, but it is just an illusion. In reality, it just refers to the internal mathematical representation to predict the next word or phrase based on the context of what you’ve written and generates meaningful sentences as answers.

### Features of LLMs

Large language models offer various advantages for creating useful real-world applications. Some of their key features are as follows:

**Natural Language Understanding:** LLMs excel at interpreting human language, enabling seamless user interactions.

**New Text Generation:** They can generate human-like text, including articles, stories, poems, and even code, by demonstrating creativity.

**Multilingual:** LLMs support multilingual input and output, including language translation.

**Summarization:** They can effectively summarize large texts by retaining the central information.

**Question Answering:** LLMs can answer questions across fields such as science, literature, history, geography, and the arts.

**Reasoning and Problem-Solving:** LLMs can perform logical reasoning and mathematical calculations and explain decisions.

**Transfer Learning:** LLMs can be fine-tuned for specific tasks to adapt to new domains and datasets.

**Multimodality Capabilities:** Some modern LLMs can process images and audio, in addition to text, making them highly versatile.

### Fundamental Concepts in LLMs

There is no entry barrier to starting to work with an LLM; you just have to provide input in plain English, and it will give you the output. That’s it!

Just in case you have never interacted with an LLM, simply visit the ChatGPT website and ask any question that comes to mind, and it will respond. Usually, LLMs also support multilingual input and output, allowing you to communicate in languages other than English. Let us understand some key concepts you should know while working with LLMs.

### Prompt

It is simply the input or instruction you provide to the model to get a response. It’s like asking a question, giving a command, or providing context to guide the model’s output, as illustrated in Figure 1-1.

A prompt can be anything:

**A Question:** “What is the capital of France?”

**A Command:** “Write an essay on global warming.”

**Context or Partial Sentences:** “Once upon a time, there was a …”

**Structured Input:** JSON-like formats, code snippets, or specific instructions.

![](images/page_26_image_1.jpg)

Figure 1-1. Prompt input to a large language model

The quality of the prompt plays a big role in guiding an LLM to generate the desired output. Writing effective prompts is more of an art, and it has given rise to a new field called Prompt Engineering. This field focuses on best practices and strategies for designing prompts that can produce quality responses from LLMs.

### Token

A “token” is a unit of text that the LLM processes while generating both input and output. It is an important concept because tokens are used to measure the work done by an LLM. The paid LLM providers charge users based on total token usage for processing both input and output.

Tokens can represent words, parts of words, or even individual characters, depending on the language and the tokenization method used by the LLM. The way tokens are calculated can vary between different LLMs, as each LLM may use its own tokenizer. This means the same input text might result in a different token count depending on the tokenizer used by the model.

### Tip It is important to keep track of token usage in an LLM application and, if required, optimize the input prompts and output generation to keep costs under control.

We are not going to dive deep into various tokenization strategies; instead, let me show you some examples to help you visualize tokens.

Table 1-1 shows how tokens are generated by using a few popular tokenization methods for the sample sentence: “Unbelievably, the AI-generated text-writing is impressive!” Notice that the token count varies depending on the tokenization method.

Table 1-1. Examples of Different Tokenization Methods

| Tokenization Method | Tokens | Token Count |
| --- | --- | --- |
| Word tokenization | [“Unbelievably”, “,”, “the”,“Al-generated”, “text-writing”, “is”, “impressive”, “!”] | 8 |
| Subword | [“Un”, “##believably”, “,”, “the”, “Al”,“-”, “generated”, “text”, 13 |  |
| tokenization | “-”, “writing”, “is”, “impressive”, “!”] ["U”,"n"”, "b”, “e”, "I”, "I”, "e”, "V”, “a”, "b”, “l”,“"y"”, ",”, ““, | 58 |
| Character tokenization | ，，"t”,“"h”, “e”,““,“A”,“"l”, “-”,“g”,“e”,"n”, “e”, "r”, “a”, “t”, “e”,"d”,““, “t”,“e”,“x”,“t”,“-”,"w"”,"r”,“i”,“t”,"”,"n”,“g”, |  |
| Byte Pair Encoding (BPE) | “",“i”,“S”,“", “”,“"m”,"p”,"r”,“e”,“S”,“s”, “"”,"v”,“e”,“!”] [“Un”, “believable”, “ly”, “ the”, “ Al”, “-”, “generated”,“ J ,，text”, “-”, “writing”, “ is”, “ impressive”, “!”] | 14 |
| GPT tokenization | [“Un”, “believably”,“",”, " the”, “ Al”,“-”, “generated”, “ text”, , ",' “-”, “writing”, “ is”, “ impressive”, “!”] | 13 |
| Special tokens | [“&lt;BOS>”, “Un”, “believably"”,“",”,“ the”, “ AI”,“-”, “generated”,“ text”, “-”, “writing”, “ is”, “ impressive”, “!”, | 15 |

### Note For building an LLM application, it is not really required to know the underlying tokenization method used by the LLM. I of token usage for billing purposes in the case of paid LLMs.

### Context Window

The term “context” refers to the tokens the LLM uses to understand context while generating output. “Window” refers to the maximum number of tokens it can pay attention to during a particular inference. Putting it together, the “context window” represents the maximum number of tokens an LLM can refer to while generating output, for understanding the context of a given prompt.

While generating an output sentence, the LLM predicts the next token based on the previous output token plus the input token. Hence, the context window size includes both the input and output tokens. This method is explained in Figure 1-2.

![](images/page_28_image_2.jpg)

Figure 1-2. Context window size includes both input and output tokens

In the early days, the context window of large language models was quite small, but now they are breaking barriers. To give you a perspective, Table 1-2 shows how the context window of OpenAI models evolved from a meagre 512 tokens for GPT-1 in 2018 to a huge 1 million tokens for the GPT-5.4 model in 2026.

Table 1-2. Evolution of Context Window Size of GPT Models

| GPT Model | Year | Context Window (Tokens) |
| --- | --- | --- |
| GPT-1 | 2018 | 512 |
| GPT-2 | 2019 | 1,024 |
| GPT-3 | 2020 | 2,048 |
| GPT-3.5 | 2022 | 4,096 |
| GPT-4 | 2023 | 8,192 and 32,768 |
| GPT-4 and GPT-4o | 2024 | 128,000 |
| GPT-o1 | 2024 | 200,000 |
| GPT-5 | 2025 | 400,000 |
| GPT 5.4 | 2026 | 1 million |

At the time of writing this book, it’s not only the OpenAI models but even the flagship models of Anthropic, Mistral, and Llama have a context window size of more than 200,000 tokens, whereas Google’s Gemini 2.5 Pro boasts an impressive context size of 2 million tokens.

As a thumb rule, it is widely considered that 100 tokens are equivalent to 75 English words in general. This implies that modern LLMs with large context windows can process around 150,000 to millions of words in a single request. But this raises an interesting question: is this even practical, like who interacts with an LLM using a million words in a single request?

Well, there are certain practical use cases for having a large context window size. Let us understand them.

### Use Cases of Large Context Windows

**Useful for Advanced Users:** Large context size enables advanced or technical users to send a huge payload in a single request to the LLM, for example, thousands of lines of code for debugging, big articles for rephrasing, long research papers for summarization, etc.

**Improved RAG Efficiency:** RAG applications internally enrich the input prompt with additional information chunks from external sources, giving the LLM better context for responding. Smaller context window limits might lead to a challenging situation when the retrieved information exceeds the limit. A larger context size enables RAG systems to augment with more relevant information, resulting in higher-quality responses.

**Large Memory Size:** LLMs are stateless by design, meaning they do not retain the memory of previous interactions. Each request is processed as a standalone query. However, applications built on top of LLMs (e.g., ChatGPT) often implement a memory mechanism that maintains conversation history and sends it with each request. This helps the LLM understand the context of the conversation when replying. A larger context window allows longer conversation history to be included in requests, leading to more relevant, context-aware responses from the LLM.

While a larger context window undoubtedly enhances the ability to work effectively with LLMs, does that mean it’s always a good idea to send hundreds of thousands of tokens in a request without any considerations? Certainly not.

There are some challenges associated with large context sizes that must be carefully evaluated while designing the LLM application.

### Challenges with Large Context Windows

**Computational Cost:** Processing a large number of tokens requires significant computational resources, which can slow processing and result in longer response times.

**Network Latency:** Sending a large payload of tokens over the network to the LLM’s API endpoint can also introduce latency and affect response time.

**Information Overload:** Just like humans, LLMs can struggle when presented with too much information all at once. A 2023 paper “Lost in the Middle: How Language Models Use Long Contexts” found that LLMs perform poorly when relevant information is present in

the middle of a long context. Instead, performance is highest when relevant details are placed at the beginning or end of the input context.

So, to conclude, while a larger context window offers significant advantages, it’s important to strike a balance. Overloading the input with excessive context without considering the above challenges can have an adverse impact.

### Model Parameters

Every large language model comes with parameter settings to control its behavior when invoked programmatically. While some parameters may be model-specific, many parameters are similar across models. In this section, we will cover parameters commonly used to influence model responses.

**Caution** The parameters covered in this section are not the same parameters that represent the model size we discussed at the start of this chapter. Both are conceptually different.

**Temperature:** It controls the randomness of the LLM output. In OpenAI, its allowed value ranges from 0 to 2. A lower value closer to 0 (e.g., 0.2) makes the output more deterministic. In contrast, a higher value, close to 1 (e.g., 0.9), makes the output more random, which is good for creative purposes such as content generation.

**Top-k:** While generating a response, the model samples the next token (of output) from a pool of probable tokens. This parameter restricts the model to sample from only the Top-k probable tokens. It can take any numerical value greater than or equal to 1. A value of k=1 will limit an LLM to choose the token with the highest probability, making the output deterministic, whereas a higher value, for example, k=100, instructs the LLM to sample from the 100 most probable tokens, allowing for greater diversity.

**Top-p:** This is similar to Top-k, but here the model samples tokens from a pool of tokens whose cumulative probability is p. Since it refers to probability, it ranges from >0 to ≤1.

Here, a higher value of p allows the model to sample from a more diverse pool of tokens, hence generating creative responses. On the other hand, a lower value of p limits the model’s choice to a restricted set of tokens, resulting in more focused or less diverse output. This sampling technique is also known as Nucleus Sampling.

**Frequency Penalty:** This parameter restricts the model from generating the same word multiple times by reducing the probability of tokens that have already appeared earlier in the output. In OpenAI models, its value ranges from –2 to 2. A positive value close to 2 strongly penalizes repeated words, forcing the model to generate more diverse tokens, which is good for creativity. A negative value near –2 will lead to greater tolerance for word repetition, yielding less creative but more focused output.

v) **Presence Penalty:** In the Frequency Penalty parameter discussed above, the tokens are penalized proportionally to their frequency. But in this parameter, tokens are penalized equally, regardless of their occurrence count. Here also, the value ranges from –2 to 2 in OpenAI models, and a positive value is good for creativity, while a negative value is ideal for focused responses.

**Max Tokens:** This parameter can be of any numerical value and refers to the maximum number of tokens a model can generate in the output. This helps control the verbosity of model responses and makes them answer the point. It can also be useful in summarization tasks by explicitly limiting the output size by the Max Tokens value.

**Stop Sequence:** This parameter takes a string value and instructs the model to stop generating output if it encounters a token matching that string. It can be a character, a word, or even a special character like newline (\n). This is useful for preventing objectionable words from appearing in the output, for implementing application logic, etc.

### Important Points to Consider

Not all parameters discussed above are supported by every LLM. You should check their documentation to identify the supported list of parameters.

The value or range for certain parameters might differ depending on the LLM provider. The range of supported OpenAI parameters is mentioned above for your reference.

Don’t go overboard in working with every parameter simultaneously unless you have a clear understanding of what you are doing. Otherwise, it can degrade the quality of the response or produce unwanted output.

**Note** We will see some of the above parameters in action while working with models using LangChain in Chapter 3.

### Landscape of Language Models

![](images/page_33_image_7.jpg)

Figure 1-3. Landscape of language models

Now that you have a foundational understanding of working with LLMs from the previous section, let’s shift our focus to exploring the broader language model landscape in general as illustrated in Figure 1-3. This is important so you can select the right model for your use case from the thousands of models available on the market now.

### Based on Characteristics

### Completion Models

The first generation of LLMs released by providers like OpenAI and Anthropic were primarily text completion models. These models accept text as an input prompt and predict the completion of the text as output. Prominent examples of such models include OpenAI’s GPT-3 and GPT-3.5, as well as Anthropic’s Claude v1 and Claude v2.

However, these completion-based LLMs have now become legacy in favor of a new type of LLMs classified as Chat Models.

### Chat Models

The chat-based models take input prompts in message format and send back a response as a message. This enables a more interactive conversation experience with the LLM, becoming a new industry standard.

Almost all new LLMs released by popular providers nowadays are chat models, whereas the older completion models have been mostly marked as legacy by them. They recommend stopping the use of completion models and migrating to chat-based models for a better experience.

### Reasoning Models

These are the latest generation of large language models, which are an extension of Chat Models but specialize in breaking down complex problems into multiple steps, reasoning through them, and solving them to achieve the intended task. This is useful for solving complex problems in fields such as science, maths, research, and coding.

The first Reasoning Model, called o1, was released by OpenAI in September 2024. In January 2025, DeepSeek from China created quite a buzz by open-sourcing its own Reasoning Model R1 that surpassed o1 models in performance benchmarks. It’s quite evident that there is a new shift happening in the LLM ecosystem toward Reasoning Models now.

### Based on Size

### Large Size

OpenAI’s GPT-3, with 175 billion parameters, was the pioneering large language model when it was released in 2020. It set the stage for modern LLMs that we know today. Since then, the size of language models has increased exponentially. For instance, Meta’s Llama 3.1 has 405 billion parameters, and DeepSeek R1 has 671 billion parameters while writing this.

OpenAI and Anthropic have not disclosed the parameter counts for their flagship models, GPT-5 and Claude Opus, but estimates place them at more than a trillion parameters.

### Small Size

As large language models (LLMs) began to dominate the landscape, the need for lighter yet efficient models became apparent. The community felt the need for models that could run on local machines without requiring high-end GPUs—or even just on CPUs. To address this, quantization techniques were developed to make open source LLMs run with lower memory and computational requirements by reducing the precision of model weights.

Identifying this gap, Microsoft released the state-of-the-art small language model (SLM) Phi-1 in 2023, with 1.3 billion parameters. They have since expanded the Phi series with Phi-2 (2.7B), Phi-3 (3.8B), and Phi-4 (14B), establishing themselves as leaders in the SLM space.

This has also influenced other providers to enter the SLM landscape, and it is now common to see SLM versions of LLMs in new releases. Notable examples include Mistral (7B), Llama 3.1 (8B), Llama 3.2 (1B, 3B), Gemma (2B, 7B), Gemma 2 (2B, 9B), and DeepSeek R1 (1.5B, 7B, 8B, 14B).

Although there is no strict definition of what qualifies as an SLM, the key characteristic is that these models are small enough to run on modest hardware, enabling users to run them on their systems. It is usually observed that models with up to 10B–14B parameters can run efficiently on powerful CPUs or low-end GPUs, which can be considered the upper boundary of SLMs.

### Medium Size

Currently, the term “Medium Language Model” (MLM) is not widely accepted, but several models now exist having parameter counts between those of SLMs and LLMs. Prominent examples include Gemma 2 (27B), Mistral (22B, 24B), Llama 3.3 (70B), Qwen (32B, 72B), and DeepSeek R1 (32B, 70B).

With more parameters, these models offer better efficiency than SLMs while requiring significantly less compute than LLMs. They are filling the wide gap between SLMs and LLMs, and we can expect more models in this category to emerge in the near future.

### Based on License

### Open Source

These models are fully available for public use, customization, and commercial purposes. They can be downloaded and run locally or accessed online through platforms like Hugging Face or cloud providers (if supported). Needless to say, such models are widely embraced by the open source community. Popular examples include Falcon models, Microsoft Phi series, Google Gemma, and select Mistral models.

### Non-commercial Open Source

Although open source for research and general use, some LLM providers may impose restrictions on commercial use. For example, Llama prohibits commercial use in products having more than 700 million active monthly users.

### Closed Source

These models are fully proprietary, meaning their weights are not publicly available. Users can access them only through the provider’s API, typically via a paid plan, though some may offer a free tier. OpenAI and Anthropic are popular providers of such proprietary models that require payment to use their APIs. Google Gemini, while also closed source, provides a free tier for using its APIs.

### Based on Access

### API Access

Proprietary models are usually available to developers through API endpoints of providers or their partners. For example, OpenAI models are available through their own endpoints or through the Microsoft Azure platform.

Some open source models are also available through Hugging Face serverless inference endpoints for free. Although not recommended for production use, it can be a good place for experimenting. For example, certain models of Mistral, Llama, and Phi are available for free inference through Hugging Face.

### Local LLM

You can also download open source LLM weights to run them locally on your computer or server. However, this requires a system with sufficient RAM, CPU, and GPU resources.

Running extremely large models with over 100 billion parameters, such as Llama 405B, is impractical on most personal machines. At best, you may be able to run SLMs like Mistral 7B or mid-sized LLMs such as Falcon 40B or Gemma 27B, depending on your hardware capabilities.

Local LLMs are a good option if you don’t want to send sensitive information over the internet to API endpoints of other LLM providers.

### Managed Cloud

Popular cloud providers now offer managed platforms for working with various LLMs. Notable examples include AWS Bedrock and Azure AI Studio. Hugging Face also provides an option to deploy dedicated model endpoints from its repository.

Though they come at a cost, these services are useful when running LLMs locally isn’t feasible due to infrastructure limitations.

### Online Chat Interface

Some LLM providers offer access to their proprietary models through their online chat interfaces under freemium plans. The most popular examples are OpenAI’s ChatGPT and Anthropic’s Claude.ai, both of which allow users to interact with their models online.

These are good for online interaction only and cannot be used for any programmatic implementation.

### Based on Modality

### Text Only

These are the de facto LLMs that support only textual input and provide output. The majority of language models in the market belong to this category.

### Multimodal

These are the new generation of models that support text, image, and audio in the input prompt. This has opened up a whole lot of possibilities for building creative, practical apps to address real-world problems. OpenAI’s GPT-5 models, Google’s Gemini, Meta’s Llama 3, and Anthropic’s Claude 3 are popular examples of multimodal models.

### Based on Purpose

### General-Purpose Models

Most LLMs are designed to excel in a wide range of general-purpose tasks, such as content creation, summarization, general Q&A, coding, etc. They also possess knowledge across various fields, such as science, history, geography, and philosophy. All this makes them well-suited for everyday assistance.

### Coder Models

Although most of the general-purpose LLMs and SLMs excel in coding tasks, some models specialize in coding only. Meta’s Code Llama, Hugging Face’s StarCoder, Google’s CodeGemma, and DeepSeek Coder are some popular examples of such models.

### Domain-Specific Models

Although general LLMs have knowledge of various domains, they can lack in-depth expertise in a particular field, industry, or subject area. This is because they are trained on publicly available internet data. Any data or process that is internal to an industry or organization is not within the model’s knowledge.

This has given rise to a new trend in which organizations are training or fine-tuning models using domain-specific data, such as banking, telecom, and insurance. In this case, they are mostly focusing on domain-specific SLMs rather than LLMs because they are easier to train and deploy.

### Overview of RAG

RAG stands for Retrieval-Augmented Generation and has grown in popularity along with the rise of LLMs. In this section, we will understand the motivation behind the RAG technique and how it works.

### Motivation for RAG

Like any Machine Learning model, LLMs carry certain risks, including bias, lack of explainability, and ethical and data privacy concerns. While these are important issues to address, let us discuss the practical shortcomings of LLMs from an application design perspective.

### Shortcomings of LLMs

**Lack of Latest Information:** LLMs are trained on static data, so they cannot provide real-time information on topics such as the latest news, current affairs, weather, or stock market updates. Each model has a cut-off date based on its training data, so it cannot answer questions about events that occurred afterward.

This is a major reason why a search engine like Google, which can provide the latest information, cannot be easily replaced by LLMs despite all the hype around them.

**Lack of Custom Information:** Since LLMs are trained primarily on public data, they lack the context of an organization’s internal and confidential information, such as policies, project details, commercial data, and strategic plans. As a result, LLMs cannot be used out of the box for internal enterprise applications.

**Hallucination:** Large language models sometimes generate false information with high confidence. They can create imaginary events, facts, knowledge, or studies and convincingly present them to users. This is known as hallucination, which can be quite misleading.

The chances of hallucination increase when, due to the above reasons, the model lacks information in its training data, yet it still tries to provide an answer. So it is important not to take their answer at face value always.

### How to Add New Information to LLMs

In the previous section, we understood that LLMs struggle when asked for information not present in the training data. This makes it challenging to work with them for many practical use cases. Let us understand the options we have for adding new information to an LLM.

### 1. Retraining a Model

Retraining involves updating the model by training it from scratch on a new dataset that includes the latest information or desired information.

### Advantage:

• The model becomes fully up to date with the latest information.

### Disadvantages:

Retraining an LLM is extremely resource-intensive, requiring high computational power and millions of dollars in investment, and is usually done only by LLM providers.

Frequent retraining is not a practical solution for keeping models up to date due to the high investment required.

### 2. Fine-Tuning

In this technique, the pretrained model is trained with domain-specific data or recent data to update only a small subset of parameters.

### Advantages:

Since no full training is involved, this process is less resourceintensive and takes less time.

It is possible for anyone to fine-tune models with their custom dataset.

Fine-tuning can be done periodically every few months to keep the model up to date.

### Disadvantages:

Depending on model size and the amount of training data, this approach might still require high-end GPUs, which can be expensive for some people.

Fine-tuning is impractical for incorporating real-time information in model responses.

### Retrieval-Augmented Generation (RAG)

As we saw in the previous section, LLMs are trained on static data, and it is not practical to retrain or fine-tune them regularly with new data. To address this issue, the community began adopting RAG.

RAG is a technique in which an LLM input prompt is enriched with contextual information retrieved from external systems at runtime.

This external information can be fetched from APIs (for real-time weather, stock prices, news, etc.) or systems like vector databases (DBs), traditional DBs, search engines, etc. With this additional context, the LLMs can generate high-quality responses with better accuracy. Figure 1-4 shows a high-level overview of a typical RAG system.

![](images/page_41_image_8.jpg)

Figure 1-4. Retrieval-Augmented Generation (RAG)

### Advantages:

Enables the model to generate answers in real time, using current or custom information without modifying the model itself.

As no training is involved, there is no requirement for GPUs.

The technique is flexible and scalable with considerably little investment.

### Disadvantages:

It requires integration with a reliable, retrievable system because the accuracy of the LLM answer depends on the accuracy of the retrieved contextual information.

It adds latency to LLM responses due to the extra retrieval step in between.

**Note** Training and fine-tuning of LLMs are beyond the scope of this book.

### Overview of AI Agents

The phenomenal success of large language models has sparked a new wave of excitement around AI Agents. This may look like a new buzzword; however, the idea of AI Agents is not new and has been at the heart of Artificial Intelligence for many decades. Let us take a quick overview of agents in this section.

### What Is an Agent

An agent is a system that has the cognitive ability to perceive its environment, make autonomous decisions, and take actions accordingly. The concept of AI Agents dates back to the 1950s and 1960s, when researchers envisioned creating machines that could mimic human intelligence. Over the years, researchers have tried to realize the philosophy behind AI Agents through different areas such as Rule-Based Expert Systems (1960s–1980s), Reinforcement Learning Agents (1980s–till date), and AI Robotics (1980s–till date).

Research in AI Agents overlaps with fields such as Computer Vision, Natural Language Processing (NLP), Classical AI, and Machine Learning. As these individual fields have advanced over the years, so too have the research and implementation of AI Agents. Let us see some examples of AI Agents over the years:

In 1966, a chatbot named ELIZA could simulate human-like conversation using rule-based pattern matching.

In the 1970s, an expert system, MYCIN, could diagnose bacterial infections using a rule-based knowledge base.

In 1997, an IBM AI Deep Blue defeated world chess champion Garry Kasparov, garnering mainstream attention. Internally, it used a classical AI algorithm called Minimax.

In 2016, AlphaGo, an AI that could play Go, defeated Go champion Lee Sedol by using Reinforcement Learning and Deep Learning. This major advancement was highly publicized because Go was considered a hard problem in AI till that time.

Since 2010, there has been significant progress in autonomous vehicles by companies like Tesla and Waymo, driven by advancements in Computer Vision, Deep Learning, Reinforcement Learning, Lidar, and other sensors.

Amazon Alexa and Google Home Assistant devices are also personal assistant agents that have become quite popular over the last ten years. They rely heavily on natural language understanding for interpreting users’ intent in their voice commands.

### Understanding LLM Agents

There is renewed excitement around AI Agents because LLMs have unlocked the possibility of creating new types of agents that was not possible before. You can visualize an LLM Agent as depicted in Figure 1-5. Let us understand this in detail in the next section.

![](images/page_44_image_1.jpg)

Figure 1-5. Visualization of modern LLM Agents (Generated by AI)

### Agent's Brain

Modern LLMs can understand and generate natural language with remarkable accuracy. They can also perform complex reasoning and analysis and even interpret images. So creating an agent that uses an LLM as its “brain” for cognitive abilities can take the AI game to the next level.

### Agent's Tools

Only cognitive ability alone isn’t enough—an agent must also be able to perform an action. This is where the concept of **tools** comes in. Tools are essentially functions or APIs that agents can invoke to interact with the external world. A tool can be as simple as a calculator function or as advanced as an API for booking travel or placing online orders.

An agent can have multiple tools at its disposal, like a toolkit. It can use the “LLM brain” to understand the context for deciding which tool to use from the toolkit and how.

### Multi-agent Systems

A multi-agent system (MAS) is a system where multiple agents operate in a shared environment and interact, cooperate, or compete to achieve individual or collective goals.

The idea is to assign each agent a specific role, equip them with the right tools, and let them collaborate dynamically, just like a real team. For example, imagine building an end-to-end automated content generation system with different agents handling different tasks:

• A **Writer Agent** generates the article based on a given topic.

An **Editor Agent** reviews the content to ensure it meets quality and SEO standards.

A **Publisher Agent** has access to an API to publish the article on a website.

Just like in a real-world workflow, there can be multiple iterations between Writer and Editor Agents to refine the article until it’s good to go. The Editor Agent then sends it to the Publisher Agent to make the article live on the website. Figure 1-6 captures this workflow between agents.

![](images/page_45_image_6.jpg)

Figure 1-6. Sample multi-agent workflow

This is just a basic example, but multi-agent systems can be designed in many different ways, depending on the complexity of the workflow. Additionally, other features can be incorporated into the architecture, such as Human-In-The-Loop and Memory.

### Real-World Application of LLM Agents

The first thing we need to understand is that LLMs will not disrupt every use case built with earlier agent types. For example, in autonomous cars, LLMs cannot replace Reinforcement Learning for real-time decision-making on roads.

Below are some real-world use cases of LLM Agents:

**Business Automation:** Agents for automating internal processes to improve productivity and turnaround time

**Market Research:** Agents for tracking market trends and creating research reports, along with new strategies

**Stock Research:** Agents for tracking the performance of stocks and recommending a Buy or Sell call

**Customer Support:** Agents for engaging in real conversations with customers to answer their queries or solve their problems

**Personal Assistant:** Agents that can assist in your daily work, like fetching the latest news, booking cabs, placing online orders, etc.

### Summary

Here are the key takeaways from this chapter:

The key concepts for working with LLMs are prompts and context windows.

When working with LLMs programmatically, there are several parameters that influence their output, such as Temperature, Top-k, Top-p, Frequency Penalty, Presence Penalty, Max Tokens, and Stop Sequence.

The language model landscape varies based on size, licensing, access type, modality, and purpose. Completion models are becoming legacy, being replaced by Chat models, and a new trend of Reasoning Models is picking up.

Models have inherent limitations, such as relying only on trained data, lacking external knowledge, and hallucinating.

Techniques such as fine-tuning and RAG help address the limitations outlined above in LLMs.

AI Agents, powered by LLMs and tool integrations, are unlocking new possibilities in automation and intelligent workflows across industries.

## Introduction to LangChain

### Introduction

In this chapter, we will introduce LangChain, which has become one of the leading frameworks for developing robust RAG and Agentic applications.

By the end of this chapter, you will

• Understand the history and evolution of LangChain.

• Learn the current landscape of LangChain.

Go through the LangChain architecture to understand the core components and ecosystem.

### Evolution and Landscape of LangChain

LangChain has undergone a significant transformation since its inception. What started as a single framework has rapidly evolved into a full-fledged startup offering a suite of frameworks and tools for building enterprise-grade LLM applications. Its rapid expansion aligns with the overall pace of growth in the LLM industry over the last few years.

Therefore, to understand the overall LangChain landscape, it would be helpful to examine its evolution and philosophy since its inception.

**Tip** If you are not interested in the evolution details of LangChain, you may just skim through it to take an overview.

### Early Days and Success

LangChain was founded in October 2022 as an open source side project by Harrison Chase for creating LLM applications. The goal was to simplify the integration and orchestration of various components around LLMs through its Python SDK.

By December 2022, the industry was already abuzz with the disruptive potential of LLMs after ChatGPT’s successful launch a few weeks earlier. Enthusiasts started building toy applications, while businesses began exploring serious proof-of-concept (PoC) projects, particularly in Retrieval-Augmented Generation (RAG). As experimentation with LLM applications gained momentum, developers began adopting LangChain to build prototypes.

LangChain offered seamless integrations with various data sources, vector DBs, and LLMs through its standardized interfaces. All these components could be tied together in what they called “chains,” and you could easily plug and play with integrations with minimal changes. It became a perfect platform for experimenting with quick prototypes.

To top it off, LangChain also offered agents that could perform some cool end-to-end activities using LLMs and tools with minimal coding. This opened up a world of possibilities for building intelligent applications with LLMs.

The timing could not have been better, and LangChain began to see a major increase in its user base through word of mouth. By the end of December 2022, its GitHub repository had already reached thousands of GitHub stars. Figure 2-1 captures this exponential growth of stars in LangChain’s GitHub repository.

![](images/page_50_chart_1.jpg)

Figure 2-1. GitHub stars of the LangChain repo from December 2022 to April 2026

To help him meet the expectations of its rapidly expanding user base, Harrison Chase quickly onboarded Ankush Gola as a co-founder of LangChain in December 2022.

### JavaScript Version

In February 2023, LangChain expanded its reach beyond Python by launching a JavaScript version, making it accessible to a wider developer community. Subsequently, all core functionalities and features of LangChain were made available in both languages.

### Criticisms

While many developers were initially excited about using LangChain to simplify LLM application development, they quickly ran into serious challenges. The framework wasn’t quite production-ready—there were too many unnecessary wrappers, many of which felt unintuitive, and the poor documentation only made things harder. Since LangChain was undergoing rapid development, mostly through community contributions, there were many teething issues, such as bugs and broken third-party integrations.

### Chapter 2 Introducii

Another major frustration was that LangChain acted as an obfuscation layer, making it difficult to trace how prompts were processed and propagated internally across various components. This turned debugging into a nightmare, often leaving developers with no choice but to dig through LangChain’s source code just to figure out what was going on under the hood.

### Turning into a Startup

Despite the criticism, LangChain remained the go-to framework for beginners, and its popularity continued to grow exponentially. By April 2023, its GitHub repository had surpassed an astonishing 25,000 stars. That same month, LangChain secured \$10 million in seed funding, marking its transition from an open source project to a full-fledged, investor-backed startup.

With fresh funding and a growing team, LangChain quickly shifted gears to address its main criticism: that it was good only for prototyping and not ready for production. Over the next few months, the team started rolling out significant updates and new offerings to address the concerns.

### LangSmith

In July 2023, LangChain took a major step to transition from just a framework to becoming a product company with the launch of LangSmith—an observability platform built on a freemium pricing model. This marked their first attempt to remove the “just for prototyping” label. In their announcement blog, they stated that LangSmith would “help developers close the gap between prototype and production,” signaling their commitment to making LangChain a production-ready ecosystem.

With LangSmith, developers can now integrate their LLM applications for tracing, logging, and debugging through a UI. This wasn’t just a significant step toward increasing explainability within LangChain; it was also a strategic move to attract enterprise clients via the LangSmith Enterprise plan. What makes LangSmith even more compelling is that it can be used independently of LangChain as a completely standalone product.

### LangChain Expression Language (LCEL)

In August 2023, LangChain introduced LangChain Expression Language (LCEL), a new declarative syntax that allowed developers to create chains using the pipe (|) operator. This marked a significant shift from the older approach, which relied on various chain classes. The goal was to provide a flexible way to compose different components by using LCEL.

However, LCEL’s syntax of the pipe (|) operator and its Runnable protocol appeared complicated to many. Due to its steep learning curve, LCEL was not widely adopted.

After the release of v1.0 (October 2025), LCEL and the Runnable protocol have become the internal engine of LangChain. Users no longer need to know these concepts to work with LangChain.

### LangServe

In their continued attempt to be seen as production-ready, LangChain introduced LangServe in October 2023. It was designed to make deploying chains, agents, and runnables as “production-ready APIs” as per their blog. Apart from creating API endpoints, LangServe also included a web playground that allowed users to experiment with different configurations, widgets, and a chat-focused mode.

The community welcomed this addition to the LangChain ecosystem. However, LangChain discontinued LangServe within a year and recommended that users adopt the LangGraph Platform instead (more on that later).

### LangChain Templates

October 2023 also saw the launch of LangChain Templates, a platform that allowed developers to publish and share their LangChain apps as ready-to-use templates. The idea was to let users quickly spin up an application using LangServe and the LangChain CLI, leveraging templates built by others.

While the concept seemed promising, it was quietly discontinued later.

### LangGraph Framework

In January 2024, LangChain introduced LangGraph, a new framework for building agents as graphs. One of its key advantages was the ability to create cyclic loops,

something that wasn’t possible with the LangChain LCEL. LangGraph offered streaming support, a persistence layer for agent memory, and built-in mechanisms for Human-In-The-Loop interactions.

Overall, LangGraph received a largely positive response from users, many of whom liked it due to the fine-grained control it offered for developing agents. In October 2025, v1.0 of LangGraph was released, marking a significant milestone in its success.

### Architectural Revamp

In December 2023, LangChain announced a roadmap for a complete architectural overhaul. The goal was to improve development and maintainability by splitting the monolithic LangChain package into multiple modular packages.

Over the next three major releases—v0.1 (January 2024), v0.2 (May 2024), and v0.3 (September 2024)—LangChain systematically refactored its architecture, phased out legacy chains in favor of LCEL, replaced traditional agents with LangGraph, and deprecated numerous redundant wrappers. These three releases helped to reduce redundancy and improve maintainability of the LangChain framework.

Then, in October 2025, the major release of LangChain v1.0 was made, in which LCEL and Runnables were moved to the background as the core engine. And the users were given a simple wrapper of the agent to work with.

Although these releases introduced many breaking changes, honestly, the overall revamp was necessary to ensure LangChain’s long-term stability and scalability. But to ensure backward compatibility, most of the legacy features of LangChain have been moved to a separate package, langchain-classic in v 1.0.

### LangGraph Cloud

With the stable v0.1 release of LangGraph in June 2024, LangChain introduced LangGraph Cloud, integrating it within the LangSmith platform. LangGraph Cloud consists of two key components:

**LangGraph Server**: A scalable and fault-tolerant deployment solution for running agents at scale. It extends the core LangGraph framework with advanced features such as double-text detection, asynchronous background jobs, and cron jobs.

**LangGraph Studio**: A dedicated IDE for visualizing Agentic workflows, debugging interactively, and refining LangGraph-based applications with an intuitive UI.

### LangGraph Templates

Similar to LangChain Templates, in September 2024, the team announced LangGraph Templates, which allowed users to quickly get started with prebuilt agent templates within LangGraph Studio. However, it has also been discontinued silently now.

### LangGraph Platform

In October 2024, LangChain announced the rebranding of LangGraph Cloud to the LangGraph Platform, which now includes LangGraph Server, LangGraph Studio, a CLI, and an SDK. The platform follows a freemium model and offers multiple deployment options: Self-Hosting, SaaS, or Bring Your Own Cloud (BYOC) for enterprise users.

However, in October 2025, the LangGraph Platform was merged into LangSmith.

### Deep Agents Framework

In July 2025, the LangChain team announced a new framework, Deep Agents, for creating agents for doing complex long-running tasks that require multiple steps. It has been built on top of the LangChain framework and is undergoing rapid development.

The Deep Agents framework has received a positive response from the community. As of May 2026, v0.6 of Deep Agents has been released.

### Sunset of the LangChain Community Package

The langchain-community package was a strong pillar of LangChain in its early days, which hosted hundreds of integrations and utilities contributed by the community. In May 2026, the langchain-community package was officially deprecated, and in June 2026 its GitHub repository was archived. It was explained that most of the major integrations now exist in their own standalone partner packages. Also, with the rise of coding agents and MCP, it is now easier for developers to implement functionalities locally in their system than using langchain-community offerings. This, coupled with maintenance

### Chapter 2 Introducii

overhead, led to the decision to close this legendary package built by the community. However, for backward compatibility, all modules of langchain-community now exist in the langchain-classic package.

### Overall Timeline

**October 2022**: Harrison Chase creates a side project, **LangChain,** as a Python-based orchestration and integration framework for LLM applications.

**December 2022**: ChatGPT goes viral, leading to a surge in LangChain’s user base. Within two months, it gains thousands of GitHub stars. **Ankush Gola joins as co-founder** to manage LangChain.

**February 2023**: LangChain releases its **JavaScript version** to expand its user base.

**April 2023**: LangChain **crosses 25,000 GitHub stars** and secures **\$10 million in seed funding**.

**July 2023**: They launch **LangSmith**, a SaaS observability platform for LLM applications, with a freemium pricing model.

**August 2023**: **LangChain Expression Language (LCEL)** is introduced, a declarative syntax for composing components using pipe operators.

**October 2023**: **LangServe** is released, allowing the deployment of chains, agents, and runnables as production-ready APIs. They also launch **LangChain Templates**, allowing developers to share and reuse LangChain applications.

**January 2024**: The first stable version of **LangChain v0.1** is released, featuring a major architectural redesign that splits LangChain into multiple internal packages. The LangGraph framework is also announced, enabling graph-based agent workflows with greater control.

**May 2024**: A new version of **LangChain v0.2** is released that continues internal refactoring and deprecates many legacy wrappers, chain classes, and agents, favoring LCEL and LangGraph.

**June 2024**: The first **LangGraph v0.1** stable release is done. They also launch **LangGraph Cloud** within LangSmith, featuring LangGraph Server (for scalable agent deployment) and LangGraph Studio (for visualization and debugging).

**September 2024**: **LangChain v0.3** is released with further improvements. **LangGraph Templates** is introduced to enable sharing and reusing agent workflows within LangGraph Studio.

**October 2024**: LangGraph Cloud is rebranded as the **LangGraph Platform**, which includes LangGraph Server, LangGraph Studio, a CLI, and an SDK.

**July 2025**: LangChain announces its third framework, Deep Agents v0.1, for running long-running, multi-step, complex tasks.

**October 2025**: **v1.0 of LangChain and LangGraph** is released. The prebuilt ReACT Agent is moved from LangGraph to LangChain as a high-level agent wrapper. Many features and modules are marked legacy and moved to the langchain-classic package for backward compatibility. The LangGraph Platform is merged into LangSmith as a single unified SaaS platform.

**May–June 2026**: **v0.6 of Deep Agents** is released. Also, the popular langchain-community package is deprecated, with all of its modules migrated to the langchain-classic package.

### Summarizing the Current Landscape

As you can see in Figure 2-2, in just two years, LangChain has transformed from a single framework into a full-fledged ecosystem. As a company, it now offers four main products at the time of writing this book:

**LangChain Framework (Open Source)**: The original framework for building RAG and Agentic applications through high-level integrations and wrappers

**LangGraph Framework (Open Source)**: A low-level graph-based framework for creating Agentic workflows

**Deep Agents Framework (Open Source)**: Framework built on top of LangGraph for creating complex agents that include multi-step planning

**LangSmith (Proprietary)**: A platform for observability, deployment, and managing Agentic applications at scale

![](images/page_57_image_4.jpg)

Figure 2-2. Current landscape of the LangChain company

### Guide for Selecting a LangChain Solution

As a beginner, you might wonder where to start in the LangChain ecosystem and whether you should explore all its solutions. Here’s a straightforward guide to help you select the right one for your needs.

### LangChain (Framework)

Start here if

You’re new to LLMs and have little to no experience in building LLM applications.

You want to quickly prototype Agentic and RAG applications.

You need to integrate various data sources (documents, APIs, databases) into your LLM workflows.

You’re building an enterprise-grade LLM application and need a robust development framework.

### LangGraph (Framework)

Choose this if

Your desired Agentic workflow involves complex logic, including loops, feedback mechanisms, or cyclic graphs.

You need more flexibility and fine-grained control than what LangChain alone provides.

You’re working on a multi-agent system.

### Deep Agents (Framework)

Go for this if

You are already comfortable with LangChain and LangGraph frameworks.

You need to design agents capable of complex multi-step task planning.

### LangSmith

Select this if

You have some experience with LLM apps and need observability tools, such as logging, tracing, and debugging.

You need to deploy, manage, and scale Agentic or LLM applications in an enterprise setting (SaaS, self-hosted, or on-prem).

You’re evaluating or implementing an enterprise-grade LLMOps platform for production monitoring.

**Tip** For most beginners, the LangChain framework is the best starting point. Other solutions will become relevant as your project's complexity grows.

### Is LangChain Production-Ready?

If you search this question online, you’ll find plenty of forums and blogs arguing that LangChain isn’t suitable for production. But don’t be discouraged—most of these opinions date back to 2023, when LangChain indeed had reliability issues. In fact, until early 2024, as an architect myself, I even advised teams against using LangChain in production. Instead, I encouraged them to implement LLM workflows in Python from scratch to keep life simple.

Back then, I also had a similar opinion that LangChain was a chaotic mix of unreliable integrations, excessive wrappers, and a poorly maintained code repository. The documentation was also ambiguous, adding to the frustration. As an architect, I simply didn’t have enough confidence to recommend it for enterprise-level production systems.

What changed my opinion?

Why am I now writing this book and promoting LangChain?

Because it has evolved significantly, and I believe it is finally in the right space now to be considered production-ready. Here’s why:

**Major Architectural Overhaul**: Between v0.1 (January 2024) and v1.0 (October 2025), LangChain refactored its architecture, removing unnecessary wrappers and improving maintainability.

**Official Integration Partners**: LangChain now collaborates directly with major third-party providers, including OpenAI, Anthropic, Hugging Face, AWS, and Redis, to jointly maintain integrations, reducing the risk of breaking changes in production.

**Thoughtful Vision**: They recognized the limitations of the LangChain framework in creating complex multi-agent applications. Instead of overcomplicating LangChain, the team developed LangGraph as a separate framework for creating agents. This decision demonstrates their clear, thoughtful vision.

**Enterprise Adoption**: LangChain is aggressively targeting enterprise adoption with its proprietary product LangSmith. This is helping them to position LangChain in the market as a viable enterprise solution for building Agentic applications.

**Active Community Engagement**: LangChain actively engages with the broader community behind it and incorporates their feedback to implement changes and features they suggest.

Overall, the current state of LangChain instils far more confidence than it did in 2023. Also, the Google Trends data in Figure 2-3, taken from the start of 2023, shows that LangChain’s popularity has only increased over time. Similarly, LangGraph has also gained popularity continuously since its launch at the start of 2024.

![](images/page_60_chart_4.jpg)

![](images/page_60_chart_5.jpg)

Figure 2-3. The popularity of LangChain and LangGraph from Google Trends (2023–2025)

### Overview of the LangChain Framework

Now that we’ve understood how LangChain, the company, has evolved over time, let us turn our focus to LangChain, the framework. In this section, we will cover the overview of the LangChain framework.

### What Is LangChain

LangChain is an open source framework available in Python and JavaScript that offers high-level abstractions and standardized integrations with various third-party providers for LLMs, vector databases, embeddings, retrievers, etc., along with several utilities and abstractions to streamline the development of production-grade LLM, RAG, or Agentic applications with ease and flexibility.

### Key Components and Utilities

Figure 2-4 shows the key components and utilities offered by LangChain. Let us understand them at a high level:

**Chat Models**: Help to seamlessly work with LLMs of all major thirdparty providers through a standard interface

**Embedding Models**: Convert text into vector representations, enabling semantic relationships between words and phrases

**Vector Stores**: Store embeddings and enable semantic search against natural language queries

**Retrievers**: Fetch relevant information from various sources (vector DBs, documents, websites, etc.) to add context to the LLM response

**Tools and Toolkits**: Functions or APIs used by both LangChain and LangGraph Agents

**Prompt Templates**: Provide reusable templates for different prompting strategies

**Text Splitters**: Utility for splitting large documents into smaller, manageable chunks for efficient vector storage and retrieval strategies

**Document Loaders**: Load documents from various formats or sources into a standard LangChain format

**Agents**: The high-level abstraction class on top of LangGraph for working with the built-in ReACT Agent

**Middlewares**: Allow adding custom functionalities to the agent beyond tools

![](images/page_62_image_1.jpg)

Figure 2-4. Key components and utilities of LangChain

### LangChain Package Ecosystem

LangChain organizes its entire ecosystem in multiple packages for ease of understanding and maintenance. The individual components are explained in detail below.

### LangChain

It is the primary package that serves as the main entry point and automatically installs its dependent packages. It contains classes for models, messages, agents, middlewares, and tools.

### LangChain Core

The langchain-core package contains the core abstractions for components, including vector stores, embeddings, and retrievers. This package is installed automatically when you install the main langchain package.

### LangChain Partner Packages

These are a group of packages of popular integrations jointly managed by the LangChain team and third-party providers. These packages follow the naming convention langchain-{partner\_name} and must be installed individually as needed. Table 2-1 below lists LangChain partner packages and their integrations.

**Caution** This list is not exhaustive, as new partners and offerings may be added or removed over time. It is recommended to check LangChain’s official documentation for the latest support for your preferred partner package.

### List of LangChain Partner Packages

Table 2-1. List of Partner Packages and Their Offerings

| Partner Package | Offerings |
| --- | --- |
| langchain-ai21 | LLMs, Chat Models, EText Splitters |
| langchain-anthropic | LLMs, Chat Models |
| langchain-astradb | Vector Store, Cache, D R |
| langchain-aws | LLMs, Chat Models, E D Loader, R |
| langchain-chroma | Vector Store |
| langchain-cohere | LLMs, Chat Models, E |
| langchain-couchbase | Vector Store, Cache, Chat H |
| databricks-langchain | Chat Models, E |
| langchain-elasticsearch | E R H |
| langchain-exa | RTool |
| langchain-fireworks | LLMs, Chat Models, E |
| langchain-google-genai | LLMs, Chat Models, E |
| langchain-google-vertexai | LLMs, Chat Models, E |
| langchain-groq | Chat Models |
| langchain-huggingface | LLMs, Chat Models, E |
| langchain_ibm | LLMs, Chat Models, E R |
| langchain-milvus | Vector Store, R |
| langchain-mistralai | Chat Models, E |
| langchain-mongodb | Vector Store, R |
| langchain-nomic | LLMs, E |
| langchain-nvidia-ai- | Chat Models, E R |
| endpoints |  |
| langchain-ollama | LLMs, Chat Models |
| langchain-openai | LLMs, Chat Models, E |
| langchain-pinecone | Vector Store |
| langchain-postgres | Vector Store, Chat H |
| langchain-qdrant | Vector Store, E |
| langchain-redis | Cache |
| langchain-together | LLMs, Chat Models |
| langchain-unstructured | D |
| langchain-upstage | Chat Models, E DTools |
| langchain-voyageai | E R |
| langchain-weaviate | Vector Store |
| langchain-xai | Chat Models |

### LangChain Text Splitters

The langchain-text-splitters package provides utilities for splitting documents into smaller chunks using different strategies.

### LangChain Classic

The langchain-classic package contains functionalities that were deprecated between v0.2 and v1.0, as well as features marked as legacy. It also contains all the modules of the langchain-community package that was officially deprecated in May 2026.

### LangChain MCP Adapters

The langchain-mcp-adapters package allows you to connect with MCP servers to access tools through LangChain.

### Getting Started

In this section, let’s go over a few technical prerequisites to ensure you have everything set up before working with code examples from this book.

### Setting Up the Python Virtual Environment

Though not mandatory, creating a project-specific virtual environment is strongly recommended to isolate dependencies from the global Python environment. This helps prevent version conflicts between different projects.

Follow the steps below to create and activate a virtual environment for working with the code examples in this book.

**Step 1:** Open the command prompt/PowerShell (Windows) or Terminal (Linux/ MacOS) and navigate to your project folder or another location of your choice:

cd path\to\your\project

**Step 2:** Create the virtual environment:

python -m venv langchain-env

If it does not work in Unix/Linux/MacOS, then try as follows:

python3 -m venv langchain-env

**Step 3:** Activate the environment in Windows as follows:

langchain-env\Scripts\activate

And in Unix/Linux/MacOS as follows:

source langchain-env/bin/activate

**Step 4:** To deactivate the environment when not in use, simply type deactivate in the command prompt:

deactivate

### Installing LangChain Packages

**Step 1:** To get started, we have to install the LangChain package:

pip install langchain

The above installation also installs the langchain-core package. Optionally, if you are looking for any specific version, it can be installed as follows:

pip install langchain-core==&lt;version_number&gt;

**Step 2:** Throughout this book, OpenAI models will be used primarily, so let us install its partner package as follows:

pip install langchain-openai

### Note Besides O A required in the book.

**Step 3:** Finally, to use text splitter utilities, the langchain-text-splitters package should be installed as follows:

pip install langchain-text-splitters

### Managing API Keys

Throughout the book, we will work with multiple integration packages that typically require generating API keys on the partner’s platform before using them with LangChain. As a best practice and for enhanced security, API keys should never be hardcoded directly in the code.

The code examples in this book assume that API keys are stored inside the environment file. The following steps explain the .env file setup that should be done as a prerequisite:

**Step 1:** Install the python-dotenv package:

pip install python-dotenv

**Step 2:** Create a file named .env in the application folder and save the relevant API keys shown below as an example. (The <> should be replaced by the actual API key value.)

```txt
OPENAI_API_KEY='<>'
ANTHROPIC_API_KEY='<>'
HUGGINGFACEHUB_API_TOKEN='<>'
GEMINI_API_KEY='<>'
```

**Step 3:** In Python code, the variables inside the .env file can be loaded and assigned to the application environment variable as follows. This style will be used in all examples; only the API key will differ depending on the integration in use:

```python
import os
from dotenv import load_dotenv
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
os.environ["ANTHROPIC_API_KEY"] = os.getenv('ANTHROPIC_API_KEY')
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv('HUGGINGFACEHUB_API_TOKEN')
os.environ["GEMINI_API_KEY"] = os.getenv('GEMINI_API_KEY')
```

**Important** It is not possible to show in this book how to get AP providers. So every code example in the book assumes you have already set up AP keys for the relevant provider in the .env file.

### Summary

The key takeaways from this chapter are as follows:

We explored how LangChain, a side project by Harrison Chase in October 2022, rapidly evolved into a full-fledged startup.

Over time, they launched the LangGraph framework for creating Agentic applications and the commercial product LangSmith.

We saw how LangChain improved its architecture by removing redundant wrappers and utilities across multiple releases from v0.2 to v1.0.

You learned how LangChain simplifies LLM application development by providing modular components, utilities, and a well-structured architecture designed for flexibility and scalability.

We walked through the essential steps to set up LangChain, including creating a Python virtual environment, installing relevant packages, and securely managing API keys using environment variables.

**PART II**

## Integrations and Utilities for LLMs in LangChain

## Chat Models

### Introduction

In this chapter, we’ll explore how to interact with large language models (LLMs) from various providers using LangChain’s Chat Model component.

By the end of this chapter, you will

• Learn the basics of LangChain’s Chat Model.

Understand different message formats used in Chat Models.

Know how to use different Chat Model methods to work with language models.

### Overview of LangChain Chat Models

In this section, we will understand the fundamental concepts of LangChain Chat Models, which will serve as the foundation for working with LLMs throughout this book.

### What Is a Chat Model

Chat Models are modern large language models that take input prompts encapsulated in a “message” format and provide a “message” in response.

Chat-based models can also offer advanced features as follows, depending on their provider:

**Structured Output**: This instructs the model to generate responses in a specific schema or format defined by the user.

**Tool Calling**: This feature allows the model to interact with external tools, such as APIs or custom functions, enhancing its functionality.

**Multimodality**: This capability enables the model to work with diverse data types beyond text, such as images, audio, or video.

**Note** Chat Models are successors of completion-based LLMs, which used to take a string as input and return a string as output. Today, almost all recent LLMs from major providers are chat models, while older completion models are considered legacy and not recommended for use. Figure 3-1 illustrates the difference between the completion model and Chat Model.

![](images/page_71_image_4.jpg)

Figure 3-1. Completion model vs. Chat Model

### Important In this book, we will use the terms Chat Model and LLM interchangeably.

### Important Terminologies of Chat Models

In this section, let us understand some important terminologies related to Chat Models.

### Message

The interaction between the user and the chat model occurs through messages. A typical “message” consists of a dictionary containing the following parts:

**Role**: This denotes who is sending the message. The commonly used roles are user, system, or assistant.

**Content**: It is the actual content of the message.

While calling the Chat Models, one or more messages are passed inside a list as input.

### Types of Message Roles

Let us explore the three roles and message formats in more detail.

### User Role

This role represents the person interacting with the model. A typical message sent to the Chat Model contains the user’s message, as shown below:

```txt
messages=[
{
"role": "user",
"content": "Tell me a random science fact"
}]
```

### System Role

Optionally, a system message can be included along with the user message to guide the model’s responses by specifying behavior, tone, or constraints. For example, you can instruct the model to act as a coding assistant or teacher or to answer in a specific style inside the system role, as shown below:

```txt
messages=[
{
"role": "system",
"content": "You are a science teacher"
},
```

```txt
Chapt Chatl R 3 CHAT MODELS
```

```javascript
{
"role": "user",
"content": "Tell me a random science fact"
}]
```

### Assistant Role

Another possible variant is using an assistant message within the input messages. This represents the model’s previous response and is useful for providing conversation history, making the model context-aware. This is the fundamental technique for maintaining memory in LLM applications:

```jsonl
messages=[
{
"role": "system",
"content": "You are a science educator."
},
{
"role": "user",
"content": "How many planets are there?"
},
{
"role": "assistant",
"content": "There are 8 planets in the solar system.'
},
{
"role": "user",
"content": "I thought there were nine?"
}
```

The assistant role is also useful for providing one or more example responses in the prompt to guide the model in following a specific pattern. These techniques are known as one-shot prompting and few-shot prompting, respectively.

The example below shows how the assistant role can be used to create a fewshot prompt:

```txt
messages=[
{
"role": "system",
"content": "You categorize customer"
},
{
"role": "user",
"content": "Review: 'I love this product!'"
},
{
"role": "assistant",
"content": "Category: Positive"
},
{
"role": "user",
"content": "Review: 'This is my worst purchase!'"
},
{
"role": "assistant",
"content": "Category: Negative"
},
{
"role": "user",
"content": "Review: 'It stopped working after 3 days!.'"
}]
```

### What Is the LangChain Chat Model Class

LangChain provides a class called Chat Model, which LLM providers can use to create integrations with their models. These provider-specific Chat Models are available inside their corresponding partner packages.

Table 3-1 shows examples of the naming of chat models of different providers.

Table 3-1. Examples of LangChain Package Convention for Legacy LLMs and Chat Models

| Package Partner | Legacy LLMs | Chat Models |
| --- | --- | --- |
| langchain-openai | OA | ChatOA |
| langchain-anthropic | A | ChatA |
| langchain-ollama | O | ChatO |
| langchain-cohere | Cohere | ChatCohere |
| langchain_aws | BedrockLLM | ChatBedrock |

### LangChain Chat Model Methods

Technically speaking, these Chat Models implement the BaseChatModel interface in LangChain, which provides the key methods for interacting with the model, as shown in Table 3-2.

Table 3-2. LangChain Chat Model Methods

| Method | Usage |
| --- | --- |
| invoke | Makes a request to the model with a list of messages and gets the response message back |
| ainvoke | A |
| stream | Makes a request to the model with a list of messages and gets a stream of tokens as output |
| astream | A |
| astream_events | S |
| batch | S |
| abatch | A |
| with_structured_ | E |
| output |  |
| bind_tools | AAP specific actions beyond text generation |

**Note** Concepts related to ToolMessage and bind\_tools will be explained in detail in Chapter 11, while with\_structured\_output will be covered in Chapter 4.

### LangChain Message Types

The role and message format we discussed in the previous section may vary slightly depending on the provider. To abstract these differences and ensure a consistent interface, LangChain provides standardized message wrapper types, as shown in Table 3-3. These message types can be accessed through the langchain. messages module.

Table 3-3. LangChain Message Types

| Role | LangChain Message |
| --- | --- |
| S | S |
| User | H |
| A | A A |
| Tool | ToolMessage |

The use of LangChain messages will be explained later in this chapter and will be used often throughout this book.

### Inferencing Chat Models

Now that we’ve covered the fundamentals of Chat Models and messages, let’s explore how to send requests and receive responses from Chat Models using LangChain.

Broadly, there are three primary ways of interacting with Chat Models:

1. Non-streaming

2. Streaming

3. Batch processing

Additionally, the above interactions can be further categorized into two execution modes:

### Synchronous

### Asynchronous

Figure 3-2 shows how the inference of LangChain Chat Models can be categorized, along with the respective methods used.

![](images/page_77_image_5.jpg)

Figure 3-2. Different LangChain methods for inferencing Chat Models

Let us now understand each inference method of LangChain Chat Models in detail, with practical examples.

### Non-streaming Method

In this approach, as shown in Figure 3-3, the model processes the request and returns the full response once processing is complete. This is a simple and direct technique, but it may introduce latency, especially with long responses. However, it is useful for smaller outputs or backend tasks such as computations and batch processing.

![](images/page_78_image_1.jpg)

Figure 3-3. Non-streaming method of calling a model

The following methods of LangChain Chat Models support this type of interaction:

**Invoke Method**: invoke()

**Async Invoke Method**: ainvoke()

Let us see examples of these methods along with detailed explanations.

### Invoke Method

The invoke() method sends the request to the underlying model and returns the response synchronously. The code snippet below demonstrates how to invoke the Chat Model.

**Important** D langchain-openai for this example and set its AP 2. You can also use the Chat Model of other providers by installing the corresponding package.

### Example of invoke()

The snippet below allows you to invoke the OpenAI model and get the response. This is our first LangChain example of working with an LLM, and you’ll use similar code many times throughout the book. We have explained this code in detail after the snippet:

import os

from dotenv import load\_dotenv

import json

```python
Chapt Chatl
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, SystemMessage
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Creating Message
messages = [
SystemMessage("You are science educator"),
HumanMessage("Tell me a random science fact on Universe in one line."),
]
## Invoking Chat Model LLM
llm.invoke(messages)
```

### Output:

```python
AIMessage(content='The universe is estimated to be about 13.8 billion years
old, and it is continuously expanding, with galaxies moving away from each
other.', additional_kwargs={'refusal': None}, response_metadata={'token
usage': {'completion_tokens': 297, 'prompt_tokens': 26, 'total_tokens':
323, 'completion_tokens_details': {'audio_tokens': 0, 'reasoning_tokens':
256, 'accepted_prediction_tokens': 0, 'rejected_prediction_tokens': 0},
prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model
name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': 'fp_0aa8d3e20b',
'finish_reason': 'stop', 'logprobs': None}, id='run-33cbb1f7-baa3-4076-
bdef-f05fdea32bd3-0', usage_metadata={'input_tokens': 26, 'output_tokens':
297, 'total_tokens': 323, 'input_token_details': {'audio': 0, 'cache_read':
0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})
```

Let’s break it down step by step for better understanding.

**Step 1:** Loading an API key with dotenv

The load\_dotenv() function loads the .env file containing the OpenAI API key.

os.getenv(‘OPENAI\_API\_KEY’) retrieves the API key from the .env file and assigns it to the environment variable OPENAI\_API\_KEY.

**Step 2:** Creating the OpenAI Chat Model instance

The ChatOpenAI module from the langchain\_openai package is used to initialize a chat model instance with the specified model (gpt-5- mini) and the API key.

**Step 3:** Message composition

The input message is structured as a list of messages, using the SystemMessage and HumanMessage classes from the langchain. messages package.

SystemMessage represents the message corresponding to the “system” role.

HumanMessage represents the message corresponding to the “user” role

**Step 4:** Invoking the Chat Model

The invoke() method sends the messages to the chat model and captures the response back.

### Accessing Content, Metadata, and Token Usage

In the previous example, we can see the output consists of AIMessage, which contains plenty of information inside it. The print statements below help to unpack all this information into a more readable format:

```txt
## Invoking Chat Model LLM
response = llm.invoke(messages)
print("\ncontent:")
print(response.content)
print("\nid:")
```

```lua
Chapt Chatl
print(response.id)
print("\nresponse_metadata:")
print(json.dumps(response.response_metadata, indent=4))
print("\nusage_metadata:")
print(json.dumps(response.usage_metadata, indent=4))
```

### Output:

### content:

The universe is approximately 13.8 billion years old and is still expanding, with galaxies moving away from each other at an accelerating rate.

```python
id:
run-35d4edfd-2a30-4003-962c-3dc8fea9f6db-0
response_metadata:
{
"token_usage": {
"completion_tokens": 358,
'prompt_tokens": 26,
"total_tokens": 384,
"completion_tokens_details": {
"audio_tokens": 0,
"reasoning_tokens": 320,
'accepted_prediction_tokens": 0,
"rejected_prediction_tokens": 0
},
"prompt_tokens_details": {
"audio_tokens": 0,
"cached_tokens": 0
}
},
"model_name": "gpt-5-mini-2025-08-07",
'system_fingerprint": "fp_72ed7ab54c",
"finish_reason": "stop",
```

```txt
"logprobs": null
}
usage_metadata:
{
"input_tokens": 26,
"output_tokens": 358,
"total_tokens": 384,
"input_token_details": {
"audio": 0,
"cache_read": 0
},
"output_token_details": {
"audio": 0,
"reasoning": 320
}
}
```

It can be seen in the above output that AIMessage consists of the following parts:

**content**: It represents the actual response to the user’s input, typically in text form. However, in cases such as tool calls or multimodal interactions, it might be in a dictionary format.

**id**: It is a unique message identifier sent by the LLM provider.

**response\_metadata**: Every LLM provider includes metadata in their responses, offering details like the model used, token usage, log probabilities, finish reason, and more. The exact information and its format vary between LLM providers, but LangChain passes this metadata directly to us without any modification or processing.

**usage\_metadata**: While response metadata varies across LLM providers, LangChain extracts token usage information from metadata and provides it in a standard format under this section. Tracking input and output token usage, along with their internal breakdown, is important for monitoring the cost of running an LLM application.

**Important** To track token usage it’s highly recommended to refer to usage\_ metadata rather than response\_metadata. This approach ensures better interoperability across different LLM providers.

### Invoking a Chat Model Without a Message

In the previous section, we used LangChain SystemMessage and HumanMessage to create a message object for invoking the chat model. However, if you only want to use HumanMessage, there is a simpler shortcut—just pass the input prompt string directly into the invoke method, as shown in the example below:

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

\## Loading OpenAI API key from env file into an environment variable

load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Creating OpenAI Chat Model instance

```python
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
```

\## Invoking Chat LLM

llm.invoke("Tell me a random science fact on Universe in one line.")

### Output:

```python
AIMessage(content='The universe is estimated to be about 13.8 billion years
old, and it is continuously expanding, with galaxies moving away from each
other.', additional_kwargs={'refusal': None}, response_metadata={'token
usage': {'completion_tokens': 298, 'prompt_tokens': 18, 'total_tokens':
316, 'completion_tokens_details': {'audio_tokens': 0, 'reasoning_tokens':
256, 'accepted_prediction_tokens': 0, 'rejected_prediction_tokens': 0},
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model
name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': 'fp_0aa8d3e20b',
'finish_reason': 'stop', 'logprobs': None}, id='run-33cbb1f7-baa3-4076-
```

```python
bdef-f05fdea32bd3-0', usage_metadata={'input_tokens': 18, 'output_tokens':
298, 'total_tokens': 316, 'input_token_details': {'audio': 0, 'cache_read':
0}, 'output_token_details': {'audio': 0, 'reasoning': 256}})
```

In this case, LangChain automatically converts the input string into HumanMessage when calling the LLM. This approach is useful for quick testing of LLMs, but it is only suitable when you don’t need to use SystemMessage or AIMessage in the input message. However, for building production-level LLM applications, it is better to explicitly use HumanMessage for better readability and clarity.

**Note** In this book, we’ll occasionally use the chat model without H in examples to keep things concise.

### Async Invoke Method

The Chat Model can also be invoked asynchronously, allowing other tasks in the code to run while awaiting the model’s response. This async request can be sent to the model by using the ainvoke() method as shown in the code below.

Similar to the invoke() method, the output of ainvoke() is also AIMessage, and its fields can be accessed in the same way, as demonstrated here:

```python
import os
from dotenv import load_dotenv
import json
from langchain_openai import ChatOpenAI
# Load OpenAI API key from the .env file
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
# Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
# Invoke Chat LLM asynchronously
response = await llm.ainvoke("Tell me a random science fact about the
Universe in one line.")
# Print the outputs
```

```jsonl
Chapt Chatl
print("\ncontent:")
print(response.content)
print("\nid:")
print(response.id)
print("\nresponse_metadata:")
print(json.dumps(response.response_metadata))
print("\nusage_metadata:")
print(json.dumps(response.usage_metadata))
Output:
content:
The Universe is approximately 13.8 billion years old, and it is still expanding,
with galaxies moving away from each other due to the influence of dark energy.
id:
run-7d94cae0-b517-4af8-a585-ea1ef73fa25a-0
response_metadata:
{"token_usage": {"completion_tokens": 562, "prompt_tokens": 19, "total
tokens": 581, "completion_tokens_details": {"audio_tokens": 0, "reasoning_
tokens": 512, "accepted_prediction_tokens": 0, "rejected_prediction
tokens": 0}, "prompt_tokens_details": {"audio_tokens": 0, "cached_tokens":
0}}, "model_name": "gpt-5-mini-2025-08-07", "system_fingerprint":
"fp_72ed7ab54c", "finish_reason": "stop", "logprobs": null}
usage_metadata:
{"input_tokens": 19, "output_tokens": 562, "total_tokens": 581, "input
token_details": {"audio": 0, "cache_read": 0}, "output_token_details":
{"audio": 0, "reasoning": 512}}
```

### Streaming Response

In this approach, the model streams the response token by token in real time as soon as it is generated. This technique, illustrated in Figure 3-4, is useful for frontend applications such as chatbots. Even if the complete response is long, users can start seeing the output token by token, thereby reducing perceived latency and improving the user experience. A relatable example of a streaming response is that of ChatGPT.

![](images/page_86_image_2.jpg)

Figure 3-4. Streaming response from the model

The following methods of LangChain Chat Models enable streaming response:

**Stream Method**: stream()

**Async Stream Method**: astream()

**Async Stream Event Method**: astream\_events()

Let us see how the above methods work, along with detailed examples.

### Stream Method

In LangChain, streaming responses from the Chat Model can be implemented using the stream() method. In the example below, we pass the input prompt to stream(), which returns token chunks in real time and prints them as they arrive.

Inside the print function, flush=True ensures the tokens are displayed immediately as they are received, while end=”” prevents adding a new line after each chunk, which is its default behavior:

import os

from langchain\_openai import ChatOpenAI

from dotenv import load\_dotenv

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

$$
{ \sf o s \: . e n v i r o n [ \: \verb ^ { m } O P E N A I \_ A P I \_ K E Y \: ] \: = \: \sf o s \: . g e t e n v ( \: \verb ^ { i } O P E N A I \_ A P I \_ K E Y \: ) \: }
$$

### Chapt Chatl

```txt
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
```

### Output:

```txt
In a chase through the house, with laughter and glee,
Tom's clever trap meets Jerry's quick spree.
With every close call, their antics unfold,
A timeless duet, a friendship of old.
```

### Deep Dive into the Streaming Process (Optional)

If you are interested in seeing the distinct token chunks as they are received during streaming, you can modify the print statement by setting end=”|”, which will add a pipe (|) after each chunk and make them easier to distinguish:

```markdown
## Streaming Output from Chat Model
for chunk in llm.stream("Write a poem on Tom and Jerry in four lines"):
|", flush=True)
```

### Output:

|In| a| whirlwind| chase|,| where| mis|chief| takes| flight|,| |Tom| plots| with| cunning|,| while| Jerry|'s| a| sprite|.| |With| each| clever| trap|,| and| each| daring| run|,| |Their| timeless| ballet| brings| laughter| and| fun|.||

Each chunk streamed by the stream() method is of type AIMessageChunk, which is similar to AIMessage we saw with the invoke() method. During streaming of actual output, AIMessageChunk consists of “content” and “id” fields. Once the output is complete, the “response\_metadata” is streamed in the final chunk.

This can be verified by printing the chunks in the following code. (The output is truncated in between to keep it concise.)

```txt
## Streaming Output from Chat Model
for chunk in llm.stream("Write a poem on Tom and Jerry in four lines"):
print(chunk)
```

```txt
content='' additional_kwargs={} response_metadata={} id='run-
f494ca38--
content='In' additional_kwargs={} response_metadata={} id='run-
f494ca38--
content=' a' additional_kwargs={} response_metadata={}
content=' chaos' additional_kwargs={} response_metadata={} id='run-
f494ca38--
content='.' additional_kwargs={} response_metadata={} id='run-
f494ca38--
content='' additional_kwargs={} response_metadata={'finish_reason':
'stop', 'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint':
fp_72ed7ab54c'} id='run-f494ca38-0e98-4468-adbb-e6c1e6e7c8eb
```

### Accessing Metadata and Token Usage

Interestingly, the individual AIMessageChunk objects can be combined using the + operator to aggregate the output. Let’s update the earlier code block to use this property by introducing an output variable that aggregates the chunks as they are streamed. Putting everything together, the code below streams the output and then prints metadata and token usage after streaming ends:

```python
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import json
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Variable for aggregating streaming chunks
output = None
```

```txt
Chapt Chatl
## Streaming Output from Chat Model
for chunk in llm.stream("Write a poem on Tom and Jerry in four lines",
stream_usage=True):
print(chunk.content, end="", flush=True)
if output is None:
output = chunk
else:
output = output + chunk
## Print Output
print("\n\nid:")
print(output.id)
print("\nresponse_metadata:")
print(json.dumps(output.response_metadata))
print("\nusage_metadata:")
print(json.dumps(output.usage_metadata))
Output:
In a whirlwind chase, they dance and play,
Tom's crafty schemes meet Jerry's sly sway.
With laughter and chaos, their antics unfold,
A timeless friendship, in mischief retold.
id:
run-1bb04b98-561d-4717-a64c-ce577321e09a
response_metadata:
{"finish_reason": "stop", "model_name": "gpt-5-mini-2025-08-07", "system_
fingerprint": "fp_bd83329f63"}
usage_metadata:
{"input_tokens": 16, "output_tokens": 240, "total_tokens": 256, "input_
token_details": {"audio": 0, "cache_read": 0}, "output_token_details":
{"audio": 0, "reasoning": 192}}
```

### Async Stream Method

Async streaming of the response from the Chat Model is supported by the astream() method.

astream() is similar to the stream() method we discussed in the earlier section. ence, we w not ve eep nto t muc . e co e e ow s ows ow to use astream() H ill  di d i i h Th d b l h h d  i d d k an access ts meta ata an to en usage:

```python
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import json
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Variable for aggregating streaming chunks
output = None
## Streaming Output from Chat Model
async for chunk in llm.astream("Write a poem on Tom and Jerry in four
lines", stream_usage=True):
print(chunk.content, end="", flush=True)
if output is None:
output = chunk
else:
output = output + chunk
## Print Output
print("\n\nid:")
print(output.id)
print("\nresponse_metadata:")
print(json.dumps(output.response_metadata))
```

```txt
Chapt Chatl
print("\nusage_metadata:")
print(json.dumps(output.usage_metadata))
```

### Output:

```txt
In a world of chase, where laughter flies,
Tom schemes and plots, while Jerry wise.
With each sly wink and every daring leap,
Their timeless antics bring joy, never sleeps.
id:
run-90d5e862-647c-44b6-8d11-78cd5d9f6737
response_metadata:
{"finish_reason": "stop", "model_name": "gpt-5-mini-2025-08-07", "system_
fingerprint": "fp_72ed7ab54c"}
usage_metadata:
{"input_tokens": 16, "output_tokens": 246, "total_tokens": 262, "input
token_details": {"audio": 0, "cache_read": 0}, "output_token_details":
{"audio": 0, "reasoning": 192}}
```

### Async Stream Event Method

LangChain provides the astream\_events() method, which includes event information with each chunk during streaming. These streaming events are particularly useful for applications that need to track the intermediate progress of LLM execution in real time:

```python
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
```

### ## Streaming Output With Events

async for event in llm.astream\_events("Tell me opposite of strong in one word", stream\_usage=True):

print(event)

### Output:

```python
{'event': 'on_chat_model_start', 'data': {'input': 'Tell me opposite
of strong in one word'}, 'name': 'ChatOpenAI', 'tags': [], 'run_id':
'019ee8fd-5980-7993-bb11-7cf2b306b03a', 'metadata': {'ls_provider':
'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type': 'chat',
'ls_temperature': None, 'ls_integration': 'langchain_chat_model', 'lc
versions': {'langchain-core': '1.4.8', 'langchain': '1.3.10', 'langchain-
openai': '1.3.2'}}, 'parent_ids': []}
```

```python
{'event': 'on_chat_model_stream', 'run_id': '019ee8fd-5980-7993-
bb11-7cf2b306b03a', 'name': 'ChatOpenAI', 'tags': [], 'metadata': {'ls
provider': 'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type':
'chat', 'ls_temperature': None, 'ls_integration': 'langchain_chat_model',
'lc_versions': {'langchain-core': '1.4.8', 'langchain': '1.3.10',
'langchain-openai': '1.3.2'}}, 'data': {'chunk': AIMessageChunk(content='',
additional_kwargs={}, response_metadata={'model_provider': 'openai'},
id='lc_run--019ee8fd-5980-7993-bb11-7cf2b306b03a', tool_calls=[], invalid
tool_calls=[], tool_call_chunks=[])}, 'parent_ids': []}
```

```python
{'event': 'on_chat_model_stream', 'run_id': '019ee8fd-5980-7993-
bb11-7cf2b306b03a', 'name': 'ChatOpenAI', 'tags': [], 'metadata':
{'ls_provider': 'openai', 'ls_model_name': 'gpt-5-mini', 'ls
model_type': 'chat', 'ls_temperature': None, 'ls_integration':
'langchain_chat_model', 'lc_versions': {'langchain-core': '1.4.8',
'langchain': '1.3.10', 'langchain-openai': '1.3.2'}}, 'data': {'chunk':
AIMessageChunk(content='Weak', additional_kwargs={}, response
metadata={'model_provider': 'openai'}, id='lc_run--019ee8fd-5980-7993-
bb11-7cf2b306b03a', tool_calls=[], invalid_tool_calls=[], tool_call
chunks=[])}, 'parent_ids': []}
```

### Chapt Chatl

```python
{'event': 'on_chat_model_stream', 'run_id': '019ee8fd-5980-7993-
bb11-7cf2b306b03a', 'name': 'ChatOpenAI', 'tags': [], 'metadata': {'ls
provider': 'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type':
'chat', 'ls_temperature': None, 'ls_integration': 'langchain_chat_model',
'lc_versions': {'langchain-core': '1.4.8', 'langchain': '1.3.10',
'langchain-openai': '1.3.2'}}, 'data': {'chunk': AIMessageChunk(content='',
additional_kwargs={}, response_metadata={'finish_reason': 'stop',
'model_name': 'gpt-5-mini-2025-08-07', 'service_tier': 'default', 'model
provider': 'openai'}, id='lc_run--019ee8fd-5980-7993-bb11-7cf2b306b03a',
tool_calls=[], invalid_tool_calls=[], tool_call_chunks=[])}, 'parent_
ids': []}
```

```python
{'event': 'on_chat_model_stream', 'run_id': '019ee8fd-5980-7993-
bb11-7cf2b306b03a', 'name': 'ChatOpenAI', 'tags': [], 'metadata': {'ls
provider': 'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type':
'chat', 'ls_temperature': None, 'ls_integration': 'langchain_chat_model',
'lc_versions': {'langchain-core': '1.4.8', 'langchain': '1.3.10',
'langchain-openai': '1.3.2'}}, 'data': {'chunk': AIMessageChunk(content='',
additional_kwargs={}, response_metadata={}, id='lc_run--019ee8fd-5980-7993-
bb11-7cf2b306b03a', tool_calls=[], invalid_tool_calls=[], usage
metadata={'input_tokens': 14, 'output_tokens': 74, 'total_tokens': 88,
'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token_
details': {'audio': 0, 'reasoning': 64}}, tool_call_chunks=[])}, 'parent
ids': []}
{'event': 'on_chat_model_stream', 'run_id': '019ee8fd-5980-7993-
bb11-7cf2b306b03a', 'name': 'ChatOpenAI', 'tags': [], 'metadata': {'ls
provider': 'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type':
'chat', 'ls_temperature': None, 'ls_integration': 'langchain_chat_model',
'lc_versions': {'langchain-core': '1.4.8', 'langchain': '1.3.10',
'langchain-openai': '1.3.2'}}, 'data': {'chunk': AIMessageChunk(content='',
additional_kwargs={}, response_metadata={}, id='lc_run--019ee8fd-5980-7993-
bb11-7cf2b306b03a', tool_calls=[], invalid_tool_calls=[], tool_call
chunks=[], chunk_position='last')}, 'parent_ids': []}
```

```python
{'event': 'on_chat_model_end', 'data': {'output':
AIMessageChunk(content='Weak', additional_kwargs={}, response
metadata={'model_provider': 'openai', 'finish_reason': 'stop',
'model_name': 'gpt-5-mini-2025-08-07', 'service_tier': 'default'},
id='lc_run--019ee8fd-5980-7993-bb11-7cf2b306b03a', tool_calls=[], invalid
tool_calls=[], usage_metadata={'input_tokens': 14, 'output_tokens': 74,
'total_tokens': 88, 'input_token_details': {'audio': 0, 'cache_read':
0}, 'output_token_details': {'audio': 0, 'reasoning': 64}}, tool_call
chunks=[])}, 'run_id': '019ee8fd-5980-7993-bb11-7cf2b306b03a', 'name':
'ChatOpenAI', 'tags': [], 'metadata': {'ls_provider': 'openai', 'ls_model
name': 'gpt-5-mini', 'ls_model_type': 'chat', 'ls_temperature': None,
'ls_integration': 'langchain_chat_model', 'lc_versions': {'langchain-core':
'1.4.8', 'langchain': '1.3.10', 'langchain-openai': '1.3.2'}}, 'parent_
ids': []}
```

The output might seem a bit overwhelming at first, but don’t worry—let’s break it down for clarity:

**First Chunk**: This chunk is associated with the event on\_chat\_ model\_start and contains the input prompt data.

**Intermediate Chunks**: While the actual content is being streamed, and until the final response and usage metadata are received, the intermediate chunks have the event on\_chat\_ model\_stream.

**Last Chunk**: The final chunk is associated with the event on\_chat\_ model\_end. It includes the complete consolidated output, which combines the content, response, and usage metadata.

### Batch Processing

As shown in Figure 3-5, in batch processing, multiple requests are sent to the Chat Model simultaneously in a batch. The model processes all the requests at once and returns the response in a batch. This approach is ideal for processing multiple backend requests at scale while optimizing API calls and reducing overhead. For example, summarization of a bulk of documents can be done with batch requests.

![](images/page_95_image_1.jpg)

Figure 3-5. Batch processing with a model

The below methods of LangChain Chat Models support batch processing:

**Batch Method**: batch()

**Async Batch Method**: abatch()

Let us now understand these methods along with examples.

### Batch Method

LangChain allows you to send multiple requests to the Chat Model in a single call by using the batch() method. To send batch requests, we first have to create a list of input messages and then pass it to the batch() method, as shown in the example below:

import os

from langchain\_openai import ChatOpenAI

from dotenv import load\_dotenv

from langchain\_core.messages import HumanMessage

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```ini
## Creating Batch Input with List of Prompts
batch_inputs = [
[HumanMessage(content="Tell me a random joke")],
[HumanMessage(content="Tell me a random science fact in one line")]
[HumanMessage(content="Tell me a random myth in one line")],
]
## Sending Batch Request to Chat Model
responses = llm.batch(batch_inputs)
responses
Output:
[AIMessage(content='Why did the scarecrow win an award? Because he was
outstanding in his field!', additional_kwargs={'refusal': None}, response_
metadata={'token_usage': {'completion_tokens': 18, 'prompt_tokens': 12,
'total_tokens': 30, 'completion_tokens_details': {'audio_tokens': 0,
'reasoning_tokens': 0, 'accepted_prediction_tokens': 0, 'rejected
prediction_tokens': 0}, 'prompt_tokens_details': {'audio_tokens': 0,
'cached_tokens': 0}}, 'model_name': 'gpt-5-mini-2025-08-07', 'system
fingerprint': 'fp_72ed7ab54c', 'finish_reason': 'stop', 'logprobs': None},
id='run-c0baf3a1-a3cc-454b-95a4-900c27e38cd8-0', usage_metadata={'input
tokens': 12, 'output_tokens': 18, 'total_tokens': 30, 'input_token_details':
{'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0,
'reasoning': 0}}),
AIMessage(content='Bananas are berries, but strawberries are not!',
additional_kwargs={'refusal': None}, response_metadata={'token_usage':
{'completion_tokens': 11, 'prompt_tokens': 16, 'total_tokens': 27,
'completion_tokens_details': {'audio_tokens': 0, 'reasoning_tokens': 0,
'accepted_prediction_tokens': 0, 'rejected_prediction_tokens': 0}, 'prompt_
tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_name':
'gpt-5-mini-2025-08-07', 'system_fingerprint': 'fp_72ed7ab54c', 'finish_
reason': 'stop', 'logprobs': None}, id='run-667af309-c7f6-44a5-b1b9-
c224ff6f563b-0', usage_metadata={'input_tokens': 16, 'output_tokens': 11,
'total_tokens': 27, 'input_token_details': {'audio': 0, 'cache_read': 0},
'output_token_details': {'audio': 0, 'reasoning': 0}}),
```

```txt
Content 1: Why did the scarecrow win an award? Because he was outstanding
in his field!
Content 2: Bananas are berries, but strawberries are not!
Content 3: In Greek mythology, the Titan Prometheus stole fire from the
gods and gave it to humanity, for which he was eternally punished by Zeus.
```

### Chapt Chatl

```python
AIMessage(content='In Greek mythology, the Titan Prometheus stole fire from
the gods and gave it to humanity, for which he was eternally punished by
Zeus.', additional_kwargs={'refusal': None}, response_metadata={'token
usage': {'completion_tokens': 30, 'prompt_tokens': 15, 'total_tokens':
45, 'completion_tokens_details': {'audio_tokens': 0, 'reasoning_tokens':
0, 'accepted_prediction_tokens': 0, 'rejected_prediction_tokens': 0},
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model
name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': 'fp_72ed7ab54c',
'finish_reason': 'stop', 'logprobs': None}, id='run-63866e69-68cf-4dac-
aa91-7c32c9b81eb9-0', usage_metadata={'input_tokens': 15, 'output_tokens':
30, 'total_tokens': 45, 'input_token_details': {'audio': 0, 'cache_read':
0}, 'output_token_details': {'audio': 0, 'reasoning': 0}})]
```

In the above output, we can see that the response consists of multiple AIMessage, one for each input prompt sent in the batch. The snippet below can help you access and print the content of each AIMessage:

```txt
## Printing Content
for idx, response in enumerate(responses):
print(f"Content {idx + 1}: {response.content}")
```

### Output:

### Async Batch Method

The async implementation of batch processing can be done by using the abatch() method of the LangChain Chat Model. It is similar to the batch() method; the code below shows its usage:

```python
import os
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
```

```python
from langchain_core.messages import HumanMessage
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Creating Batch Input with List of Prompts
batch_inputs = [
[HumanMessage(content="Tell me a random joke")],
[HumanMessage(content="Tell me a random science fact in one line")],
[HumanMessage(content="Tell me a random myth in one line")],
]
## Sending async batch request
responses = await llm.abatch(batch_inputs)
## Printing Content
for idx, response in enumerate(responses):
print(f"Response {idx + 1}: {response.content}")
Output:
Content 1: Why don't scientists trust atoms? Because they make up
everything!
Content 2: A single teaspoon of honey represents the life work of
approximately 12 bees.
Content 3: In ancient Greece, the Titan Prometheus stole fire from the gods and
gave it to humanity, sparking both progress and eternal punishment from Zeus.
```

### Chat Model Settings

In the previous section, while covering various LangChain methods for inferencing the Chat Model, we instantiated the OpenAI Chat Model with the model name and API key. However, the Chat Models can also have other standard parameters that allow you to set the model behavior, listed in Table 3-4.

Table 3-4. LangChain Chat Model Settings

| Parameter | Description |
| --- | --- |
| model | The model name you want to use (e.g., "gpt-5-mini"). |
| temperature | It controls the randomness of the output and usually ranges from 0 to 1 in most LLMs. A value generates more random or creative responses. |
| timeout | It sets the maximum time (in seconds) to wait for a response before timing out the request. |
| max_tokens | It defines the limit on the number of tokens to be generated in the model response. It is useful to limit the output to manageable size and cost associated with it. |
| stop | It is a custom string that is used to signal the model to stop the response once it encounters this value in the output. This is helpful to limit the output length, avoid generating objectionable words, build custom application logic, etc. |
| max_retries | It denotes the number of times the system will try to resend the request to the model in case of failure. This is helpful while dealing with intermittent network issues. |
| api_key | This is the AP authentication. |
| base_url | It is the URAP |
| rate_limiter | It is a custom mechanism provided by LangChain to avoid crossing the rate limit set by the LLM provider. It is implemented with the help of the In-Memory R |

It should be noted that these standard parameters are available only for Chat Models implemented in their own partner package (e.g., langchain-openai, langchainanthropic, langchain-google-genai, etc.).

It’s also possible that a model provider may not support all of these standard parameters or could offer additional parameters. As good practice, you should refer to the model provider’s partner package documentation for a better understanding.

Let us explore these parameters in more detail using examples.

**Note** We are using gpt-4o-mini in the following examples because gpt-5-mini does not support most of these parameters and the langchain\_openai package drops them silently during execution.

### Temperature, Timeout, and Max Retries

The example below shows the typical settings of the Chat Model with temperature, timeout, and max\_retries, as discussed earlier. (You can try to set the temperature value to 0; you’ll notice that the output remains consistent, generating the same response every time.)

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

\## Creating OpenAI Chat Model instance

\## Invoking Chat LLM response = llm.invoke("Write two random sentences starting with 'Tom' and 'Jerry'")

\## Print Output

print(response.content)

**Output**:

Tom decided to take a long walk in the park to clear his mind. Jerry, on the other hand, was busy experimenting with new recipes in his kitchen, eager to impress his friends at the dinner party.

```txt
Chapt Chatl
```

### Stop Sequence

Let us modify the above code to add a stop sequence with the string “Jerry,” and you can see the second sentence starting with “Jerry” has not been generated despite the prompt:

```python
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-4o-mini",temperature=0.5, timeout=60,
stop='Jerry', max_retries=5, api_key=os.environ["OPENAI_API_KEY"])
```

```txt
## Invoking Chat LLM
response = llm.invoke("Write two random sentences starting with 'Tom' and
'Jerry'")
```

```txt
## Print Output
print(response.content)
```

**Output**:

Tom decided to take a long walk in the park to clear his mind.

### Max Tokens

Now, let’s add the max\_tokens parameter with a value of 5. This time, the output is restricted to just five tokens (or words):

```python
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-4o-mini",temperature=0.5, max_tokens=5,
timeout=60, stop='Jerry',max_retries=5, api_key=os.environ["OPENAI
API_KEY"])
```

```txt
## Invoking Chat LLM
response = llm.invoke("Write two random sentences starting with 'Tom' and
'Jerry'")
```

```txt
## Print Output
print(response.content)
```

**Output**:

```txt
Tom decided to take a
```

### Rate Limiter

Often, model endpoints have rate limits to prevent too many requests from a single system within a short period. These limits are typically enforced to prevent endpoint resources from being overused or misused. When a client exceeds the rate limit, they receive an error response, which restricts them to stay within the rate limit.

To achieve this, LangChain provides an InMemoryRateLimiter to ensure the LLM application remains within the rate limits set by LLM providers. It is based on the Token Bucket Algorithm, which is commonly used for controlling data transmission rates in network traffic shaping and rate-limiting scenarios. The following is the key concept of the Token Bucket Algorithm in the context of the model call.

### Terminology:

**Token**: Each token represents the ability to send one request to an LLM. Please note that this token is conceptually different from the LLM tokens.

**Bucket**: This is a logical collection for accumulating tokens. The bucket is filled at a steady rate by a token, for example, one token per five seconds or one token per ten seconds.

### Algorithm:

i) The bucket is filled with tokens at a steady rate. When a request arrives, it consumes a token for invoking the LLM.

ii) If the number of tokens accumulates when the system is idle, it is possible to send multiple requests to the LLM in a burst.

iii) If no tokens are found in the bucket, the request has to wait until a new token accumulates in the bucket.

LangChain has implemented this algorithm in the InMemoryRateLimiter module of langchain\_core.rate\_limiters. The code below shows how to instantiate and use the InMemoryRateLimiter object while creating the Chat Model:

import os

import time

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

```txt
Chapt Chatl
from langchain_core.rate_limiters import InMemoryRateLimiter
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Defining Parameters for limiting rate
rate_limiter = InMemoryRateLimiter(requests_per_second=0.2, check_every_n_
seconds=0.1, max_bucket_size=5)
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-4o-mini",temperature=1, max_tokens=512,
timeout=60, max_retries=5, rate_limiter=rate_limiter, api_key=os.
environ["OPENAI_API_KEY"])
## Calling LLM in a loop and recording time interval
for _ in range(3):
start_time = time.time()
response = llm.invoke("Tell me a random quote on life in one line")
end _time = time.time()
print(end time - start time)
print(response.content)
Output:
Time Interval: 5.105281114578247
"Life is not measured by the breaths we take, but by the moments that take
our breath away."
Time Interval: 5.718050956726074
"Life is a journey, not a destination."
Time Interval: 5.107384204864502
"Life is what happens when you're busy making other plans."
Let us understand what exactly is happening in the code.
The InMemoryRateLimiter module has three main parameters as follows:
requests_per_second: This denotes the number of requests per
second, that is, the rate at which the conceptual bucket fills (as
explained earlier). In our example, it is 0.2 requests per second,
which means one request per five seconds.
```

**check\_every\_n\_seconds**: This represents the frequency in seconds at which the rate limiter checks the bucket. In our example, it is 0.1, which means it checks the bucket every 100 milliseconds for accumulated requests.

**max\_bucket\_size**: Defines the maximum bucket size to control the burst size; in our example, it’s 5.

So the request is made every five seconds, as evidenced by the time interval between requests. For practical purposes, these parameters can be adjusted to match the rate limit defined at the provider’s model endpoint.

### Other Chat Models (Free Alternatives)

So far, we’ve been using OpenAI’s model in our code examples. However, OpenAI no longer provides free credits upon sign-up, meaning you’ll need to purchase credits to use their models.

So let’s take a look at a few free alternatives for Chat Model providers and platforms.

**Note** While you can try these free alternatives to generate text output, their support for advanced features, such as streaming, multimodality, structured output, and tool calling, may vary by model. Therefore, to ensure consistency, this book will use OpenAl models throughout.

**Caution** Please be wary of the fact that providers mentioned here might withdraw or modify their free plan or change the availability of free models at any time.

### Google Gemini

Google offers a “free tier” for evaluating Gemini models via the API, with a lower rate limit. In my opinion, this is the best free alternative to OpenAI’s paid models for getting hands-on experience with LangChain Chat Models.

### Prerequisite

**Step 1:** Sign up with Google AI Studio and create an API key.

**Step 2:** Create a file named .env in the application folder and save the Gemini API keys shown below as an example. (<> should be replaced by the actual API key value.)

GEMINI\_API\_KEY='<>'

**Step 3:** Install the langchain\_google\_genai package, the LangChain partner package for Google Gemini:

pip install langchain\_google\_genai

### Code Example

The snippet is similar to what we saw earlier in the chapter with the OpenAI model. The only difference is that we have used the ChatGoogleGenerativeAI module from langchain\_google\_genai to initialize the Gemini model:

import os

from langchain\_google\_genai import ChatGoogleGenerativeAI

from dotenv import load\_dotenv

\## Loading Gemini API key from env file into an environment variable load\_dotenv()

os.environ["GEMINI\_API\_KEY"] = os.getenv('GEMINI\_API\_KEY')

\## Creating Gemini Chat Model instance

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api\_key=os. environ["GEMINI\_API\_KEY"])

\## Invoking Chat Model

llm.invoke("Explain Black Holes in two lines.")

**Output**:

AIMessage(content='Black holes are regions in spacetime where gravity is so strong that nothing, not even light, can escape. They form from the remnants of massive dying stars or through other extreme processes, warping space and time around them.\n', additional\_kwargs={}, response metadata={'prompt\_feedback': {'block\_reason': 0, 'safety\_ratings': []},

```python
'finish_reason': 'STOP', 'safety_ratings': []}, id='run-d62eff46-e5b7-4219-
a853-8427aa7031bb-0', usage_metadata={'input_tokens': 7, 'output_tokens':
44, 'total_tokens': 51, 'input_token_details': {'cache_read': 0}})
```

### Mistral Models

Mistral also offers a free “Experiment” plan for developers to explore its models through its API. Mistral provides a range of large and small language models, which can be a good opportunity for you to try diverse models for free through LangChain.

### Prerequisite

**Step 1:** Sign up with Mistral and create an API key.

**Step 2:** Create a file named .env in the application folder and save the Mistral API keys shown below as an example. (<> should be replaced by the actual API key value.)

```txt
MISTRAL_API_KEY='<>'
```

**Step 3:** Install the langchain\_mistralai package, the LangChain partner package for Mistral:

pip install langchain\_mistralai

### Code Example

This code uses the ChatMistralAI module from langchain\_mistralai to work with the Mistral model:

```python
import os
from langchain_mistralai import ChatMistralAI
from dotenv import load_dotenv
```

```python
## Loading Mistral API key from env file into an environment variable
load_dotenv()
os.environ["MISTRAL_API_KEY"] = os.getenv('MISTRAL_API_KEY')
```

```julia
## Creating Mistral Chat Model instance
llm = ChatMistralAI(model="mistral-large-latest", api_key=os.
environ["MISTRAL_API_KEY"])
```

```txt
Chapt Chatl
```

```txt
## Invoking Chat Model
llm.invoke("Explain Black Holes in two lines.")
```

### Output:

```python
AIMessage(content='Black holes are regions in space where the gravitational
pull is so strong that nothing, not even light, can escape. They form
from the remnants of massive stars collapsing under their own gravity,
leaving behind a singularity surrounded by an event horizon.', additional
kwargs={}, response_metadata={'token_usage': {'prompt_tokens': 12, 'total
tokens': 65, 'completion_tokens': 53}, 'model': 'mistral-large-latest',
'finish_reason': 'stop'}, id='run-ce976081-b0a4-439b-98f6-7f29ddb34acc-0',
usage_metadata={'input_tokens': 12, 'output_tokens': 53, 'total
tokens': 65})
```

### GroqCloud

GroqCloud is a managed platform that provides endpoints for inferencing several leading open-weight models from providers like Llama, Qwen, DeepSeek, etc. Although they have a “free plan,” the only drawback is that it comes with strict rate limits for using models hosted on their platforms.

### Prerequisite

**Step 1:** Sign up with GroqCloud and create an API key.

**Step 2:** Create a file named .env in the application folder and save the Groq API keys shown below as an example. (<> should be replaced by the actual API key value.)

```txt
GROQ_API_KEY='<>'
```

**Step 3:** Install the langchain\_groq package, the LangChain partner package for Groq:

pip install langchain\_groq

### Code Example

This code uses the ChatGroq module from langchain\_groq to work with the Llama model hosted on their platform:

```python
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
## Loading Groq API key from env file into an environment variable
load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv('GROQ_API_KEY')
## Creating Groq Chat Model instance
llm = ChatGroq(model="llama-3.3-70b-versatile", api_key=os.environ["GROQ_
API_KEY"])
## Invoking Chat Model
llm.invoke("Explain Black Holes in two lines.")
```

### Output:

```python
AIMessage(content='Black holes are regions in space where gravity is so
strong that nothing, including light, can escape once it falls inside. They
are formed when a massive star collapses in on itself, creating an intense
gravitational pull that warps the surrounding space and time.', additional
kwargs={}, response_metadata={'token_usage': {'completion_tokens': 51,
'prompt_tokens': 44, 'total_tokens': 95, 'completion_time': 0.185454545,
'prompt_time': 0.005087235, 'queue_time': 0.457813145, 'total_time':
0.19054178}, 'model_name': 'llama-3.3-70b-versatile', 'system_fingerprint':
'fp_e669a124b2', 'finish_reason': 'stop', 'logprobs': None}, id='run-
eeff6907-f91d-40b2-9ba7-c0e9464a0481-0', usage_metadata={'input_tokens':
44, 'output_tokens': 51, 'total_tokens': 95})
```

### Hugging Face Hub

Hugging Face Hub is an online repository for sharing open source Machine Learning models and datasets. It serves as the go-to platform for both providers and the community to publish open source language models. Hugging Face also offers free serverless inference for some models; however, this is limited to models under 10 GB in size. As a result, only small language models (SLMs) can be invoked for free, and that, too, only if they are supported.

Below are some models that are available on Hugging Face for free inference:

microsoft/Phi-3.5-mini-instruct

• HuggingFaceH4/zephyr-7b-beta

mistralai/Mistral-7B-Instruct-v0.3

google/gemma-2-27b-it

deepseek-ai/DeepSeek-R1-Distill-Qwen-32B

You can also search Hugging Face for other models available for free inference.

### Prerequisite

**Step 1:** Sign up with Hugging Face and create an API key.

**Step 2:** Create a file named .env in the application folder and save the Hugging Face keys shown below as an example. (<> should be replaced by the actual API key value.)

```txt
HUGGINGFACEHUB_API_TOKEN ='<>'
```

**Step 3:** Install the langchain\_huggingface package, the LangChain partner package for Hugging Face:

pip install langchain\_huggingface

### Code Example

This code uses the ChatHuggingFace and HuggingFaceEndpoint modules from the langchain\_huggingface package. HuggingFaceEndpoint is used to initialize the model endpoint for the Qwen model hosted on the Hugging Face server. And then, this endpoint is used to initialize and invoke the model:

import os

from langchain\_huggingface import ChatHuggingFace, HuggingFaceEndpoint from dotenv import load\_dotenv

\## Loading HuggingFace Hub API key from env file into an environment variable

```python
load_dotenv()
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv('HUGGINGFACEHUB
API_TOKEN')
```

```txt
## Defining HuggingFace Endpoint
model_endpoint = HuggingFaceEndpoint(
repo id="Qwen/Qwen3.5-27B:novita",
task="text-generation",
max new tokens=512
)
```

\## Creating HuggingFace Chat Model instance

\## Invoking Chat Model

llm.invoke("Explain Black Holes in two lines.")

### Output:

AIMessage(content='Black holes are regions in space where gravity is so strong that not even light can escape, formed from the remnants of large stars that collapse under their own gravity.\n\nThey are invisible to the naked eye as they emit no light, but their presence is inferred by the gravitational effects on nearby matter and the bending of light around them.', additional\_kwargs={}, response\_metadata={'token\_usage': ChatComple tionOutputUsage(completion\_tokens=74, prompt\_tokens=12, total\_tokens=86), 'model': '', 'finish\_reason': 'stop'}, id='run-27dadf2a-a018-4a07-8a0e-5 f3120a79330-0')

### Init Chat Model Interface

You would have noticed in the previous few examples that, to work with the chat models of different providers, you have to import their partner packages and initialize their respective chat model classes.

To simplify working with models of different providers, LangChain offers a unified interface called init\_chat\_model. You can initialize init\_chat\_model with the model name directly without the need to export its integration package. This is helpful when working or experimenting with models from multiple providers; you can maintain the same code and only modify the model name.

**Important** You still have to install the respective integration package of the provider in your environment to work with init\_chat\_model. A the corresponding AP

### How Init Chat Model Works

Internally, LangChain maintains a mapping between the model prefix and the provider name, as shown in Table 3-5. Based on the model name used to initialize init\_chat\_ model(), LangChain infers the provider from the model name prefix and uses the corresponding integration package.

Table 3-5. Model Prefix Mapping with Providers

| Model Prefix | Provider Name |
| --- | --- |
| gpt- \| o1 \| o3 | openai |
| claude | anthropic |
| gemini | google_vertexai |
| amazon | bedrock |
| command | cohere |
| accounts/fireworks | fireworks |
| mistral | mistralai |
| deepseek | deepseek |
| sonar | perplexity |
| grok | xai |
| solar | upstage |

**Caution** The mapping presented in Table 3-5 is not exhaustive and might change; hence, it is recommended to check the documentation for up-to-date mapping.

At times, merely providing the model name to init\_chat\_model() might not be enough to resolve the integration package. This is especially true when the same model is available in multiple platforms and integration packages.

For example, OpenAI models are available both with OpenAI and Azure OpenAI. Similarly, the Gemini models are available both in Google Vertex and the Gemini platform.

To help LangChain infer the integration package more accurately, you can optionally also use the provider name in init\_chat\_model() along with the model name. Table 3-6 shows the available mappings between provider names and integration packages.

Table 3-6. Provider Name Mapping with the Integration Package

| Provider Name | Integration Package |
| --- | --- |
| openai | langchain-openai |
| azure_openai | langchain-openai |
| anthropic | langchain-anthropic |
| azure_ai | langchain-azure-ai |
| google_vertexai | langchain-google-vertexai |
| google_genai | langchain-google-genai |
| anthropic_bedrock | langchain-aws |
| bedrock | langchain-aws |
| mistralai | langchain-mistralai |
| huggingface | langchain-huggingface |
| groq | langchain-groq |

**Caution** The mapping presented in Table 3-6 is not exhaustive and might change; hence, it is recommended to check the documentation for up-to-date mapping.

### Example 1: Use Only the Model Name

In this example, we import init\_chat\_model from the langchain.chat\_models package and then initialize it directly with the “gpt-5-mini” model. Also, notice that we have loaded the OpenAI API keys as usual.

We invoke the model and receive the expected response:

import os

from dotenv import load\_dotenv

from langchain.chat\_models import init\_chat\_model

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Creating OpenAI Chat Model instance

```python
llm = init_chat_model("gpt-5-mini")
```

\## Invoking Chat LLM

response = llm.invoke("Tell me a random science fact on Trees in one line.")

\## Print Content

print(response.content)

**Output**:

Many trees communicate and share nutrients through underground mycorrhizal fungal networks—often called the "wood wide web"—allowing them to signal stress and support seedlings.

### Example 2: Use the Provider and Model Names

Let us now try using the Gemini model “gemini-2.5-flash” with init\_chat\_model(), as shown in the snippet below. Interestingly, it throws an error in the output saying langchain-google-vertexai is not installed in the environment. This is because, as Table 3-5 shows, the prefix “gemini” maps to the langchain-google-vertexai package, but we have been using the langchain-google-genai package to work with Gemini models:

```python
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
## Loading Gemini API key from env file into an environment variable
load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv('GEMINI_API_KEY')
## Creating Gemini Chat Model instance
llm = init_chat_model("gemini-2.5-flash")
## Invoking Chat LLM
response = llm.invoke("Tell me a random science fact on Trees in
one line.")
## Print Content
print(response.content)
```

### Output:

ImportError: Could not import langchain-google-vertexai python package. Please install it with \`pip install langchain-google-vertexai\`

To help LangChain infer the package clearly, we can use Table 3-6 to find the provider name “google\_genai” corresponding to langchain-google-genai and prefix it with the model name in init\_chat\_model(). This is shown in the snippet below:

```python
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
## Loading Gemini API key from env file into an environment variable
load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv('GEMINI_API_KEY')
## Creating Gemini Chat Model instance
llm = init_chat_model("google_genai:gemini-2.5-flash")
## Invoking Chat LLM
response = llm.invoke("Tell me a random science fact on Trees in one line.")
```

```txt
Chapt Chatl
```

```txt
## Print Content
print(response.content)
```

### Output:

Trees can "communicate" and share resources with each other through vast underground networks of fungi called mycorrhizae.

### Example 3: Use Model Settings

Optionally, we can pass the model settings (e.g., temperature, timeout, max\_tokens, etc.) from Table 3-4 to init\_chat\_model() as shown below:

```python
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
## Loading Mistral API key from env file into an environment variable
load_dotenv()
os.environ["MISTRAL_API_KEY"] = os.getenv('MISTRAL_API_KEY')
## Creating Mistral Chat Model instance
llm = init_chat_model("mistral-large-latest", temperature=0.8, timeout=30,
max_tokens=500)
## Invoking Chat LLM
response = llm.invoke("Tell me a random science fact on Trees in
one line.")
## Print Content
print(response.content)
```

### Output:

Trees can communicate and share nutrients through underground fungal networks called the "Wood Wide Web."

### Multimodality in Chat Models

Traditional language models like GPT-3 and GPT-4 could only process textual input and generate textual output. Now, a new class of multimodal language models has emerged that can process different formats like images, audio, and video.

Currently, most modern models from major providers like OpenAI, Google Gemini, Claude, etc. support multimodality.

In LangChain, multimodal inputs can be passed within the “content” block of the HumanMessage wrapper by specifying the input type.

### Examples of Multimodal Input

Let’s go through some examples to understand how this works in practice.

### Input Image

For our examples, we’ll use the image in Figure 3-6 as input, downloaded from the following source:

![](images/page_116_image_9.jpg)

Figure 3-6. Sample input image for showing multimodal examples

```txt
https://st5.depositphotos.com/1007930/62661/i/450/depositphotos
626619490-stock-photo-portrait-romantic-girl-woods.jpg
```

### Passing an Image URL As Input

The OpenAI model gpt-5-mini, which we’ve been using so far, is a multimodal model that supports image inputs. This means it can process both text and images as input and generate meaningful responses based on visual information.

The quickest way to provide an image as input to the gpt-5-mini model is by using its URL. In the example below, we create HumanMessage that includes two types of content:

**"text"**: This provides instructions to the model, asking it to describe the image and list all the objects present.

**"image\_url"**: This contains the direct URL of the image.

By combining these two inputs, we can prompt the model to process the image and generate a meaningful response. From the output, it can be seen that gpt-5-mini was able to describe the input image and list all the objects with great accuracy!

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Setting Image URL
image_url = 'https://st5.depositphotos.com/1007930/62661/i/450/
depositphotos_626619490-stock-photo-portrait-romantic-girl-woods.jpg
##Creating Human Message with both text and image URL
message = HumanMessage(
content=[
{
100
```

```python
"type": "text",
"text": "Describe this image and list down all objects"
},
{
"type": "image_url",
"image_url": {"url": image_url}
},
1,
)
## Invoking Chat Model
response = llm.invoke([message])
## Print Response
print(response.content)
```

### Output:

The image depicts a serene outdoor scene featuring a young woman sitting on a chair in a forest setting.

\### Objects in the Image:

1. \*\*Young Woman\*\*: Dressed in a light-colored sweater and shorts, wearing a straw hat and holding a small bunch of flowers.

2. \*\*Chair\*\*: A green folding chair, positioned beside her.

3. \*\*Flowers\*\*: A small bouquet of flowers in her hand.

4. \*\*Forest\*\*: Numerous trees with a blurred background, indicating a wooded area.

5. \*\*Ground\*\*: Covered with dry leaves, creating a natural, rustic atmosphere.

The overall scene conveys a sense of calm and connection with nature.

### Passing a Local Image As Input

Instead of using a URL, the model can also be fed a local image as input. However, the image has to be encoded in base64 format before it can be used, as shown in the following example. Here, we asked the model to identify the season depicted in the same input image (that we saved locally), and, again, it answered correctly:

```python
Chapt Chatl
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
import base64
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
# Path to your image
image_path = "image.png"
# Function to encode the image
with open(image_path, "rb") as image_file:
base64_image = base64.b64encode(image_file.read()).decode("utf-8")
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
##Creating Human Message with both text and image URL
message = HumanMessage(
content=[
{
"type": "text",
"text": "What season is it in the image?",
"type": "image_url",
"image_url": {"url": f"data:image/jpeg;base64,{base64_
image}"},
},
1,
)
## Invoking Chat Model
response = llm.invoke([message])
```

```txt
## Print Response
print(response.content)
```

### Output:

The scene appears to depict autumn, as indicated by the fallen leaves covering the ground. The attire, including a sweater and hat, suggests a cooler temperature typical of this season.

### Multimodality Example with Free Gemini

Again, if you are looking for a free alternative to OpenAI’s multimodal LLM, then you can try the Google Gemini model gemini-2.5-flash. The following code demonstrates how to use the same input image with the Gemini model to identify the type of hat the woman is wearing:

```python
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.messages import HumanMessage
```

```txt
## Loading Gemini API key from env file into an environment variable
load_dotenv()
os.environ["GEMINI_API_KEY"] = os.getenv('GEMINI_API_KEY')
## Creating Gemini Chat Model instance
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", api_key=os.
environ["GEMINI_API_KEY"])
## Setting Image URL
image_url = 'https://st5.depositphotos.com/1007930/62661/i/450/
depositphotos_626619490-stock-photo-portrait-romantic-girl-woods.jpg
## Creating Human Message with both text and image URL
message = HumanMessage(
content=[
{
"type": "text",
"text": "What type of hat is the woman wearing?'
```

```txt
Chapt Chatl
```

```txt
},
{
"type": "image_url",
"image_url": {"url": image_url}
},
1,
)
```

```txt
## Invoking Chat Model
response = llm.invoke([message])
```

```txt
## Print Response
print(response.content)
```

### Output:

The woman is wearing a straw hat.

### Summary

Here are the key takeaways from this chapter:

We explored the differences between text completion models (legacy LLMs) and Chat Models in LangChain.

We understood the message formats used with Chat Models.

We discussed different ways to call Chat Models, including non-streaming, streaming, and batch processing, along with their corresponding LangChain methods.

We also saw how to work with multimodal inputs in LangChain.

## Generating Structured Outputs

### Introduction

Up to this point, we have been working with outputs from LLMs that are primarily freeflowing and unstructured text. In this chapter, we will shift our focus toward generating structured outputs using LLMs.

By the end of this chapter, you will understand

What structured output is and why it is important in the context of LLMs

Various approaches to generate structured output—both natively through an LLM and by using LangChain Output Parsers

### Introduction to LangChain Structured Outputs

In this section, we will first understand the motivation for generating structured outputs from LLMs. Then we will give a quick overview of the options available in LangChain for generating structured output.

### Motivation for Structured Output

Free-flow responses or unstructured outputs from LLMs are ideal for human users, for example, in chat-based interfaces such as ChatGPT, where natural, conversational responses create a better user experience.

### Chapter 4 Generatingcs

However, when LLMs are integrated into automated backend systems, unstructured output quickly becomes problematic. Unlike humans, machines require data to follow a strict format and schema for processing. Whether it’s a REST API, a database, or a data pipeline, the expected format is usually structured, such as a JSON object, XML document, or a Python dictionary or list.

Figure 4-1 illustrates this concept. Hence, when LLMs are intended for such backend workflows, it becomes important to enforce mechanisms that guide or constrain the LLM to produce structured output. This ensures that the data it generates can be parsed, validated, and consumed directly by downstream components.

![](images/page_123_image_3.jpg)

Figure 4-1. Importance of structured output formats

### Ways to Generate Structured Output in LangChain

LangChain primarily offers the following ways to generate structured outputs:

**with\_structured\_output Method**: This is a method of the Chat Model class that works only with models that support structured output generation natively.

**Output Parsers**: These are a set of custom parsers offered by LangChain, used with models that do not natively generate structured outputs.

**LangChain Agents**: LangChain provides a create\_agent() module for creating ReACT Agents, which includes configurations for generating structured output both for LLMs that natively support structured output and LLMs that don’t.

**Important** In this chapter, we will discuss only the first two approaches. The third approach, which involves the LangChain A 15.

### LangChain With Structured Output Method

In this section, we’ll explore LangChain’s with\_structured\_output() method in detail and understand the various options available for working with it.

### Overview of the with\_structured\_output() Method

Many modern LLM providers natively support generating structured output that conforms to a predefined schema. LangChain leverages this ability through its with structured\_output() method of the Chat Model class. This method enables you to instruct the LLM to return outputs in a structured format (such as a Pydantic model or TypedDict), ensuring consistency, type safety, and easier downstream processing.

If the LLM you want to use supports structured output natively, then with\_ structured\_output() is the most reliable and recommended approach.

### Supported Providers

The providers listed in Table 4-1 natively support structured output and offer official integrations with LangChain.

Table 4-1. List of Providers in LangChain That Support Structured Outputs

| Provider | Partner Package |
| --- | --- |
| ChatA | langchain-anthropic |
| ChatMistralAI | langchain-mistralai |
| ChatFireworks | langchain-fireworks |
| AAI | langchain-openai |
| ChatOpenAI | langchain-openai |
| ChatTogether | langchain-together |
| ChatVertexAI | langchain-google-vertexai |
| ChatGoogleGenerativeAI | langchain-google-genai |
| ChatGroq | langchain-groq |
| ChatCohere | langchain-cohere |
| ChatBedrock | langchain-aws |
| ChatH | langchain-huggingface |
| ChatNIDIA | langchain-nvidia-ai-endpoints |
| ChatOllama | langchain-ollama |
| ChatLlamaCpp | langchain-community |
| ChatAI | langchain-ai21 |
| ChatU | langchain-upstage |
| ChatD | databricks-langchain |
| ChatWatsonx | langchain-ibm |
| ChatXAI | langchain-xai |
| ChatPerplexity | langchain-perplexity |

**Important** This is an indicative list and may change over time. For the most up-to-date information, please verify with the official LangChain documentation.

### How with\_structured\_output() Works

To work with the with\_structured\_output() method, you first have to define a schema that specifies the expected structure of the output, including the attribute names, types, and optional descriptions.

```txt
## Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
```

The schema can be defined in one of the following formats:

1. Typing TypedDict

2. JSON Schema

3. Pydantic BaseModel

Once this method is called with the defined schema, it returns an object of type Runnable. (For your understanding, you can imagine that at this step, we bind the schema with the LLM.) This object can be invoked like a Chat Model with input, but it returns a structured output in accordance with the defined schema.

In the following sections, we will present examples of generating structured output using schemas defined with the three formats mentioned above.

### TypedDict Schema

In this section, we will see two examples of defining schemas with TypedDict. In the first example, we will create a simple schema, and in the second, a more detailed one.

### Example 1

In this example, we define a Python TypedDict class named UserProfile, which specifies the expected output fields: name, age, location, and interests. We then bind this schema to the LLM using the with\_structured\_output() method.

Finally, we invoke the LLM with a sample user profile input, which, in turn, extracts the details in the format defined by the schema and returns them as a Python dictionary:

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

from typing import TypedDict, List

\## Load OpenAI API key from the env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

### Chapter 4 Generatingcs

```python
## Define Expected Output Format
class UserProfile(TypedDict):
name: str
age: int
location: str
interests: List[str]
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(UserProfile)
## Invoke LLM
llm_with_structured_output.invoke("I'm Priya, 44, live in Bangalore and
love yoga, travel, data science.")
Output:
{'name': 'Priya',
'age': 44,
'location': 'Bangalore',
'interests': ['yoga', 'travel', 'data science']}
```

### Example 2

Now, let’s look at a more creative example where we add metadata to the schema fields using Annotated from the typing module. This can be useful to provide more context or instructions to the LLM.

In the example below, we define the UserProfile schema with field-level transformation instructions to the LLM using Annotated as follows:

• **Name**: Convert it to uppercase.

• **Age**: If the age is below 18, then append (underage) to Name.

**Location**: Append the country name after the location, if not provided.

**Interests**: Exclude interests that are related to studies.

We then use this UserProfile to bind the LLM using with\_structured\_output() and then invoke it with a sample user profile.

From the output, it can be observed that the LLM has not only generated structured output in accordance with the UserProfile schema but also transformed the input as per the instructions provided via Annotated:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from typing import TypedDict, List, Optional, Annotated
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
name: Annotated[str, "The user's full name. It should be converted to
uppercase"]
age: Annotated[int, "The user's age. If Age is below 18 append
(Underage) near name field."]
location: Annotated[str, "The user's location. Append country after
comma if not provided"]
interests: Annotated[Optional[List[str]], "The user's interest. Exclud
interests which are related to studies"]
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(UserProfile)
## Invoke LLM and Print output
output = llm_with_structured_output.invoke("I'm Annie, 16, live in London,
and I like painting, reading comics.. and maths.")
print(output)
Output:
{'name': 'ANNIE (Underage)',
'age': 16,
```

```txt
Chapter 4 Generatingcs
```

```txt
'location': 'London, United Kingdom',
'interests': ['painting', 'reading comics']}
```

**Note** The quality of data transformation, as shown in the above example, can vary based on the type of LLM being used.

### What About JSON, YAML, XML, etc.?

One thing to note in the example above is that the structured output is returned as a Python dictionary:

```txt
#Check type of the output
type(output)
Output
dict
```

This works perfectly fine if your downstream tasks are also Python-based. But what if you need the output in a different representation—like JSON, YAML, or XML?

No worries! Once you have the data as a Python dictionary, converting it to any of these formats just takes a few lines of Python code. Let us extend the above example and convert the dictionary output to other formats.

**Important** I PNA even though you can convert a P methods shown below, the result is just a String data type of P

### JSON Format

To convert the dictionary output into JSON format, you can use the json.dumps() function from Python’s built-in json library, which comes preinstalled with any standard Python distribution:

```python
pip install pyyaml
import yaml
# Convert to YAML
yaml_output = yaml.dump(output, sort_keys=False)
print(yaml_output)
Output:
name: ANNIE (Underage)
age: 16
location: London, United Kingdom
interests:
- painting
- reading comics
```

```python
import json
# Convert to JSON
json_output = json.dumps(output, indent=2)
print(json_output)
Output:
{
"name": "ANNIE (Underage)",
'age": 16,
"location": "London, United Kingdom",
'interests": [
'painting",
"reading comics"
}
```

### YAML Format

To convert the dictionary output to YAML format, you can use the yaml.dump() function from the yaml library. Unlike JSON, this library doesn’t come preinstalled, so you may need to install it first using

```python
from dicttoxml import dicttoxml
```

### Chapter 4 Generatingcs

### XML Format

To convert a Python dictionary into XML format, you can use the dicttoxml library. Just like with YAML, you’ll need to install it first using

```batch
pip install dicttoxml
```

```python
# dicttoxml expects the root key to be added, or it uses 'root' by default
xml_output = dicttoxml(output, custom_root='user', attr_type=False).
decode()
print(xml_output)
```

### Output:

```xml
<?xml version="1.0" encoding="UTF-8" ?>
<user>
<name>ANNIE (Underage)</name>
<age>16</age>
<location>London, United Kingdom</location>
<interests>
<item>painting</item>
<item>reading comics</item>
</interests>
</user>
```

### Python List

You can also convert a dictionary into other native Python data structures based on what your downstream system requires. For example, here’s how you can convert it into a Python list:

```txt
# Convert to List
list_output = list(output.values())
print(list_output)
```

### Output:

['ANNIE (Underage)', 16, 'London, United Kingdom', ['painting', 'reading comics']]

### Pydantic BaseModel Schema

You can also use Pydantic BaseModel to define a schema for structured output. Its syntax is similar to TypedDict and can also be combined with various Typing library options.

Let us understand this with an example.

### Example

In this example, we create a data class named UserProfile using the BaseModel module from the Pydantic library. We also use Annotated from Typing and Field from Pydantic to create a condition that age should be greater than 18 (gt=18).

After binding this schema with the LLM through with\_structured\_output(), we invoke it with user information. It returns a Pydantic object, which we print as a dictionary in the output:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field
from typing import List, Optional, Annotated
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define a custom class UserProfile using TypedDict
class UserProfile(BaseModel):
name: str
age: Annotated[int, Field(gt=18)]
location: str
```

```python
interests: Optional[List[str]] = None
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(UserProfile)
## Invoke LLM
output = llm_with_structured_output.invoke("John here.. 31, from Ohio I am
into jazz music, physics and camping")
## Print Output as Dictionary
print(output.model_dump())
Output:
{'name': 'John', 'age': 31, 'location': 'Ohio', 'interests': ['jazz music',
'physics', 'camping']}
```

**Note** When using P returns a Pydantic object. You can convert it to a Python dictionary, as shown in the example above.

**Tip** You can experiment by adding instructions to the LLM for additional transformation of input data through A TypedD data model example.

### JSON Schema

While TypedDict and Pydantic are Pythonic ways to define schemas, LangChain also supports defining structured output schemas using JSON Schema. This can be particularly helpful when working across languages, APIs, or configurations where JSON is a more natural fit.

### Example

In this example, we reimplement the UserProfile schema (previously implemented as a TypedDict) as a JSON Schema dictionary. We also provide the same field descriptions to instruct the LLM on how to format and transform data.

Just like before, we use with\_structured\_output() to bind this JSON Schema with the LLM and invoke it with a sample user profile. We can see that the output is similar to that in the earlier example:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
```

```python
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
# Defining schema as a plain JSON Schema dict
user_profile_schema = {
"name": "extract _user_profile",
"description": "Extracts user profile details such as name, age,
location, and interests.",
'parameters": {
"type": "object",
"properties": {
"name": {"type": "string",
"description": "The user's full name. It should be
converted to uppercase"
},
"age": {
"type": "integer",
"description": "This is user's age. If Age is below 18
append (Underage) near name field."
},
"location": {"type": "string",
"description": "The user's location. Append
country after comma if not provided"
}，
"interests": {
```

```python
"type": "array",
"items": {"type": "string"},
"description": "The user's interest. Exclude interests
which are related to studies"
},
}，
"required": ["name", "age", "location"]
}
}
# Use with_structured_output
llm_with_structured_output = llm.with_structured_output(user
profile_schema)
# Invoke LLM
llm_with_structured_output.invoke("I'm Annie, 16, live in London, and I
like painting, reading comics.. and maths.")
Output:
{'name': 'ANNIE (UNDERAGE)',
'age': 16,
'location': 'London, United Kingdom',
'interests': ['painting', 'reading comics']}
```

### Chapter 4 Generatingcs

### More Use Cases

So far, we have focused our discussion entirely on parsing a given user input into a specific key–value-structured format. This might lead you to believe that with structured\_output() is only meant for parsing input text into a structured format. However, the with\_structured\_output() method can also be used to create content structured according to a given schema.

Let us see a couple of examples.

### Example 1

In this example, we create a schema using TypedDict with two fields, “fact” and “joke,” and bind it with the LLM. Since the field names are self-explanatory, the LLM understands the expectation and generates both a fact and a joke for the topic “ice”, which is passed as input:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from typing import TypedDict
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define Expected Output Format
class Topic(TypedDict):
fact: str
joke: str
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(Topic)
## Invoke LLM
llm_with_structured_output.invoke("ice")
Output:
{'fact': 'Ice is less dense than liquid water, which is why it floats.',
'joke': 'Why did the ice cube break up with the glass? Because it found
someone cooler!'}
```

### Example 2

Here we define a schema class called Word with two fields: “synonym” and “antonym.” These field names are self-explanatory to the LLM, and hence it correctly returns them as structured output for the input “muscular”:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
```

### Chapter 4 Generatingcs

```python
from typing import TypedDict
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define Expected Output Format
class Word(TypedDict):
synonym: str
antonym: str
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(Word)
## Invoke LLM
llm_with_structured_output.invoke("muscular")
Output:
{'synonym': 'strong', 'antonym': 'weak'}
```

### Example 3

If the schema field names aren’t very intuitive, and the metadata in Annotated does not provide much clarity either, you can turn to few-shot prompting to help the LLM grasp the parsing logic. Let’s look at an example to understand how this works.

In this example, we’ve defined a UserProfile schema with non-intuitive field names such as “part1,” “part2,” and “part3.” Since these names don’t clearly convey their meaning, we use few-shot prompting to help the LLM understand the expected parsing logic.

To do this, we create a PromptTemplate with a few sample inputs and their corresponding structured outputs. This acts as guidance for the LLM.

As you can see from the results, the LLM successfully picks up the pattern from the few-shot examples:

part1 refers to the city mentioned in the user’s input.

part2 is the country that the city belongs to.

part3 is the capital of that country.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from typing import TypedDict, List, Optional, Annotated
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Create a Prompt Template with Few Shot Prompts
prompt_template = PromptTemplate(
template="""
Input: John here from Texas, I am 23 years old and I love playing
basketball and hiking.
Output: {{'part1': 'Texas', 'part2': 'USA', 'part3':
'Washington, D.C.'}}
Input: Hi.. am Priya. I love singing and writing. I live in Mumbai.
Output: {{'part1': 'Mumbai', 'part2': 'India', 'part3': 'New Delhi'}}
Input: Friends I am Akari. I am from Yokohama. I like food.
Output: {{'part1': 'Yokohama', 'part2': 'Japan', 'part3': 'Tokyo'}}
Input: {query}""",
input_variables=["query"],
)
## Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
part1: str
part2: str
part3: str
## Use with_structured_output
llm_with_structured_output = llm.with_structured_output(UserProfile)
```

### Chapter 4 Generatingcs

\## Format Prompt

prompt = prompt\_template.format(query= "I'm Jullian, 22, live in Leeds, and I like painting and reading.")

### ## Invoke LLM

llm\_with\_structured\_output.invoke(prompt)

### Output:

```txt
{'part1': 'Leeds', 'part2': 'United Kingdom', 'part3': 'London'}
```

### LangChain Output Parsers

In this section, we will understand the ecosystem of Output Parsers offered by LangChain and then dive deep into each with examples.

### Overview of How LangChain Output Parsers Work

LangChain Output Parsers are a collection of parsers that guide LLMs to produce structured output when they do not support it natively.

**Caution** Starting with LangChain v1.0, it is recommended to use LangChain Agents to generate structured output, especially if the underlying LLM does not support it. A Parsers still exist for backward compatibility, they are no longer recommended.

### Components of Output Parsers

The LangChain Output Parsers consist of two components:

**Format Instruction**: This includes a method called get\_format\_ instructions(), which generates an instruction prompt for the LLM that tells it how to format its response in a structured format (e.g., JSON) based on a given schema. The output generated by the LLM is a string—typically formatted in JSON, XML, etc., depending on the type of the Output Parser.

**Parser**: This includes a method called parse(), which takes the structured string output from the LLM and converts it into Python-native data types such as a dictionary, list, or Pydantic class instance, depending on the parser used.

### How to Work with Output Parsers

Below are typical steps that have to be followed while working with LangChain Output Parsers:

**Create a Schema**: Define a schema that the LLM should follow for generating structured output (e.g., a Pydantic model or a dictionary structure).

**Initialize the Output Parser**: Use the schema defined above to initialize an appropriate Output Parser.

**Create a Prompt Template**: Define a prompt template for your use case and append formatting instructions to it using the get\_ format\_instructions() method of the parser.

**Invoke the LLM**:Format the prompt template with user input and invoke the LLM to receive structured output (typically as a string in JSON, XML, etc.). If your downstream task can consume this string-based structured output, you can stop here.

**Parse the Structured Output (If Needed)**: If your downstream task requires a Python-native object (like a dictionary, list, or Pydantic model), use the parser’s parse() method to convert the structured string into the corresponding Python object.

### Types of Output Parsers

Table 4-2 summarizes the various Output Parsers available in LangChain. It outlines the input schema required by each parser, the format of the output generated by the LLM when formatting instructions are applied, and the final output after parsing using the parse() method.

Table 4-2. Types of LangChain Output Parsers with Details

| Name | Input Schema | Format Instruction Output | Parse Output |
| --- | --- | --- | --- |
| JsonOutputParser | Pydantic BaseModel | JSON string | Python dictionary |
| XMLOutputParser | XML Tags (optional) | XML string | Python dictionary |
| CommaSeparatedListOutputParser | None | Comma-separated string | Comma-separated Python list |
| PydanticOutputParser | Pydantic BaseModel | JSON string | Pydantic dictionary |
| StrOutputParser | Not applicable | Not applicable | String |

### JSON Output Parser

As the name suggests, LangChain’s JsonOutputParser formats an LLM’s response as JSON based on a Pydantic schema.

### How It Works

JsonOutputParser provides formatting instructions to the LLM to return a JSON-formatted string.

The use of the parse() method on the above LLM output converts this JSON string into a Python dictionary.

### Example

In this example, we import JsonOutputParser from the langchain\_core.output\_parsers module. Here, we will reuse the same UserProfile Pydantic class that we used earlier with with\_structured\_output().

**Steps**:

I. We start by creating an instance of JsonOutputParser named parser, passing in the UserProfile schema.

II. Then we define a PromptTemplate that includes a variable format\_instructions, which gets its default value from parser.get\_ format\_instructions().

III. We format the prompt with the user input, invoke the LLM with the formatted prompt, and print the output content.

From the output, you can see that the response is in proper JSON format, adhering to the structure defined by the UserProfile Pydantic class:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import List
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define Expected Output Format
class UserProfile(BaseModel):
name: str
age: int
location: str
interests: List[str]
## Define Parser
parser = JsonOutputParser(pydantic_object=UserProfile)
## Define Prompt Template
prompt_template = PromptTemplate(
template="""Parse following user Profile:
{profile}
```

```python
Chapter 4 Generatingcs
Follow below formatting instructions:
{format_instructions}
I I "
input_variables=["profile"],
partial_variables={"format_instructions": parser.get_format_
instructions()},
)
## Format Prompt with Input
input_prompt = prompt_template.format(profile= "I am Priya, 44, live in
Bangalore and I love yoga, travel, data science.")
## Invoke LLM
output = llm.invoke(input_prompt)
## Print Content of Output
print(output.content)
Output:
``json
{
"name": "Priya",
"age": 44,
"location": "Bangalore",
"interests": ["yoga", "travel", "data science"]
}
```

### How It Works

Behind the scenes, the formatting of LLM output as JSON is handled by a prompt.

As a developer, you don’t need to worry about writing these prompt instructions. LangChain automatically generates formatting instructions that guide the LLM to respond in valid JSON based on the Pydantic schema defined by you. You simply have to insert these instructions into your prompt using the get\_format\_instructions() method provided by the parser.

Let’s take a look at the actual input prompt that was used in our earlier example. You’ll notice that LangChain inserts a detailed set of formatting instructions, making it easier for the LLM to return a well-structured JSON output that matches the expected Pydantic schema:

```jsonl
## Let see the input prompt
print(input_prompt)
Output
Parse following user Profile:
I am Priya, 44, live in Bangalore and I love yoga, travel, data science.
Follow below formatting instructions:
The output should be formatted as a JSON instance that conforms to the JSON
schema below.
As an example, for the schema {"properties": {"foo": {"title": "Foo",
"description": "a list of strings", "type": "array", "items": {"type":
"string"}}}, "required": ["foo"]}
the object {"foo": ["bar", "baz"]} is a well-formatted instance of the
schema. The object {"properties": {"foo": ["bar", "baz"]}} is not well-
formatted.
Here is the output schema:
{"properties": {"name": {"title": "Name", "type": "string"}, "age": {"title":
"Age", "type": "integer"}, "location": {"title": "Location", "type": "string"},
"interests": {"items": {"type": "string"}, "title": "Interests", "type":
array"}}, "required": ["name", "age", "location", "interests"]}
```

### Parse into a Python Dictionary

Since JSON is not a native data type in Python, it is often practical to convert the JSON-formatted string returned by the LLM into a Python dictionary for easier downstream processing. This conversion can be handled conveniently using the parse() method provided by the parser:

```python
## Parse Content of Output
parsed_output = parser.parse(output.content)
print(parsed_output)
```

```txt
Chapter 4 Generatingcs
```

```txt
Output
{'name': 'Priya',
'age': 44,
'location': 'Bangalore',
'interests': ['yoga', 'travel', 'data science']}
```

### XML Output Parser

If you want to generate XML output using an LLM, LangChain provides the XMLOutputParser for this purpose.

### How It Works

XMLOutputParser provides formatting instructions to the LLM to return an XML-formatted string.

The use of the parse() method on the above LLM output converts this XML string into a Python dictionary.

### Example

The XMLOutputParser can be imported from the langchain\_core.output\_parsers module of LangChain. In this example, we initialize the parser without specifying any tag names. Similar to the previous parsers, we append XML formatting instructions to the prompt template by using the get\_format\_instructions() method.

The prompt is formatted with a sample user profile and passed to the LLM. The model responds with an XML string. Since no tag names were explicitly provided, the LLM intelligently infers them from the profile context:

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import XMLOutputParser
from langchain_core.prompts import PromptTemplate
```

```txt
## Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

````python
Chapter 4 Generatingcs
## Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
## Define Parser
parser = XMLOutputParser()
## Define Prompt Template
prompt_template = PromptTemplate(
template="""Parse following user Profile:
{profile}
Follow below formatting instructions:
{format_instructions}
I  I
input_variables=["profile"],
partial_variables={"format_instructions": parser.get_format_
instructions()},
)
## Format Prompt with Input
input_prompt = prompt_template.format(profile= "I am Priya, 44, live in
Bangalore and I love yoga, travel, data science.")
## Invoke LLM
output = llm.invoke(input_prompt)
## Print Content of Output
print(output.content)
Output:
```xml
<userProfile>
<name>Priya</name>
<age>44</age>
<location>Bangalore</location>
<hobbies>
<hobby>yoga</hobby>
````

## Chapter 4 Generatingcs

```txt
<hobby>travel</hobby>
<hobby>data science</hobby>
</hobbies>
</userProfile>
```

## Comma-Separated List Output Parser

CommaSeparatedListOutputParser is helpful when you want the LLM to return output as a comma-separated string that can also be converted into a Python list.

## How It Works

CommaSeparatedListOutputParser provides formatting instructions to the LLM to return a string of comma-separated values.

The use of the parse() method on the above LLM output converts this string into a Python list of comma-separated values.

## Example

You can import CommaSeparatedListOutputParser from the langchain\_core.output\_ parsers module. In this example, we create a parser instance and use its get\_format\_ instructions() method to embed formatting instructions into the prompt. The LLM produces comma-separated string values of continents as output:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import CommaSeparatedListOutputParser
from langchain_core.prompts import PromptTemplate
```

```python
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
```

```python
### Define Parser
parser = CommaSeparatedListOutputParser()
### Define Prompt Template
prompt_template = PromptTemplate(
template="""Answer user question:
{question}
Follow below formatting instructions:
{format_instructions}
I I
input_variables=["question"],
partial_variables={"format_instructions": parser.get_format
instructions()},
)
### Format Prompt with Input
input_prompt = prompt_template.format(question= "Give all
continents name.")
### Invoke LLM and Print Output
output = llm.invoke(input_prompt)
print(output.content)
```

## Output:

Asia, Africa, North America, South America, Antarctica, Europe, Australia

## Convert to a List

Although the LLM initially returns a string above, we can convert it into a Python list using the parse() method, as shown below:

```python
### <...Same code here as above example...>
### Parse Content of Output
parsed_output = parser.parse(output.content)
print(parsed_output)
```

```txt
Chapter 4 Generatingcs
```

**Output**:

```javascript
['Asia', 'Africa', 'North America', 'South America', 'Antarctica',
Europe', 'Australia']
```

## Pydantic Output Parser

The PydanticOutputParser is ideal when you want to convert the output of an LLM into a Pydantic object based on a predefined Pydantic class.

## How It Works

PydanticOutputParser provides formatting instructions to the LLM to return a JSON-formatted string.

The use of the parse() method on the above LLM output converts this JSON string into the defined Pydantic class.

## Example

PydanticOutputParser can be imported from the langchain\_core.output\_parsers module. In this example, we use the same UserProfile Pydantic model as before. The parser is initialized with the model, and after invoking the LLM, we use the parse() method to convert the output content into a UserProfile object:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import List
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
132
```

```python
### Define Expected Output Format
class UserProfile(BaseModel):
name: str
age: int
location: str
interests: List[str]
### Define Parser
parser = PydanticOutputParser(pydantic_object=UserProfile)
### Define Prompt Template
prompt_template = PromptTemplate(
template="""Parse following user Profile:
{profile}
Follow below formatting instructions:
{format_instructions}
input_variables=["profile"],
partial_variables={"format_instructions": parser.get_format_
instructions()},
)
### Format Prompt with Input
input_prompt = prompt_template.format(profile= "I am Priya, 44, live in
Bangalore and I love yoga, travel, data science.")
### Invoke LLM
output = llm.invoke(input_prompt)
### Parse Content of Output
parser.parse(output.content)
Output:
UserProfile(name='Priya', age=44, location='Bangalore', interests=['yoga',
'travel', 'data science'])
```

**Important** PParser internally relies on JsonOutputParser to instruct the LLM to generate output in JSON above). This JSON string can be converted into a Pydantic class object using the parse() method, as shown in the earlier example.

## Summary

Here are the key takeaways from this chapter:

Structured outputs are well-defined formats such as JSON, XML, YAML, or Python-native objects (dictionaries, lists, Pydantic models), which are used for downstream processing in LLM applications.

Some LLM providers natively support structured output generation (usually a Python dictionary) based on TypedDict, Pydantic, or JSON Schema. In LangChain, they can be accessed through the with\_ structured\_output() method.

If the LLM does not support structured output natively, we can use the Output Parsers of LangChain.

# Prompt Templates

## Introduction

In this chapter, we will learn about prompt templates in LangChain that will help you to maintain prompts for reusability.

By the end of this chapter, you will learn

• The motivation behind using prompt templates

The two main types of prompt template classes in LangChain: PromptTemplate and ChatPromptTemplate

Advanced techniques of using MessagesPlaceholder and FewShotPromptTemplate

## Introduction to Prompt Templates

In this section, we’ll begin with an introductory look at prompt templates—what they are, why they’re useful, and how they can help you build better prompts. We’ll walk through some examples to illustrate their advantages and then formally define what a prompt template is in the context of LangChain.

## Motivation for Prompt Templates

Let us first understand the broader motivation for using prompt templates. It’s important to understand why templatizing prompts isn’t just a good practice; it’s essential for building robust, scalable LLM applications.

```toml
### Input prompt for the first article for summarization
input_prompt1 = "Please summarize the following article concisely in two
paragraphs: <Some very long article content...>"
```

```txt
### Input prompt for the second article for summarization
input_prompt2 = "Please summarize the following article properly:
<Different long article content...>"
```

```txt
Chapter 5 P T
```

## Scenario

Let’s say your application workflow involves summarizing two different articles using an LLM. Your code might look something like the following.

## Without a Prompt Template

```markdown
### <... send input_prompt1 to the LLM ...>
```

```markdown
### <... somewhere else in the code ...>
```

```markdown
### <... send input_prompt2 to the LLM ...>
```

```txt
While this code works, it has a few clear drawbacks:
```

**Hard to Maintain**: Updating the prompt style wording requires changes in multiple locations.

**Inconsistency**: When multiple developers are involved, prompts intended to perform the same task may differ slightly across implementations, leading to unpredictable quality.

In contrast, here’s how your code should look if you use a prompt template.

## With a Prompt Template

prompt\_template = "Please summarize the following article concisely in two paragraphs: {article}"

```txt
### Input prompt for the first article for summarization
first_article = "Some very long article content..."
input_prompt1 = prompt_template.format(article=first_article)
```

```txt
### ... send input_prompt1 to the LLM ...
```

\## Input prompt for the second article for summarization second\_article = "Different long article content..." input\_prompt2 = prompt\_template.format(article=second\_article)

```txt
### ... send input_prompt2 to the LLM ...
```

## Advantages of Using a Prompt Template

From the previous examples, we can see that the following advantages are present in the improved code with the prompt template:

**Separation of Logic and Data**: The prompt logic is separated from data in a template. This makes the code clean and easy to follow.

**Reusability**: The same template can be reused throughout the codebase or across applications when stored centrally.

**Easy to Maintain**: Since prompt templates are defined centrally, keeping them up to date is easy.

**Standardization**: Using a standard template ensures consistency in prompt structure and output quality.

As you can see, it should be a no-brainer to use prompt templates to build scalable, maintainable production-grade applications.

## LangChain Prompt Templates

LangChain provides a convenient way to define prompt templates. Let us look at the example below for a quick overview of how it works.

## Note Don’t worry if you don’t understand everything; we will cover everything in detail in the next section.

In this example, we first import the PromptTemplate class from the langchain\_core. prompts package. Using this class, we define a prompt template in which {topic} is a variable placeholder.

Finally, the LLM is invoked twice with prompts formatted by passing two topic values to the prompt template.

## Chapter 5 P T

You can see that with the PromptTemplate class, you can easily create a prompt template and reuse it with multiple LLM invocations:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
### Loading OpenAI API key from env file into environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Define Prompt Template using LangChain
prompt_template = PromptTemplate.from_template("Give an interesting fact on
medieval belief on {topic} in one line")
### ------ First Invocation
### Format Prompt Template with value
prompt = prompt_template.format(topic = "cats")
### Invoking LLM and Print Output
response = llm.invoke(prompt)
print("Output 1: ", response.content)
### ------ Second Invocation
### Format Prompt Template with value
prompt = prompt_template.format(topic = "sun")
### Invoking LLM and Print Output
response = llm.invoke(prompt)
print("Output 2: ", response.content)
```

## Output:

Output 1:   In medieval Europe, cats—especially black ones—were often feared as witches' familiars or even witches in disguise, leading to their persecution.

Output 2:   Many medieval Europeans believed the Sun was a perfect luminous sphere fixed to a crystalline shell that revolved around a motionless Earth, its motion governed by angelic intelligences rather than physical forces.

## Deep Dive into LangChain Prompt Templates

![](images/page_156_image_5.jpg)

Figure 5-1. Types of prompt templates

At a high level, LangChain provides two main classes for building prompt templates, as shown in Figure 5-1:

**PromptTemplate**: Ideal for creating simple, string-based prompt templates

**ChatPromptTemplate**: Used for creating prompt templates based on chat messages

In the following sections, we’ll take a closer look at each of these template types to understand how and when to use them.

## PromptTemplate

PromptTemplate is used to create reusable templates for formatting simple stringbased prompts. It’s ideal when you want to interact with LLMs using plain text prompts, without using chat message structures.

There are two primary ways to create templates using PromptTemplate:

**Using the from\_template() Method**: This is the approach we’ve used so far, where the prompt string has variables as placeholders.

**By Directly Initializing the PromptTemplate Class**: You can also create a prompt template by explicitly passing the template string, input variables, and other parameters to its class constructor.

## PromptTemplate Using from\_template()

PromptTemplate can be imported from the langchain\_core.prompts module in LangChain. One of the simplest use cases is to create a template with a single variable placeholder by using the from\_template() method.

At runtime, you can format the template by passing the variable and its value using the format() method. This returns the final string with the placeholder filled in as shown below:

from langchain\_core.prompts import PromptTemplate

```txt
### Create Prompt Template
prompt_template = PromptTemplate.from_template("Tell me a joke about
{topic}")
```

```txt
### Format Prompt Template with value
prompt_template.format(topic = "cats")
```

**Output**:

```txt
'Tell me a joke about cats'
```

## PromptTemplate with Multiple Variables

PromptTemplate can also handle multiple variable placeholders within a single prompt. To format the template, you must pass all required variables and their values to the format() method, as shown below:

```python
from langchain_core.prompts import PromptTemplate
```

```txt
### Create Prompt Template
prompt_template = PromptTemplate.from_template("Tell me a {content_type}
about {topic} in {line_count} lines")
```

```txt
### Format Prompt Template
prompt_template.format(content_type = "fact", topic = "tortoise", line_
count = "two")
```

**Output**:

```txt
'Tell me a fact about tortoise in two lines'
```

## Using Partial Variables with PromptTemplate

LangChain provides a flexible way to define variables in a PromptTemplate with default values. These are called partial variables. If you don’t supply values for these variables while formatting, their defaults will be used automatically.

To define partial variables, use the partial\_variables parameter as a dictionary inside from\_template() as shown in the following example.

(When dealing with multiple parameters, you should explicitly define the prompt template using the template keyword to avoid errors.)

from langchain\_core.prompts import PromptTemplate

```txt
### Create Prompt Template with Partial Variables
prompt_template = PromptTemplate.from_template(
template= "Tell me a {content_type} about {topic} in {line_count} lines",
partial_variables = {"content_type":"joke","line_count":"three"}
)
### Format Prompt Template
prompt_template.format(topic = "elephant")
```

```txt
Chapter 5 P T
```

## Output:

```txt
'Tell me a joke about elephant in three lines'
```

## Alternative Way of Declaring Partial Variables

LangChain also allows you to assign partial variables after a PromptTemplate has already been created. This is done using the partial() method as demonstrated in the following example:

```python
from langchain_core.prompts import PromptTemplate
```

```txt
### Create Prompt Template
prompt_template = PromptTemplate.from_template(template= "Tell me a
{content_type} about {topic} in {line_count} lines")
```

```python
### Assign Partial Variables to Prompt Template
prompt_template = prompt_template.partial(content_type = "fact", line_count
= "two")
```

```txt
### Format Prompt Template
prompt_template.format(topic = "elephant")
```

## Output:

```txt
'Tell me a fact about elephant in two lines'
```

## Using Functions with Partial Variables

It is also possible to get the value of a partial variable dynamically through a function. In the example below, a function get\_date is created to return the current date. This function is used as the value of the partial variable {date}, such that when the prompt is formatted, it executes the function and assigns the current date to the date variable:

```python
from langchain_core.prompts import PromptTemplate
from datetime import datetime
```

```txt
### Define function to get current date
def get_date():
now = datetime.now()
return now.strftime("%m/%d/%Y")
```

```txt
### Create Prompt Template
prompt_template = PromptTemplate.from_template(template= "Give me news on
{topic} for today {date}")
```

```python
### Assign Partial Variables to Prompt Template
prompt_template = prompt_template.partial(date = get_date)
```

```txt
### Format Prompt Template
prompt_template.format(topic = "sports")
```

## Output:

```txt
'Give me news on sports for today 04/14/2025'
```

## Directly Initializing the PromptTemplate Class

As discussed at the beginning of this section, there is an alternative way to define a prompt template by directly initializing the PromptTemplate class instead of using the from\_template() method. The example below demonstrates how the same parameters we used with from\_template(), such as template, input\_variables, and partial\_variables, can be passed directly to PromptTemplate() while creating its instance:

from langchain\_core.prompts import PromptTemplate

```python
### Create Prompt Template
prompt_template = PromptTemplate(input_variables=['topic'],
partial_variables={'content_type': 'fact', 'line_count': 'two'},
template='Tell me a {content_type} about {topic} in {line_count} lines')
### Format Prompt Template
prompt_template.format(topic = "universe")
```

## Output:

```txt
'Tell me a fact about the universe in two lines'
```

```txt
Chapter 5 P T
```

```txt
### Create Prompt Template
prompt_template = PromptTemplate.from_template("Tell me a joke about
{topic}")
### Invoke Prompt Template with value
prompt_template.invoke("cats")
```

## Invoking PromptTemplate

Essentially, PromptTemplate is a type of Runnable class only. Hence, we can use the invoke method on PromptTemplate, which returns an object of type StringPromptValue containing a formatted prompt string. The snippet below demonstrates how to invoke the prompt:

from langchain\_core.prompts import PromptTemplate

## Output:

```txt
StringPromptValue(text='Tell me a joke about cats')
```

This StringPromptValue object can be passed directly to the Chat Model’s invoke method. Below is the complete end-to-end example:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Create Prompt Template
prompt_template = PromptTemplate.from_template("Tell me a joke about
{topic}")
### Invoke Prompt Template with value
prompt = prompt_template.invoke("cats")
```

```txt
### Invoke LLM with prompt and print content
response = llm.invoke(prompt)
print(response.content)
```

**Output**:

Why was the cat sitting on the computer? It wanted to keep an eye on the mouse.

## ChatPromptTemplate

In Chapter 3, we learned that Chat Models work best with prompts structured as messages rather than plain strings. However, the PromptTemplate we explored in the previous section is designed only for creating string-based prompts.

Hence, LangChain provides the ChatPromptTemplate module, which allows us to build message-based templates. Despite this difference in format, the fundamentals of working with ChatPromptTemplate remain similar to what we’ve already learned with PromptTemplate.

There are two ways to define a ChatPromptTemplate in LangChain:

• Using the **from\_messages() method** of ChatPromptTemplate

By directly initializing the **ChatPromptTemplate class**

Let’s explore how ChatPromptTemplate works through some practical examples.

## ChatPromptTemplate Using from\_messages()

ChatPromptTemplate can be imported from the langchain\_core.prompts module. In this example, we use the from\_messages() method to create a chat prompt template by defining a list of message templates for each of the three possible roles: system, user, and ai.

The prompt is then formatted using the format() method, providing values for all required variables. Finally, the formatted output is printed as output:

from langchain\_core.prompts import ChatPromptTemplate

```python
### Create Chat Prompt Template
prompt_template = ChatPromptTemplate.from_messages([
("system", "You are a {assistant_type}"),
```

```txt
Chapter 5 P T
```

```python
("user", "Tell me a joke about {topic}"),
("ai", "{greeting}! Why was the cat sitting on the computer? Mouse
hunting!")
])
### Format Chat Prompt Template
prompt = prompt_template.format(assistant_type = "funny person", topic =
"cats", greeting = "Hola")
### Print Formatted Prompt
print(prompt)
```

## Output:

```txt
System: You are a funny person
Human: Tell me a joke about cats
AI: Hola! Why was the cat sitting on the computer? Mouse hunting!
```

## Directly Initializing the ChatPromptTemplate Class

This example is similar to the previous one, but instead of using the from\_messages() method, we directly initialize the ChatPromptTemplate class with a list of message templates.

This approach is preferred because it allows additional parameters, such as partial variables, to be specified, which is not possible with from\_messages(). We’ll see this in the next example:

from langchain\_core.prompts import ChatPromptTemplate

```julia
### Create Chat Prompt Template
prompt_template = ChatPromptTemplate([
("system", "You are a {assistant_type}"),
("user", "Tell me a joke about {topic}"),
("ai", "{greeting}! Why was the cat sitting on the computer? Mouse
hunting!")
])
```

```txt
### Format Chat Prompt Template
prompt = prompt_template.format(assistant_type = "funny person", topic =
"cat", greeting = "Hola")
```

```txt
### Print Formatted Prompt
print(prompt)
```

## Output:

```txt
System: You are a funny person
Human: Tell me a joke about cat
AI: Hola! Why was the cat sitting on the computer? Mouse hunting!
```

## Using Partial Variables with ChatPromptTemplate

Just like with PromptTemplate, you can use partial\_variables in ChatPromptTemplate to define default values for certain variables. If a value for a partial variable isn’t explicitly provided, then the default is automatically used.

In the following example, we set a default value for “assistant\_type”. While formatting the prompt, this value is not passed, yet the default is applied:

from langchain\_core.prompts import ChatPromptTemplate

```txt
### Create Chat Prompt Template with Partial Variable
prompt_template = ChatPromptTemplate([
("system", "You are a {assistant_type}"),
("user", "Tell me a joke about {topic}"),
("ai", "{greeting}! Why was the cat sitting on the computer? Mouse
hunting!")
], partial_variables={"assistant_type":"humorous person"})
### Format Chat Prompt Template
prompt = prompt_template.format(topic = "cat", greeting = "Hello")
### Print Formatted Prompt
print(prompt)
```

```txt
Chapter 5 P T
```

## Output:

```txt
System: You are a humorous person
Human: Tell me a joke about cat
AI: Hello! Why was the cat sitting on the computer? Mouse hunting!
```

## Invoking ChatPromptTemplate

Just like PromptTemplate, ChatPromptTemplate is also a type of Runnable. When you invoke a ChatPromptTemplate using the invoke() method, it returns an object of type ChatPromptValue. This object contains structured message objects such as SystemMessage, HumanMessage, and AIMessage, corresponding to the roles defined in your template.

Here’s an example:

from langchain\_core.prompts import ChatPromptTemplate

```txt
### Create Chat Prompt Template with Partial Variable
prompt_template = ChatPromptTemplate([
("system", "You are a {assistant_type}"),
("user", "Tell me a joke about {topic}"),
("ai", "{greeting}! Why was the cat sitting on the computer? Mouse
hunting!")
], partial_variables={"assistant_type":"humorous person"})
### Invoke Chat Prompt Template
prompt_template.invoke({"topic" : "cat", "greeting" : "Hello"})
Output:
ChatPromptValue(messages=[SystemMessage(content='You are a
humorous person', additional_kwargs={}, response_metadata={}),
HumanMessage(content='Tell me a joke about cat', additional_kwargs={},
response_metadata={}), AIMessage(content='Hello! Why was the cat sitting
on the computer? Mouse hunting!', additional_kwargs={}, response_
metadata={})])
```

The ChatPromptValue object can be used to invoke the LLM as a prompt. Below is the complete end-to-end example:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Create Chat Prompt Template with Partial Variable
prompt_template = ChatPromptTemplate([
("system", "You are a {assistant_type}"),
("user", "Tell me a joke about {topic}"),
("ai", "{greeting}! Why was the cat sitting on the computer? Mouse
hunting!")
], partial_variables={"assistant_type":"humorous person"})
### Invoke Prompt Template with value
prompt = prompt_template.invoke({"topic" : "cat", "greeting" : "Hello"})
### Invoke LLM with prompt and print content
response = llm.invoke(prompt)
print(response.content)
```

## Output:

Why did the cat sit on the computer? It wanted to keep an eye on the mouse.

## Advanced Topics

The basic concepts of LangChain PromptTemplates and ChatPromptTemplates that we learned in the previous section are usually enough to help you build any type of LLM application. Still, LangChain provides a few more advanced tools that can make your life as a developer easy. Let’s explore them in this section.

## MessagesPlaceholder

MessagesPlaceholder in LangChain lets you add a placeholder for a list of messages inside a ChatPromptTemplate. This is useful when you want to dynamically insert content such as previous conversation history or example messages for few-shot prompting.

Let’s understand it with an example.

## Simple Example of MessagesPlaceholder

MessagesPlaceholder is available inside the langchain\_core.prompts module of LangChain.

In the example below:

I. We create a ChatPromptTemplate with a system message, a MessagesPlaceholder called “message\_history”, and a {user\_ question} variable.

II. Then we define a list “conversation\_history” containing one HumanMessage and one AIMessage, denoting previous conversations between the user and the LLM.

III. Finally, we invoke the prompt by passing the value of both message\_history (i.e., conversation\_history) and user\_question.

IV. It can be seen that the message list got inserted in the ChatPromptValue output.

from langchain\_core.prompts import ChatPromptTemplate, MessagesPlaceholder from langchain.messages import HumanMessage, AIMessage

```julia
### Create Prompt Template with Placeholder
prompt_template = ChatPromptTemplate([
("system", "You are helpful assistant"),
MessagesPlaceholder("message_history"),
("user", "{user_question}")
])
```

```python
### Create list of conversation history as list of Messages
conversation_history = [HumanMessage(content="How old is Earth?"),
AIMessage(content="The Earth is 4.5 billion
years old.")]
### Invoke Prompt Template
prompt_template.invoke({"message_history": conversation_history, "user
question":"What is its diameter?"})
Output:
ChatPromptValue(messages=[SystemMessage(content='You are helpful
assistant', additional_kwargs={}, response_metadata={}),
HumanMessage(content='How old is Earth?', additional_kwargs={}, response_
metadata={}), AIMessage(content='The Earth is 4.5 billion years old.',
additional_kwargs={}, response_metadata={}), HumanMessage(content='What is
its diameter?', additional_kwargs={}, response_metadata={})])
```

## Alternative Shorthand Style

Instead of importing MessagesPlaceholder, you can use a simpler shorthand by specifying the role “placeholder” directly in the ChatPromptTemplate. This will produce exactly the same output as the previous one:

```python
from langchain_core.prompts import ChatPromptTemplate
from langchain.messages import HumanMessage, AIMessage
```

```txt
### Create Prompt Template with Placeholder
prompt_template = ChatPromptTemplate([
("system", "You are helpful assistant"),
("placeholder","{message_history}"),
("user", "{user_question}")
])
### Create list of conversation history as list of Messages
conversation_history = [HumanMessage(content="How old is Earth?"),
AIMessage(content="The Earth is 4.5 billion
years old.")]
```

## Chapter 5 P T

```txt
### Invoke Prompt Template
prompt_template.invoke({"message_history": conversation_history, "user
question":"What is its diameter?"})
```

## Complete Example with an LLM

Below is the complete end-to-end implementation of MessagesPlaceholder with the LLM. We have reused the setup of MessagesPlaceholder with ChatPromptTemplate from the previous example. The rest of the implementation is self-explanatory:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage, AIMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
### Loading OpenAI API key from env file into environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Create Prompt Template with Placeholder
prompt_template = ChatPromptTemplate([
("system", "You are helpful assistant"),
MessagesPlaceholder("message_history"),
("user", "{user_question}")
])
### Create list of conversation history as list of Messages
conversation_history = [HumanMessage(content="How old is Earth?"),
AIMessage(content="The Earth is 4.5 billion
years old.")]
### Invoke Prompt Template
prompt = prompt_template.invoke({"message_history": conversation_history,
"user_question":"What is its diameter?"})
```

\## Invoke LLM with prompt and print content response = llm.invoke(prompt) print(response.content)

**Output**:

The average diameter of Earth is about 12,742 kilometers (7,918 miles).

## FewShotPromptTemplate

LangChain provides a dedicated class, FewShotPromptTemplate, for working with fewshot prompts.

**Note** Few-shot prompting is a prompting technique in which the LLM presented with several sets of input and output as examples to make it adapt to the desired output style.

Let’s understand how FewShotPromptTemplate works with an example.

## Example of FewShotPromptTemplate

FewShotPromptTemplate can be imported from the langchain\_core.prompts module. At first glance, the example below might look a bit complex, but don’t worry, we’ll break it down step by step.

**Create Few-Shot Examples**: We start by creating a list of example inputs and outputs. In this case, the input is a country name, and the output is a sentence describing the longest river in that country.

**Define the PromptTemplate**: Next, we create a PromptTemplate to match the examples from the step above. The template takes a country and its corresponding answer.

**Create the FewShotPromptTemplate**: Now, we combine everything into a FewShotPromptTemplate with the following parameters:

**examples**: The few-shot examples from step I.

**example\_prompt**: The PromptTemplate from step II.

**prefix**: (Optional) A prefix to introduce the prompt.

**suffix**: (Important!) Despite the name appearing to be optional like the prefix above, this is mandatory. It should actually contain a variable whose value has to be provided at runtime. It is {user\_input} in our case.

**Invoke the Prompt**: Finally, we invoke the prompt by passing a value for {user\_input}. The resulting prompt will include all fewshot examples followed by the user input—ready to be sent to the LLM.

from langchain\_core.prompts import PromptTemplate, FewShotPromptTemplate

```python
### Create Examples for Few Shots Prompt
few_shot_examples = [
{
"country": "Egypt",
"answer": "Longest river of Egypt is Nile",
},
{
"country": "India",
"answer": "Longest river of India is Ganga",
},
{
"country": "Bangladesh",
"answer": "Longest river of Bangladesh is Padma",
},
{
"country": "Canada",
"answer": "Longest river of Canada is Mackenzie River",
}，
]
### Create Prompt Template that complies above Examples
few_shot_example_prompt = PromptTemplate.from_template("User Input:
{country}\n{answer}")
```

```python
### Create Few Shot Prompt Template
few_shot_prompt_template = FewShotPromptTemplate(
examples=few_shot_examples,
example_prompt=few_shot_example_prompt,
prefix="Give longest river of every country in input",
suffix="User Input: {user_input}"
)
### Invoke Few Shot Prompt Template and Print
prompt = few_shot_prompt_template.invoke({"user_input": "United States"})
print(prompt.to_string())
Output:
Give longest river of every country in input
User Input: Egypt
Longest river of Egypt is Nile
User Input: India
Longest river of India is Ganga
User Input: Bangladesh
Longest river of Bangladesh is Padma
User Input: Canada
Longest river of Canada is Mackenzie River
User Input: United States
```

## Complete Example with an LLM

The code below reuses the previous setup of the FewShotPromptTemplate and uses it with an LLM to provide a more complete example:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
```

## Chapter 5 P T

```python
### Loading OpenAI API key from env file into environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Create Examples for Few Shots Prompt
few_shot_examples = [
{
"country": "Egypt",
"answer": "Longest river of Egypt is Nile",
},
{
"country": "India",
"answer": "Longest river of India is Ganga",
},
{
"country": "Bangladesh",
"answer": "Longest river of Bangladesh is Padma",
},
{
"country": "Canada",
"answer": "Longest river of Canada is Mackenzie River",
},
]
### Create Prompt Template that complies above Examples
few_shot_example_prompt = PromptTemplate.from_template("User Input:
{country}\n{answer}")
### Create Few Shot Prompt Template
few_shot_prompt_template = FewShotPromptTemplate(
examples=few_shot_examples,
example_prompt=few_shot_example_prompt,
prefix="Give longest river of every country in input",
suffix="User Input: {user_input}"
)
156
```

```txt
### Invoke Few Shot Prompt Template
prompt = few_shot_prompt_template.invoke({"user_input": "Australia"})
```

\## Invoke LLM with prompt and print content

response = llm.invoke(prompt)

print(response.content)

## Output:

Longest river of Australia is Murray River

## Example Selectors of FewShotPromptTemplate

LangChain’s FewShotPromptTemplate includes built-in support for Example Selectors, which allow you to dynamically select relevant examples at runtime based on the user’s query.

Instead of hardcoding static examples into your prompt, an Example Selector intelligently chooses the most appropriate few-shot examples from a larger pool. This approach makes your prompt strategy context-aware and scalable, helping the LLM produce high-quality output. Figure 5-2 illustrates this concept of an Example Selector.

![](images/page_174_image_10.jpg)

Figure 5-2. How an Example Selector works with FewShotPromptTemplate

Table 5-1 lists the built-in Example Selectors available in LangChain.

Table 5-1. Types of LangChain Example Selectors

| Name | Class | Description |
| --- | --- | --- |
| L | LES | S fit within a given length constraint (usually token limit). |
| Ngram | NGramOES | P (i.e., similar word or phrase patterns) with the input. |
| S | SSES | Chooses examples that are semantically similar to the user's input with the help of vector embeddings to calculate the closeness between examples and input. |
| MMR | MMRES | Balances between similarity and diversity. It picks examples that are not only relevant to the input but also diverse among themselves to avoid redundancy. |

**Note** In this chapter, we’ll focus only on NGramO ES LengthBasedExampleSelector. The other two—SemanticSimilarityExampleSelector and MaxMarginalRelevanceExampleSelector—will be covered later in the book, once we’ve learned about embeddings and vector stores.

## Length-Based Example Selector

LengthBasedExampleSelector helps control how many examples are picked from the example pool based on a predefined length limit. The idea is simple: If the user input is long, fewer examples are selected so that the final prompt stays within the length constraint. On the other hand, if the user input is short, more examples can be included.

This is useful when working with LLMs with a strict context size limit, as it ensures that the full prompt (few-shot examples plus user input) remains within the allowed size.

Let’s understand this better with the help of an example in the next section.

## Example of LengthBasedExampleSelector

LengthBasedExampleSelector can be imported from the langchain\_core.example\_ selectors module of LangChain. In this example, we define a pool of ten product review examples, each associated with a sentiment label (positive, negative, or neutral) and a corresponding prompt template.

Next, we create an instance of LengthBasedExampleSelector by passing in the example list and the prompt template. We also set a max\_length of 100 words to limit the total word count of the final prompt.

By default, LengthBasedExampleSelector uses word count to compute example length. However, you can define a custom function and assign it to the get\_text\_length parameter if you want to use a different method for length calculation (like character count or token count).

Unlike earlier examples, where we passed static examples to the FewShotPromptTemplate, here we pass the example\_selector instead. This dynamically selects examples based on the total length constraint.

When the FewShotPromptTemplate is invoked with a user review, it intelligently includes only a subset of examples (in this case, four) that fit within the word limit defined by max\_length:

from langchain\_core.prompts import PromptTemplate, FewShotPromptTemplate from langchain\_core.example\_selectors import LengthBasedExampleSelector

```python
### Create Few Shot Example Pool
few_shot_examples = [
{
"review": "This smartwatch exceeded my expectations with its sleek
design and long battery life.",
"sentiments": "The user review is Positive",
},
{
"review": "The vacuum cleaner broke down after just two uses,
totally disappointed.",
"sentiments": "The user review is Negative",
},
```

```jsonl
{
"review": "The blender works fine, but it’s a bit noisier than I
anticipated.",
"sentiments": "The user review is Neutral",
},
{
"review": "Absolutely love the camera quality on this phone—photos
are stunning even in low light!",
"sentiments": "The user review is Positive",
},
{
"review": "The laptop gets hot quickly and slows down during basic
tasks.",
"sentiments": "The user review is Negative",
"review": "Received the jacket on time, fits okay, color’s a bit
off from the pictures.",
"sentiments": "The user review is Neutral",
"review": "These headphones deliver crisp sound and the noise
cancellation is top-notch.",
"sentiments": "The user review is Positive",
},
{
"review": "The software crashes frequently and customer support is
unresponsive.",
"sentiments": "The user review is Negative",
},
{
"review": "It’s just a regular notebook—nothing to rave or complain
about.",
"sentiments": "The user review is Neutral",
},
```

```python
Chapter 5 P T
"review": "Super comfy shoes, wore them all day at the event and
felt great!",
"sentiments": "The user review is Positive",
},
]
### Create Prompt Template that complies with above Examples
few_shot_example_prompt = PromptTemplate.from_template("User Review:
{review}\n{sentiments}")
### Create Length Based Example Selector
length_example_selector = LengthBasedExampleSelector(
examples=few_shot_examples,
example_prompt=few_shot_example_prompt,
max_length=100,
)
### Create Few Shot Prompt Template
few_shot_prompt_template = FewShotPromptTemplate(
example_selector=length_example_selector,
example_prompt=few_shot_example_prompt,
suffix="User Review: {user_review}",
)
### Invoke Few Shot Prompt Template and Print
prompt = few_shot_prompt_template.invoke({"user_review": "I liked the
watch, it is sleek and modern. But the dial could have been bigger"})
print(prompt.to_string())
Output:
User Review: This smartwatch exceeded my expectations with its sleek design
and long battery life.
The user review is Positive
User Review: The vacuum cleaner broke down after just two uses, totally
disappointed.
The user review is Negative
```

## Chapter 5 P T

User Review: The blender works fine, but it’s a bit noisier than I anticipated.

```txt
The user review is Neutral
```

User Review: Absolutely love the camera quality on this phone—photos are stunning even in low light! The user review is Positive

User Review: I liked the watch, it is sleek and modern. But the dial could have been bigger

Just to further prove our point, let us invoke the same FewShotPromptTemplate again, this time with a longer user review. Since the total allowed prompt length is capped at 100 words, this time only three examples are selected from the example pool to stay within the limit. This demonstrates how the length selector dynamically adjusts the number of examples based on the user’s input length:

prompt = few\_shot\_prompt\_template.invoke({"user\_review": "The phone is good but its camera quality could have been better with crisp and sharp images. However the AI feature of the phone is good and helps you with productivity"})

## Output:

User Review: This smartwatch exceeded my expectations with its sleek design and long battery life.

The user review is Positive

User Review: The vacuum cleaner broke down after just two uses, totally disappointed.

The user review is Negative

User Review: The blender works fine, but it’s a bit noisier than I anticipated.

The user review is Neutral

User Review: The phone is good but its camera quality could have been better with crisp and sharp images. However the AI feature of the phone is good and helps you with productivity

## NGram Overlap Example Selector

NGramOverlapExampleSelector selects examples based on ngram overlap using the sentence-level BLEU score (from the NLTK library). This allows the selector to measure how closely the example text (in the example pool) matches the user input based on shared phrases (ngrams). Examples are internally scored and ranked in descending order of similarity.

## Caution As of LangChain v1.0, NGramOverlapExampleSelector has been marked legacy and moved to the langchain-classic package. You should avoid using this feature in production.

NGramOverlapExampleSelector then uses an important parameter called “threshold” to determine how many examples are selected based on their BLEU score from the above-ranked list. Table 5-2 shows how the value of this threshold parameter influences the selection.

Table 5-2. Behavior of NGramOverlapExampleSelector Based on the Threshold Value

| Threshold Value | Behavior |
| --- | --- |
| &lt; 0 | S |
| == 0 | Filters out examples with zero overlap. |
| > 0 and ≤ 1 | Includes only examples with BLE |
| > 1 | No examples are selected (since the BLE |

## Install the NLTK Library

NGramOverlapExampleSelector internally uses the popular NLP library called NLTK to compute the BLEU score. Hence, it is a prerequisite to install the NLTK library using pip, if not installed already:

pip install nltk

## Example of NGramOverlapExampleSelector

NGramOverlapExampleSelector is available in the langchain\_classic.prompts.example\_ selector.ngram\_overlap module. In this example, we first define a pool of few-shot examples and a prompt template. We then initialize the NGramOverlapExampleSelector with a chosen threshold of 0.5 for this example.

The selector is then used for initializing FewShotPromptTemplate, which is invoked with the input: “Tell me a fact on whales”. As shown in the output, only fact-based examples are selected due to their similarity to the input query:

```python
from langchain_classic.prompts.example_selector.ngram_overlap import
NGramOverlapExampleSelector
from langchain_core.prompts import PromptTemplate, FewShotPromptTemplate
```

```txt
### Create Few Shot Example Pool
few_shot_examples = [
{"input": "Tell me a fact about cats", "output": "Cats sleep for 70% of
their lives."},
{"input": "Tell me a fact about elephants", "output": "Elephants can
recognize themselves in a mirror."},
{"input": "Tell me a fact about dolphins", "output": "Dolphins have
names and call each other."},
{"input": "Tell me a joke about dogs", "output": "Why did the dog sit
in the shade? Because he didn’t want to be a hot dog!"},
{"input": "Tell me a joke about fish", "output": "What do you call a
fish without eyes? Fsh."},
{"input": "Tell me a joke about parrots", "output": "Why did the parrot
get a timeout? For using fowl language!"}
]
### Create Prompt Template that complies above Examples
example_prompt = PromptTemplate(
input_variables=["input", "output"],
template="User: {input}\nBot: {output}'
)
```

```python
### Create Ngram Overlap Based Example Selector
ngram_example_selector = NGramOverlapExampleSelector(
examples=few_shot_examples,
example_prompt=example_prompt,
## Lowered to allow for approximate matching
)
### Create Few Shot Prompt Template
few_shot_prompt_template = FewShotPromptTemplate(
example_selector=ngram_example_selector,
example_prompt=example_prompt,
prefix="The following are examples of user queries and bot responses:",
suffix="User: {input}\nBot:"
)
### Invoke Few Shot Prompt Template and Print
prompt = few_shot_prompt_template.invoke({"input": "Tell me a fact on
whales"})
print(prompt.to_string())
Output:
The following are examples of user queries and bot responses:
User: Tell me a fact about cats
Bot: Cats sleep for 70% of their lives.
User: Tell me a fact about elephants
Bot: Elephants can recognize themselves in a mirror.
User: Tell me a fact about dolphins
Bot: Dolphins have names and call each other.
User: Tell me a fact on whales
Bot:
```

```python
### Invoke Few Shot Prompt Template and Print
prompt = few_shot_prompt_template.invoke({"input": "Tell me interesting
fact on whales"})
print(prompt.to_string())
```

## Shortcoming of NGramOverlapExampleSelector

NGramOverlapExampleSelector relies on the BLEU score, which works well for identifying linguistic similarity but struggles with semantic understanding. This means it may fail to match inputs that differ in structure but have the same meaning.

For example, if we slightly modify our earlier input by adding the word “interesting,” the selector is unable to find any matching examples even though the intent is the same:

## Output:

The following are examples of user queries and bot responses:

User: Tell me interesting fact on whales

Bot:

NGramOverlapExampleSelector is handy for simple use cases that require structural similarity. But for semantic-based selection, the other two LangChain selectors, namely, SemanticSimilarityExampleSelector and MaxMarginalRelevanceExampleSelector, are better choices. We will explore these later in the book after we have learned the concepts of embeddings and vector stores.

## Summary

Here are the key takeaways from this chapter:

Prompt templates are a powerful way to build reusable, consistent, and easy-to-maintain prompts.

LangChain provides two main prompt template types: PromptTemplate for simple string prompts and ChatPromptTemplate for chat-based interactions.

The MessagesPlaceholder utility helps you insert a dynamic list of messages into a ChatPromptTemplate, making it especially useful for including chat history or few-shot examples.

For use cases that require few-shot prompting, LangChain offers FewShotPromptTemplate, which offers built-in Example Selectors. These selectors automatically select relevant examples from a predefined example pool based on the user’s input and include them in the final prompt.

**PART III**

# Integrations and Utilities for RAG in LangChain

# Document Loaders

## Introduction

In this chapter, we will explore LangChain Document Loaders, a collection of utilities that load documents of various types and from different sources into a standard LangChain Document format.

By the end of this chapter, you will

Understand the motivation behind using Document Loaders in LangChain.

Learn the structure and format of a LangChain Document.

Explore the standard methods and capabilities provided by Document Loaders and the usage of commonly used Document Loaders.

Understand how commonly used Document Loaders work through practical examples.

## Overview of a LangChain Document Loader

In this section, we’ll explore the motivation behind using LangChain’s Document Loader, followed by a detailed look into its key functionalities and available options.

## Motivation for a LangChain Document Loader

Consider a scenario where you’re building a Retrieval-Augmented Generation (RAG) application that needs to ingest data from multiple formats, such as PDF, TXT, JSON, CSV, and more. While Python offers various libraries to handle these file types individually, this approach has certain drawbacks:

**Fragmented Codebase**: Each file format often requires a separate library with its own interface and code usage, leading to non-standard code.

**Various Integrations**: When your data doesn’t reside on the local file system but instead comes from cloud storage, public websites, social media platforms, etc., setting up and maintaining different integrations becomes difficult.

**Multiple File Object Formats**: Different libraries return content in varying object formats, making it harder to standardize document processing steps such as chunking, embedding, and storage in vector databases.

**Limited Scalability**: Managing diverse load mechanisms for each data source slows development, especially in early-stage prototyping, where speed is essential.

LangChain addresses this gap by offering two utility components that work together to provide a seamless development experience:

1. LangChain Document

2. LangChain Document Loader

Let us explore them in detail in the next sections.

## LangChain Document

A LangChain Document is a fundamental data structure in LangChain that holds the content of a source file (e.g., PDF, JSON) along with its associated metadata. It follows a predefined structure, as described below.

## Structure

A LangChain Document consists of two parts:

**Page Content**: The actual content of the source file.

**Metadata**: It contains information about the source file.

Figure 6-1 illustrates this structure to give you visual clarity of a LangChain Document.

![](images/page_188_image_6.jpg)

Figure 6-1. Structure of a LangChain Document

## Example

The code below demonstrates how to create a LangChain Document by importing it from the langchain\_core.documents module. In this example, we assign the sample text “Hello, world!” to the page\_content field and add some custom metadata. Finally, we print the content, metadata, and type of the document:

from langchain\_core.documents import Document

```txt
document = Document(
page content="Hello, world!",
metadata={"source": "https://example.com", "purpose": "Explain
LangChain Document Loader"}
)
```

```txt
Chapter 6 Docd
```

```python
### Print output
print("Content:", document.page_content)
print("Metadata:", document.metadata)
print("Type:", type(document))
```

## Output:

```txt
Content: Hello, world!
Metadata: {'source': 'https://example.com', 'purpose': 'Explain LangChain
Document Loader'}
Type: <class 'langchain_core.documents.base.Document'>
```

## Advantage of a LangChain Document

Regardless of the original file format, a LangChain Document stores the data in a standardized, universal structure as explained above. This helps eliminate the complexity of handling various file object types in your code when building a document processing pipeline for a RAG application.

## LangChain Document Loaders

While a LangChain Document provides a standardized structure for various file formats, **LangChain Document Loaders** standardize how different Python libraries are used to load these documents.

Document Loaders in LangChain are a set of utility components that help you load data from various sources and file formats into a standardized format of LangChain Document objects. They serve as connectors between your raw data (PDFs, text files, JSON, web pages, etc.) and LangChain’s document processing pipelines.

**Caution** The majority of Document Loaders were developed by the community and maintained in the langchain-community package. H M was officially deprecated by LangChain, and in June 2026 all its modules were moved to the langchain-classic package, which holds legacy modules of LangChain. H is advisable not to use any Document Loaders from the langchain-classic package in production. You can, however, still use third-party document loaders that have their own integration package with LangChain (e.g., U

## Standard Methods

LangChain offers a variety of Document Loaders (such as PyPDFLoader, CSVLoader, TextLoader, JSONLoader, WebBaseLoader, etc.), each acting as a wrapper around existing Python libraries for specific file types. All of these loaders expose a standard set of methods for loading content into LangChain Document objects. Table 6-1 outlines these standard methods.

Table 6-1. Standard Methods of Document Loaders

| Method | Description |
| --- | --- |
| load() | Load data into Document objects. |
| aload() | A |
| lazy_load() | Lazy load data into Document objects. |
| alazy_load() | A |
| load_and_split() | Load documents and split into chunks. |

**Important** Document Loaders are essentially wrappers around other P libraries. Hence, you have to install the underlying libraries corresponding to the Document Loader you are working with.

**Note** We will cover load\_and\_split() in Chapter 7, which deals with Text S

## Example 1: Load a PDF File with PyPDFLoader

LangChain offers multiple Document Loader classes for reading PDF files. In this example, we’ll use PyPDFLoader, which is based on the pypdf Python library. Make sure to install this package before proceeding:

pip install pypdf

In this example, we import the PyPDFLoader module from the langchain\_classic. document\_loaders package.

As a best practice, we will use Python’s os module to construct file paths in all examples. This avoids platform-specific issues related to hardcoded slashes (/ or \) and ensures the code works across Windows, MacOS, and Linux.

We then initialize PyPDFLoader with the file path and use the load() method to load the document. Once loaded, we print the number of documents and the metadata of the first one:

```python
import os
from langchain_classic.document_loaders import PyPDFLoader
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "sample.pdf")
### Initialize Document Loader & Load Document
loader = PyPDFLoader(file_path)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
Output:
Loaded 30 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.pdf',
'page': 0}
```

## What’s Happening Here?

When you load a file using a Document Loader, it returns a list of documents. To access individual documents, you need to use indexing. That’s why in the example above, we accessed metadata using docs[0].metadata.

```txt
Chapter 6 Docd
The following snippet confirms that docs is a list and each item in it is a
Document object:
### Document Loader Returns List of Document
print(type(docs))
print(type(docs[0]))
Output:
<class 'list'>
<class 'langchain_core.documents.base.Document'>
And if you print docs, you can clearly see it’s a list of Document objects, each
containing metadata and the page_content field as shown below:
print(docs)
Output:
[Document(metadata={'source': '/Users/ankur/Desktop/Langchain/documents/
sample.pdf', 'page': 0}, page_content='Lorem ipsum \nLorem...' ),
Document(metadata={'source': '/Users/ankur/Desktop/Langchain/documents/
sample.pdf', 'page': 1}, page_content='In non mauris justo...'),
Document(metadata={'source': '/Users/ankur/Desktop/Langchain/documents/
sample.pdf', 'page': 2}, page_content='Lorem ipsum dolor...'),
Document(metadata={'source': '/Users/ankur/Desktop/Langchain/documents/
sample.pdf', 'page': 29}, page_content='Lorem ipsum justo...'),]
You may wonder why the output says 30 documents were loaded when we
only passed one PDF file. That’s because our sample PDF contains 30 pages, and
PyPDFLoader treats each page as a separate document.
Note This behavior is specific to PyPDFLoader. Other loaders, like
PyMuPDF4LLMLoader, can be configured to treat the entire PDF file as a single
document.
```

```txt
Chapter 6 Docd
```

## View Content

To view the content of a particular page, you can access the page\_content field of a document. (Output has been truncated for brevity.)

print(docs[0].page\_content)

## Output:

```txt
Lorem ipsum
Lorem ipsum dolor sit amet, consectetur adipiscing
elit. Nunc ac faucibus odio...
```

Next, let’s see an example of loading a simple text file.

## Example 2: Load a Text File with TextLoader

To load a plain text file, we can use the TextLoader class from the langchain\_classic. document\_loaders module. The steps are exactly the same as the previous example. Once the document is loaded, we print the number of documents and their metadata:

```python
import os
from langchain_classic.document_loaders import TextLoader
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "sample.txt")
### Initialize Document Loader & Load Document
loader = TextLoader(file_path)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
Output:
Loaded 1 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.txt'}
```

## Points to Note Here

Although the code is similar to the previous example, there are a couple of things worth noting from the output:

It shows that only one document is loaded. Unlike PyPDFLoader, TextLoader treats an entire file as a single document, which makes sense because text files aren’t divided into pages, regardless of their size.

The metadata content depends on the underlying loader. Since page information does not apply to text files, it’s not included in the metadata here.

## View Content

To view the actual content of the loaded document, you can access the page\_content field of the Document object as shown below. (Output is omitted for brevity.)

print(docs[0].page\_content)

## Async Load

LangChain provides an asynchronous version of the load() method, called aload(), which is useful for loading documents asynchronously. In the example below, we use the same TextLoader but call aload() with await, which is the standard way to invoke asynchronous functions or methods in Python:

import os

from langchain\_classic.document\_loaders import TextLoader

\## Get the current working directory

cwd = os.getcwd()

\## Construct the full path to the file

file\_path = os.path.join(cwd, "documents", "sample.txt")

\## Initialize Document Loader & Load Document

loader = TextLoader(file\_path)

docs = await loader.aload()

```python
docs_iterator = loader.lazy_load()
```

file\_path = os.path.join(cwd, "documents", "sample.pdf")

```txt
Chapter 6 Docd
```

```julia
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
```

**Output**:

```txt
Loaded 1 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.txt'}
```

## Lazy Load

The load() method we used in earlier examples reads the entire file into memory all at once and returns a list of documents. This approach is known as eager loading.

As an alternative, all Document Loaders in LangChain offer a lazy\_load() method. Instead of loading everything at once, it returns a generator object that yields one document at a time on demand. This approach is especially helpful when handling large files or multiple files.

Below is an example using PyPDFLoader with lazy\_load(). Here, output is omitted for brevity:

import os

from langchain\_classic.document\_loaders import PyPDFLoader

\## Get the current working directory

```txt
cwd = os.getcwd()
```

\## Construct the full path to the file

\## Initialize Document Loader

```hcl
loader = PyPDFLoader(file_path)
```

\## Lazy load document

The use of lazy\_load() is highly beneficial when the file size is large or when working with many documents, as it optimizes memory usage and improves performance.

Table 6-2 shows the comparison between load() and lazy\_load() for your quick reference.

Table 6-2. load() vs. lazy\_load()

| Feature | load() | lazy_load() |
| --- | --- | --- |
|  | Memory usage Loads entire content at once into memory Loads one document at a time on (eager load) | demand (lazy load) |
| Return type | List of Document objects | Generator yielding Document objects |
| Performance | Faster for small files | Better for large files or many documents |
| Use case | Simple or small-scale scenarios | Scalable, memory-efficient scenarios |

## Advantage of LangChain Document Loaders

LangChain Document Loaders offer a significant advantage by abstracting the complexity of using different Python libraries for reading various file formats. Since it converts files of various formats into a common standard LangChain Document format, it becomes easier to process it further in the document processing pipeline of chunking, vectorization, and storing in vector DBs. This is illustrated in Figure 6-2.

![](images/page_196_image_7.jpg)

Figure 6-2. Advantage of LangChain Document Loaders

## Landscape of LangChain Document Loaders

The LangChain ecosystem offers nearly 200 types of Document Loaders. Covering each one individually is not feasible, but in this section, we will provide a high-level overview of the landscape by categorizing them into groups. This will give you a better idea of the available options.

That said, it’s highly recommended to check the official LangChain documentation to identify the right Document Loader for your requirement and to understand their configurations. Some of the loaders rely on open source Python libraries, while others are built on top of paid APIs for more advanced capabilities.

## PDF Loaders

In the earlier section, we explored how PyPDFLoader can be used to load content from PDF files. However, PDFs often contain complex elements such as tables, images, and multi-column layouts, which makes parsing them more challenging.

To address this, LangChain offers a variety of PDF loaders—each with its own strengths in accuracy, performance, and support for different content types, such as tables, images, and scanned documents via OCR (Optical Character Recognition).

Some commonly used PDF loaders in the LangChain ecosystem include

**PyPDFLoader**: Basic text extraction using the pypdf package underneath it; good for simple PDFs.

**PDFPlumberLoader**: Allows finer control over layout and tables.

**PyMuPDF4LLMLoader**: An enhanced loader optimized for LLM input from PDFs.

**UnstructuredLoader**: Uses the unstructured.io API; supports rich layouts, OCR, and more. However, the underlying API of unstructured.io is not free to use.

**PyMuPDFLoader**: A fast and efficient loader using the fitz library (PyMuPDF).

**AmazonTextractPDFLoader**: Uses AWS Textract service to extract text and structured data (paid).

**MathPixPDFLoader**: Especially suited for documents with math and scientific notations (paid).

## Loaders for Common File Types

This category of loaders is designed to handle common file formats such as text, CSV, JSON, and others. Apart from PDF loaders, these are among the most frequently used loaders in LangChain-based applications. Below is a list of some key loaders for common file types:

**CSVLoader**: Loads data from .csv files

• **TextLoader**: Loads plain text files (.txt)

**JSONLoader**: Loads structured data from .json files, with flexible parsing using jq\_schema

**JSONLinesLoader**: Designed for .jsonl files where each line is a valid JSON object

**UnstructuredMarkdownLoader**: Parses .md files using the Unstructured API

**UnstructuredWordDocumentLoader**: Supports loading .doc and.docx Word files

## Web-Based Loaders

These loaders are useful for extracting content from general web pages or specific online platforms and loading it as LangChain Document objects. Below are some of the important loaders in this category:

**WebBaseLoader**: Loads the content of any web page by taking its URL

**BSHTMLLoader**: Loads an HTML file using Beautiful Soup

**GitHubFileLoader**: Fetches files directly from GitHub repositories

**WikipediaLoader**: Retrieves articles from Wikipedia based on search queries

## Cloud Storage Loaders

These loaders are designed to connect with popular cloud storage platforms and load files directly into LangChain as documents. Below are some of the popular loaders available for cloud storage systems:

**GoogleDriveLoader**: Loads files from Google Drive

**DropboxLoader**: Loads files from Dropbox

**S3FileLoader**: Loads files from Amazon S3

**AzureBlobStorageFileLoader**: Loads documents stored in Microsoft Azure Blob Storage

**GCSFileLoader**: Loads data from Google Cloud Storage

**OneDriveLoader**: Loads documents from Microsoft OneDrive accounts

**SharePointLoader**: Loads files from SharePoint sites

## Loaders for Social and Messaging Platforms

This loader category can work with popular social media and messaging platforms and load their data into the LangChain Document format. The loaders of some popular platforms are as follows:

**TwitterTweetLoader**: Loads tweets from Twitter/X for a given user or search query

**RedditPostsLoader**: Fetches posts and threads from Reddit communities

**WhatsAppChatLoader**: Parses exported WhatsApp chat files and converts them into documents

**TelegramChatFileLoader**: Loads Telegram chat data from exported JSON or HTML files

**FacebookChatLoader**: Extracts conversations from Facebook Messenger export files

• **DiscordChatLoader**: Loads message history from Discord channels

**SlackDirectoryLoader**: Parses Slack exports from workspace archives and loads them as documents

**Note** The loaders listed above represent only a subset of what LangChain offers. It is strongly recommended to check the official LangChain documentation for the complete, up-to-date list of supported loaders tailored to different use cases.

## Examples of Various Document Loaders

We have already seen the working of PyPDFLoader and TextLoader in the earlier introductory sections. In this section, we will walk you through the usage of some other commonly used loaders.

All loaders in the subsequent examples are available in the LangChain Classic package and can be imported from the langchain\_classic.document\_loaders module.

These examples will help reinforce the idea that most loaders have a similar usage pattern. The main difference lies in the configuration options, which depend on the specific underlying Python library.

## CSV Loader

In this example, we load a CSV file containing 100 rows using CSVLoader. This loader treats each row as a separate document, which is why the output says that 100 documents have been loaded:

import os

from langchain\_classic.document\_loaders import CSVLoader

\## Get the current working directory

cwd = os.getcwd()

\## Construct the full path to the file

file\_path = os.path.join(cwd, "documents", "sample.csv")

```txt
Chapter 6 Docd
```

```python
### Initialize Document Loader & Load Document
loader = CSVLoader(file_path)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
Output:
Loaded 100 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.csv',
'row': 0}
Content:
Index: 1
Customer Id: DD37Cf93aecA6Dc
First Name: Sheryl
Last Name: Baxter
Company: Rasmussen Group
City: East Leonard
Country: Chile
Phone 1: 229.077.5154
Phone 2: 397.884.0519x718
Email: zunigavanessa@smith.info
Subscription Date: 2020-08-24
```

## JSON Loader

To work with JSONLoader, you need to install the jq Python package as shown below:

pip install jq

## Content of the JSON File

Just to help you visualize, the content of the sample.json file we’re going to load looks like below. Now we will see how we can load this file in two different ways:

```jsonl
[ {"color": "red", "value": "#f00"},
{"color": "green", "value": "#ofo"},
{"color": "blue", "value": "#oof"},
{"color": "cyan", "value": "#off"},
{"color": "magenta", "value": "#fof"},
{"color": "yellow", "value": "#ffo"},
{"color": "black", "value": "#o0o"} ]
```

## Load Entire JSON As a Single LangChain Document

JSONLoader provides a parameter called jq\_schema that allows you to control how the JSON file is parsed and loaded.

In this example, we use jq\_schema=“.” to tell the loader to treat the entire JSON object as a single document. As seen in the output, only one document is loaded, and docs[0]. page\_content prints the entire JSON file:

```python
import os
from langchain_classic.document_loaders import JSONLoader
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "sample.json")
### Initialize Document Loader & Load Document
loader = JSONLoader(
file_path=file_path,
jq_schema= ".",
text content=False
)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
```

```txt
Chapter 6 Docd
```

```jsonl
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
Output:
Loaded 1 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain_Review/documents/
sample.json', 'seq_num': 1}
Content:
[{"color": "red", "value": "#f00"}, {"color": "green", "value": "#0f0"},
{"color": "blue", "value": "#00f"}, {"color": "cyan", "value": "#0ff"},
{"color": "magenta", "value": "#f0f"}, {"color": "yellow", "value":
"#ff0"}, {"color": "black", "value": "#000"}]
```

## Load Each JSON Array Record As a LangChain Document

If you want to treat each record in the JSON array as a separate document, you can pass jq\_schema=“.[]” to JSONLoader.

This configuration tells the loader to iterate over each element in the top-level list and convert it into a separate LangChain Document. As a result, seven documents are loaded, and docs[0].page\_content prints just the first record in the printed output:

```python
import os
from langchain_classic.document_loaders import JSONLoader
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "sample.json")
### Initialize Document Loader & Load Document
loader = JSONLoader(
file_path=file_path,
jq_schema= ".[]",
text content=False
)
docs = loader.load()
188
```

```python
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
Output:
Loaded 7 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.
json', 'seq_num': 1}
Content:
{"color": "red", "value": "#f00"}
```

## Directory Loader

DirectoryLoader is extremely useful for loading multiple files from a directory, especially when working with a collection of documents. However, it is important to note that DirectoryLoader is not a true document loader on its own—it delegates the actual file reading to appropriate loaders, such as TextLoader, PyPDFLoader, CSVLoader, etc.

In the example below, we use DirectoryLoader with TextLoader to recursively load multiple text files from the “documents” folder, including subfolders.

While initializing DirectoryLoader, we use

path to specify the directory to scan

• glob=“\*\*/\*.txt” to fetch only .txt files recursively

loader\_cls=TextLoader to tell it how to load each file

• show\_progress=True to display a progress bar during loading.

From the output, we can observe the following:

sample2.txt and sample.txt were loaded from the main “documents” folder.

sample3.txt was loaded from inside a subfolder named “subfolder” within the “documents” directory.

```python
Chapter 6 Docd
import os
from langchain_classic.document_loaders import DirectoryLoader, TextLoader
### Get the current working directory
cwd = os.getcwd()
### Set your documents folder path
folder_path = os.path.join(cwd, "documents")
### Initialize the DirectoryLoader to load only .txt files using TextLoader
loader = DirectoryLoader(
path=folder path,
## Recursive pattern for .txt files
## Use TextLoader for each file
show_progress=True # Optional: shows a progress bar
)
### Load documents
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
## Iterate and print metadata
for idx, doc in enumerate(docs, start=1):
print(f"Document {idx}:")
print("Metadata:", doc.metadata)
print("-" * 60)
Output:
100%|
| 3/3 [00:00<00:00, 573.83it/s]
Loaded 3 document(s)
Document 1:
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
sample2.txt'}
```

```yaml
Document 2:
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.txt'}
Document 3:
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/subfolder/
sample3.txt'}
```

## About Glob

DirectoryLoader in LangChain uses the glob parameter to determine which files to load by matching file path names against a specified pattern. The term glob comes from the Python glob module, which is used to search for files using wildcard matching.

Table 6-3 illustrates several useful examples of glob patterns commonly used with DirectoryLoader.

Table 6-3. Examples of Glob Patterns for DirectoryLoader

| Pattern | Meaning |
| --- | --- |
| "*.txt" | A |
| "**/*.txt" | A |
| "*.csv" | A |
| "**/*.json" | A |
| "**" | A |
| "data_*.txt" | Files starting with data_ and ending in .txt |
| "202*.txt" | Files that start with 202 (like 2020, 2021, etc.) and end in .txt |

**Note** If your glob pattern selects files of multiple formats (e.g., .pdf, .docx,.csv together), you must use a file loader that can handle multiple formats. For example, you can use U file types via an AP langchain-unstructured package.

```txt
Chapter 6 Docd
```

## Base HTML Loader

```python
To load HTML files as LangChain Documents, you can use the BSHTMLLoader
(Beautiful Soup HTML Loader). To work with this loader, you have to install the
beautifulsoup and lxml packages as shown below:
pip install beautifulsoup4
pip install lxml
The use of BSHTMLLoader is similar to that of other file loaders we saw earlier.
It considers the entire HTML file as a single LangChain Document, as observed in
the output:
import os
from langchain_classic.document_loaders import BSHTMLLoader
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "sample.html")
### Initialize Document Loader & Load Document
loader = BSHTMLLoader(file_path)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
Output:
Loaded 1 document(s)
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/sample.
html', 'title': 'Sample HTML 1'}
Content:
Sample HTML 1
192
```

```txt
Minime vero, inquit ille, consentit.
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Inscite
autem medicinae et gubernationis ultimum cum ultimo sapientiae comparatur.
Cur igitur, cum de re conveniat, non malumus usitate loqui?
```

```txt
Si qua in iis corrigere voluit, deteriora fecit.
At quicum ioca seria, ut dicitur, quicum arcana, quicum occulta omnia?
```

## Web Base Loader

WebBaseLoader is useful for loading the contents of web pages (i.e., HTML content from a URL) as a LangChain Document object.

Unlike file-based loaders that require a local file path, WebBaseLoader accepts a URL. It automatically fetches the web page content, parses it, and converts it into a LangChain Document for downstream processing.

In the example below, we load the LangChain documentation page using WebBaseLoader:

from langchain\_classic.document\_loaders import WebBaseLoader

```python
### Initialize Document Loader with website URL
page_url = "https://python.langchain.com/docs/concepts/document_loaders/"
loader = WebBaseLoader(web_paths=[page_url])
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
Output:
Loaded 1 document(s)
Metadata: {'source': 'https://python.langchain.com/docs/concepts/document
loaders/', 'title': 'Document loaders | LangChain', 'description': '*
Document loaders API reference', 'language': 'en'}
```

```txt
Chapter 6 Docd
```

Content:

```txt
Document loaders | LangChain
```

Skip to main contentWe are growing and hiring for multiple roles for LangChain, LangGraph and LangSmith. ReferenceMoreContributingPeopleError referenceLangSmithLangGraphLangChain HubLangChain JS/TSv0.3v0.3v0.2v0.1 SearchIntroductionTutorialsBuild a Question Answering application over a Graph DatabaseTutorialsBuild a simple LLM application with chat models..

## Wikipedia Loader

WikipediaLoader is a specialized document loader to retrieve content directly from Wikipedia articles. It wraps around the Python Wikipedia package and returns data in LangChain’s standardized Document format. As a prerequisite, we have to install the Wikipedia package as shown below:

pip install wikipedia

To initialize WikipediaLoader, you can provide a query string to search within Wikipedia. Here, each Wikipedia result is treated as a single LangChain Document. You can limit the number of documents (i.e., Wikipedia articles) to be loaded using the load max\_docs parameter, as demonstrated in the example below.

(The output is truncated for brevity.)

from langchain\_classic.document\_loaders import WikipediaLoader

```python
### Initialize Document Loader & Load Document
loader = WikipediaLoader(query="LangChain", load_max_docs=2)
docs = loader.load()
### Print output
print(f"Loaded {len(docs)} document(s)")
print("Metadata:", docs[0].metadata)
print("Content:")
print(docs[0].page_content)
```

## Output:

Loaded 2 document(s)

Metadata: {'title': 'LangChain', 'summary': "LangChain is a software framework that helps facilitate the integration of large language models (LLMs) into applications. As a language model integration framework, LangChain's use-cases largely overlap with those of language models in general, including document analysis and summarization, chatbots, and code analysis.", 'source': 'https://en.wikipedia.org/wiki/LangChain'}

Content:

LangChain is a software framework that helps facilitate the integration of large language models (LLMs) into applications. As a language model integration framework, LangChain's use-cases largely overlap with those of language models in general, including document analysis and summarization, chatbots, and code analysis.

== History ==

LangChain was launched in October 2022 as an open source project by Harrison Chase, while working at machine learning startup Robust Intelligence. The project quickly garnered popularity, with improvements from hundreds of contributors on GitHub, trending…

## Summary

Here are the key takeaways from this chapter:

LangChain Document Loaders serve as wrappers for external Python libraries and APIs to load data into the standard Document format used in LangChain.

A LangChain Document consists of two main parts: metadata and page\_content.

All Document Loaders provide standard methods such as load() and lazy\_load() to retrieve documents.

There are nearly 200 Document Loaders available, and while their usage patterns are similar, they differ in configuration options based on the underlying library wrap.

# Text Splitters

## Introduction

In this chapter, we will explore LangChain Text Splitters, which split documents into smaller chunks.

By the end of this chapter, you will

Understand the motivation for using Text Splitters.

Identify key concepts intrinsic to Text Splitters.

Explore the standard methods and capabilities of various splitters available in LangChain.

## Overview of LangChain Text Splitters

In this section, we will take an overview of LangChain Text Splitters. We’ll begin by understanding what text splitters are and how they work and then explore the various types of text splitters available in the LangChain ecosystem.

## What Are LangChain Text Splitters

Text Splitters in LangChain are a set of utility classes designed to split long documents into smaller chunks. These chunks are especially useful in RAG (Retrieval-Augmented Generation) applications, where they are vectorized and stored in a vector database for efficient retrieval.

Apart from RAG applications, Text Splitters can be used in other use cases, for example, MapReduce-based text summarization.

## Why Do We Need Text Splitters

Splitting large documents into smaller chunks offers several advantages as follows:

**Better Vector Representation**: When you vectorize an entire long document, the embedding may lose semantic accuracy due to information dilution. In contrast, vectorizing smaller, focused chunks yields embeddings that capture the meaning more accurately, improving search and reasoning quality.

**Better Semantic Search**: Smaller, topic-specific chunks improve the precision of similarity search in vector databases, resulting in more accurate retrieval of context, based on the user’s input queries.

**Avoids Token Limitations**: Most LLMs come with a maximum token limit (ranging from a few thousand to several million). Chunking helps ensure that content can be processed by the LLM within its context window limits.

**Improved Accuracy**: Even though LLMs now support large context windows, response accuracy improves when they are fed focused, relevant context via chunking.

**Better Performance**: Chunking large documents and providing relevant context to the LLM reduces memory consumption and processing time, leading to faster responses from the LLM.

Figure 7-1 shows where Text Splitters fit within the overall pipeline of injecting documents into a vector database for a RAG application. It takes documents from upstream Document Loaders, splits them into chunks, and passes them downstream for conversion into vectors and storage in the vector database.

![](images/page_212_image_9.jpg)

Figure 7-1. Use of Text Splitters

## How to Use LangChain Text Splitters

In this section, we will understand the foundational concepts and commonly used methods that you should know to use any of the Text Splitters.

## Chunk Size

Chunk size refers to the maximum length of each text segment when splitting a document. This is typically measured in characters, tokens, or other units depending on the text splitter being used.

For example, a chunk size of 200 means each segment will contain up to 200 characters or tokens.

## Chunk Overlap

Chunk overlap is the number of characters/tokens shared between two consecutive chunks. When a document is split, important information might be cut off abruptly mid-sentence or mid-concept. Chunk overlap ensures that contextual information flows between chunks, preventing loss of semantic coherence at boundaries. Figure 7-2 depicts the concept of chunk overlap.

For example, if you have a chunk overlap of 50 characters, the last 50 characters of one chunk will also appear as the first 50 characters of the next chunk.

Chunk 1 Chunk 2 Chunk 3

![](images/page_213_image_10.jpg)

Figure 7-2. Chunk overlap

## Optimal Value of Chunk Size and Chunk Overlap

Both chunk size and chunk overlap are configurable parameters that need to be specified when initializing a Text Splitter. Their optimal settings can significantly improve the effectiveness of vectorization and the accuracy of context retrieval in a RAG application.

But what are the optimal values? There are no universal values—the best values often depend on the specific use case, the size and nature of the document, and how the content is structured. However, the guidelines below can help you strategize the right values.

## Guidelines

For medium to large documents, a chunk size of 500–1,000 tokens is a good starting point.

Although there’s no strict formula, it’s commonly observed that setting the chunk overlap to around 10–20% of the chunk size yields good results.

Evaluate performance by running actual retrieval queries from your use case and fine-tune these parameters accordingly.

Ensure that a large chunk size does not increase the overall LLM input (which includes the chunk, user query, and potentially history). While modern LLMs support millions of tokens in the context window, unnecessarily large inputs can lead to latency, reduced output quality, or incorrect reasoning.

On the other hand, setting the chunk size too small may result in important context being fragmented across many smaller chunks, leading to poor retrieval and reasoning.

Avoid a large chunk overlap unless your document structure demands it—excessive overlap can introduce unnecessary redundancy and processing overhead.

**Important** Remember that optimal settings of chunk size and chunk overlap depend highly on your specific use case, document content, and performance requirements. Always validate your settings with real queries related to your use cases.

## Different Types of Text Splitters in LangChain

LangChain offers a variety of Text Splitters, each designed for specific strategies and use cases. Broadly, these splitters can be categorized into two main groups:

**Character- and Token-Based Splitters**: These splitters divide documents by measuring chunk size based on characters or tokens. The splitters in this group include

• CharacterTextSplitter

RecursiveCharacterTextSplitter

TokenTextSplitter

SpacyTextSplitter

NLTKTextSplitter

SentenceTransformersTokenTextSplitter

**Document Structure–Based Splitters**: These splitters take the document's underlying structure into account when performing the split. The following splitters fall into this category:

RecursiveJsonSplitter

MarkdownHeaderTextSplitter

HTMLHeaderTextSplitter

HTMLSectionSplitter

• HTMLSemanticPreservingSplitter

## Deep Dive into LangChain Text Splitters

In this section, we will go through each LangChain Text Splitter in detail, one by one, along with examples.

## Character Text Splitter

CharacterTextSplitter is the most basic Text Splitter available in LangChain. It splits text based on a specified character sequence and measures chunk size in terms of the number of characters.

If no separator is explicitly provided, it defaults to splitting the text using “\n\n”, which essentially means paragraph-wise splitting.

Below are some of the important parameters of CharacterTextSplitter:

**chunk\_size**: Maximum number of characters per chunk

**chunk\_overlap**: Number of characters that should overlap between consecutive chunks

**separator**: Optional string that defines where the split should happen (e.g., “ “, “.”, “\n”, or even an empty string for character-level split)

**Note** CharacterTextSplitter prioritizes the provided separator over chunk\_size and chunk\_overlap. I then it may override the chunk size or ignore the chunk overlap setting to preserve text structure.

Table 7-1 shows the methods supported by CharacterTextSplitter, along with their descriptions.

Table 7-1. Methods Supported by CharacterTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L chunks as a list of documents (T LText Splitter.) |

## Usage of CharacterTextSplitter

Let us understand the above methods of CharacterTextSplitter with examples.

## Split Text Method

The split\_text() method of CharacterTextSplitter takes raw string input and returns a list of chunks in plain string format.

In the example below, we initialize the splitter with chunk\_size=200 but do not explicitly provide a separator. By default, CharacterTextSplitter uses “\n\n” as the separator, meaning it attempts to split the text at paragraph boundaries.

Since the text below contains natural paragraph breaks, the splitter finds a clean split based on structure—even if that results in chunks that are slightly larger than the specified chunk size. This is reflected in the warning message in the output that a chunk was created, which is longer than the specified size. And for the same reason, it avoids chunk overlap as well:

from langchain\_text\_splitters import CharacterTextSplitter

\## Example text

text = """Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

## Chapter 7 Ts

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

```python
### Initialize the Text Splitter
splitter = CharacterTextSplitter(chunk_size=200)
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Output:

Created a chunk of size 262, which is longer than the specified 200

Chunk 1: Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

Chunk 2: AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Create Document Method

The create\_documents() method of CharacterTextSplitter takes a list of text and a corresponding list of metadata as input and returns a list of chunks in LangChain Document format.

In the example below, we initialize the splitter with chunk\_size=200, chunk\_ overlap=20, and separator='', which means the splitter will break the text strictly based on character count, ignoring natural text boundaries.

```python
We pass a single input text and a sample metadata dictionary. As the output shows,
the splitter returns a list of LangChain Document objects. Each document chunk has a
page_content field and a metadata field, which are printed as output. Also, notice the
clear character-level overlap between the chunks, as defined by chunk_overlap:
from langchain_text_splitters import CharacterTextSplitter
### Example text
text = """Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions, often exceeding human capabilities in speed
and accuracy.
"""
### Initialize the Text Splitter
splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=20,
separator='')
### Split the text
chunks = splitter.create_documents([text], metadatas=[{"author": "Ankur",
"purpose":"example"}])
### Print document chunks one by one
for i, doc in enumerate(chunks):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print(f"Metadata: {doc.metadata}\n")
print("---")
Output:
Document 1
Content: Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations,
```

```txt
Chapter 7 Ts
Metadata: {'author': 'Ankur', 'purpose': 'example'}
Document 2
Content: zed recommendations, AI is becoming increasingly integrated into
our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions, often exceed
Metadata: {'author': 'Ankur', 'purpose': 'example'}
Document 3
Content: isions, often exceeding human capabilities in speed and accuracy.
Metadata: {'author': 'Ankur', 'purpose': 'example'}
```

## Split Document Method

The create\_documents() method we saw in the previous section takes plain text as input and converts it into LangChain Document objects, splitting it along the way.

However, if your input is already in the LangChain Document format, you should use the split\_documents() method instead. This fits perfectly into a typical document processing pipeline where

A Document Loader loads files into the LangChain Document format.

The Text Splitter then chunks those documents using split\_ documents().

In this example, we have stored the input text in a file called example.txt, which is first loaded using TextLoader. Since TextLoader returns a list of LangChain Document objects, we can directly pass this list to split\_documents() for splitting.

Also, here we have used a separator as ‘,’ to split the document based on commas. The output is a list of chunks of type LangChain Document whose page\_content and metadata are printed one by one:

import os

from langchain\_classic.document\_loaders import TextLoader from langchain\_text\_splitters import CharacterTextSplitter

```python
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "example.txt")
### Initialize Document Loader & Load Document
loader = TextLoader(file_path=file_path)
docs = loader.load()
### Initialize the Text Splitter
splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=20,
separator=',')
### Split the document
chunks = splitter.split_documents(docs)
### Print document chunks one by one
for i, doc in enumerate(chunks):
print(f"Document Chunk {i+1}")
print(f"Content: {doc.page_content}")
print(f"Metadata: {doc.metadata}\n")
print("---")
Output:
Document Chunk 1
Content: Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
Document Chunk 2
Content: AI is becoming increasingly integrated into our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions
```

```txt
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
Document Chunk 3
Content: often exceeding human capabilities in speed and accuracy.
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Chapter 7 Ts
```

## Load and Split Method

Unlike the previous three methods, which belong to the Text Splitter class, the load\_and\_ split() method is part of the Document Loader class.

In the previous example, there were two distinct steps of loading the document and then splitting it. But the load\_and\_split() method performs both steps in a single call.

In this example, we use the load\_and\_split() method of TextLoader to load and split the same file example.txt by passing a CharacterTextSplitter instance. The final output is exactly the same as in the previous example; hence, it is omitted for brevity:

```python
from langchain_classic.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter
```

```python
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "example.txt")
### Initialize Document Loader
loader = TextLoader(file_path=file_path)
### Initialize the Text Splitter
splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=20,
separator=',')
### Split the document
chunks = loader.load_and_split(text_splitter=splitter)
```

```python
### Print document chunks one by one
for i, doc in enumerate(chunks):
print(f"Document Chunk {i+1}")
print(f"Content: {doc.page_content}")
print(f"Metadata: {doc.metadata}\n")
print("---")
```

## Using Tokens with CharacterTextSplitter

By default, CharacterTextSplitter calculates chunk length based on character count. However, it also supports measuring chunk size using tokens, which can be useful when working with language models where token limits matter more than character limits.

CharacterTextSplitter supports two types of tokenizers for this purpose:

Tiktoken tokenizer

HuggingFace tokenizer

Let’s explore how to use each of them through examples.

## Tiktoken Tokenizer

To split text using CharacterTextSplitter with the Tiktoken tokenizer, you can use the from\_tiktoken\_encoder() class method. Keep in mind that the resulting chunks may exceed the specified chunk size due to how token boundaries are calculated by the tokenizer.

The from\_tiktoken\_encoder() method accepts an encoding\_name (e.g., “cl100k\_ base”). Apart from this, the usual parameters such as chunk\_size, chunk\_overlap, and separator are passed to this method to configure CharacterTextSplitter:

```python
from langchain_text_splitters import CharacterTextSplitter
```

text = """Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

```txt
### Initialize the Text Splitter
splitter = CharacterTextSplitter.from_tiktoken_encoder(encoding_
name="cl100k_base",chunk_size=30, chunk_overlap=5, separator=',')
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

```txt
Chapter 7 Ts
```

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Output:

Chunk 1: Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations

Chunk 2: AI is becoming increasingly integrated into our daily lives.

AI systems use techniques like machine learning and deep learning to solve problems and make decisions

Chunk 3: often exceeding human capabilities in speed and accuracy.

## HuggingFace Tokenizer

To use HuggingFace tokenizers with CharacterTextSplitter, you can use the from huggingface\_tokenizer() class method. Start by initializing a tokenizer using the HuggingFace transformers library, which will get downloaded in the background. Once the tokenizer is ready, pass it to the from\_huggingface\_tokenizer() method along with the regular parameters such as chunk\_size, chunk\_overlap, and separator.

```python
Below is an example using the GPT-2 tokenizer:
from langchain_text_splitters import CharacterTextSplitter
from transformers import GPT2TokenizerFast
### Initialize Tokenizer
tokenizer = GPT2TokenizerFast.from_pretrained("gpt2")
### Example text
text = """Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions, often exceeding human capabilities in speed
and accuracy.
"""
### Initialize the Text Splitter
splitter = CharacterTextSplitter.from_huggingface_
tokenizer(tokenizer,chunk_size=50, chunk_overlap=5, separator='\n')
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
```

Chunk 2: AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Recursive Character Text Splitter

CharacterTextSplitter we saw previously splits text purely based on a given separator, without considering the structure of the text. This may lead to abrupt breaks, for example, a sentence getting cut off mid-sentence.

RecursiveCharacterTextSplitter addresses this issue by following a smarter, structureaware approach. It attempts to split the text in a hierarchical order—first by paragraphs, then by new lines (sentences), then by spaces (words), and finally by characters. It balances these splits while trying its best to maintain the maximum chunk\_size constraint.

Internally, it uses the following list of separators in order of precedence:

```json
["\n\n", "\n", " ", ""]
```

These default separators are usually suited for English texts or languages with a similar structure. However, if you're working with any other languages or need custom behavior, this list can be overridden via the separators parameter.

**Note** Just like CharacterTextSplitter, R TextSplitter also prioritizes separators and can create a chunk with a length greater than the maximum chunk size to preserve the logical structure of split.

**Tip** RTextSplitter is almost always the preferred splitter when dealing with regular text documents due to its structure-aware behavior.

Below are some of the important parameters of RecursiveCharacterTextSplitter:

**chunk\_size**: Maximum number of characters per chunk

**chunk\_overlap**: Number of characters that should overlap between consecutive chunks

**separators**: If you optionally want to override the default list of separators

RecursiveCharacterTextSplitter supports the methods listed in Table 7-2.

Table 7-2. Methods Supported by RecursiveCharacterTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L chunks as a list of documents (T LText Splitter.) |

## Note Since the functionality of the above methods is the same as we saw earlier with CharacterTextSplitter, we will not go into them again. I demonstrate a working example of RTextSplitter using only the split\_text() method.

## Usage of RecursiveCharacterTextSplitter

In this example, we initialize RecursiveCharacterTextSplitter with chunk\_size=300 and chunk\_overlap=30. We then call split\_text() on a long input text and print each chunk in the output. You can observe in the output that each chunk is neatly split based on the logical paragraph:

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter
### Example text
text = """Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions, often exceeding human capabilities in speed
and accuracy.
"""
### Initialize the Text Splitter
splitter = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=30)
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
```

Chunk 2: AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Using Tokens with RecursiveCharacterTextSplitter

Just like CharacterTextSplitter, RecursiveCharacterTextSplitter also supports working with token-based chunking using the same two methods:

• from\_tiktoken\_encoder()

• from\_huggingface\_tokenizer()

**Note** The usage of from\_tiktoken\_encoder() and from\_huggingface\_tokenizer() with RTextSplitter is similar to what we’ve already seen with CharacterTextSplitter. T section.

## Token Text Splitter

While CharacterTextSplitter and RecursiveCharacterTextSplitter can be extended to work with tokens via specific methods, LangChain also provides a dedicated class called TokenTextSplitter designed to handle token-based chunking directly.

By default, TokenTextSplitter uses the Tiktoken tokenizer, but it can also be configured to work with other tokenizers as needed.

Here are some of the key parameters you can configure:

• **chunk\_size**: The maximum number of tokens allowed per chunk

**chunk\_overlap**: The number of tokens that should overlap between consecutive chunks

TokenTextSplitter supports the methods listed in Table 7-3.

Table 7-3. Methods Supported by TokenTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L as a list of documents (T Loader class, not Text Splitter.) |

**Note** Since the functionality of the above methods is the same as we saw earlier with CharacterTextSplitter, we will not go into all of them again. I we will demonstrate a working example of TokenTextSplitter using the split\_text() method only.

## Usage of TokenTextSplitter

In this example, we initialize TokenTextSplitter with chunk\_size = 25 and chunk\_overlap = 5 and split the sample text with the split\_text() method. In the output, we print the resulting chunks one by one:

from langchain\_text\_splitters import TokenTextSplitter

\## Example text

text = """Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

```txt
AI systems
```

```txt
Chunk 3:
```

```python
### Initialize the Text Splitter
splitter = TokenTextSplitter(chunk_size=25, chunk_overlap=5)
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
```

Chunk 1: Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice

Chunk 2: human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in

Chunk 4: often exceeding human capabilities in speed and accuracy.

## Spacy Text Splitter

Spacy is an open source library for Natural Language Processing. SpacyTextSplitter is designed to work with the tokenizer models available in Spacy.

The following are some of the key parameters of SpacyTextSplitter you can configure:

• **chunk\_size**: The maximum number of characters allowed per chunk

**chunk\_overlap**: The number of tokens that should overlap between consecutive chunks

SpacyTextSplitter supports the methods listed in Table 7-4.

Table 7-4. Methods Supported by SpacyTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L chunks as a list of documents (T LText Splitter.) |

## Note Since the functionality of the above methods is the same as we saw earlier with CharacterTextSplitter, we will not go into all of them again. I we will demonstrate a working example of SpacyTextSplitter using only the split text() method.

## Usage of SpacyTextSplitter

To use SpacyTextSplitter, you need to install the Spacy library and download its English tokenizer model en\_core\_web\_sm, as shown below:

\## Install Spacy

pip install spacy

\## Download en\_core\_web\_sm model

python -m spacy download en\_core\_web\_sm

In the example below, we have initialized SpacyTextSplitter with chunk\_size=200 and chunk\_overlap=5 and split the sample text with the split\_text() method. By default, it uses the en\_core\_web\_sm tokenizer to segment the input text:

from langchain\_text\_splitters import SpacyTextSplitter

```txt
### Example text
text = """Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence. From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
AI systems use techniques like machine learning and deep learning to solve
problems and make decisions, often exceeding human capabilities in speed
and accuracy.
"""
### Initialize the Text Splitter
splitter = SpacyTextSplitter(chunk_size=200, chunk_overlap=5)
### Split the text
chunks = splitter.split_text(text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: Artificial intelligence (AI) is rapidly transforming the world,
enabling machines to perform tasks that traditionally require human
intelligence.
Chunk 2: From voice assistants to personalized recommendations, AI is
becoming increasingly integrated into our daily lives.
Chunk 3: AI systems use techniques like machine learning and deep learning
to solve problems and make decisions, often exceeding human capabilities in
speed and accuracy.
```

## NLTK Text Splitter

NLTKTextSplitter is built on top of the popular open source NLP library NLTK (Natural Language Toolkit). It leverages NLTK’s punkt sentence tokenizer to segment text into meaningful chunks.

The following are some of the key parameters of NLTKTextSplitter you can configure:

• **chunk\_size**: The maximum number of characters allowed per chunk

**chunk\_overlap**: The number of tokens that should overlap between consecutive chunks

NLTKTextSplitter supports the methods listed in Table 7-5.

Table 7-5. Methods Supported by NLTKTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L chunks as a list of documents (T LText Splitter.) |

**Note** Since the functionality of the above methods is the same as we saw earlier with CharacterTextSplitter, we will not go into all of them again. I we will demonstrate a working example of NLTTextSplitter using only the split\_ text() method.

## Usage of NLTKTextSplitter

To use NLTKTextSplitter, we have to ensure that the nltk package is installed and the punkt tokenizer model is downloaded with the following steps:

\## Install NLTK pip install nltk

Run the code below in Jupyter Notebook to download the punkt tokenizer model, which is used by the NLTKTextSplitter by default:

\## Download punkt tokenizer

import nltk

nltk.download('punkt\_tab')

In the example below, we have initialized NLTKTextSplitter with chunk\_size=200 and chunk\_overlap=20 and split the sample text with the split\_text() method. By default, it uses the punkt tokenizer to chunk the input text:

```python
from langchain_text_splitters import NLTKTextSplitter
```

\## Example text

text = """Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

\## Split the text

## Chapter 7 Ts

\## Print chunks one by one

for i, chunk in enumerate(chunks):

```lua
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Output:

Chunk 1: Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence.

Chunk 2: From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

Chunk 3: AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Sentence Transformers Token Text Splitter

SentenceTransformersTokenTextSplitter is a specialized splitter designed to work with sentence-transformer models.

Below are some of the key configuration parameters:

**chunk\_overlap**: Number of tokens that should overlap between consecutive chunks.

**tokens\_per\_chunk**: Target number of tokens per chunk.

**model\_name**: Name of the sentence-transformer model to be used. It defaults to “sentence-transformers/all-mpnet-base-v2”.

SentenceTransformersTokenTextSplitter supports the methods listed in Table 7-6. **Note** Since the functionality of the above methods is the same as we saw earlier with CharacterTextSplitter, we will not go into all of them again. I demonstrate a working example of the SentenceTransformersTokenTextSplitter using only the split\_text() method.

Table 7-6. Methods Supported by SentenceTransformersTokenTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw text and returns a list of chunks in plain string format |
| create_documents() | Splits raw text and returns a list of chunks in L |
| split_documents() | Splits L format |
| load_and_split() | L L chunks as a list of documents (T LText Splitter.) |

## Usage of SentenceTransformersTokenTextSplitter

To use SentenceTransformersTokenTextSplitter, we have to first install the sentencetransformers package as shown below:

pip install sentence-transformers

In the example below, we have initialized SentenceTransformersTokenTextSplitter with tokens\_per\_chunk=50 and chunk\_overlap=5 and chunk the sample text with the split\_text() method. (When you run this snippet for the first time, it will download a transformer model from Hugging Face to your local machine, which might take some time.)

from langchain\_text\_splitters import SentenceTransformersTokenTextSplitter

\## Example text

text = """Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalized recommendations, AI is becoming increasingly integrated into our daily lives.

## Chapter 7 Ts

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

```r
### Initialize the Text Splitter
splitter = SentenceTransformersTokenTextSplitter(tokens_per_chunk=50,
chunk_overlap=5)
```

```txt
### Split the text
chunks = splitter.split_text(text)
```

```lua
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Output:

Chunk 1: artificial intelligence ( ai ) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. from voice assistants to personalized recommendations, ai is becoming increasingly integrated into our daily lives. ai systems use techniques like machine learning and deep learning

Chunk 2: machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Recursive JSON Splitter

RecursiveJsonSplitter is designed specifically for splitting JSON data. It performs a depth-first traversal of the JSON structure, creating smaller chunks along the way while preserving the structure of nested JSON objects as much as possible.

The following are some of the key parameters of RecursiveJsonSplitter you can configure:

**max\_chunk\_size**: The maximum number of characters allowed in a chunk. By default, it is 2,000.

**min\_chunk\_size**: The minimum number of characters allowed in a chunk. If not provided, it defaults to max\_chunk\_size – 200, with a lower bound of 50.

RecursiveJsonSplitter supports the methods listed in Table 7-7.

Table 7-7. Methods Supported by RecursiveJsonSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits raw JSON text and returns a list of chunks in plain string format |
| create_documents() | Splits raw JSON text and returns a list of chunks in L format |
| split_json() | Splits raw JSON text and returns a list of chunks in dictionary format |

**Note** Unlike other splitters we saw so far, R split\_documents() and load\_and\_split() methods. H method, split\_json(), whose example we will see in the next section.

## Usage of RecursiveJsonSplitter

In the example below, we begin with a sample JSON structure that contains sections on HTML and CSS concepts. We then initialize RecursiveJsonSplitter with a max\_chunk size of 500 and use its split\_json() method to split the content into chunks. This method returns a list of smaller JSON chunks in dictionary format, which we print one by one:

```python
from langchain_text_splitters import RecursiveJsonSplitter
### Example JSON data
json_data = {
"htmlBasics": {
```

```txt
pter 7 Ts
"title": "HTML Basics",
"content": "HTML is the standard markup language used to create web
pages.",
"subsections": [
{
"title": "HTML Elements",
"content": "HTML elements are building blocks of web pages,
defined using tags.",
"details": [
"Paragraphs are defined using the <p> tag.",
"Headings range from <h1> to <h6>.",
"Links are created with the <a> tag."
},
{
"title": "Forms and Inputs",
"content": "Forms are used to collect user input and
interact with web servers.",
"details": [
"<form> element wraps all form controls."
"<input> is used for fields like text boxes and
checkboxes.",
"<button> submits the form data."
}
},
"cssStyling": {
"title": "CSS Styling",
"content": "CSS is used to control the style and layout of web
pages.",
"subsections": [
{
"title": "Selectors and Properties",
"content": "CSS selectors target HTML elements, and
properties define styles.",
```

```txt
Chapter 7 Ts
"details": [
"Class selectors use a period (e.g., .container).",
"ID selectors use a hash (e.g., #header).",
"Common properties include color, font-size, and
margin."
1
},
{
"title": "Responsive Design",
"content": "Responsive design ensures web pages look good
on all devices.",
"details": [
"Media queries apply styles based on screen size.",
"Flexible grids and layouts adapt to different
resolutions.",
"Mobile-first design starts with small screen styles."
1
}
1
}
}
### Initialize the RecursiveJsonSplitter
splitter = RecursiveJsonSplitter(max_chunk_size=500)
### Split the JSON data
chunks = splitter.split_json(json_data)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Chapter 7 Ts

## Output:

```txt
Chunk 1: {'htmlBasics': {'title': 'HTML Basics', 'content': 'HTML is
the standard markup language used to create web pages.', 'subsections':
[{'title': 'HTML Elements', 'content': 'HTML elements are building blocks
of web pages, defined using tags.', 'details': ['Paragraphs are defined
using the <p> tag.', 'Headings range from <h1> to <h6>.', 'Links are
created with the <a> tag.']}, {'title': 'Forms and Inputs', 'content':
'Forms are used to collect user input and interact with web servers.',
'details': ['<form> element wraps all form controls.', '<input> is used
for fields like text boxes and checkboxes.', '<button> submits the form
data.']}]}}
```

```txt
Chunk 2: {'cssStyling': {'title': 'CSS Styling', 'content': 'CSS is used
to control the style and layout of web pages.', 'subsections': [{'title':
'Selectors and Properties', 'content': 'CSS selectors target HTML elements,
and properties define styles.', 'details': ['Class selectors use a period
(e.g., .container).', 'ID selectors use a hash (e.g., #header).', 'Common
properties include color, font-size, and margin.']}, {'title': 'Responsive
Design', 'content': 'Responsive design ensures web pages look good on all
devices.', 'details': ['Media queries apply styles based on screen size.',
'Flexible grids and layouts adapt to different resolutions.', 'Mobile-first
design starts with small screen styles.']}]}}
```

## Handling Lists Inside JSON

If you look closely at the previous output, you’ll notice that the resulting chunks exceed the max\_chunk\_size specified in the code. This happens because the example JSON contains list objects such as subsections and details. By default, RecursiveJsonSplitter does not split list elements, which can lead to oversized chunks.

To handle this, we can enable list splitting by passing the option convert\_lists=True to the split\_json() method. When this option is enabled, list elements inside the JSON structure are also considered while splitting.

Here’s the modified code snippet demonstrating this:

```python
### <...same code here as earlier..>
### Split the JSON data
chunks = splitter.split_json(json_data, convert_lists=True)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: {'htmlBasics': {'title': 'HTML Basics', 'content': 'HTML is the
standard markup language used to create web pages.', 'subsections': {'0':
{'title': 'HTML Elements', 'content': 'HTML elements are building blocks of
web pages, defined using tags.', 'details': {'0': 'Paragraphs are defined
using the <p> tag.', '1': 'Headings range from <h1> to <h6>.', '2': 'Links
are created with the <a> tag.'}}}}}
Chunk 2: {'htmlBasics': {'subsections': {'1': {'title': 'Forms and Inputs',
'content': 'Forms are used to collect user input and interact with web
servers.', 'details': {'0': '<form> element wraps all form controls.',
'1': '<input> is used for fields like text boxes and checkboxes.', '2':
'<button> submits the form data.'}}}}}
Chunk 3: {'cssStyling': {'title': 'CSS Styling', 'content': 'CSS is used
to control the style and layout of web pages.', 'subsections': {'0':
{'title': 'Selectors and Properties', 'content': 'CSS selectors target
HTML elements, and properties define styles.', 'details': {'0': 'Class
selectors use a period (e.g., .container).', '1': 'ID selectors use a hash
(e.g., #header).', '2': 'Common properties include color, font-size, and
margin.'}}}}}
```

```txt
Chapter 7 Ts
Chunk 4: {'cssStyling': {'subsections': {'1': {'title': 'Responsive
Design', 'content': 'Responsive design ensures web pages look good on all
devices.', 'details': {'0': 'Media queries apply styles based on screen
size.', '1': 'Flexible grids and layouts adapt to different resolutions.',
'2': 'Mobile-first design starts with small screen styles.'}}}}}
```

## Markdown Header Text Splitter

MarkdownHeaderTextSplitter is used to split text formatted in Markdown. Unlike other splitters, it does not require you to specify a chunk size. Instead, it relies on Markdown header types to determine where to split the text and returns the resulting chunks in LangChain Document format.

In Markdown, headers are denoted using the # symbol:

• # represents an H1 heading.

\## represents an H2 heading.

\### represents an H3 heading.

• And so on, up to ######, which represents an H6 heading.

When initializing MarkdownHeaderTextSplitter, we have to instruct it on which header types it has to split for creating chunks. This is done by passing a list of tuples as a parameter. Each tuple contains the header tag and a custom metadata field name, for example:

**(“#”, “H1”)**: Split on #, and the custom metadata field will be labeled as “H1”.

**(“##”, “Subheading”)**: Split on ##, and the custom metadata field will be labeled as “Subheading”.

**Note** MarkdownH TextSplitter works only with header tags (e.g., #, ##, etc.) and does not split based on any other Markdown elements.

Below are the parameters of MarkdownHeaderTextSplitter that you can configure:

**headers\_to\_split\_on**: A mandatory list of (header, metadata field name) tuples that specifies which header levels to use for splitting.

**strip\_headers**: A boolean that determines whether the header should be removed from the content. The default value is True.

**return\_each\_line**: A boolean that specifies whether each line associated with a header should be returned as an individual chunk or combined into one chunk. The default value is False.

MarkdownHeaderTextSplitter supports only one method listed in Table 7-8.

Table 7-8. Method Supported by MarkdownHeaderTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits Markdown text and returns a list of chunks in L |

**Note** Unlike other splitters, the split\_text() method of MarkdownHTextSplitter returns chunks as L as plain strings.

## Usage of MarkdownHeaderTextSplitter

In this example, we begin by defining a sample Markdown-formatted text. We then initialize MarkdownHeaderTextSplitter by specifying a list of headers to split on. After that, we call the split\_text() method, which returns the chunks in LangChain Document format that are printed one by one:

from langchain\_text\_splitters import MarkdownHeaderTextSplitter

\## Example Markdown data

```toml
md_text = """
```

\# Product Guide

Welcome to the product guide.

```python
Chapter 7 Ts
### Features
- Feature A: Easy to use
- Feature B: Fast
### Notes
Please read the terms.
Contact support if needed.
"""
### Initialize the Splitter
splitter = MarkdownHeaderTextSplitter(
headers_to_split_on=[("#", "H1"), ("##", "H2"), ("###", "H3")]
)
### Split the Markdown data
chunks = splitter.split_text(md_text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='Welcome to the product guide.' metadata={'H1':
'Product Guide'}
Chunk 2: page_content='- Feature A: Easy to use
- Feature B: Fast' metadata={'H1': 'Product Guide', 'H2': 'Features'}
Chunk 3: page_content='Please read the terms.
Contact support if needed.' metadata={'H1': 'Product Guide', 'H2': 'Notes'}
```

## Strip Headers

The strip\_headers parameter controls whether the Markdown headers used for splitting (like #, ##, etc.) should be included in the resulting content chunks. By default, this is set to True, so the headers are excluded from the chunk content (as evident in the output above).

If you want the headers to be included in the output, simply set strip\_headers=False when initializing MarkdownHeaderTextSplitter. In the example below, we disable this parameter, and the output chunks now contain the headers along with the associated text:

```python
### <...same code here as earlier..>
### Initialize the Splitter
splitter = MarkdownHeaderTextSplitter(
headers_to_split_on=[("#", "H1"), ("##", "H2"), ("###", "H3")],
strip_headers = False
)
### Split the Markdown data
chunks = splitter.split_text(md_text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='# Product Guide
Welcome to the product guide.' metadata={'H1': 'Product Guide'}
Chunk 2: page_content='## Features
- Feature A: Easy to use
- Feature B: Fast' metadata={'H1': 'Product Guide', 'H2': 'Features'}
Chunk 3: page_content='## Notes
Please read the terms.
Contact support if needed.' metadata={'H1': 'Product Guide', 'H2': 'Notes'}
```

```txt
Chapter 7 Ts
```

## Return Each Line

By default, MarkdownHeaderTextSplitter merges all the lines under a particular header into a single chunk. This behavior is controlled by the return\_each\_line parameter, which is set to False by default.

If you want each individual line under a header to be returned as a separate chunk, you can enable this by setting return\_each\_line=True.

The example below demonstrates this behavior. Pay close attention to Chunks 2 and 3—they both belong to the same H2 header (Features) but are returned as individual chunks:

```python
### <...same code here as earlier..>
### Initialize the Splitter
splitter = MarkdownHeaderTextSplitter(
headers_to_split_on=[("#", "H1"), ("##", "H2"), ("###", "H3")],
return_each_line = True
)
### Split the Markdown data
chunks = splitter.split_text(md_text)
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='Welcome to the product guide.' metadata={'H1':
'Product Guide'}
Chunk 2: page_content='- Feature A: Easy to use
- Feature B: Fast' metadata={'H1': 'Product Guide', 'H2': 'Features'}
Chunk 3: page_content='Please read the terms.' metadata={'H1': 'Product
Guide', 'H2': 'Notes'}
```

Chunk 4: page\_content='Contact support if needed.' metadata={'H1': 'Product Guide', 'H2': 'Notes'}

## HTML Header Text Splitter

HTMLHeaderTextSplitter is designed to split HTML content into chunks and return them as LangChain Document objects. Similar to MarkdownHeaderTextSplitter, this splitter uses header tags to define logical boundaries for splitting.

When initializing HTMLHeaderTextSplitter, we must provide a list of (header\_tag, metadata\_field) tuples. Each tuple specifies an HTML header tag (e.g., h1, h2) and the corresponding custom metadata key that will store the header’s value in the resulting documents.

For example:

$\left[ \left(  h1 ,  Hender 1 \right) , \left(  h2 ,  Hender 2 \right) \right]$

This configuration instructs HTMLHeaderTextSplitter to divide content based on &lt;h1&gt; and &lt;h2&gt; tags. The actual text content of each header will be captured in the document metadata fields named “Header 1” and “Header 2”, respectively.

The points below explain the characteristics of how HTMLHeaderTextSplitter works:

It splits the HTML by each header (&lt;h1&gt;, &lt;h2&gt;, etc.).

Then it treats each header and its content as a sequence of small chunks—including the header itself as a chunk.

• Maintains a hierarchy (e.g., H1 → H2 → H3) inside the metadata field.

You may see multiple chunks for the same header level: one for the header, others for each piece of content.

The following are some of the key parameters of HTMLHeaderTextSplitter you can configure:

**headers\_to\_split\_on**: A required list of tuples in the form (header\_ tag, metadata\_field\_name) that defines which HTML header tags to split on and what metadata field names to assign to them.

**return\_each\_element**: A boolean flag that controls how granular the splitting should be:

## Chapter 7 Ts

If set to True, every encountered HTML element, for example, header, paragraph, list, etc., is returned as a separate LangChain Document.

If set to False, content under the same header hierarchy is grouped together, resulting in fewer but larger chunks.

HTMLHeaderTextSplitter supports the methods listed in Table 7-9.

Table 7-9. Methods Supported by HTMLHeaderTextSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits HTL L |
| split_text_from_file() | R HTL L |
| split_text_from_url() | Fetches HTLRL L |

## Usage of HTMLHeaderTextSplitter

Let us understand the above methods of HTMLHeaderTextSplitter with examples.

## Split Text Method

In this example, we define a simple HTML document as a string and then initialize HTMLHeaderTextSplitter to split the content based on &lt;h1&gt;, &lt;h2&gt;, and &lt;h3&gt; tags.

We then use the split\_text() method to split this HTML string, which returns a list of chunks in the LangChain Document format that are printed in output one by one:

from langchain\_text\_splitters import HTMLHeaderTextSplitter

```erb
### Example HTML data
html_data = """
<html>
<body>
<h1>My Daily Routine</h1>
<h2>Morning Tasks</h2>
```

```python
<01>
<li>Wake up</1i>
<li>Exercise</li>
<li>Breakfast</li>
</o1>
<h2>Grocery List</h2>
<ul>
<li>Bread</1i>
<li>Milk</1i>
<li>Eggs</1i>
</u1>
<h3>Meal Plan</h3>
<table border="1">
<tr>
<th>Meal</th>
<th>Time</th>
</tr>
<tr>
<td>Lunch</td>
<td>1:00 PM</td>
</tr>
<tr>
<td>Dinner</td>
<td>7:00 PM</td>
</tr>
</table>
</body>
</html>
"""
### Initialize the Splitter
splitter = HTMLHeaderTextSplitter(headers_to_split_on=[("h1", "Header 1"),
("h2", "Header 2"),
### Split the HTML data
chunk_html = splitter.split_text(html_data)
```

## Chapter 7 Ts

```txt
### Print chunks one by one
for i, chunk in enumerate(chunk_html):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='My Daily Routine' metadata={'Header 1': 'My Daily
Routine'}
Chunk 2: page_content='Morning Tasks' metadata={'Header 1': 'My Daily
Routine', 'Header 2': 'Morning Tasks'}
Chunk 3: page_content='Wake up
Exercise
Breakfast' metadata={'Header 1': 'My Daily Routine', 'Header 2':
'Morning Tasks'}
Chunk 4: page_content='Grocery List' metadata={'Header 1': 'My Daily
Routine', 'Header 2': 'Grocery List'}
Chunk 5: page_content='Bread
Milk
Eggs' metadata={'Header 1': 'My Daily Routine', 'Header 2': 'Grocery List'}
Chunk 6: page_content='Meal Plan' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Grocery List', 'Header 3': 'Meal Plan'}
Chunk 7: page_content='Meal
Time
Lunch
1:00 PM
Dinner
7:00 PM' metadata={'Header 1': 'My Daily Routine', 'Header 2': 'Grocery
List', 'Header 3': 'Meal Plan'}
```

## Return Each Element

In the previous example, all HTML elements under a particular header were grouped in a single chunk. This behavior is controlled by the return\_each\_element parameter, which defaults to False.

If you want each HTML element, such as list items (&lt;li&gt;) or table entries(&lt;tr&gt;, &lt;td&gt;), to be returned as separate chunks, you can enable this behavior by setting return\_each\_ element=True in HTMLHeaderTextSplitter, as shown in the code below.

```python
In the output below, you can see that each individual item, such as “Wake up,”
“Exercise,” and “Breakfast,” is now returned as its own chunk. (For brevity, some parts of
the output have been truncated.)
### <...same code here as earlier..>
### Initialize the Splitter
splitter = HTMLHeaderTextSplitter(headers_to_split_on=[("h1", "Header 1"),
("h2", "Header 2"),
### Split the HTML data
chunk_html = splitter.split_text(html_data)
### Print chunks one by one
for i, chunk in enumerate(chunk_html):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='My Daily Routine' metadata={'Header 1': 'My Daily
Routine'}
Chunk 2: page_content='Morning Tasks' metadata={'Header 1': 'My Daily
Routine', 'Header 2': 'Morning Tasks'}
Chunk 3: page_content='Wake up' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Morning Tasks'}
Chunk 4: page_content='Exercise' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Morning Tasks'}
```

```txt
Chapter 7 Ts
Chunk 5: page_content='Breakfast' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Morning Tasks'}
Chunk 6: page_content='Grocery List' metadata={'Header 1': 'My Daily
Routine', 'Header 2': 'Grocery List'}
Chunk 14: page_content='1:00 PM' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Grocery List', 'Header 3': 'Meal Plan'}
Chunk 15: page_content='Dinner' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Grocery List', 'Header 3': 'Meal Plan'}
Chunk 16: page_content='7:00 PM' metadata={'Header 1': 'My Daily Routine',
'Header 2': 'Grocery List', 'Header 3': 'Meal Plan'}
```

## Split Text from File Method

The split\_text\_from\_file() method of HTMLHeaderTextSplitter is used to split the content of an HTML file directly.

In the example below, we assume the HTML content from the previous example has been saved in a file named routine.html. We provide the file path to split\_text\_from file(), which reads the file and splits the HTML content based on the configured headers.

(Since the output is the same as the earlier example, it has been omitted here for brevity.)

```python
import os
from langchain_text_splitters import HTMLHeaderTextSplitter
```

```txt
### Get the current working directory
cwd = os.getcwd()
```

```txt
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "routine.html")
### Initialize the Splitter
splitter = HTMLHeaderTextSplitter(headers_to_split_on=[("h1", "Header 1"),
("h2", "Header 2"),
### Split the HTML data
chunk_html = splitter.split_text_from_file(file_path)
### Print chunks one by one
for i, chunk in enumerate(chunk_html):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Split Text from URL Method

The split\_text\_from\_url() method of HTMLHeaderTextSplitter allows you to fetch and split HTML content directly from a live web page. This is useful when you want to process HTML data from online sources without manually downloading the file.

In the example below, we use the LangChain documentation URL and pass it to split\_text\_from\_url(). The splitter then retrieves the page content and breaks it down based on the specified header tags. (The output shown here is truncated for brevity.)

```python
from langchain_text_splitters import HTMLHeaderTextSplitter
### HTML URL
html_url = "https://python.langchain.com/docs/tutorials/"
### Initialize the Splitter
splitter = HTMLHeaderTextSplitter(headers_to_split_on=[("h2", "Header 2"),
("h3", "Header 3")], return_each_element=True)
### Split the HTML data
chunk_html = splitter.split_text_from_url(html_url)
### Print chunks one by one
for i, chunk in enumerate(chunk_html):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
```

## Chapter 7 Ts

```yaml
Output:
Chunk 1: page_content='Skip to main content'
Chunk 2: page_content='Our
Chunk 3: page_content='Building Ambient Agents with LangGraph
Chunk 4: page_content='Integrations
Chunk 5: page_content='API Reference
Chunk 6: page_content='More'
Chunk 7: page_content='Contributing
```

## HTML Section Splitter

HTMLSectionSplitter also splits HTML content based on header tags (&lt;h1&gt;, &lt;h2&gt;, etc.), as we saw in the previous HTMLHeaderTextSplitter. However, it works a bit differently as follows:

It treats each header tag as the start of a “section.”

Each section includes the header + all content under it, until the next same-level or higher-level header is encountered.

A header is not separated as its own chunk—it's embedded in the section content.

Only the lowest header level in the section is stored as metadata.

Below is the main parameter for configuring HTMLSectionSplitter:

**headers\_to\_split\_on**: A required list of tuples in the form (header tag, metadata\_field\_name) that defines which HTML header tags to split on and what metadata field names to assign to them.

HTMLSectionSplitter supports the methods listed in Table 7-10.

Table 7-10. Methods Supported by HTMLSectionSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits HTL L |
| split_text_from_file() | R HTL L |
| split_documents() | Splits HTL L Document format |
| create_documents() | Splits HTL L |

## Note We have already seen the functionality of the above methods in earlier splitters. H HT L only the split\_text() method.

## Usage of HTMLSectionSplitter

In this example, we use the same HTML data and split it with HTMLSectionSplitter by using the split\_text() method. As a prerequisite, make sure you have the lxml package installed in your environment, if not already:

\## Install lxml

pip install lxml

```txt
### Example HTML data
html_data = """
<html>
<body>
<h1>My Daily Routine</h1>
<h2>Morning Tasks</h2>
<o1>
<li>Wake up</1i>
<li>Exercise</li>
<li>Breakfast</li>
</01>
<h2>Grocery List</h2>
<ul>
<li>Bread</1i>
<li>Milk</1i>
<li>Eggs</1i>
</u1>
<h3>Meal Plan</h3>
<table border="1">
<tr>
<th>Meal</th>
<th>Time</th>
</tr>
<tr>
<td>Lunch</td>
<td>1:00 PM</td>
</tr>
```

## Chapter 7 Ts

Observe that it has chunked HTML differently from HTMLHeaderTextSplitter by grouping content under a particular header into a single chunk. Also, metadata contains only the specific header associated with that chunk, not the full hierarchy:

from langchain\_text\_splitters import HTMLSectionSplitter

```txt
<tr>
<td>Dinner</td>
<td>7:00 PM</td>
</tr>
</table>
</body>
</html>
"""
### Initialize the Splitter
splitter = HTMLSectionSplitter(headers_to_split_on=[("h1", "Header 1"),
("h2", "Header 2"),
### Split the HTML data
chunk_html = splitter.split_text(html_data)
### Print chunks one by one
for i, chunk in enumerate(chunk_html):
print(f"Chunk {i+1}: {chunk}\n")
print("---")
Output:
Chunk 1: page_content='My Daily Routine' metadata={'Header 1': 'My Daily
Routine'}
Chunk 2: page_content='Morning Tasks
Wake up
Exercise
Breakfast' metadata={'Header 2': 'Morning Tasks'}
Chunk 3: page_content='Grocery List
Bread
Milk
Eggs' metadata={'Header 2': 'Grocery List'}
```

## Chapter 7 Ts

```txt
Chunk 4: page_content='Meal Plan
Meal
Time
Lunch
1:00 PM
Dinner
7:00 PM' metadata={'Header 3': 'Meal Plan'}
```

## HTML Semantic Preserving Splitter

HTMLSemanticPreservingSplitter is used to split HTML data based on logical and semantic structure, such as lists, tables, and paragraphs, while also attaching the nearest header (H1, H2, H3, etc.) as metadata and optionally preserving media elements like images, audio, video, and links. It can also preserve images, videos, and audio elements by converting them into Markdown format.

**Caution** HTMLSemanticPreservingSplitter is in beta at the time of writing this. Its implementation may change in the future, so it's not recommended for use in production environments yet.

There are many parameters that can be configured while initializing HTMLSemanticPreservingSplitter. Some of the important parameters are

**headers\_to\_split\_on**: List of HTML headers (like “h1”, “h2”) to use as section boundaries.

**max\_chunk\_size**: Maximum number of characters allowed per chunk. May be exceeded slightly to preserve structure.

**chunk\_overlap**: Number of overlapping characters between chunks for maintaining context.

**elements\_to\_preserve**: HTML tags (like &lt;table&gt;, &lt;ul&gt;) to be retained during chunking.

**preserve\_links**: Converts &lt;a&gt; tags into Markdown-style links, for example, [text](url).

**preserve\_images**: Converts &lt;img&gt; tags into Markdown images:![alt](src).

**preserve\_videos**: Converts &lt;video&gt; tags into a Markdown-style placeholder.

**preserve\_audio**: Converts &lt;audio&gt; tags into a Markdown-style placeholder.

**custom\_handlers**: Lets you define custom tag processing logic for specific HTML elements.

HTMLSemanticPreservingSplitter supports the method listed in Table 7-11.

Table 7-11. Method Supported by HTMLSemanticPreservingSplitter

| Method | Description |
| --- | --- |
| split_text() | Splits HTL L |

## Usage of HTMLSemanticPreservingSplitter

In this example, we use HTML data that includes an &lt;a&gt; link and an &lt;img&gt; tag. If we had used the other HTML splitters discussed earlier, they would have ignored these elements during chunking. However, here we have enabled both preserve\_links and preserve images parameters in HTMLSemanticPreservingSplitter to retain this information.

In the output, you can observe that

Content within list (&lt;ul&gt;) and table (&lt;table&gt;) elements is split into individual chunks.

The hyperlink is preserved and converted into Markdown link format.

The image is retained and represented using Markdown image syntax.

from langchain\_text\_splitters import HTMLSemanticPreservingSplitter

```python
### Sample HTML content
html_data = """
<html>
<body>
<h1>Project Alpha</h1>
<h2>Team Members</h2>
<ul>
<li>Alice</li>
<li>Bob</1i>
<li>Charlie</1i>
</u1>
<h2>Milestones</h2>
<table>
<tr><th>Phase</th><th>Deadline</th></tr>
<tr><td>Design</td><td>2025-07-01</td></tr>
<tr><td>Development</td><td>2025-08-15</td></tr>
</table>
<h2>Resources</h2>
<p>For more info, visit <a href="https://example.com">our
portal</a>.</p>
<img src="logo.png" alt="Project Logo" />
</body>
</html>
"""
### Initialize the semantic splitter
splitter = HTMLSemanticPreservingSplitter(
headers_to_split_on=[("h1", "Project"), ("h2", "Section")],
preserve_links=True,
preserve_images=True
)
### Split the HTML content
chunks = splitter.split_text(html_data)
```

```markdown
### Print chunks one by one
for i, chunk in enumerate(chunks):
print(f"\n--- Chunk {i + 1} ---")
print("Content:\n", chunk.page_content)
print("Metadata:", chunk.metadata)
Output:
--- Chunk 1 ---
Content:
Alice Bob Charlie
Metadata: {'Section': 'Team Members'}
--- Chunk 2 ---
Content:
Phase Deadline Design 2025-07-01 Development 2025-08-15
Metadata: {'Section': 'Milestones'}
--- Chunk 3 ---
Content:
For more info, visit [our portal](https://example.com) . ![image:logo.png]
(logo.png)
Metadata: {'Section': 'Resources'}
```

## Split Code

Although LangChain does not provide a dedicated code splitter, RecursiveCharacterTextSplitter can be extended to split code by language-specific syntax. It includes built-in support for various programming languages and uses appropriate separators to split the code.

To view the list of supported languages, we can iterate over the Language enum provided by the langchain\_text\_splitters module:

from langchain\_text\_splitters import Language

```markdown
### List of Languages Supported
for e in Language:
print(e.value)
```

cpp go java kotlin js ts php proto python r rst ruby rust scala swift markdown latex html sol csharp cobol c lua perl haskell elixir powershell visualbasic6

To view the separators used internally by RecursiveCharacterTextSplitter for a specific language (e.g., Python), you can use the get\_separators\_for\_language() method: from langchain\_text\_splitters import RecursiveCharacterTextSplitter, Language ## Get List of Separators for Python Language RecursiveCharacterTextSplitter.get\_separators\_for\_language(Language.PYTHON) 250

```txt
Output:
['\nclass ', '\ndef ', '\n\tdef ', '\n\n', '\n', ' ', '']
```

The above separators are used by RecursiveCharacterTextSplitter internally to split Python code. Let us understand this with an example.

## Example

In this example, we use a sample Python script and split it using the from\_language() method of RecursiveCharacterTextSplitter. We specify the programming language as Python and configure additional parameters such as chunk\_size and chunk\_overlap. The splitter then applies Python-specific separators to split the code at logical boundaries.

As shown in the output, the code is cleanly divided into coherent chunks, preserving the structure of each block:

```python
from langchain_text_splitters import Language,
RecursiveCharacterTextSplitter
### Sample Python Code
python_code = """
import random
questions = {
"What is the capital of France?": "Paris",
"Which planet is known as the Red Planet?": "Mars",
"What is 5 multiplied by 6?": "30"
}
score = 0
question_list = list(questions.items())
random.shuffle(question_list)
for question, answer in question_list:
user answer = input(question + " ")
if user_answer.strip().lower() == answer.lower():
print("Correct!")
score += 1
else:
print(f"Wrong! The correct answer was {answer}.")
```

```python
Chapter 7 Ts
print(f"Your final score: {score}/{len(questions)}")
"""
### Initialize RecursiveCharacterTextSplitter to Split P
python_splitter = RecursiveCharacterTextSplitter.from_
language(language=Language.PYTHON, chunk_size=250, chun
### Split Python Code
code_chunks = python_splitter.split_text(python_code)
### Print chunks one by one
for i, chunk in enumerate(code_chunks):
print(f"\n--- Chunk {i + 1} ---")
print("Content:\n", chunk)
Output:
--- Chunk 1 ---
Content:
import random
questions = {
"What is the capital of France?": "Paris",
"Which planet is known as the Red Planet?": "Mars",
"What is 5 multiplied by 6?": "30"
}
--- Chunk 2 ---
Content:
score = 0
question_list = list(questions.items())
random.shuffle(question_list)
--- Chunk 3 ---
Content:
for question, answer in question_list:
user_answer = input(question + " ")
if user_answer.strip().lower() == answer.lower():
print("Correct!")
252
```

```txt
score += 1
else:
print(f"Wrong! The correct answer was {answer}.")
--- Chunk 4 ---
Content:
print(f"Your final score: {score}/{len(questions)}")
```

## Summary

Here are the key takeaways from this chapter:

Text Splitters are used to divide large documents into smaller, manageable chunks.

They play a crucial role in enhancing semantic search and retrieval accuracy in RAG applications.

Most text splitters are based on two key concepts: chunk size and chunk overlap.

At a broad level, LangChain provides two types of splitters:

Character- and token-based splitters

Document structure–based splitters

# Embeddings and Vector Stores

## Introduction

In this chapter, we will dive into LangChain Embeddings and Vector Stores, two fundamental building blocks for designing RAG applications.

By the end of this chapter, you will

Learn the core concepts of embeddings and the motivation behind using them.

Understand what a vector store is and why it is an essential component.

Explore fundamentals of the LangChain Embedding interface, with practical examples.

Explore fundamentals of the LangChain Vector Store interface, with detailed examples.

Learn how to create an end-to-end data ingestion pipeline for a RAG system.

Additionally, revisit FewShotPromptTemplate to learn about Example Selectors that make use of embeddings and vector stores.

## Overview of Embeddings and Vector Stores

In this section, we will cover the fundamental concepts and importance of Embeddings in modern NLP (Natural Language Processing) and their role in building RAG applications.

## What Are Embeddings

Embeddings are numerical representations of data (e.g., text, images, audio) in a highdimensional space. Specifically, in NLP, the embeddings capture semantic relationships among words, sentences, or documents by transforming them into fixed-size dense vectors.

## Note The models that generate these Embeddings are known as Embedding Models.

Table 8-1 shows hypothetical embedding vectors for individual words and sentences.

Table 8-1. Examples of Embeddings

| Input | Embedding |
| --- | --- |
| Cat | [0.12, 0.89, 0.45, ...] |
| Dog | [0.14, 0.87, 0.46, ...] |
| Banana | [0.65, 0.23, 0.91, ...] |
| Apple | [0.71, 0.19, 0.97, ...] |
| How are you? | [-0.29, 0.21, 0.89, ...] |
| Hello there! | [0.43, -0.69, 0.48, ...] |

## Motivation for Embeddings

To appreciate the importance of embeddings, let us first understand the historical context that motivated researchers to develop Embedding Models.

## Need for Numerical Representation of Text

Why is it required to represent textual data in numerical format in the first place? This is because several NLP algorithms, information retrieval systems, and Machine Learning models (from classical models to modern transformers) all depend on mathematical computation at their core. Direct mathematical operations on text are not possible. Hence, it is required to represent text numerically but in a meaningful way.

## Techniques Before Embeddings

Embedding models have become mainstream only in the last decade, driven by advances in computing power that enable training Deep Learning models on large datasets. Before that, other traditional techniques were used to represent text numerically. The most popular methods included Bag of Words (BoW), TF-IDF (Term Frequency–Inverse Document Frequency), and One-Hot Encoding.

## Limitations of Traditional Approaches

Although these traditional methods were useful to some extent, especially in classical NLP systems, they had major limitations:

**No Understanding of a Semantic Relationship**: These methods were incapable of capturing the meaning or relationship between words. Take words like “cat” and “mouse,” for example. As humans, we understand that “cat” and “mouse” are related to each other both as animals and also in popular culture where they appear together in stories, cartoons, etc. But classical techniques would treat these two words as entirely unrelated.

**Lack of Contextual Understanding**: In older techniques, words were processed one by one independently, without considering the context in which they appear in a sentence or document. This approach was problematic for homograph words, which have the same spelling but different meanings depending on context. For example, the word “row” can have three meanings based on its usage:

John sat in the third row of the seminar (row: line of seats).

• There was a row between Paul and the landlord (row: argument).

• The boys will row the boat across the river (row: paddle).

## Word2Vec: The First Embedding Model

The breakthrough came in 2013, when researchers at Google trained the first embedding model, Word2Vec, using a neural network on a large text corpus. This became the first model to understand the semantic relationships between words. It was able to do calculations like the following to produce semantically meaningful output:

$$
\mathrm { k i n g } - \mathrm { m a n } + \mathrm { w o m a n } \approx \mathrm { q u e e n }
$$

The above equation had become iconic at the time, and Word2Vec successfully demonstrated that words could be represented numerically while preserving their semantic relationships. It was the beginning of a shift toward a modern way of representing text numerically with Embeddings.

Under the hood, Word2Vec vectorized words in a high-dimensional vector space during the training phase. Figure 8-1 illustrates a Word2Vec visualization of 10,000 words in a 3D vector space, generated at [https://projector.tensorflow.org/](https://projector.tensorflow.org/).

![](images/page_272_image_1.jpg)

Figure 8-1. Word2Vec vector space visualization ([https://projector.tensorflow.org/](https://projector.tensorflow.org/))

In the same web application ([https://projector.tensorflow.org/](https://projector.tensorflow.org/)), you can search for a particular word and view its top K nearest neighbors in the vector space. Figure 8-2 shows the top 20 neighboring words of “king,” and you can see it’s surrounded by terms like “reign,” “crowned,” “kingdom,” “queen,” and so on. This clearly demonstrates that Word2Vec places semantically related words close together in the vector space.

![](images/page_273_image_1.jpg)

Figure 8-2. Neighboring words of “king” ([https://projector.tensorflow.org/](https://projector.tensorflow.org/))

## The Rise of Embedding Models

Word2Vec inspired more researchers to develop their own embedding models. Stanford introduced its embedding model, GloVe, in 2014, followed by Facebook, which released its own model, FastText, in 2016.

While it was a revolutionary advancement, these models assigned a fixed vector to each word, regardless of the context in which it was used. This meant they still struggled with contextual understanding of homograph words (e.g., “row”), which we discussed while explaining the limitations of traditional methods earlier.

This shortcoming was addressed in 2018 by AllenNLP, which released ELMo, the first model to generate contextual embeddings. Unlike earlier models such as Word2Vec, GloVe, and FastText, this new model, ELMo, could assign different vectors to the same word depending on its context.

In the same year, Google released BERT, a Transformer-based contextual embedding model, to the open source community. It became so popular that the community created a plethora of BERT variants in 2019, including RoBERTa, DistilBERT, and domainspecific models such as BioBERT (for biomedical texts) and SciBERT (for scientific literature), among others. There was also a variant called Sentence-BERT (SBERT) designed to generate sentence-level embeddings.

Since then, the landscape of embedding models has grown by leaps and bounds. Today, you can choose from a wide variety of models from different providers. While leading providers such as OpenAI, Voyage AI, Mistral, and Cohere offer high-quality embeddings, they are usually behind paywalls. However, you can find many free embedding models on platforms like Hugging Face and Ollama.

## Vector Stores

Vector stores are a type of database used for storing and querying vector embeddings. A typical vector store supports standard CRUD operations, which means you can do operations like Create, Read, Update, and Delete for vector data. When you search in a vector store, it uses semantic search to retrieve results that are most similar in meaning to your query.

## Vector Stores vs. Vector Databases

People often use the terms “vector store” and “vector database” interchangeably, which is usually fine. However, technically speaking, a vector database can offer more advanced capabilities. They can be distributed and highly optimized to handle production-level workloads. Such vector databases are typically targeted for enterprise customers and come with paid licenses.

## Note I vector store and vector database will be used interchangeably.

## Landscape of Vector Databases

As the popularity of the RAG-based solution continues to grow, many vector database providers have emerged in the market. Usually, you will find two categories of vector databases:

**Free and Open Source**: These vector stores are mostly self-hosted and can be a good choice if you want to experiment or you prefer open source technologies in your application stack. However, for a full production-grade implementation, you need to perform manual setup for scaling, high availability, and security. Popular options in this category are FAISS, Chroma, Qdrant, Weaviate, Milvus, etc.

**Paid and Licensed**: These databases offer a fully managed solution and require minimal setup for production readiness. Features like autoscaling, high availability, backups, observability, and tight cloud security come out of the box. They are usually SaaS platforms, but can be deployed on-prem or on private cloud, depending on the provider. Popular vector databases in this category are Chroma Cloud, Pinecone, Weaviate Cloud, Qdrant Cloud, Astra DB, Zilliz, etc.

## Note Many vector DB names are common between both categories because certain providers offer a free open source version along with a paid SS

While the basic functionalities remain the same in all vector database solutions, some providers go beyond to stand out. Some support hybrid search, which combines vector search with traditional keyword search. Others support metadata filtering, so you can narrow down results by tags or other structured information.

## Use of Embeddings and Vector Stores in RAG

Now that we have a basic understanding of Embeddings and vector databases, let us turn our focus to how they are used in RAG applications.

In a typical RAG pipeline, documents are split into small chunks, converted into vectors with embedding models, and finally stored in a vector database. This process is illustrated in Figure 8-3.

![](images/page_275_image_7.jpg)

## Figure 8-3. RAG pipeline

At query time, the user’s text input is first converted to a vector by using the same embedding model. Then, using this vectorized query, semantic search is performed in the vector DB to retrieve semantically similar chunks. These chunks are then appended with the user’s original query and sent to the LLM as additional context. This flow is shown in Figure 8-4.

![](images/page_276_image_1.jpg)

Figure 8-4. Retrieval of accurate chunks based on user query

**Important** Ensure that you vectorize the user’s query with the same Embedding Model used earlier for vectorizing document chunks in the vector database.

## Importance of Embeddings in RAG

If there were no embeddings, RAG systems would have had to rely on traditional techniques such as keyword-based search or TF-IDF to retrieve contextual information. Such an approach would fail when the user query differed from the chunk stored in the database, even though they were related.

For example, suppose the user has a query, “How can I change my email?”, and the right chunk has the content: “Go to profile settings to update contact information.”

TF-IDF might miss fetching this chunk because the content in the user query and the chunk do not match. But good Embedding Models understand that “change” is similar to “update” and “email” is similar to “contact information.” This is why converting document chunks into Embeddings before inserting them into a vector DB is an important step in a RAG application.

## LangChain Embeddings

In this section, we will explore the Embedding interface provided by LangChain, along with its standard methods and examples.

## What Is LangChain Embedding

LangChain offers an interface called Embedding, which offers a set of standard methods that third-party providers of embedding models can implement. This makes it easier for developers to do quick integration and experimentation across multiple embedding models through the same standard methods.

## Standard Methods of LangChain Embedding

Table 8-2 lists the standard methods available with the LangChain Embedding interface.

Table 8-2. Standard Methods of the LangChain Embedding Interface

| Method | Description |
| --- | --- |
| embed_documents() | Converts a list of strings into a list of embeddings |
| aembed_documents() | Asynchronously converts a list of strings into embeddings |
| embed_query() | Converts a single string into an embedding |
| aembed_query() | Asynchronously converts a single string into an embedding |

## Integration of Popular Embedding Models

Table 8-3 lists some of the most popular embedding model providers that have official integrations with LangChain. Some of these, like OpenAI and Mistral, are direct providers of embedding models. Others, such as Hugging Face and Ollama, act as platforms that host a wide variety of models, including the free ones.

Table 8-3. Popular LangChain Integrations of Embedding Model Providers

| Provider Name | Partner Package |
| --- | --- |
| OI | langchain-openai |
| G G | langchain-google-genai |
| O | langchain-ollama |
| Together | langchain-together |
| Mistral AI | langchain-mistralai |
| Azure OI | langchain-openai |
| Fireworks | langchain-fireworks |
| Cohere | langchain-cohere |
| Hugging Face | langchain-huggingface |
| N | langchain-nomic |
| Databricks | databricks-langchain |
| I | langchain-ibm |

Note The providers listed above are just a few popular ones. LangChain supports many more integrations for Embedding Models, so be sure to check the official documentation for a complete and up-to-date list.

## Embed Query Method

The embed\_query() method is straightforward; it takes a single piece of text as input and returns its corresponding embedding. This method is available across all official providers that implement LangChain’s Embedding interface for their models.

## Example

In the example below, we use OpenAI’s embedding model. We import the OpenAIEmbeddings class from the langchain\_openai package and initialize it with the

## Chate Embeddadect Ste

text-embedding-3-large model. Then, we call the embed\_query() method, passing in a sample string. The method returns a vector representation of the input, which we print as output (truncated here for brevity):

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
```

```txt
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

```txt
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
```

```txt
### Create embedding
embeddings = embeddings_model.embed_query("What was the name mentioned in
the conversation?")
```

## Output:

```csv
[0.005891937762498856, 0.042004384100437164, -0.02682335488498211,
0.007860340178012848, -0.030344363301992416, 0.005241701379418373,
0.012960493564605713, -0.01111152209341526, 0.009253703989088535,
0.024310877546668053, 0.0004697073018178344, 0.03832413628697395,
-0.008205363526940346, 0.03804104030132294, 0.029672009870409966,
-0.0009576610173098743, -0.058247022330760956, 0.007904574275016785,
-0.033086854964494705, 0.012730477377772331, 0.007404174225016785
```

## Understanding Output

The vector representation of a given text is essentially a list of floating-point numbers, as we saw in the previous output. Let’s check the length of this list to better understand it:

```txt
print("Length of Embedding:", len(embeddings))
Output
```

```txt
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
```

Length of Embedding: 3072

The number 3072 represents the dimensionality of the vector space used by the text-embedding-3-large model to encode any piece of text. This dimension is fixed for a specific embedding model and does not depend on the length or size of the input text.

In general, higher-dimensional embeddings can capture more nuanced textual and semantic details, leading to richer and more accurate representations.

## Async Method

LangChain also provides an asynchronous version of the embed query method, called aembed\_query(). Its usage is very similar to embed\_query(), but since it’s asynchronous, it is called using await, which is a standard way in async programming.

The output is the same as the above synchronous version and is omitted here for brevity:

import os

from dotenv import load\_dotenv

from langchain\_openai import OpenAIEmbeddings

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Create embedding

embeddings = await embeddings\_model.aembed\_query("What was the name mentioned in the conversation?")

\## Print Output

print(embeddings)

## Embed Documents Method

The embed\_documents() method is part of the LangChain Embedding interface. It takes a list of text strings and returns a list of corresponding embeddings. This method is especially useful when you want to vectorize multiple texts at once.

**Important** Despite its name, embed\_documents() does not accept LangChain Document objects as input. I

## Example

```python
In the example below, we create a list of six random text strings and pass them to the
embed_documents() method of OpenAIEmbeddings initialized with the text-
embedding-3-large model. The method returns a list of embeddings—one for each input
string. To verify, we print the length of the resulting embeddings list, which matches the
number of input texts (i.e., 6):
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
### List of Texts
text_list =[
"I love dogs!",
"What! Are you serious?",
"He decided to take off from his work.",
"How are you doing?",
"Hello World!",
"Cat caught the mouse, but it escaped!"
1
### Create embedding
embeddings_list = embeddings_model.embed_documents(text_list)
### Print Output
print("Number of Embeddings:",len(embeddings_list))
268
```

## Output:

Number of Embeddings: 6

## Understanding Output

You can use the following lines to print the entire list of embeddings or just the first one. The actual output is omitted here for brevity:

\## Print All Embeddings

print(embeddings\_list)

\## Print First Embedding

print(embeddings\_list[0])

You can also verify the dimension of the embedding for the first text, as shown below. It returns 3072, which matches what we saw earlier with the embed\_query() method—confirming that the embedding dimension is consistent for the text-embedding-3-large model.

\## Dimension of Embedding

print("Length of Embedding:", len(embeddings\_list[0]))

## Output:

Length of Embedding: 3072

## Async Method

LangChain also provides an asynchronous version of the embed\_documents() method, called aembed\_documents(). Just like other async methods, it needs to be called using await as shown in the example below. The output is the same as the previous example of embed\_documents() and is omitted for brevity:

import os

from dotenv import load\_dotenv

from langchain\_openai import OpenAIEmbeddings

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

${ \sf o s \: . e n v i r o n [ \: \verb ^ { m } O P E N A I \_ A P I \_ K E Y \: ] \: = \: \sf o s \: . g e t e n v ( \: \verb ^ { i } O P E N A I \_ A P I \_ K E Y \: ) \: }$

\## Initializing OpenAI Embedding Model

## Chate Embeddadect Ste

```txt
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
### List of Texts
text_list =[
"I love dogs!",
"What! Are you serious?",
"He decided to take off from his work.",
"How are you doing?",
"Hello World!",
"Cat caught the mouse, but it escaped!"
1
### Create embedding
embeddings_list = await embeddings_model.aembed_documents(text_list)
### Print Output
print(embeddings_list)
```

## Free Embedding Models

The examples we saw in the previous section with OpenAI embeddings require a paid API key. Alternatively, we can use free embedding models available on Hugging Face with LangChain.

The official Hugging Face partner package langchain-huggingface provides two modules for working with sentence-transformer embeddings:

**HuggingFaceEmbeddings**: This module downloads and runs the embedding model locally on your system to compute embeddings.

**HuggingFaceEndpointEmbeddings**: This module makes an API call to invoke embedding models hosted on Hugging Face’s platform and returns the embedding. In this case, the embeddings are calculated remotely on the Hugging Face server.

This is a good option if you want to use free embedding models in your application or experiment with embeddings without incurring charges for paid models. Let us see examples of each.

```txt
### Print embeddings
print(embedding_result[:4])
```

## HuggingFaceEmbeddings

The HuggingFaceEmbeddings module from the langchain-huggingface package allows you to run embedding models locally on your machine. These models are sourced from the Hugging Face platform.

When you run it for the first time, LangChain checks whether the specified model is already present on your system. If not, it automatically downloads the model from Hugging Face and then executes it. On subsequent runs, if the model is already cached locally, it will be used directly.

**Note** The first run may take some time, as the model needs to be downloaded in the background. After that, performance improves significantly since the model is loaded locally.

For using the examples below, make sure you have the following packages installed:

pip install langchain-huggingface sentence\_transformers einops

## Example

The example below shows the use of HuggingFaceEmbeddings with sentencetransformer embedding models. The sample text is converted to embeddings with the embed\_query() method, and to maintain brevity, only the first four elements of the vector output are printed:

from langchain\_huggingface.embeddings import HuggingFaceEmbeddings

```txt
### Initializing Embedding Model
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-
mpnet--
```

```txt
### Create embeddings for sample text
embedding_result = embeddings.embed_query("Sun is shining bright")
```

```txt
Output:
[-0.0038420725613832474, -0.03717075660824776, -0.020212575793266296,
-0.013367749750614166]
```

## HuggingFaceEndpointEmbeddings

The HuggingFaceEndpointEmbeddings module is used to call API endpoints of embedding models hosted on Hugging Face and return embeddings of given input texts. Under the hood, it uses the Hugging Face InferenceClient to perform inference on the endpoint.

## Note Not all embedding models on Hugging Face are freely available for inference through API P regarding this.

## Example

In the example below, we initialize the HuggingFaceEndpointEmbeddings client with a model name and an API token (you should generate API keys in Hugging Face and save them in the .env file). The sample text is converted into embeddings using the embed query() method, and for demonstration, only the first four elements of the resulting embedding vector are printed:

```python
import os
from dotenv import load_dotenv
from langchain_huggingface.embeddings import HuggingFaceEndpointEmbeddings
### Loading HuggingFace Hub API key from env file into an environment
variable
load_dotenv()
os.environ["HUGGINGFACEHUB_API_TOKEN"] = os.getenv('HUGGINGFACEHUB
API_TOKEN')
### Initializing Embedding Endpoint Client
embeddings = HuggingFaceEndpointEmbeddings(model="sentence-transformers/
```

```json
Output:
[0.027563275769352913, 0.0880085825920105, 0.09709438681602478,
0.08822690695524216]
```

```txt
### Create embeddings for sample text
embedding_result = embeddings.embed_query("Sun is shining bright")
```

all-MiniLM-L6-v2", huggingfacehub\_api\_token=os.environ["HUGGINGFACEHUB\_API\_ TOKEN"])

\## Print embeddings

## LangChain Fake Embedding

LangChain provides a utility class called FakeEmbeddings that returns fixed-length dummy vectors. These are helpful when

You are testing your logic where calling real embedding models is unnecessary or expensive.

• You’re developing offline without online API access.

**Caution** FakeEmbeddings returns completely random values and should never be used in production applications.

## Example

The FakeEmbeddings class is available in the langchain\_core.embeddings module. To initialize FakeEmbeddings, we have to define its dimension size using the size parameter, which is set to 125 in the example below. This class returns a randomly generated list of floating-point numbers with the specified dimension. In the output, only the first four elements are printed:

from langchain\_core.embeddings import FakeEmbeddings

\## Initialize Fake Embedding with Dimension Size

## Chate Embeddadect Ste

embeddings = FakeEmbeddings(size=125)

\## Create embeddings for sample text

embedding\_result = embeddings.embed\_query("How are you doing?")

\## Print embeddings

print(embedding\_result[:4])

**Output**:

[np.float64(-0.4106222301549447), np.float64(1.0592463812882649),

np.float64(1.575773457033884), np.float64(1.05265518290066)]

## LangChain Vector Stores

In this section, we will cover the Vector Store interface offered by LangChain. We will understand its standard methods and see their detailed examples.

## What Is LangChain Vector Store

Just like Embedding, LangChain also offers another interface called Vector Store, which exposes several standard methods.

The key features of LangChain Vector Store are

**Third-Party Integrations**: A wide range of third-party vector database integrations are available with LangChain Vector Store, including FAISS, Chroma, Pinecone, Weaviate, Qdrant, etc.

**Standardized Methods**: It exposes a set of standard methods to add, delete, and search data irrespective of the type of underlying vector database.

**Embeds Text into Vectors**: You can bind an embedding model to the vector store, and it performs embedding conversion internally before storing. This saves you from the overhead of converting text to embedding beforehand.

**Performs Similarity Search**: It allows the user to perform a similarity search with a normal text query over the vectorized data saved in the vector store. It internally converts query text into embeddings for similarity search.

**Retriever Interface**: A vector store can also be converted into LangChain Retrievers so that it can be used as a Runnable.

**Note** The R 9, where we will exclusively explain different types of retrievers available in LangChain.

## Popular Vector Database Integrations

Table 8-4 lists a few popular vector database providers that have official integrations with LangChain.

Table 8-4. Popular LangChain Integrations of Vector Database Providers

| Provider Name | Package |
| --- | --- |
| FAISS | langchain-community |
| Chroma | langchain-chroma |
| P | langchain-pinecone |
| Weaviate | langchain-weaviate |
| Qdrant | langchain-qdrant |
| Milvus | langchain_milvus |
| R | langchain-redis |

**Note** The providers listed above are just a few popular ones. LangChain supports many more integrations for Vector S documentation for a complete, up-to-date list.

## Standard Methods of LangChain Vector Store

Table 8-5 shows some of the important standard methods available with LangChain Vector Store.

Table 8-5. Standard Methods of LangChain Vector Store

| Method | Description |
| --- | --- |
| add_documents() | Adds a list of LangChain Documents into the Vector S |
| aadd_documents() | Asynchronously adds a list of LangChain Documents into the Vector S |
| add_texts() | Adds a list of text into the Vector S |
| aadd_texts() | Asynchronously adds a list of text into the Vector S |
| delete() | Deletes a list of documents from the Vector S document I |
| adelete() | Asynchronously deletes a list of documents from the Vector S on their document I |
| similarity_search() | Takes a text query as input and returns documents from the Vector S that semantically match the query |
| asimilarity_search() | Asynchronously takes a text query as input and returns documents from the Vector S |
| similarity_search_by_ | Takes an embedding vector as input and returns documents from the |
| vector() | Vector S |
| asimilarity_search_by_ | Asynchronously takes an embedding vector as input and returns |
| vector() | documents from the Vector S |
| similarity_search_with_ | Takes a text query as input and returns documents from the Vector S |
| score() | along with their similarity score |
| asimilarity_search_ | Asynchronously takes a text query as input and returns documents from |
| with_score() | the Vector S |
| max_marginal_ | Takes a text query as input and returns documents using the Max |
| relevance_search() | Marginal RR |
| amax_marginal_ | Asynchronously takes a text query as input and returns documents using |
| relevance_search() | the Max Marginal RR |
| from_documents() | I S |
| afrom_documents() | Asynchronously initializes a Vector S Documents |
| from_texts() | I S |
| afrom_texts() | Asynchronously initializes a Vector S |

**Important** The methods listed above are common across all vector store providers. However, some providers may offer additional methods that are specific to their implementation. For the full set of methods, you should refer to the official LangChain documentation for the respective provider.

## LangChain In-Memory Vector Store

Apart from integration with several vector DBs, LangChain provides a built-in vector store called InMemoryVectorStore. It lets you store embeddings in memory and supports standard operations such as addition, deletion, and querying data. However, unlike other vector databases, data stored in InMemoryVectorStore is not persisted to disk and is lost once the application session ends. It is ideal for rapid prototyping, demos, or testing RAG data ingestion pipelines.

**Note** We will use I S methods available in the LangChain Vector S

## Initializing LangChain Vector Store with Embeddings

LangChain Vector Stores are typically initialized using an embedding model. Depending on the backend vector database, you may need to provide additional parameters specific to that database.

## Example

In the example below, we import InMemoryVectorStore from the langchain\_core. vectorstores module and then initialize it by using OpenAIEmbeddings:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
### Initialize with an embedding model
vector_store = InMemoryVectorStore(embedding=embeddings_model)
```

**Tip** You can also use free embedding models available on the Hugging Face platform, as explained earlier.

## Add Documents Method

The add\_documents() method of LangChain Vector Store takes a list of LangChain Documents as input and adds them to the database. Optionally, it is recommended to provide an ID associated with the document so that it becomes easy to delete the documents in the future. If IDs are not provided, then this method internally assigns IDs using UUID.

## Example

In the example below, we create a list of LangChain Documents and then pass it to the add\_documents() method along with a list of corresponding IDs. It returns the list of IDs of the documents inserted in the vector DB:

from langchain\_core.documents import Document

```txt
### Define documents with metadata
docs = [
Document(
page_content="LangChain enables LLM orchestration for
applications.",
metadata={"source": "blog", "topic": "LangChain"}
),
Document(
page_content="InMemoryVectorStore is suitable for testing and
prototyping.",
metadata={"source": "docs", "topic": "VectorStore"}
),
Document(
page_content="You can perform semantic search using vector
embeddings.",
metadata={"source": "guide", "topic": "Search"}
),
Document(
page_content="LangChain Vector Store is used to save embeddings.",
metadata={"source": "blog", "topic": "LangChain"}
]
### Add documents to vector store with custom IDs
vector_store.add_documents(docs, ids=["doc1", "doc2", "doc3","doc4"])
Output:
['doc1', 'doc2', 'doc3', 'doc4']
```

```txt
Chate Embeddadect Ste
```

## Async Method

The asynchronous version of this method is aadd\_documents(), which can be used to add documents to the vector store in an async environment:

\## Asynchronously Add documents to vector store with custom IDs await vector\_store.aadd\_documents(docs, ids=["doc1", "doc2", "doc3","doc4"])

## Add Texts Method

The add\_texts() method takes a list of texts as input and adds them to the vector store. Optionally, you can also pass a corresponding list of metadata and IDs.

## Example

In the example below, we continue using the same InMemoryVectorStore initialized earlier. We define a list of raw texts and associated metadata and then pass them to the add\_texts() method along with corresponding IDs. This adds the entries to the vector store:

```python
### Define raw texts
texts = [
"LangChain supports chaining LLM tools and components.",
"Vector stores allow for semantic search using embeddings.",
"InMemoryVectorStore is useful for fast prototyping.
]
### Optionally, define metadata for each text
metadatas = [
{"source": "blog", "category": "LangChain"},
{"source": "docs", "category": "Search"},
{"source": "guide", "category": "Testing"}
]
### Add texts to vector store with metadata and IDs
vector_store.add_texts(texts=texts, metadatas=metadatas, ids=["t1",
"t2", "t3"])
```

```txt
Output:
['t1', 't2', 't3']
```

## List Down Database Entries

Let’s take a moment to check the entries of the InMemoryVectorStore done so far. The following snippet prints all entries stored so far, including those added using the add\_ documents() and add\_texts() methods:

```python
### Print Entries of Vector DB
for index, (id, doc) in enumerate(vector_store.store.items()):
print(f"ID: {id}")
print(f"Content: {doc['text']}")
print(f"Metadata: {doc['metadata']}")
print("="*40)
Output:
ID: doc1
Content: LangChain enables LLM orchestration for applications.
Metadata: {'source': 'blog', 'topic': 'LangChain'}
ID: doc2
Content: InMemoryVectorStore is suitable for testing and prototyping.
Metadata: {'source': 'docs', 'topic': 'VectorStore'}
==
ID: doc3
Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
ID: doc4
Content: LangChain Vector Store is used to save embeddings.
Metadata: {'source': 'blog', 'topic': 'LangChain'}
ID: t1
Content: LangChain supports chaining LLM tools and components.
Metadata: {'source': 'blog', 'category': 'LangChain'}
```

```txt
Chate Embeddadect Ste
```

```txt
ID: t2
Content: Vector stores allow for semantic search using embeddings.
Metadata: {'source': 'docs', 'category': 'Search'}
ID: t3
Content: InMemoryVectorStore is useful for fast prototyping.
Metadata: {'source': 'guide', 'category': 'Testing'}
```

**Caution** This way of accessing entries using vector\_store.store.items() works only with InMemoryVectorStore and is not supported by other vector databases like FAISSP

## Async Method

aadd\_texts() is the asynchronous variation of the add\_texts() method. It allows you to add text to the vector store in an async environment:

\## Asynchronously Add texts to vector store with metadata and IDs await vector\_store.aadd\_texts(texts=texts, metadatas=metadatas, ids=["t1", "t2", "t3"])

## Delete Method

The delete() method in InMemoryVectorStore allows you to remove one or more entries by specifying their document IDs as a list.

## Example

In the example below, we delete two entries by passing their IDs (“doc2” and “t1”) to the delete() method. After deletion, we print all remaining entries to confirm that these items have been removed:

```txt
### Delete Embedding from Vector Store
vector_store.delete(ids=["doc2","t1"])
```

```python
### Print Entries of Vector DB
for index, (id, doc) in enumerate(vector_store.store.items()):
print(f"ID: {id}")
print(f"Content: {doc['text']}")
print(f"Metadata: {doc['metadata']}")
print("="*40)
Output:
ID: doc1
Content: LangChain enables LLM orchestration for applications.
Metadata: {'source': 'blog', 'topic': 'LangChain'}
ID: doc3
Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
ID: doc4
Content: LangChain Vector Store is used to save embeddings.
Metadata: {'source': 'blog', 'topic': 'LangChain'}
ID: t2
Content: Vector stores allow for semantic search using embeddings.
Metadata: {'source': 'docs', 'category': 'Search'}
ID: t3
Content: InMemoryVectorStore is useful for fast prototyping.
Metadata: {'source': 'guide', 'category': 'Testing'}
```

## Async Method

To delete entries from the vector store asynchronously, you can use the adelete() method:

\## Asynchronously Delete Embedding from Vector Store await vector\_store.adelete(ids=["doc2","t1"])

## Similarity Search Method

The similarity\_search() method takes a text query as input, performs a similarity search in the vector store, and returns the documents that are semantically similar to the query. You can control how many top matching documents are returned using the k parameter, which defaults to 4.

Depending on the underlying vector database, it may also support additional parameters. For example, certain databases like Chroma allow you to apply metadatabased filters directly within the similarity\_search() method.

## Underlying Technique

The underlying algorithm used for performing similarity search can vary across providers. However, the commonly used techniques for calculating similarity are

Cosine similarity

Euclidean distance

• Dot product

To optimize performance, many vector stores make use of approximate nearest neighbor (ANN) algorithms. One such method is HNSW (Hierarchical Navigable Small World), which uses graph structures to enable fast, efficient traversal across the DB for retrieving the most similar documents.

**Tip** As an end user, you may not worry about the internal implementation of the similarity\_search() algorithm. However, if you’re curious, you can always refer to the LangChain documentation of the specific vector store provider for more details.

## Example

In the example below, we pass a query and k=2 as input parameters to the similarity search() method and print the search results.

Observe that, keyword-wise, this query does not match the data in InMemoryVectorStore we have added so far in the above examples. Yet in the output, we can see that it has correctly fetched the top two documents via semantic search:

```python
### Perform a similarity search
results = vector_store.similarity_search("How do I query DB with
similarity?", k=2)
### Print Search Results
print("Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
Output:
Search Results:
- Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
Content: Vector stores allow for semantic search using embeddings.
Metadata: {'source': 'docs', 'category': 'Search'}
```

## Async Method

You can perform a similarity search asynchronously using the asimilarity\_search() method:

```txt
### Asynchronously Perform a similarity search
results = await vector_store.asimilarity_search("How do I query DB with
similarity?", k=2)
```

## Similarity Search by Vector

The similarity\_search\_by\_vector() method is similar to similarity\_search() discussed above, but instead of a query string, it takes the query in vector form as input.

## Example

In the example below, we first convert the query string into a vector using the embedding model and then pass it to the similarity\_search\_by\_vector() method. The search result is exactly the same as we saw in the previous example:

```txt
### Embed the query into a vector
query = "How do I query DB with similarity?"
```

```python
query_vector = embeddings_model.embed_query(query)
### Perform similarity search by vector
results = vector_store.similarity_search_by_vector(query_vector, k=2)
### Print Search Results
print("Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
Output:
Search Results:
- Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
Content: Vector stores allow for semantic search using embeddings.
Metadata: {'source': 'docs', 'category': 'Search'}
```

```txt
Chate Embeddadect Ste
```

## Async Method

The asimilarity\_search\_by\_vector() method is the asynchronous variant for performing similarity searches using a precomputed vector query:

```txt
### Perform similarity search by vector
results = await vector_store.asimilarity_search_by_vector(query_
vector, k=2)
```

## Similarity Search with Score

The similarity\_search\_with\_score() method performs a similarity search in the vector store and returns not just the matching documents, but also the similarity score for each result. This score gives insight into how closely each document matches the query.

## Example

In the example below, we pass a query and k=2 to similarity\_search\_with\_score() and print each result along with its similarity score. InMemoryVectorStore returns cosine similarity scores where a higher score implies a closer semantic match with the

```txt
search query:
```

```python
### Perform search and return similarity scores
results = vector_store.similarity_search_with_score("How do I query DB with
similarity?", k=2)
### Print Search Results
print("Search Results:")
for doc, score in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
print(f" Score: {score:.4f}")
Output:
Search Results:
- Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
Score: 0.4265
Content: Vector stores allow for semantic search using embeddings.
Metadata: {'source': 'docs', 'category': 'Search'}
Score: 0.3195
```

## Async Method

You can use the asimilarity\_search\_with\_score() method to perform a similarity search with scores asynchronously:

```python
### Asynchronously Perform search and return similarity scores
results = await vector_store.asimilarity_search_with_score("How do I query
DB with similarity?", k=2)
```

## Max Marginal Relevance Search

The similarity search method we discussed earlier mainly focuses on semantic similarity to retrieve documents from the vector store. However, Max Marginal Relevance (MMR) search goes a step further to retrieve documents that are not only semantically relevant but also diverse.

This approach helps avoid fetching results that are too redundant (e.g., multiple overlapping chunks of the same paragraph). In other words, MMR ensures that the search results balance both relevance and diversity.

In LangChain, you can use the max\_marginal\_relevance\_search() method to perform MMR search.

## Example

In the example below, we use the same query as before and set k=2. By comparing the MMR search output with the earlier similarity search output, you will notice the difference in results:

```txt
results = vector_store.max_marginal_relevance_search("How do I query DB
with similarity?", k=2)
```

```txt
### Print Search Results
print("Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
```

## Output:

Search Results:

```txt
- Content: You can perform semantic search using vector embeddings.
Metadata: {'source': 'guide', 'topic': 'Search'}
- Content: LangChain enables LLM orchestration for applications.
Metadata: {'source': 'blog', 'topic': 'LangChain'}
```

## Async Method

You can also perform MMR search asynchronously using the amax\_marginal\_relevance\_ search() method:

```python
### Perform Max Marginal Relevance Search
results = await vector_store.amax_marginal_relevance_search("How do I query
DB with similarity?", k=2)
```

## From Documents Method

The from\_documents() method lets you create a vector store directly by passing a list of LangChain Document objects along with an embedding model.

## Example

In the example below, we initialize InMemoryVectorStore by passing a list of LangChain Documents and the OpenAI embedding model into the from\_documents() method.

We then perform a similarity search on the vector store and print the search results:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_core.documents import Document
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
### Prepare documents with metadata
documents = [
Document(page_content="LangChain helps with LLM orchestration.",
metadata={"source": "doc1"}),
Document(page_content="Vector stores allow efficient semantic search.",
metadata={"source": "doc2"}),
]
### Create vector store from documents
vector_store = InMemoryVectorStore.from_documents(documents,
embeddings_model)
### Run a simple similarity search
results = vector_store.similarity_search("What does vector DB do?", k=1)
### Print Search Results
```

```txt
Chate Embeddadect Ste
```

```lua
print("Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
```

## Output:

```txt
Search Results:
- Content: Vector stores allow efficient semantic search.
Metadata: {'source': 'doc2'}
```

## Async Method

Similarly, to create a vector store asynchronously from a list of documents, you can use the afrom\_documents() method:

```txt
### Asynchronously create vector store from documents
vector_store = await InMemoryVectorStore.afrom_documents(documents,
embeddings_model)
```

## From Texts Method

The from\_texts() method allows you to initialize a vector store directly by passing a list of texts and corresponding metadata (optionally) along with an embedding model.

## Example

In the example below, we initialize InMemoryVectorStore using the from\_texts() method by passing a list of text strings and the OpenAI embedding model.

We then perform a similarity search on the vector store and print the search results:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
```

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```toml
Chate Embeddadect Ste
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initializing OpenAI Embedding Model
embeddings_model = OpenAIEmbeddings(model="text-embedding-3-large")
### Text list
texts = [
"LangChain simplifies building apps with LLMs.",
"Embeddings are numerical representations of text.",
]
### Optional metadata
metadatas = [
{"topic": "langchain"},
{"topic": "embeddings"},
]
### Create vector store from plain texts
vector_store = InMemoryVectorStore.from_texts(texts, embedding=embeddings_
model, metadatas=metadatas)
### Run similarity search
results = vector_store.similarity_search("How are LLMs used?", k=1)
### Print Search Results
print("Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
Output:
Search Results:
- Content: LangChain simplifies building apps with LLMs.
Metadata: {'topic': 'langchain'}
```

## Async Method

The afrom\_texts() method can be used to create a vector store asynchronously from a list of texts:

\## Asynchronously create a vector store from plain texts

vector\_store = await InMemoryVectorStore.afrom\_texts(texts,

embedding=embeddings\_model, metadatas=metadatas)

## Chroma Vector Database

In the previous sections, we explored basic methods available in the LangChain Vector Store interface using InMemoryVectorStore. Now, let’s look at working examples using a popular vector database called Chroma.

Unlike InMemoryVectorStore, the Chroma database persists data to disk. It offers two variants:

• An open source version you can run locally

A cloud SaaS version (paid and managed)

In the examples below, we will be using the open source version of Chroma DB.

**Note** As an end user, you may not worry about the internal implementation of the similarity\_search() algorithm. However, if you’re curious, you can always refer to the LangChain documentation of the specific vector store provider for more details.

## Prerequisite Installation

To use Chroma DB with LangChain, you need to install the Chroma integration package for LangChain using the following command:

pip install langchain-chroma

## Creating a Chroma Vector Store

In the example below, we first import the Chroma module from the langchain\_chroma package. We then create a few sample LangChain Document objects and initialize

OpenAI embeddings. Finally, we create a Chroma vector store using the from\_ documents() method, where we pass the documents, the embedding model, and a directory path for persisting data.

When you run this code, a folder named chroma\_store is created. This directory will contain Chroma DB’s vector data. Unlike in-memory vector stores, the data will remain persisted even after the session ends:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Set persistence directory
PERSIST_DIR = "chroma_store"
### Create LangChain Documents
documents = [
Document(page_content="LangChain integrates with many vector stores.",
metadata={"topic": "vectorstore", "source": "doc1"}),
Document(page_content="Chroma is an in-memory vector database with
persistence.",
metadata={"topic": "chroma", "source": "doc2"}),
Document(page_content="OpenAI embeddings can be used to embed text for
similarity search.",
metadata={"topic": "embeddings", "source": "doc3"})
]
### Initialize Embeddings
embeddings = OpenAIEmbeddings()
### Create and persist the Documents in Vector Store
vectorstore = Chroma.from_documents(
documents=documents,
```

```txt
Chate Embeddadect Ste
```

```txt
embedding=embeddings,
persist_directory=PERSIST_DIR
)
```

**Important** If you don't specify a persist\_directory, the data will be stored in memory only, just like IS session ends.

## Perform Similarity Search

In the previous example, we saved data into a Chroma vector store. Now, let’s consider a different scenario where a client wants to query this existing vector database.

In this case, we need to first reinitialize the Chroma store by providing the same directory path used during persistence. Then we can use the similarity\_search() method to query the vector store, just like we did with InMemoryVectorStore.

The example below shows these steps, and the search results are printed as output:

```python
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Re-initialize embeddings
embeddings = OpenAIEmbeddings()
### Directory Location of Vector Store
PERSIST_DIR = "chroma_store"
### Load the persisted vector store
vectorstore = Chroma(
embedding_function=embeddings,
persist directory=PERSIST DIR
```

```python
)
### Regular Similarity Search
results = vectorstore.similarity_search("Which database supports
persistence?", k=2)
### Print Search Results
print("Similarity Search Results:")
for doc in results:
print(f"- Content: {doc.page_content}")
print(f" Metadata: {doc.metadata}")
Output:
Similarity Search Results:
- Content: Chroma is an in-memory vector database with persistence.
Metadata: {'source': 'doc2', 'topic': 'chroma'}
Content: LangChain integrates with many vector stores.
Metadata: {'source': 'doc1', 'topic': 'vectorstore'}
```

## Similarity Search with Metadata Filtering

Chroma is one of the vector databases that supports metadata filtering via the filter parameter in the similarity\_search() method. This helps to narrow down search results based on metadata values of documents present inside the vector store.

In the following example, we reuse the same query from the previous section and add an additional filter to return only those documents where the metadata field topic is set to “chroma”. (This metadata field and value were part of the document that we had added to the Chroma store earlier.)

By comparing this output with the previous example, you can observe that only the document tagged with the topic “chroma” appears in the results:

```hcl
### Similarity Search with Metadata Filter
filtered_results = vectorstore.similarity_search(
query="Which database supports persistence?",
k=2,
filter={"topic": "chroma"}
)
```

```txt
### Print Search Results
print("Similarity Search Results:")
for doc in filtered_results:
print(f"- Content: {doc.page content}")
print(f" Metadata: {doc.metadata}")
Output:
Similarity Search Results:
- Content: Chroma is an in-memory vector database with persistence.
Metadata: {'source': 'doc2', 'topic': 'chroma'}
```

```txt
Chate Embeddadect Ste
```

## LangChain Indexing API

So far, we have explored various methods of LangChain Vector Store for adding documents to the vector database. While these methods are good for creating a simple data ingestion pipeline, there are still a few open points we have not considered yet:

**Handling Duplicates**: What happens if the same document is inserted into the vector store again? Can duplicates be avoided, and if so, how?

**Managing Updated Documents**: If a modified version of a document is inserted, how can it be detected? And what should happen to the original, outdated version already in the store? Should it be deleted, and how can this be done seamlessly?

For enterprise-level RAG applications, the above scenarios are important to address. To address these challenges, LangChain provides the Indexing API for Vector Stores, which we discuss in this section.

**Caution** As of LangChain v1.0, the I PI moved to the langchain-classic package. You should avoid using this feature in production.

## What Is the LangChain Indexing API

The LangChain Indexing API is a utility designed to manage deduplication, updates, and deletion of data in Vector Stores. It acts as a wrapper to monitor all write operations to the vector database and ensure it remains up to date without manual intervention.

## Record Manager

At its core, the LangChain Indexing API internally relies on a component called the Record Manager, which tracks every write operation into the vector store.

When a document is indexed, the Record Manager internally stores

**Document Hash**: A hash value calculated from both the page content and metadata, ensuring any change is detected.

**Write Timestamp**: The exact time the document was added or updated.

**Document Source**: A required field in the document’s metadata that identifies where the document came from. Without this source information, the Record Manager will not work.

This setup allows the LangChain Indexing API to detect when a document is new, modified, or unchanged and helps it to handle updates or deletions automatically in the vector store.

## SQLRecordManager

In LangChain, the Record Manager is implemented as SQLRecordManager, which uses an internal SQLite database for tracking document writes into the vector store. This tracking ensures the Indexing API can prevent duplicate inserts, identify updates, and manage deletions properly.

We’ll explore its functionality in detail through examples shortly.

## Cleanup Mode

While the Indexing API always prevents duplicate documents from being written, deletion behavior depends on the chosen cleanup mode. LangChain offers four cleanup modes:

**None**: No automatic deletions are performed. It should be done manually by the users.

**Incremental**: Deletes only the old version of documents that have been updated.

**Full**: Deletes all existing documents before reindexing everything fresh.

**Scoped Full**: Deletes all documents only from a specific source group before reindexing that source’s data all over again.

We’ll discuss each mode in detail with examples in the upcoming sections.

**Caution** Do not use the I PI Record Manager will have no information about the existing data in the store and will not function properly.

## Supported Vector Stores

The Indexing API works only with LangChain vector stores that support adding and deleting documents by their IDs.

Some of the compatible vector stores include

Chroma FAISS Milvus Qdrant Weaviate Astra DB …and more

**Note** For the full list of vector stores compatible with the I PI the official LangChain documentation.

## Examples of the LangChain Indexing API

In this section, we will see examples of the LangChain Indexing API and its various cleanup modes step by step.

## Create a Chroma Vector DB

We’ll begin by creating a Chroma vector store, which will serve as the database for all document indexing operations in the examples.

Along with the embeddings and persist directory, we also specify a collection name. In Chroma, a collection is a container for storing related data—similar to a table in a relational database.

Once this code runs, you’ll see a folder named “chroma\_db” created in your working directory. This is where all vector data will be persisted:

```python
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
```

```txt
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define a collection name
collection_name = "test_collection"
### Create Chroma Vector Store
vectorstore = Chroma(
embedding_function=OpenAIEmbeddings(),
persist directory="chroma db",
collection_name=collection_name
)
```

## Create SQL Record Manager

SQLRecordManager can be imported from the langchain\_classic.indexes package. We first define a namespace using the same collection\_name that was used when creating the Chroma DB in the previous step.

## Chate Embeddadect Ste

Next, we initialize SQLRecordManager by passing the namespace and the db\_url for SQLite.

Finally, we create the schema by calling the create\_schema() method. Once you run this code, a file named record\_manager.sql will be created in your working directory, which will store the tracking information for documents:

from langchain\_classic.indexes import SQLRecordManager

```bazel
### Define a namespace name
namespace = f"chroma/{collection_name}"
### Initialize SQLRecordManager
record_manager = SQLRecordManager(
namespace, db_url="sqlite:///record_manager.sq1'
)
### Create Schema
record_manager.create_schema()
```

## Utility Function to Print Content of the Vector Store

The function below uses the get() method of the Chroma Vector Store to retrieve all stored data and print it in a readable format.

We will use this utility function at various points in our examples to quickly check the current contents of the vector store:

```python
def print_vector_store_content():
## Get content of vector store
vector_store_content = vectorstore.get(include=["documents",
"metadatas"])
## Check if store is empty
if not vector_store_content["documents"] or not vector_store_
content["metadatas"]:
print("\nVector Store is Empty!\n")
return
print("\nContent of Vector Store:\n")
```

```lua
print("Document Content:", doc)
print("Metadata:", meta)
print("-" * 50)
```

\# Iterate and print

for doc, meta in zip(vector\_store\_content["documents"], vector\_store\_ content["metadatas"]):

With this setup in place, we can now proceed to index documents using different cleanup modes and understand how each mode behaves.

## Cleanup Mode: Full

This mode ensures that only the documents in the current batch remain in the vector store. Any pre-existing documents that are not part of the batch will be deleted automatically.

It’s especially useful for removing outdated documents from deleted sources or when performing a complete dataset refresh. But since the entire document set is indexed all over again, the performance may take a hit. Let us see an example.

## Step 1: Index Two Documents

In this example, we will index two documents into the vector store by following these steps:

I. We first import the index from langchain\_classic.indexes.

II. We then create two sample LangChain Document objects—doc1 and doc2.

III. Finally, we index these documents into the Chroma store by calling index() and passing

The list of documents

Our Record Manager

The vector store instance

• cleanup=“full” mode

source\_id\_key=“book”

## Chate Embeddadect Ste

After indexing, we print both the indexing results and the contents of the current vector store.

As we can see in the indexing results, the num\_added value is 2—signifying two documents were added—which is also confirmed from the contents of the vector store printed in the output:

```python
from langchain_core.documents import Document
from langchain_classic.indexes import index
```

```python
### Define LangChain Documents
doc1 = Document(page_content="Vector Stores are used to build RAG
applications.", metadata={"book": "doc1"})
doc2 = Document(page_content="LLM is built on Transformer architecture.",
metadata={"book": "doc2"})
### Index Documents in Vector Store
indexing_results = index([doc1, doc2], record_manager, vectorstore,
cleanup="full", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 2, 'num_updated': 0, 'num_skipped': 0, 'num
deleted': 0}
Content of Vector Store:
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
Document Content: LLM is built on Transformer architecture.
Metadata: {'book': 'doc2'}
```

## Step 2: Index One New and One Duplicate Document

Now, let’s rerun the example—this time inserting the existing document doc1 along with a new document doc3. We are omitting doc2 to simulate the case where it has been deleted at the source.

After indexing, you can observe that the vector store contains only doc1 and doc3, whereas doc2 was automatically removed because it was not part of the new batch.

Looking at the indexing results:

num\_added = 1 → corresponds to the new document doc3.

• num\_skipped = 1 → corresponds to the duplicate document doc1.

• num\_deleted = 1 → corresponds to doc2, which was removed.

This confirms the behavior of Full cleanup mode, where duplicates are prevented and deleted source documents are also deleted from the vector store:

```python
### Define LangChain Documents
doc3 = Document(page_content="Python is preferred language for AI/ML",
metadata={"book": "doc3"})
### Index Documents in Vector Store
indexing_results = index([doc1, doc3], record_manager, vectorstore,
cleanup="full", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 1, 'num_updated': 0, 'num_skipped': 1, 'num
deleted': 1}
Content of Vector Store:
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
```

```txt
Vector Store is Empty!
```

```txt
Chate Embeddadect Ste
```

```txt
Document Content: Python is preferred language for AI/ML
Metadata: {'book': 'doc3'}
```

**Note** Although not shown in the examples, you can also try modifying the content of an existing document. I the older version will be deleted, and the updated version will be added to the vector store.

## Step 3: Index an Empty List of Documents

Here’s an interesting case—if we pass an empty list of documents to the index() function in “full” cleanup mode, it will end up clearing all existing documents in the vector store.

In the indexing result below, you can see num\_deleted is 2, which means the two documents carried forward from the previous example got deleted.

This is expected behavior because in “full” mode, the Indexing API removes all documents that are no longer present at the source. Since we passed an empty list, it interpreted this as “all source documents have been deleted” and cleared the vector store:

```txt
### Index Documents in Vector Store
indexing_results = index([], record_manager, vectorstore, cleanup="full",
source_id_key="book")
```

```julia
### Print Indexing Result
print("Indexing Result:", indexing_results)
```

```txt
### Print Vector Store Content
print_vector_store_content()
```

**Output**:

```txt
Indexing Result: {'num_added': 0, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 2}
```

## Utility Function to Clear a Vector Store

From our above discussion, we know that using “full” cleanup mode with an empty document list can empty the vector store.

We can use this behavior to quickly reset the vector store between subsequent examples. Below is a simple utility function for that:

```python
def clear_vector_store():
index([], record_manager, vectorstore, cleanup="full", source_id_
key="book")
```

## Cleanup Mode: Scoped Full

The behavior of “scoped\_full” cleanup mode is similar to “full” mode, but its effect is limited to a specific source. Only documents within the particular source are updated or removed, and other sources remain untouched. Let’s understand this with an example.

## Step 1: Add Initial Documents

In this example, we first clear the vector store to start fresh. We then create four LangChain Documents, grouped into two book sources—“python” and “java” in the metadata field.

When we index them with “scoped\_full” cleanup mode, all four documents are added (since the store is empty).

So far, this looks just like Full mode, but the difference will be clear in the next step:

```python
from langchain_core.documents import Document
from langchain_classic.indexes import index
### Clear Vector Store
clear_vector_store()
### Create LangChain Documents
python_doc1 = Document(page_content="Python use dynamic typing.",
metadata={"book": "python"})
python_doc2 = Document(page_content="Python use indentation syntax.",
metadata={"book": "python"})
java_doc1 = Document(page_content="Java use static typing.",
metadata={"book": "java"})
```

```python
Chate Embeddadect Ste
java_doc2 = Document(page_content="Java use JVM to compile.",
metadata={"book": "java"})
### Index Documents in Vector Store
index_results = index([python_doc1, python_doc2, java_doc1, java_doc2],
record_manager, vectorstore, cleanup="scoped_full", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 4, 'num_updated': 0, 'num_skipped': 0, 'num
deleted': 0}
Content of Vector Store:
Document Content: Python use dynamic typing.
Metadata: {'book': 'python'}
Document Content: Python use indentation syntax.
Metadata: {'book': 'python'}
Document Content: Java use static typing.
Metadata: {'book': 'java'}
Document Content: Java use JVM to compile.
Metadata: {'book': 'java'}
```

## Step 2: Add a Document for One Source Group

Now, we index a new document for the java group by using “scoped\_full” mode. This time, the two old java documents are removed, and this new java document is added. However, the python documents remain untouched.

```python
If we had used “full” cleanup mode instead, all documents (including the Python
ones) would have been deleted:
### Create LangChain Document
java_doc3 = Document(page_content="Java supports multithreading.",
metadata={"book": "java"})
### Index Documents in Vector Store
indexing_results = index([java_doc3], record_manager, vectorstore,
cleanup="scoped_full", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 1, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 2}
Content of Vector Store:
Document Content: Python use dynamic typing.
Metadata: {'book': 'python'}
Document Content: Python use indentation syntax.
Metadata: {'book': 'python'}
Document Content: Java supports multithreading.
Metadata: {'book': 'java'}
```

## Cleanup Mode: Incremental

In “incremental” cleanup mode, the index continuously cleans up old versions of documents as more modified versions are indexed. Unlike “full” and “scoped\_full” modes, this mode does not delete any document from the vector store if it has been deleted at the source.

## Chate Embeddadect Ste

This also means you don’t need to send the entire document set for indexing each time to prevent the deletion of non-modified documents. It is therefore faster, but the drawback is that you must manually delete documents from the vector store if they no longer exist in the source.

Let’s see an example to better understand this.

## Step 1: Add Initial Documents

Just like the earlier example, we start by clearing the vector store. We then index three documents with “incremental” cleanup mode. Since the vector store is empty, it simply adds the three documents, as evident from the output:

```python
from langchain_core.documents import Document
from langchain_classic.indexes import index
### Clear Vector Store
clear_vector_store()
### Create LangChain Documents
doc1 = Document(page_content="Vector Stores are used to build RAG
applications.", metadata={"book": "doc1"})
doc2 = Document(page_content="LLM is built on Transformer architecture.",
metadata={"book": "doc2"})
doc3 = Document(page_content="Python is preferred language for AI/ML",
metadata={"book": "doc3"})
### Index Documents in Vector Store
indexing_results = index([doc1, doc2, doc3], record_manager, vectorstore,
cleanup="incremental", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 3, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 0}
308
```

```txt
Content of Vector Store:
```

```txt
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
```

```txt
Document Content: LLM is built on Transformer architecture.
Metadata: {'book': 'doc2'}
```

```txt
Document Content: Python is preferred language for AI/ML
Metadata: {'book': 'doc3'}
```

## Step 2: More Indexing Operations

Next, we modify doc2 and create a fourth document doc4. We then perform another indexing operation using doc2, doc3, and doc4 in “incremental” mode.

Let us understand the behavior here from the output:

doc2 was modified, so the old version was deleted and the new one added.

doc3 was unmodified and a duplicate, so it was skipped.

doc4 was new, so it was added.

Also note that doc1, which was not included in the second indexing, is not deleted from the vector store, unlike in full mode.

Overall, two documents were added, one skipped, and one deleted, which is reflected in both the indexing results and the vector store content:

```txt
### Modify 2nd LangChain Documents
doc2 = Document(page_content="LLM has a context window.", metadata={"book":
"doc2"})
```

```txt
### Create 4th LangChain Documents
doc4 = Document(page_content="Java use JVM to compile code ",
metadata={"book": "doc4"})
```

```txt
### Index Documents in Vector Store
indexing_results = index([doc2, doc3, doc4], record_manager, vectorstore,
```

```txt
Chate Embeddadect Ste
cleanup="incremental", source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 2, 'num_updated': 0, 'num_skipped': 1, 'num_
deleted': 1}
Content of Vector Store:
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
Document Content: Python is preferred language for AI/ML
Metadata: {'book': 'doc3'}
Document Content: LLM has a context window.
Metadata: {'book': 'doc2'}
Document Content: Java use JVM to compile code
Metadata: {'book': 'doc4'}
```

## Cleanup Mode: None

When a document is modified with cleanup mode set to None, the Indexing API only adds the modified document, but does not delete the outdated document from the vector store. This results in both the old and modified copies of the same document residing in the database unless the user manually deletes the former.

Let us see this with an example.

## Step 1: Add an Initial Document

In this example, after resetting the vector store, we first create a LangChain Document, doc1, and then index it into the vector store with cleanup mode set to None:

```python
from langchain_core.documents import Document
from langchain_classic.indexes import index
### Clear Vector Store
clear_vector_store()
### Create LangChain Document
doc1 = Document(page_content="Vector Stores are used to build RAG
applications.", metadata={"book": "doc1"})
### Index Documents in Vector Store
indexing_results = index([doc1], record_manager, vectorstore, cleanup=None,
source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 1, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 0}
Content of Vector Store:
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
```

## Step 2: Add a Modified Document

Here, we modify the content of doc1 and reindex it in the vector store with a cleanup mode set to None. Although this modified document is added, the old document is

## Chate Embeddadect Ste

```python
not deleted, resulting in two copies of doc1 in the vector store. This is confirmed by the
vector store content in the output:
### Modify LangChain Documents
doc1 = Document(page_content="Vector Store stores embeddings",
metadata={"book": "doc1"})
### Index Documents in Vector Store
indexing_results = index([doc1], record_manager, vectorstore, cleanup=None,
source_id_key="book")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Print Vector Store Content
print_vector_store_content()
Output:
Indexing Result: {'num_added': 1, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 0}
Content of Vector Store:
Document Content: Vector Stores are used to build RAG applications.
Metadata: {'book': 'doc1'}
Document Content: Vector Store stores embeddings
Metadata: {'book': 'doc1'}
```

## End-to-End Data Ingestion Pipeline for RAG

In the previous chapters and the earlier sections of this chapter, we explored the LangChain concepts of Document Loaders, Text Splitters, Embeddings, and Vector Stores. These are the key building blocks that can be combined to create a data ingestion pipeline for a RAG application, as illustrated in Figure 8-3 of this chapter.

Now, let’s put everything together and see a complete example of ingesting a raw text file into a vector database.

## Example Text File

For this example, we’ll use a text file named example.txt with the following content. Place this file in a folder named documents in your current working directory:

Artificial intelligence (AI) is rapidly transforming the world, enabling machines to perform tasks that traditionally require human intelligence. From voice assistants to personalised recommendations, AI is becoming increasingly integrated into our daily lives.

AI systems use techniques like machine learning and deep learning to solve problems and make decisions, often exceeding human capabilities in speed and accuracy.

## Simple Data Ingestion Pipeline

In this example, we’ll create a pipeline that loads a text file, splits it into chunks, converts those chunks into vector embeddings, and stores them in a Chroma DB. Here is what is happening in the setup below:

I. We load the text file using the TextLoader class.

II. We split the document into smaller chunks using RecursiveCharacterTextSplitter, which returns a list of split documents.

III. We use the from\_documents() method to create a Chroma vector store from these split documents using OpenAI embeddings and store them inside a collection named “test\_collection” under the directory “chroma\_store”.

IV. Finally, to verify that the chunked documents are properly stored, we fetch them back using Chroma’s get() method and print their content along with metadata.

import os

from dotenv import load\_dotenv

from langchain\_chroma import Chroma

from langchain\_openai import OpenAIEmbeddings

## Chate Embeddadect Ste

```python
from langchain_classic.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
### Loading OpenAI API key from env file into an environment variabl
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "example.txt")
### Load the document from a .txt file
loader = TextLoader(file_path)
documents = loader.load()
### Split the document into chunks
splitter = RecursiveCharacterTextSplitter(
chunk size=150,
chunk_overlap=5 # Overlap between chunks
split_docs = splitter.split_documents(documents)
### Create & persist the Chroma vector store from documents
vectorstore = Chroma.from_documents(
documents=split_docs,
embedding=OpenAIEmbeddings(model="text-embedding-3-smal1"),
persist_directory="chroma_store",
collection name = "test collection"
)
### Check the Content of Chroma Vector Store
results = vectorstore.get()
for doc, meta in zip(results["documents"], results["metadatas"]):
print("Document Content:", doc)
print("Metadata:", meta)
print("-" * 50)
```

```txt
Document Content: Artificial intelligence (AI) is rapidly transforming the
world, enabling machines to perform tasks that traditionally require human
intelligence. From
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

## Output:

```txt
Document Content: From voice assistants to personalized recommendations, AI
is becoming increasingly integrated into our daily lives.
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Document Content: AI systems use techniques like machine learning and
deep learning to solve problems and make decisions, often exceeding human
capabilities in speed
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Document Content: and accuracy.
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

## Data Ingestion Pipeline with Indexing

In the previous example, we built a simple ingestion pipeline. However, that approach does not handle duplicate content or updates to the source document. To overcome these limitations, we can enhance our pipeline using the LangChain Indexing API, which we discussed earlier.

In the setup below, we still load the text file with TextLoader and split it into chunks using RecursiveCharacterTextSplitter. But instead of directly initializing the Chroma DB with the from\_documents() method, we first create an empty database. Then, we set up SQLRecordManager and use the index() function in Incremental mode to insert the document chunks.

## Chate Embeddadect Ste

Finally, we print both the indexing result and the contents of the Chroma DB to verify that the document chunks have been successfully added:

```python
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_classic.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.indexes import SQLRecordManager, index
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Get the current working directory
cwd = os.getcwd()
### Construct the full path to the file
file_path = os.path.join(cwd, "documents", "example.txt")
### Load the document from a .txt file
loader = TextLoader(file_path)
documents = loader.load()
### Split the document into chunks
splitter = RecursiveCharacterTextSplitter(
chunk_size=150,
chunk_overlap=5
)
split_docs = splitter.split_documents(documents)
### Define a collection name
collection_name = "test_collection"
### Create Chroma Vector Store
vectorstore = Chroma(
embedding_function=OpenAIEmbeddings(model="text-embedding-3-smal1"),
persist_directory="chroma_db",
```

```python
collection name=collection name
)
### Define a namespace name
namespace = f"chroma/{collection_name}"
### Initialize SQLRecordManager
record_manager = SQLRecordManager(
namespace, db_url="sqlite:///record_manager.sq1'
)
### Create Schema
record_manager.create_schema()
### Index Documents in Vector Store
indexing_results = index(split_docs, record_manager, vectorstore,
cleanup="incremental", source_id_key="source")
### Print Indexing Result
print("Indexing Result:", indexing_results)
### Check the Content of Chroma Vector Store
results = vectorstore.get()
print("\n")
for doc, meta in zip(results["documents"], results["metadatas"]):
print("Document Content:", doc)
print("Metadata:", meta)
print("-" * 50)
Output:
Indexing Result: {'num_added': 4, 'num_updated': 0, 'num_skipped': 0, 'num_
deleted': 0}
Document Content: Artificial intelligence (AI) is rapidly transforming the
world, enabling machines to perform tasks that traditionally require human
intelligence. From
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Chate Embeddadect Ste
```

```txt
Document Content: From voice assistants to personalized recommendations, AI
is becoming increasingly integrated into our daily lives.
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Document Content: AI systems use techniques like machine learning and
deep learning to solve problems and make decisions, often exceeding human
capabilities in speed
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

```txt
Document Content: and accuracy.
Metadata: {'source': '/Users/ankur/Desktop/Langchain/documents/
example.txt'}
```

## Revisiting FewShotPromptTemplate Example Selectors

In Chapter 5, we mentioned four types of Example Selectors available with FewShotPromptTemplate. However, there we discussed only two of them (LengthBasedExampleSelector and NGramOverlapExampleSelector) in detail and left out the following two because they require some understanding of vectors and vector stores:

• SemanticSimilarityExampleSelector

• MaxMarginalRelevanceExampleSelector

Since we have now covered the necessary concepts in this chapter, let’s quickly go through the working of these two Example Selectors.

**Tip** A quick recap of FewSP S covered in Chapter 5 might be helpful before continuing here.

## Semantic Similarity Example Selector

SemanticSimilarityExampleSelector identifies the most relevant examples from an example pool by calculating their semantic similarity to the user’s input. Behind the scenes, it converts the few-shot examples into vectors using an embedding model, then stores them in an in-memory vector store, and then uses the similarity\_search() method to retrieve similar examples.

Both the embedding model and the vector store are provided by the user as input parameters. Let us understand this with an example.

## Example

SemanticSimilarityExampleSelector can be imported from the langchain\_core.example selectors module in LangChain. In this example, we create a pool of ten product review examples, each tagged with a sentiment label (positive, negative, or neutral). We also define a prompt template for these examples.

Next, we initialize SemanticSimilarityExampleSelector by passing

The list of examples

• The prompt template

An OpenAI embedding model

The Chroma vector store

• k=4 to fetch four examples from the pool

We then use this selector with FewShotPromptTemplate along with other standard parameters. When invoked, FewShotPromptTemplate picks examples from the pool that are semantically closest to the user’s input and creates a final prompt. This prompt is then printed as the output:

import os

from dotenv import load\_dotenv

from langchain\_chroma import Chroma

from langchain\_core.example\_selectors import

SemanticSimilarityExampleSelector

from langchain\_core.prompts import FewShotPromptTemplate, PromptTemplate

from langchain\_openai import OpenAIEmbeddings

```txt
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create Few Shot Example Pool
few_shot_examples
{
"review": "This smartwatch exceeded my expectations with its sleek
design and long battery life.",
"sentiments": "The user review is Positive",
},
{
"review": "The vacuum cleaner broke down after just two uses,
totally disappointed.",
"sentiments": "The user review is Negative",
},
{
"review": "The blender works fine, but it's a bit noisier than I
anticipated.",
"sentiments": "The user review is Neutral",
},
{
"review": "Absolutely love the camera quality on this phone—photos
are stunning even in low light!",
"sentiments": "The user review is Positive",
},
{
"review": "The laptop gets hot quickly and slows down during basic
tasks.",
"sentiments": "The user review is Negative",
},
{
"review": "Received the jacket on time, fits okay, color's a bit
off from the pictures.",
"sentiments": "The user review is Neutral",
},
```

```python
"review": "These headphones deliver crisp sound and the noise
cancellation is top-notch.",
"sentiments": "The user review is Positive",
},
{
"review": "The software crashes frequently and customer support is
unresponsive.",
"sentiments": "The user review is Negative",
},
{
"review": "It's just a regular notebook—nothing to rave or complain
about.",
"sentiments": "The user review is Neutral",
"review": "Super comfy shoes, wore them all day at the event and
felt great!",
"sentiments": "The user review is Positive",
},
]
### Create Prompt Template that complies above Examples
few_shot_example_prompt
input_variables=["review", "sentiments"],
template="User Review: {review}\n{sentiments}",
)
### Create Semantic Similarity Example Selector
example_selector = SemanticSimilarityExampleSelector.from_examples(
examples=few_shot_examples,
embeddings=OpenAIEmbeddings(),
vectorstore_cls=Chroma,
k=4,
)
### Create Few Shot Prompt Template
```

```txt
Chate Embeddadect Ste
few_shot_prompt_template
example selector=example selector,
example_prompt=few_shot_example_prompt ,
suffix="User Review: {user_review}",
input_variables=["user_review"],
### Invoke Few Shot Prompt Template and Print
prompt = few_shot_prompt_template.invoke({"user_review": "I liked the
watch, it is sleek and modern. But the dial could have been bigger"})
print(prompt.to_string())
Output:
User Review: This smartwatch exceeded my expectations with its sleek design
and long battery life.
The user review is Positive
User Review: Absolutely love the camera quality on this phone—photos are
stunning even in low light!
The user review is Positive
User Review: Received the jacket on time, fits okay, color's a bit off from
the pictures.
The user review is Neutral
User Review: It's just a regular notebook—nothing to rave or
complain about.
The user review is Neutral
User Review: I liked the watch, it is sleek and modern. But the dial could
have been bigger
```

## Max Marginal Relevance Example Selector

MaxMarginalRelevanceExampleSelector uses the Maximum Marginal Relevance (MMR) algorithm, which not only checks for semantic similarity but also ensures that the selected examples are more diverse.

Internally, it works with an embedding model and a vector store to store the examples, retrieving them through the max\_marginal\_relevance\_search() method of the vector store. Let’s go through an example.

## Example

In this setup, everything is similar to the previous SemanticSimilarityExampleSelector example, except we’re now using MaxMarginalRelevanceExampleSelector in FewShotPromptTemplate as our Example Selector.

To initialize MaxMarginalRelevanceExampleSelector, we provide

The list of examples

The prompt template

• An OpenAI embedding model

The Chroma vector store

k=4 to retrieve four examples from the pool

Finally, we invoke FewShotPromptTemplate with an input review and print the final prompt containing the selected examples:

```python
import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_core.example_selectors import
MaxMarginalRelevanceExampleSelector
from langchain_core.prompts import FewShotPromptTemplate, PromptTemplate
from langchain_openai import OpenAIEmbeddings
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create Few Shot Example Pool
few_shot_examples
{
"review": "This smartwatch exceeded my expectations with its sleek
design and long battery life.",
```

```csv
Chate Embeddadect Ste
"sentiments": "The user review is Positive",
},
{
review": "The vacuum cleaner broke down after just two uses,
totally disappointed.",
"sentiments": "The user review is Negative",
},
{
"review": "The blender works fine, but it's a bit noisier than I
anticipated.",
"sentiments": "The user review is Neutral",
},
{
"review": "Absolutely love the camera quality on this phone—photos
are stunning even in low light!",
"sentiments": "The user review is Positive",
},
{
"review": "The laptop gets hot quickly and slows down during basic
tasks.",
"sentiments": "The user review is Negative",
},
"review": "Received the jacket on time, fits okay, color's a bit
off from the pictures.",
"sentiments": "The user review is Neutral",
},
{
"review": "These headphones deliver crisp sound and the noise
cancellation is top-notch.",
"sentiments": "The user review is Positive",
},
"review": "The software crashes frequently and customer support is
unresponsive.",
```

```txt
Chate Embeddadect Ste
"sentiments": "The user review is Negative",
},
{
"review": "It's just a regular notebook—nothing to rave or complain
about.",
"sentiments": "The user review is Neutral",
}，
{
"review": "Super comfy shoes, wore them all day at the event and
felt great!",
"sentiments": "The user review is Positive",
},
]
### Create Prompt Template that complies above Examples
few_shot_example_prompt
input_variables=["review", "sentiments"],
template="User Review: {review}\n{sentiments}",
)
### Create Max Marginal Relevance Example Selector
example_selector = MaxMarginalRelevanceExampleSelector.from_examples(
examples=few shot examples,
embeddings=OpenAIEmbeddings(),
vectorstore_cls=Chroma,
k=4
)
### Create Few Shot Prompt Template
few_shot_prompt_template
example_selector=example_selector,
example_prompt=few_shot_example_prompt ,
#prefix="Give the antonym of every input",
suffix="User Review: {user_review}",
input_variables=["user_review"],
)
```

## Chate Embeddadect Ste

\## Invoke Few Shot Prompt Template and Print prompt = few\_shot\_prompt\_template.invoke({"user\_review": "I liked the watch, it is sleek and modern. But the dial could have been bigger"}) print(prompt.to\_string())

## Output:

User Review: This smartwatch exceeded my expectations with its sleek design and long battery life.

The user review is Positive

User Review: Received the jacket on time, fits okay, color's a bit off from the pictures.

The user review is Neutral

User Review: It's just a regular notebook—nothing to rave or complain about.

The user review is Neutral

User Review: The vacuum cleaner broke down after just two uses, totally disappointed.

The user review is Negative

User Review: I liked the watch, it is sleek and modern. But the dial could have been bigger

## Summary

Here are the key takeaways from this chapter:

Embeddings are numerical representations of text in a highdimensional space that capture semantic relationships between words and phrases.

A vector database (or vector store) is used to store embeddings, which can later be queried efficiently.

Both embeddings and vector stores are essential components of a RAG application.

LangChain Embeddings provide a standard wrapper interface to convert text into vectors using any underlying embedding model.

LangChain Vector Stores serve as wrapper interfaces for third-party vector database providers and provide methods for adding, deleting, and querying data.

The LangChain Indexing API helps seamlessly manage document updates and prevents duplicate documents from being inserted into the vector store.

# Retrievers

## Introduction

In this chapter, we will explore LangChain Retrievers, which are used to fetch data from diverse data sources by applying various strategies.

By the end of this chapter, you will understand

What Retrievers are and their broad types in LangChain

Various LangChain Retrievers along with examples

## Overview of LangChain Retrievers

In this section, we will first understand what a Retriever is in general and then take a high-level look at the different types of Retrievers available in LangChain.

## What Is a Retriever

It is commonly assumed that in a RAG application, for a given query, the contextual document is always retrieved from a vector database. However, it is also possible to design a RAG system that retrieves context from external sources, for example, internet search results, weather APIs, or enterprise systems.

A Retriever is a system that takes an input query and returns the matching documents from an external source. It often forms a part of the RAG architecture to retrieve relevant documents from the source, which are then added to the original input query as context and sent to the LLM as a prompt.

The illustration in Figure 9-1 shows the Retriever’s role in the design of the RAG application.

![](images/page_342_image_1.jpg)

Figure 9-1. Role of a Retriever in a RAG application

## What Are LangChain Retrievers

In the previous section, we understood the purpose of the Retriever conceptually. LangChain provides a set of Retrievers that can retrieve contextual information from various data sources using different retrieval strategies.

The LangChain Retrievers are essentially a type of Runnable and hence expose all standard methods such as invoke(), stream(), etc.

Although LangChain doesn’t explicitly categorize different types of Retrievers it offers, for ease of understanding, we can divide LangChain Retrievers into two broad categories:

1. Source based

2. Retrieval strategy based

## Source-Based Retrievers

These are a set of ready-to-use Retrievers built to connect to a specific third-party source and retrieve the relevant document based on an input query. The most popular Retrievers in this category are

Vector Store Retrievers (include all vector DB providers that have LangChain integration)

Wikipedia Retriever

Tavily Search Retriever

And more …

**Note** LangChain provides a wide range of R party data sources. For a complete up-to-date list of these R check the LangChain documentation.

## Strategy-Based Retrievers

These are a set of Retrievers from LangChain that use different retrieval strategies to retrieve information from the source. Some of them are used in conjunction with source-based Retrievers, with a sole focus on improving the efficiency and accuracy of information retrieval. The most prominent Retrievers in this category include

MultiQuery Retriever

Compression Retrievers

Parent Document Retriever

BM25 Retriever

TF-IDF Retriever

## Source-Based LangChain Retrievers

In this section, we will go through the different types of source-based LangChain Retrievers along with examples.

## Vector Store As Retrievers

In Chapter 8, we learned about the LangChain Vector Store interface and its various standard methods for search and retrieval from a vector database. All vector database providers that have integration with LangChain can be initialized using the LangChain Vector Store interface.

It is also possible to use the as\_retriever() method of LangChain Vector Store to convert it into a LangChain Retriever object. As a Retriever object, we can use the invoke() method to search and retrieve matching documents from the vector DB based on the given query.

```txt
Chapter 9 R
```

Let us understand this with examples.

## Vector DB Setup For Example

Let us first set up a vector database with sample data, which we will use in the Retriever examples. Here, we create a list of LangChain Documents and then use it to initialize an in-memory Chroma DB:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
```

```python
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### List of LangChain Documents
documents = [
Document(
page_content="Mars is often called the Red Planet due to its
reddish appearance.",
metadata={"topic": "space"}
),
Document(
page_content="The Hubble Space Telescope has provided stunning
images of distant galaxies.",
metadata={"topic": "space"}
),
Document(
page_content="Saturn is famous for its large and bright ring
system.",
metadata={"topic": "space"}
),
Document(
```

```python
Chapter 9 R
page_content="Regular exercise helps improve cardiovascular health
and stamina.",
metadata={"topic": "health"}
),
Document(
page_content="A balanced diet rich in fruits and vegetables boosts
the immune system.",
metadata={"topic": "health"}
),
Document(
page_content="Sleep is essential for maintaining both physical and
mental well-being.",
metadata={"topic": "health"}
]
### Create Chroma Vector Store
vectorstore = Chroma.from_documents(
documents=documents,
embedding=OpenAIEmbeddings()
)
```

## Convert the Vector Store to a Retriever

Next, to create a LangChain Retriever from the Chroma Vector Store, we simply use the as\_retriever() method, as shown in the snippet below:

```txt
### Convert vector store into retriever
retriever = vectorstore.as_retriever()
```

## Invoke the Retriever

Finally, to query the vector store, we use the invoke() method by passing the search query. By default, it uses the similarity\_search() method under the hood to retrieve the top four matching documents from the vector store:

```txt
Output
[Document(id='992566bc-b9d6-4229-90a3-63a1bfd28bec', metadata={'topic':
'health'}, page_content='A balanced diet rich in fruits and vegetables
boosts the immune system.'),
Document(id='3744dd01-c894-487f-bc6a-5052986c4019', metadata={'topic':
'health'}, page_content='Regular exercise helps improve cardiovascular
health and stamina.'),
Document(id='c85fd97f-0458-4d80-b9f4-5198f5fd7488', metadata={'topic':
'health'}, page_content='Sleep is essential for maintaining both physical
and mental well-being.'),
Document(id='ab43dc14-a2df-474a-94ca-89c6697fd1ab', metadata={'topic':
'space'}, page_content='Saturn is famous for its large and bright ring
system.')]
```

## Configure the Vector Store Retriever

In the above setup, we did not explicitly use any parameters while initializing the Retriever. However, we can use the following two parameters to control the working of the Retriever:

**search\_type**: Using this parameter, we can specify the search strategy as “similarity”, “similarity\_score\_threshold”, or “mmr”. Behind the scenes, it uses the corresponding vector store methods, similarity search(), similarity\_search\_with\_score(), and max\_marginal relevance\_search(), which we saw in Chapter 8. By default, it uses “similarity” if not specified.

**search\_kwargs**: This parameter can be used to pass Vector Store– specific arguments in a dictionary format. The kind of arguments that can be used here depends on the underlying provider of the vector database.

## Search Type As “similarity”

With this understanding, let us initialize the previous vector store again with search\_type as “similarity” and k=2 in search\_kwargs. Although the default search strategy remains the same, this time, the top two matching documents are returned:

```txt
### Convert vector store into retriever
retriever = vectorstore.as_retriever(search_type="similarity", search_
kwargs={"k": 2})
```

```txt
### Invoke Retrievers
retriever.invoke("What is importance of fruits")
```

## Output:

```txt
[Document(id='992566bc-b9d6-4229-90a3-63a1bfd28bec', metadata={'topic':
'health'}, page_content='A balanced diet rich in fruits and vegetables
boosts the immune system.'),
Document(id='3744dd01-c894-487f-bc6a-5052986c4019', metadata={'topic':
'health'}, page_content='Regular exercise helps improve cardiovascular
health and stamina.')]
```

## Search Type As “similarity\_score\_threshold”

Here, we pass search\_type as “similarity\_score\_threshold” and also set score\_threshold = 0.7 in search\_kwargs to ensure only those documents that have a similarity score of 0.7 or more are fetched.

When this retriever is invoked with an input query, only one document qualifies for this threshold score and is returned as output:

```txt
### Convert vector store into retriever
retriever = vectorstore.as_retriever(search_type="similarity_score_
threshold", search_kwargs={"score_threshold": 0.7})
### Invoke Retrievers
retriever.invoke("What is importance of fruits")
```

```python
### Convert vector store into retriever
retriever = vectorstore.as_retriever(search_type="mmr", search_
kwargs={"k": 3})
### Invoke Retrievers
retriever.invoke("What is importance of fruits")
```

```txt
Chapter 9 R
```

```txt
Output:
[Document(id='50b78a6b-52fc-46f8-bafd-55a6903cda5b', metadata={'topic':
'health'}, page_content='A balanced diet rich in fruits and vegetables
boosts the immune system.')]
```

## Search Type As “mmr”

In this example, we create a retriever by passing search\_type as “mmr” and k=3 in search\_kwargs. When it is invoked with an input query, the Maximum Marginal Relevance search is performed, and the top three matching documents are returned as output:

## Output:

```txt
[Document(id='4d61a25d-d648-41f7-bec3-ad1cd0bf0014', metadata={'topic':
'health'}, page_content='A balanced diet rich in fruits and vegetables
boosts the immune system.'),
Document(id='6a8a5b31-12e5-4788-bf3e-0442151e3d15', metadata={'topic':
'health'}, page_content='Sleep is essential for maintaining both physical
and mental well-being.'),
Document(id='0968206c-c061-4063-a959-3d91800c1141', metadata={'topic':
'space'}, page_content='Mars is often called the Red Planet due to its
reddish appearance.')]
```

## Use of a Retriever in RAG

For this example, we are using the same Vector Store we had initialized earlier. We first initialize an OpenAI LLM and a prompt template with placeholders for context and question. Next, we create a function, format\_docs(), that concatenates a list of LangChain Documents to be used as context when formatting the prompt template.

The vector store is then converted to a retriever and invoked with an input question. The retrieved documents are concatenated with format\_docs() to form context. The input and context are used to format the prompt template, which in turn is used to invoke the LLM. Finally, the content of the LLM response is printed as output:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Create Prompt Template
prompt = ChatPromptTemplate.from_template(
"""Answer following question using only below context:
Context: {context}
Question: {question}"""
)
### Function To Concatenate Documents
def format_docs(docs):
return "\n\n".join(doc.page_content for doc in docs)
### Create retriever
retriever = vectorstore.as_retriever(
search_type="similarity",
```

```python
Chapter 9 R
search_kwargs={"k": 2}
)
### Input question
question = "What is importance of fruits?"
### Convert vector store into retriever
retrieved_docs = retriever.invoke(question)
### Format documents into context string
context = format_docs(retrieved_docs)
### Create prompt input
prompt_input = {
"context": context,
'question": question
}
### Format prompt
formatted_prompt = prompt.invoke(prompt_input)
### Invoke LLM with formatted prompt
llm_response = llm.invoke(formatted_prompt)
### Print result
print(llm_response.content)
```

## Output:

Fruits are important as they are a key component of a balanced diet that boosts the immune system.

## Tavily Search API Retriever (Internet Search)

Tavily is an internet search engine company that provides an API to search the internet. LangChain’s Tavily API Retriever connects with the Tavily Search Engine API to fetch search results from the internet. The most common use case for this retriever is to fetch real-time information from the internet and pass it to the LLM or agent as context.

**Caution** T Tavily S R package, which was recently deprecated in May 2026. T to the langchain\_classic package as legacy. H production anymore.

## Prerequisites

While the Tavily Retriever is available in the LangChain Classic package, it requires the tavily-python package to function. Hence, as a prerequisite, you should install this package as follows:

pip install tavily-python

Also, you should create an account with Tavily ([https://www.tavily.com/](https://www.tavily.com/))and generate an API key. It allows a limited monthly usage for free, which should be sufficient for us.

Once the Tavily API is generated, it should be configured in the .env environment file as

TAVILY\_API\_KEY=&lt;your tavily api key&gt;

Let us now see an example to understand how it works.

## Example of the Tavily Search Retriever

In this example, we first import the TavilySearchAPIRetriever module from the langchain\_classic.retrievers package. Next, we load the Tavily API key into the ‘TAVILY\_API\_KEY’ environment variable and then initialize an instance of TavilySearchAPIRetriever with parameter k=3.

Finally, we invoke the Tavily Retriever with an input query, which returns the top three matching results from the internet in LangChain Document format. In the metadata section, it also provides the internet source from which the information was fetched:

import os

from dotenv import load\_dotenv

from langchain\_classic.retrievers import TavilySearchAPIRetriever

```txt
Chapter 9 R
### Load Tavily API Key into Environment Variable
load_dotenv()
os.environ['TAVILY_API_KEY'] = os.getenv("TAVILY_API_KEY")
### Initialize Tavily Search Retriever
retriever = TavilySearchAPIRetriever(k=3)
### Invoke Retriever
retriever.invoke("How are Apple stocks performing today?")
```

## Output:

```txt
[Document(metadata={'title': 'NASDAQ:AAPL Stock Price
TradingView', 'source': 'https://www.tradingview.com/symbols/NASDAQ-AAPL/',
'score': 0.6599319, 'images': []}, page_content='The current price of AAPL
is 256.08 USD - it has increased by 3.31% in the past 24 hours. Watch Apple
Inc stock price performance more closely on the chart.'),
Document(metadata={'title': 'Buy or Sell Apple Stock
Quote & News | Robinhood', 'source': 'https://robinhood.com/us/en/stocks/
AAPL/', 'score': 0.5709301, 'images': []}, page_content='Apple Inc AAPL
is showing strong early demand for the iPhone 17, leading to analysts
highlighting more upside in shares. AAPL stock is up today. See the
market.'),
Document(metadata={'title': 'Stock Price
'source': 'https://investor.apple.com/stock-price/default.aspx', 'score':
0.5462305, 'images': []}, page_content="Stock Quote: NASDAQ: AAPL ; Day's
Open248.30 ; Closing Price256.08 ; Volume105.5 ; Intraday High256.64 ;
Intraday Low248.12.")]
```

## Use of the Tavily Search Retriever in a RAG Chain

Here, the code implementation is similar to that of the Vector Store Retriever we saw earlier. The only difference is that we have initialized the retriever with the Tavily Search Retriever and asked for real-time information about Apple stock.

The code first retrieves the top three documents from the Tavily internet search results, concatenates them, and then appends them to the input query as context to construct the input prompt for the LLM. Finally, the LLM’s response is printed as the output:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.retrievers import TavilySearchAPIRetriever
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
os.environ['TAVILY_API_KEY'] = os.getenv("TAVILY_API_KEY")
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Create Prompt Template
prompt = ChatPromptTemplate.from_template(
"""Answer following question using only below context:
Context: {context}
Question: {question}"""
)
### Function To Concatenate Documents
def format_docs(docs):
return "\n\n".join(doc.page content for doc in docs)
### Initialize Tavily Search Retriever
retriever = TavilySearchAPIRetriever(k=3)
### Input question
question = "How are Apple stocks performing today?"
### Invoke retriever
retrieved_docs = retriever.invoke(question)
### Format documents into context string
context = format_docs(retrieved_docs)
### Create prompt input
```

```python
Chapter 9 R
prompt_input = {
"context": context,
'question": question
}
### Format prompt
formatted_prompt = prompt.invoke(prompt_input)
### Invoke LLM with formatted prompt
llm_response = llm.invoke(formatted_prompt)
### Print result
print(llm_response.content)
```

## Output:

Apple is down modestly today. The current price is \$247.99, a decline of about 0.39% over the past 24 hours. Shares fell to an intraday low of \$246.55 (the lowest since January 2026) and are roughly 1.6% above that low and about 0.5% below the session high (shares noted at \$249.84). Trading volume is 88.33M.

## Wikipedia Retriever

Wikipedia is a huge, publicly available online encyclopedia with information on almost anything in the world. Since LLMs are pretrained on the public internet, they already have knowledge of Wikipedia data. However, because an LLM’s knowledge is limited to a cut-off date, it might not reflect up-to-date information on Wikipedia.

The Wikipedia Retriever is useful for searching and retrieving matching Wikipedia documents from an input query. This can be sent to the LLM as additional context to provide it with the latest information from Wikipedia.

**Caution** The Wikipedia Retriever was originally part of the langchain-community package, which was recently deprecated in May 2026. T moved to the langchain\_classic package as legacy. H to use it in production anymore.

## Prerequisites

To work with the Wikipedia Retriever, you should have the Wikipedia package of Python installed:

pip install wikipedia

## Example of the Wikipedia Retriever

In this example, we first import the WikipediaRetriever module from the langchain classic.retrievers package. Then we initialize an instance of WikipediaRetriever by passing top\_k\_results=2 to limit the number of documents retrieved. By default, it fetches three documents, but since they can be quite long, we restrict it to two.

Finally, we invoke the retriever with an input query and print the output, which has been truncated for brevity:

from langchain\_classic.retrievers import WikipediaRetriever

\## Initialize Wikipedia Retriever

retriever = WikipediaRetriever(top\_k\_results=2)

\## Invoke Retriever

retriever.invoke("What is the population of France?")

## Output:

[Document(metadata={'title': 'Demographics of France', 'summary': 'The demography of France is monitored by the Institut national d\'études démographiques (INED) and the Institut national de la statistique et des études économiques (INSEE). As of 1 January 2025, 66,352,000 people lived in Metropolitan France, while 2,254,000 lived in overseas France, for a total of 68,606,000 inhabitants in the French Republic. In January 2022,...

**Note** Wikipedia R RA implemented for the previous two R again, but you can try it yourself.

## Retrieval Strategy–Based Retrievers

In this section, we will understand various types of retrieval strategy–based Retrievers along with examples.

## MultiQuery Retriever

When querying a RAG application, users can construct their input question in a vague manner. Remember, they are end users and are not bound to write an optimized query that can internally help the retriever to fetch accurate context from the source. To address this situation, we can use LangChain’s MultiQuery Retriever.

The MultiQuery Retriever generates multiple versions of the user’s original query from different perspectives and uses them individually to fetch documents from the main source retriever. The idea is that when the source is queried for the same information from a different perspective, the probability of retrieving accurate context increases significantly.

**Caution** As of LangChain v1.0, the MultiQuery Retriever has been marked legacy and moved to the langchain-classic package. You should avoid using this feature in production.

Just to be clear, the MultiQuery Retriever is not standalone but consists of the following two components:

**LLM**: It takes a user query and generates multiple versions of it.

**Base Source Retriever**: It fetches matching documents from a source (e.g., Vector Store, Wikipedia, Tavily Search, etc.) for each of the multiple queries.

Figure 9-2 shows how LangChain’s MultiQuery Retriever enhances the overall RAG pipeline. Here, the user’s query is sent to the MultiQuery Retriever, which internally first generates three more versions of the query. Then, for each query, the base source Retriever fetches a set of matching documents. Subsequently, it removes the duplicate documents and returns the final set of unique documents. These documents are then appended with the user’s original query as context and sent to the LLM.

![](images/page_357_image_1.jpg)

Figure 9-2. MultiQuery Retriever in RAG

Let us understand this with an example.

## Example of the MultiQuery Retriever

In this example, we first import the MultiQueryRetriever module from the langchain classic.retrievers.multi\_query package. To initialize MultiQueryRetriever, we use an OpenAI Chat Model and the Tavily Search Retriever. The OpenAI model is used for internally generating multiple versions of the input query. On the other hand, the Tavily Search Retriever serves as the base source retriever for fetching documents.

By design, MultiQueryRetriever acts like a black box and does not reveal the multiple variations of the input query it uses internally to retrieve the documents. But in this example, we have enabled logging for langchain\_classic.retrievers.multi\_query to observe variations of the query generated.

With this setup in place, we invoke MultiQueryRetriever with an input query. In the output, we can see a log that shows the three additional versions of the input query generated by MultiQueryRetriever. Below it, the final uniquely retrieved documents are printed:

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

from langchain\_classic.retrievers import MultiQueryRetriever

from langchain\_classic.retrievers import TavilySearchAPIRetriever

import logging

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

$$
{ \sf o s \: . e n v i r o n [ \: \verb ^ { m } O P E N A I \_ A P I \_ K E Y \: ] \: = \: \sf o s \: . g e t e n v ( \: \verb ^ { i } O P E N A I \_ A P I \_ K E Y \: ) \: }
$$

```txt
Chapter 9 R
os.environ['TAVILY_API_KEY'] = os.getenv("TAVILY_API_KEY")
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Initialize Tavily Search Retriever
retriever=TavilySearchAPIRetriever(k=2)
### Initialize MultiQuery Retriever
multi_query_retriever = MultiQueryRetriever.from_llm(retriever=retriever,
llm=llm)
### Enable Logging
logging.basicConfig()
logging.getLogger("langchain_classic.retrievers.multi_query").
setLevel(logging.INFO)
### Invoke MultiQuery Retriever
docs = multi_query_retriever.invoke("Is this the right time to purchase
Apple stocks?")
### Print Retrieved Documents
for i, doc in enumerate(docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
INFO:langchain_classic.retrievers.multi_query:Generated queries: ['1.
Should I consider investing in Apple stocks at this moment?
a good opportunity to buy shares of Apple?
market conditions for purchasing Apple stock?']
Document 1
Content: # Down 19%, Should You Buy the Dip on Apple Stock? It hasn't
been a good year for investors in **Apple** (NASDAQ: AAPL). Apple stock's
disappointing showing this year doesn't take away from the fact that it's
up 564% in the past decade. Until the P/E gets closer to 25, investors
shouldn't buy Apple shares. Before you buy stock in Apple, consider this:
```

The \*Motley Fool Stock Advisor\* analyst team just identified what they believe are the \*\*10 best stocks\*\* for investors to buy now... and Apple wasn't one of them.

## Document 2

Content: The \*\*Apple\*\* stock price increased \*\*0.95%\*\* on the final trading day (Tuesday, 26th Aug 2025), rising from \*\*\$227.16\*\* to \*\*\$229.31\*\*. The \*\*Apple\*\* stock holds buy signals from both short and long-term Moving Averages giving a positive forecast for the stock. Should I buy or sell Apple Stock? Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term.

## Document 3

Content: Apple finds support from accumulated volume at \$245.50 and this level may hold a buying opportunity as an upwards reaction can be expected when the support is

Document 4

Content: ... opportunity → https://youtu.be/Fgxi9gcTqo8 ... Should You BUY APPLE Stock Now? #appleai #

## Document 5

Content: The current Apple stock price \$undefined is 100.00% below its 52-week high ... Such information is time sensitive and subject to change based on market conditions

## Document 6

Content: However, Apple stock has lost a bit of its luster this year, with tariff fears and a federal antitrust lawsuit weighing on investor sentiment.

```txt
Chapter 9 R
```

## Use of the MultiQuery Retriever in RAG

In the example below, we initialize the MultiQuery Retriever using the Tavily Search Retriever and an OpenAI LLM. The rest of the implementation is similar to that of other retrievers we discussed earlier:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.retrievers import TavilySearchAPIRetriever
from langchain_classic.retrievers import MultiQueryRetriever
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
os.environ['TAVILY_API_KEY'] = os.getenv("TAVILY_API_KEY")
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Create Prompt Template
prompt = ChatPromptTemplate.from_template(
"""Answer following question using only below context:
Context: {context}
Question: {question}"""
)
### Function To Concatenate Documents
def format_docs(docs):
return "\n\n".join(doc.page_content for doc in docs)
### Input question
question = "How are Apple stocks performing today?"
### Initialize MultiQuery Retriever
multi_query_retriever = MultiQueryRetriever.from_llm(
```

```python
retriever=TavilySearchAPIRetriever(k=3), 11m=11m
)
### Invoke MultiQuery Retriever
retrieved_docs = multi_query_retriever.invoke(question)
### Format documents into context string
context = format_docs(retrieved_docs)
### Create prompt input
prompt_input = {
"context": context,
"question": question
}
### Format prompt
formatted_prompt = prompt.invoke(prompt_input)
### Invoke LLM with formatted prompt
llm_response = llm.invoke(formatted_prompt)
### Print result
print(llm_response.content)
```

## Output:

Mixed but mostly flat-to-slightly down. The context shows a current price of \$247.99 (down −0.39% over the past 24 hours), while an intraday snapshot lists shares at \$249.80 (about +1.5% above the intraday low and −0.5% below the session high) with volume \~88.33M. sales in China (up 23%) provide a positive backdrop.

## Contextual Compression Retriever

The documents fetched from the source Retrievers for a given query can be quite long, such that the relevant information might be hidden somewhere in between. Also, not all documents returned by a Retriever might contain the relevant information related to the user’s query. Both scenarios have been illustrated in Figure 9-3.

![](images/page_362_image_1.jpg)

Figure 9-3. Scenarios of irrelevant information in retrieval results

Effectively, in both cases, the context that is sent to the LLM in the RAG application contains information that is not relevant to the user’s query. This can decrease the quality of the final output from the LLM.

To address this situation, LangChain offers a retriever called ContextualCompressionRetriever, which optimizes the documents fetched by the source retriever by retaining only relevant information and discarding irrelevant content.

**Caution** As of LangChain v1.0, the Contextual Compression Retriever has been marked legacy and moved to the langchain-classic package. You should avoid using this feature in production.

ContextualCompressionRetriever consists of two components:

**Base Source Retriever**: It fetches matching documents from a source (e.g., Vector Store, Wikipedia, Tavily Search, etc.) based on the user query.

**Compressor**: It compresses the document fetched by the source retriever. LangChain offers the following four types of compressors that implement different strategies to compress the document to only the relevant context:

**LLMChainExtractor**: It uses an LLM to review each document and extract only the relevant information through summarization. If no relevant information is found, it drops the document.

**LLMChainFilter**: It uses an LLM to retain only documents that contain relevant information and to filter out those without any relevant content. It should be noted that it returns the relevant documents without any summarization or transformation.

**LLMListwiseRerank**:It uses an LLM to rerank documents by relevance and return only the top N documents.

**EmbeddingsFilter**: It uses an Embedding Model to retain only documents that meet a specified similarity threshold and discard the rest.

Figure 9-4 illustrates the operation of the Contextual Compression Retriever in a RAG setup.

![](images/page_363_image_5.jpg)

Figure 9-4. Contextual Compression Retriever in RAG

We will cover each of the four compressors individually, using examples. However, before that, let us set up a vector store with sample data that will be used throughout the examples.

## Vector Store Retriever Setup For Examples

Here, we create a Chroma vector DB with three sample excerpts about Apple stock news. Note that it is an in-memory setup without persistence. Next, the vector store is converted to a Retriever object with k=3. This will serve as the base source Retriever in the subsequent examples.

**Note** Here, k=3 has been kept purposely to force the Retriever to fetch all three documents irrespective of the query. T the Retriever returns irrelevant documents

At the end of this code setup, we invoke the Retriever with a sample query, which returns all three documents:

```python
import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### List of LangChain Documents
documents = [
Document(
page_content="""Top Analyst Stocks Top Smart Score Stocks Dividend
CenterBest Dividend Stocks Top Insiders Stocks Top Stocks Compare
stocks Stock Screener Penny Stock Screener Top Analyst Stocks AI
Analyst Top Stocks Top Insiders Stocks Compare Stocks Trending Stocks
Dividend Stocks Dividend Calculator Best Dividend Stocks Best High
Yield Dividend Stocks Dividend Stock Comparison Dividend Calculator
STOCKS The pressures on Apple's stock price this year have come from a
litany of sources, ranging from worries over tariffs that could inflate
iPhone manufacturing costs to frustration with the company's slow
progress in AI.
over next 1 month after launch of Iphone 17.""",
),
Document(
page_content="""The **Apple** stock price increased **0.95%** on the
final trading day (Tuesday, 26th Aug 2025), rising from **$227.16**
to **$229.31**. The **Apple** stock holds buy signals from both short
```

```python
and long-term Moving Averages giving a positive forecast for the
stock. Several short-term signals, along with a general good trend,
are positive and we conclude that the current level may hold a buying
opportunity as there is a fair chance for **Apple** stock to perform
well in the short-term. Should I buy or sell Apple Stock? Several
short-term signals, along with a general good trend, are positive
and we conclude that the current level may hold a buying opportunity
as there is a fair chance for **Apple** stock to perform well in the
short-term.""",
),
Document(
page_content="""Recent price changes and earnings estimate revisions
indicate this would be a good stock for momentum investors with a
Momentum Score of A.""",
]
### Create Chroma Vector Store
vectorstore = Chroma.from_documents(
documents=documents,
embedding=OpenAIEmbeddings()
)
### Convert vector store into retriever
retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
### Invoke Retriever
docs=retriever.invoke("How much Apple stocks increased?")
### Print document chunks one by one
for i, doc in enumerate(docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
```

## Chapter 9 R

## Document 1

Content: The \*\*Apple\*\* stock price increased \*\*0.95%\*\* on the final trading day (Tuesday, 26th Aug 2025), rising from \*\*\$227.16\*\* to \*\*\$229.31\*\*. The \*\*Apple\*\* stock holds buy signals from both short and long-term Moving Averages giving a positive forecast for the stock. Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term. Should I buy or sell Apple Stock? Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term.

## Document 2

Content: Top Analyst Stocks Top Smart Score Stocks Dividend CenterBest Dividend Stocks Top Insiders Stocks Top Stocks Compare stocks Stock Screener Penny Stock Screener Top Analyst Stocks AI Analyst Top Stocks Top Insiders Stocks Compare Stocks Trending Stocks Dividend Stocks Dividend Calculator Best Dividend Stocks Best High Yield Dividend Stocks Dividend Stock Comparison Dividend Calculator STOCKS The pressures on Apple's stock price this year have come from a litany of sources, ranging from worries over tariffs that could inflate iPhone manufacturing costs to frustration with the company's slow progress in AI. 1-3% over next 1 month after launch of Iphone 17.

## Document 3

Content: Recent price changes and earnings estimate revisions indicate this would be a good stock for momentum investors with a Momentum Score of A.

## Example of LLMChainExtractor

In this example, we import the ContextualCompressionRetriever module from the langchain\_classic.retrievers package and LLMChainExtractor from the langchain classic.retrievers.document\_compressors package.

Next, we create an OpenAI LLM and use it to initialize LLMChainExtractor. Then we use this LLMChainExtractor and the Vector Store Retriever (we set up earlier) to initialize ContextualCompressionRetriever.

Finally, we invoke ContextualCompressionRetriever with a query and print the output. In the output, you can observe that it has extracted only the relevant portion from the two documents and skipped the third document, as it did not contain a relevant answer for the query:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import
LLMChainExtractor
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Initialize LLM Chain Extractor with LLM
compressor = LLMChainExtractor.from_llm(llm)
### Initialize Contextual Compression Retriever
compression_retriever = ContextualCompressionRetriever(
base_compressor=compressor, base_retriever=retriever
)
### Invoke Contextual Compression Retriever
compressed_docs = compression_retriever.invoke("How much Apple stocks
increased?")
### Print retrieved documents one by one
for i, doc in enumerate(compressed_docs):
print(f"Document {i+1}")
```

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import
LLMChainFilter
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Initialize LLM Chain Filter with LLM
356
```

```txt
print(f"Content: {doc.page_content}")
print("---")
Output:
Document 1
Content: The **Apple** stock price increased **0.95%** on the final trading
day (Tuesday, 26th Aug 2025), rising from **$227.16** to **$229.31**.
Document 2
Content: Overall we can expect increase of 1-3% over next 1 month after
launch of Iphone 17.
```

```txt
Chapter 9 R
```

## Example of LLMChainFilter

In this example, we first import LLMChainFilter from langchain\_classic.retrievers. document\_compressors and then initialize it with an OpenAI LLM.

Next, we use this LLMChainFilter and the Vector Store Retriever (we set up earlier) to initialize ContextualCompressionRetriever. Again, we invoke ContextualCompressionRetriever with the same query and print the output. This time, the output shows that it has filtered out the irrelevant third document. However, it returned the other two documents as they are, just as we expected:

```python
compressor = LLMChainFilter.from_llm(llm)
### Initialize Contextual Compression Retriever
compression_retriever = ContextualCompressionRetriever(
base_compressor=compressor, base_retriever=retriever
)
### Invoke Contextual Compression Retriever
compressed_docs = compression_retriever.invoke(
"How much Apple stocks increased?"
)
### Print retrieved documents one by one
for i, doc in enumerate(compressed_docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
```

## Output:

## Document 1

Content: The \*\*Apple\*\* stock price increased \*\*0.95%\*\* on the final trading day (Tuesday, 26th Aug 2025), rising from \*\*\$227.16\*\* to \*\*\$229.31\*\*. The \*\*Apple\*\* stock holds buy signals from both short and long-term Moving Averages giving a positive forecast for the stock. Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term. Should I buy or sell Apple Stock? Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term. Document 2 Content: Top Analyst Stocks Top Smart Score Stocks Dividend CenterBest Dividend Stocks Top Insiders Stocks Top Stocks Compare stocks Stock Screener Penny Stock Screener Top Analyst Stocks AI Analyst Top Stocks Top

## Chapter 9 R

Insiders Stocks Compare Stocks Trending Stocks Dividend Stocks Dividend Calculator Best Dividend Stocks Best High Yield Dividend Stocks Dividend Stock Comparison Dividend Calculator STOCKS The pressures on Apple's stock price this year have come from a litany of sources, ranging from worries over tariffs that could inflate iPhone manufacturing costs to frustration with the company's slow progress in AI. 1-3% over next 1 month after launch of Iphone 17.

## Example of LLMListwiseRerank

In this example, we first import LLMListwiseRerank from langchain\_classic.retrievers. document\_compressors and then initialize it with an OpenAI LLM. Next, we initialize LLMListwiseRerank with parameter top\_n=2, which ensures only the top two documents are returned.

Then we use this LLMListwiseRerank and the Vector Store Retriever (we set up earlier) to initialize ContextualCompressionRetriever. Finally, we invoke ContextualCompressionRetriever with the same query. This time, it reranks the document by relevance and returns the top two documents in the output:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import
LLMListwiseRerank
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Creating OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.getenv('OPENAI_API_KEY'))
### Initialize LLM Listwise Rerank with LLM
compressor = LLMListwiseRerank.from_llm(llm, top_n=2)
### Initialize Contextual Compression Retriever
```

```python
Chapter 9 R
compression_retriever = ContextualCompressionRetriever(
base compressor=compressor, base retriever=retriever
)
### Invoke Contextual Compression Retriever
compressed_docs = compression_retriever.invoke("How much Apple stocks
increased?")
### Print retrieved documents one by one
for i, doc in enumerate(compressed_docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
```

## Output:

## Document 1

Content: The \*\*Apple\*\* stock price increased \*\*0.95%\*\* on the final trading day (Tuesday, 26th Aug 2025), rising from \*\*\$227.16\*\* to \*\*\$229.31\*\*. The \*\*Apple\*\* stock holds buy signals from both short and long-term Moving Averages giving a positive forecast for the stock. Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term. Should I buy or sell Apple Stock? Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term.

## Document 2

Content: Top Analyst Stocks Top Smart Score Stocks Dividend CenterBest Dividend Stocks Top Insiders Stocks Top Stocks Compare stocks Stock Screener Penny Stock Screener Top Analyst Stocks AI Analyst Top Stocks Top Insiders Stocks Compare Stocks Trending Stocks Dividend Stocks Dividend Calculator Best Dividend Stocks Best High Yield Dividend Stocks Dividend Stock Comparison Dividend Calculator STOCKS The pressures on Apple's stock price this year have come from a litany of sources, ranging from worries

over tariffs that could inflate iPhone manufacturing costs to frustration with the company's slow progress in AI. 1-3% over next 1 month after launch of Iphone 17.

## Example of EmbeddingsFilter

EmbeddingsFilter requires an embedding model rather than an LLM, as we saw with the other three compressors earlier. Hence, we use an OpenAI embedding model to initialize EmbeddingsFilter along with two other parameters, similarity\_threshold=0.85 and k=2. These two parameters ensure that only the top two documents are retrieved, with a similarity threshold of 0.85 or higher.

Then we initialize ContextualCompressionRetriever with this EmbeddingsFilter and the Vector Store Retriever (we set up earlier). Finally, we invoke ContextualCompressionRetriever with the same query again. This time, only one document is returned as output that has satisfied the similarity threshold criteria, while the other two documents are discarded:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_classic.retrievers import ContextualCompressionRetriever
from langchain_classic.retrievers.document_compressors import
EmbeddingsFilter
```

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Initializing OpenAI Embedding

```txt
### Initialize Embedding Filter
embeddings_filter = EmbeddingsFilter(embeddings=embeddings, similarity_
threshold=0.85, k=2)
```

```txt
### Initialize Contextual Compression Retriever
```

```python
Chapter 9 R
compression_retriever = ContextualCompressionRetriever(
base compressor=embeddings filter, base retriever=retriever
)
### Invoke Contextual Compression Retriever
compressed_docs = compression_retriever.invoke("How much Apple stocks
increased?")
### Print retrieved documents one by one
for i, doc in enumerate(compressed_docs):
print(f"Document{i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
```

## Document 1

Content: The \*\*Apple\*\* stock price increased \*\*0.95%\*\* on the final trading day (Tuesday, 26th Aug 2025), rising from \*\*\$227.16\*\* to \*\*\$229.31\*\*. The \*\*Apple\*\* stock holds buy signals from both short and long-term Moving Averages giving a positive forecast for the stock. Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term. Should I buy or sell Apple Stock? Several short-term signals, along with a general good trend, are positive and we conclude that the current level may hold a buying opportunity as there is a fair chance for \*\*Apple\*\* stock to perform well in the short-term.

**Note** The Contextual Compression Retriever can be used in a RAG pipeline similar to the MultiQuery R S same, we are not going to repeat it here or for any of the subsequent R that we will see in the remainder of this chapter.

## Parent Document Retriever

There can be scenarios where, although you store small chunks of documents in a vector store, you prefer to send the parent document of the chunk to the LLM as context. The purpose of storing a small document chunk is just to improve the precision and recall of retrieval for a given question, whereas the parent document serves as the main context for the LLM. To implement this scenario, LangChain provides a retriever called ParentDocumentRetriever.

## Caution A Parent Document R legacy and moved to the langchain-classic package. You should avoid using this feature in production.

To set up ParentDocumentRetriever, we require two types of stores:

**Document Store:** This is the file document store in which the original documents are stored directly.

**Vector Store:** This is the standard vector database setup, in which documents are saved after chunking and embedding.

This is illustrated in Figure 9-5.

LangChain Parent Document Retriever

![](images/page_374_image_9.jpg)

Figure 9-5. Setup of the Parent Document Retriever

Internally, ParentDocumentRetriever maintains a mapping between chunks saved in the Vector Store and their parent documents in the Document Store.

When a user’s query is sent to ParentDocumentRetriever, it first retrieves relevant document chunks from the Vector Store, then fetches the parent documents of these chunks from the Document Store, and returns them as output. In the RAG application, the parent documents are appended to the user’s query as context and sent to the LLM, as shown in Figure 9-6.

![](images/page_375_image_1.jpg)

Figure 9-6. Parent Document Retriever in RAG

Let us understand this better with an example in the next section.

## Example of ParentDocumentRetriever

In the example below, we use LangChain’s key–value Document Store and Chroma vector store to create ParentDocumentRetriever.

## Setup of ParentDocumentRetriever

For setting up the Document Store, we import LocalFileStore from the langchain\_classic. storage package and create\_kv\_docstore from the langchain\_classic.storage.\_lc\_store package.

Then we initialize LocalFileStore with a path where the document files will be stored and use it further to initialize the key–value Document Store with the help of create\_kv\_ docstore.

Next, we initialize the Chroma Vector Store by using OpenAI embeddings and passing the persist directory path. We also initialize RecursiveCharacterTextSplitter with chunk\_size as 100 and chunk\_overlap as 50. This will be used as a child splitter in ParentDocumentRetriever for chunking documents before they are saved in the Vector Store.

With all these individual initializations, we finally create ParentDocumentRetriever and add a list of two sample documents that we had created at the top of the code. When you run this code, two folders with the names “document\_store” and “vector\_store” will be created with data:

## Chapter 9 R

import os

from dotenv import load\_dotenv

from langchain\_classic.retrievers import ParentDocumentRetriever

from langchain\_core.documents import Document

from langchain\_chroma import Chroma

from langchain\_openai import OpenAIEmbeddings

from langchain\_text\_splitters import RecursiveCharacterTextSplitter

from langchain\_classic.storage import LocalFileStore

from langchain\_classic.storage.\_lc\_store import create\_kv\_docstore

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

os.environ["OPENAI\_API\_KEY"] = os.getenv('OPENAI\_API\_KEY')

\## List of LangChain Documents

```txt
docs = [
```

Document(

page\_content="""A black hole is a region in space where gravity is so strong that nothing, not even light, can escape from it. Black holes form when very massive stars collapse at the end of their life cycles. They have an invisible boundary called the event horizon, beyond which anything that crosses is trapped forever. Although black holes cannot be seen directly, scientists detect them by observing their effects on nearby stars and gas. They are among the most mysterious objects in the universe, challenging our understanding of space, time, and physics."""),

Document(

page\_content="""Global warming refers to the long-term rise in Earth's average temperature due to the buildup of greenhouse gases in the atmosphere. Human activities such as burning coal, oil, and gas, along with deforestation, release large amounts of carbon dioxide and other heat-trapping gases. This causes the planet to heat up beyond natural levels, leading to melting glaciers, rising sea levels, more frequent heatwaves, and changes in rainfall patterns. If left unchecked, global warming threatens ecosystems, human health, and the balance of life on Earth."""

```python
CHAPTER 9 RETRIEVERS
]
### Initialize LocalFileStore with
file_store = LocalFileStore("./document_store")
### Initialize Key Value Doc Store
parent_doc_store = create_kv_docstore(file_store)
### Initialize Chroma Store
vectorstore = Chroma(embedding_function=OpenAIEmbeddings(), persist_
directory="./vector_store")
### Initialize a RecursiveCharacterTextSplitter for Child Splitter
child_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_
overlap = 50)
### Initialize Parent Document Retriever
parent_retriever = ParentDocumentRetriever(
vectorstore=vectorstore,
docstore=parent_doc_store,
child splitter=child splitter
)
### Add Documents to Parent Document Retriever
parent_retriever.add_documents(docs, ids=None)
Query the Vector Store
Now, with this setup in place, let us first query the vector store directly using the snippet
below. In the output, we can see that document chunks have been retrieved:
### Perform Similarity Search on Base Vector Store
chunks = vectorstore.similarity_search("What is impact of global warming?")
### Print retrieved chunks one by one
for i, doc in enumerate(chunks):
print(f"Chunk {i+1}")
print(f"Content: {doc.page_content}")
print("---")
365
```

```txt
Chapter 9 R
```

```txt
Output:
Chunk 1
Content: global warming threatens ecosystems, human health, and the balance
of life on Earth.
Chunk 2
Content: and changes in rainfall patterns. If left unchecked, global
warming threatens ecosystems, human
Chunk 3
Content: to heat up beyond natural levels, leading to melting glaciers,
rising sea levels, more frequent
Chunk 4
Content: and other heat-trapping gases. This causes the planet to heat up
beyond natural levels, leading to
```

## Invoke ParentDocumentRetriever

Let us now invoke ParentDocumentRetriever with the same query by using the snippet below. This time, we can see that the main parent document has been returned by ParentDocumentRetriever, which is the expected behavior:

```python
### Invoke Parent Document Retriever
parent_docs = parent_retriever.invoke("What is impact of global warming?")
### Print retrieved documents one by one
for i, doc in enumerate(parent_docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
Document 1
Content: Global warming refers to the long-term rise in Earth's average
temperature due to the buildup of greenhouse gases in the atmosphere. Human
```

activities such as burning coal, oil, and gas, along with deforestation, release large amounts of carbon dioxide and other heat-trapping gases. This causes the planet to heat up beyond natural levels, leading to melting glaciers, rising sea levels, more frequent heatwaves, and changes in rainfall patterns. If left unchecked, global warming threatens ecosystems, human health, and the balance of life on Earth.

## Using the Parent Splitter

There may be situations where the original documents are too large to retrieve and send to the LLM as context. So a workaround can be to split documents into larger chunks before saving them in the Document Store.

ParentDocumentRetriever allows you to implement this with the help of the parent splitter, as illustrated in Figure 9-7. Here, large chunks are first stored in the Document Store and then split into smaller chunks before being stored in the Vector Store.

![](images/page_379_image_5.jpg)

Figure 9-7. Use of the parent splitter in the Parent Document Retriever

ParentDocumentRetriever maintains the parent–child relationship between large and small chunks. Hence, it returns the larger chunk from the Document Store, which is related to the smaller chunk retrieved from the Vector Store based on the user query.

## Setup of ParentDocumentRetriever with the Parent Splitter

Here, the setup is similar to the previous one; however, we have created a parent\_splitter by using RecursiveCharacterTextSplitter. Notice that the chunk\_size=200 used for parent\_splitter is larger than the chunk\_size of 100 used by child\_splitter. This parent\_ splitter is used to initialize ParentDocumentRetriever along with other components, and the same two documents are added just like before.

**Note** P S Vector S previous example and restart the Jupyter Notebook kernel. T any conflict between the previous and the following example.

```python
import os
from dotenv import load_dotenv
from langchain_classic.retrievers import ParentDocumentRetriever
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_classic.storage import LocalFileStore
from langchain_classic.storage._lc_store import create_kv_docstore
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### List of LangChain Documents
docs = [
Document(
page_content="""A black hole is a region in space where gravity is so
strong that nothing, not even light, can escape from it. Black holes
form when very massive stars collapse at the end of their life cycles.
They have an invisible boundary called the event horizon, beyond which
anything that crosses is trapped forever. Although black holes cannot
be seen directly, scientists detect them by observing their effects on
nearby stars and gas. They are among the most mysterious objects in the
universe, challenging our understanding of space, time, and physics.
I I "
),
Document(
page_content="""Global warming refers to the long-term rise in
Earth's average temperature due to the buildup of greenhouse gases
in the atmosphere. Human activities such as burning coal, oil, and
```

gas, along with deforestation, release large amounts of carbon dioxide and other heat-trapping gases. This causes the planet to heat up beyond natural levels, leading to melting glaciers, rising sea levels, more frequent heatwaves, and changes in rainfall patterns. If left unchecked, global warming threatens ecosystems, human health, and the balance of life on Earth. I " I

```txt
)
]
### Initialize LocalFileStore with
file_store = LocalFileStore("./document_store")
### Initialize Key Value Doc Store
parent_doc_store = create_kv_docstore(file_store)
### Initialize Chroma Store
vectorstore = Chroma(embedding_function=OpenAIEmbeddings(), persist_
directory="./vector_store")
### Initialize a RecursiveCharacterTextSplitter for Parent Splitter
parent_splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_
overlap = 50)
### Initialize a RecursiveCharacterTextSplitter for Child Splitter
child_splitter = RecursiveCharacterTextSplitter(chunk_size=100, chunk_
overlap = 50)
### Initialize Parent Document Retriever
parent_retriever = ParentDocumentRetriever(
vectorstore=vectorstore,
docstore=parent_doc_store,
child_splitter=child_splitter,
parent splitter=parent splitter
### Add Documents to Parent Document Retriever
parent_retriever.add_documents(docs, ids=None)
```

## Invoke ParentDocumentRetriever

Let us now invoke this ParentDocumentRetriever with the same query. This time, the output shows that, instead of the original parent document, the corresponding larger chunk has been returned:

```txt
### Invoke Parent Document Retriever
parent_docs = parent_retriever.invoke("What is impact of global warming?")
```

```python
for i, doc in enumerate(parent_docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
```

## Output:

## Document 1

Content: planet to heat up beyond natural levels, leading to melting glaciers, rising sea levels, more frequent heatwaves, and changes in rainfall patterns. If left unchecked, global warming threatens

## Document 2

Content: Global warming refers to the long-term rise in Earth's average temperature due to the buildup of greenhouse gases in the atmosphere. Human activities such as burning coal, oil, and gas, along with

## BM25 Search Retriever

BM25 is an information retrieval algorithm used for searching and retrieving relevant documents from a corpus based on an input query. It is a classic algorithm, widely used in search applications before embedding models and vector search came onto the scene. It remains popular today for its simple yet effective use in traditional NLP.

**Note** Detailed explanation of how the BM25 algorithm works is out of scope for this book. You can refer to various online resources if you are curious to understand the algorithm.

LangChain has a retriever called BM25Retriever, which uses the BM25 algorithm to fetch documents. Let us see an example of BM25Retriever.

**Caution** The BM25 Retriever was originally part of the langchain-community package, which was recently deprecated in May 2026. T moved to the langchain\_classic package as legacy. H to use it in production anymore.

## Prerequisites

To use BM25Retriever, we have to first install the rank\_bm25 package of Python:

pip install rank\_bm25

## Example of BM25Retriever

In this example, we first import the BM25Retriever module from the langchain\_ classic.retrievers package. Then we create a list of documents and use it to initialize BM25Retriever, along with another parameter k=2, to ensure only the top two documents are returned.

Finally, BM25Retriever is invoked with a query, and the retrieved documents are printed in the output:

```python
from langchain_core.documents import Document
from langchain_classic.retrievers import BM25Retriever
```

```txt
### List of LangChain Documents
documents = [
Document(
page_content="Mars is often called the Red Planet due to its
reddish appearance.",
),
```

```txt
Chapter 9 R
Document(
page_content="The Hubble Space Telescope has provided stunning
images of distant galaxies.",
),
Document(
page_content="Saturn is famous for its large and bright ring
system.",
),
Document(
page_content="Regular exercise helps improve cardiovascular health
and stamina.",
),
Document(
page_content="A balanced diet rich in fruits and vegetables boosts
the immune system.",
),
Document(
page_content="Sleep is essential for maintaining both physical and
mental well-being.",
）
### Initialize BM25 Retriever
retriever = BM25Retriever.from_documents(documents, k=2)
### Invoke BM25Retriever
docs = retriever.invoke("which planet has ring")
### Print retrieved documents one by one
for i, doc in enumerate(docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
Document 1
Content: Saturn is famous for its large and bright ring system.
```

Document 2

Content: The Hubble Space Telescope has provided stunning images of distant galaxies.

## TF-IDF Retriever

TF-IDF (Term Frequency–Inverse Document Frequency) is another traditional information retrieval algorithm used to fetch documents from a corpus based on an input query. LangChain has a retriever called TFIDFRetriever for doing document search using the TF-IDF algorithm.

**Note** Detailed explanation of how the T I this book. You can refer to various online resources if you are curious to understand the algorithm.

**Caution** T TI R package, which was recently deprecated in May 2026. T moved to the langchain\_classic package as legacy. H to use it in production anymore.

## Prerequisites

To use TFIDFRetriever, we have to first install the scikit-learn package of Python:

pip install scikit-learn

## Example of TFIDFRetriever

In this example, we first import the TFIDFRetriever module from the langchain\_ classic.retrievers package. Next, we create a list of documents and use it to initialize TFIDFRetriever with k=2 to return only two documents.

Then we invoke TFIDFRetriever with the input query and print the matching documents returned:

```python
Chapter 9 R
from langchain_core.documents import Document
from langchain_classic.retrievers import TFIDFRetriever
### List of LangChain Documents
documents = [
Document(
page_content="Mars is often called the Red Planet due to its
reddish appearance.",
),
Document(
page_content="The Hubble Space Telescope has provided stunning
images of distant galaxies.",
),
Document(
page_content="Saturn is famous for its large and bright ring system.",
),
Document(
page_content="Regular exercise helps improve cardiovascular health
and stamina.",
),
Document(
page_content="A balanced diet rich in fruits and vegetables boosts
the immune system.",
),
Document(
page_content="Sleep is essential for maintaining both physical and
mental well-being.",
]
### Initialize TF-IDF Retriever
retriever = TFIDFRetriever.from_documents(documents, k=2)
### Invoke TFIDFRetriever
docs = retriever.invoke("which planet has ring")
```

```txt
### Print retrieved documents one by one
for i, doc in enumerate(docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
Output:
Document 1
Content: Saturn is famous for its large and bright ring system.
Document 2
Content: The Hubble Space Telescope has provided stunning images of distant
galaxies.
```

## Ensemble Retriever

LangChain provides a retriever called EnsembleRetriever, in which you can wrap multiple retrievers of different types, and it internally invokes each retriever individually for a given user query. Then it uses the Reciprocal Rank Fusion algorithm to rerank the resultant documents together from the individual retrievers and return the combined document set.

**Caution** As of LangChain v1.0, the Ensemble Retriever has been marked legacy and moved to the langchain-classic package. You should avoid using this feature in production.

In a RAG setup, the final combined documents would be sent to the LLM as appended context, as illustrated in Figure 9-8.

![](images/page_388_image_1.jpg)

Figure 9-8. Ensemble Retriever in RAG

Since results from multiple retrievers are used in the Ensemble Retriever, the accuracy of the context sent to the LLM increases, compared with using just a single retriever.

**Note** Detailed explanation of how the R R is out of scope for this book. You can refer to various online resources if you are curious to understand the algorithm.

## Example of EnsembleRetriever

In the example below, we create three retrievers with different search types on top of the Chroma Vector store and then use them to create the Ensemble Retriever.

## Setup of EnsembleRetriever

Here, we first import EnsembleRetriever from the langchain\_classic.retrievers package. Then we create a list of documents and use it to create a Chroma Vector Store with OpenAI embeddings.

Next, we create three retrievers using this Chroma store with three different search types as “similarity”, “mmr”, and “similarity\_score\_threshold”. Finally, these three retrievers are used to initialize EnsembleRetriever:

import os

from dotenv import load\_dotenv

```python
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings
from langchain_classic.retrievers import EnsembleRetriever
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### List of LangChain Documents
documents = [
Document(
page_content="Mars is often called the Red Planet due to its
reddish appearance.",
),
Document(
page_content="The Hubble Space Telescope has provided stunning
images of distant galaxies.",
),
Document(
page_content="Saturn is famous for its large and bright ring
system.",
),
Document(
page_content="Regular exercise helps improve cardiovascular health
and stamina.",
),
Document(
page_content="A balanced diet rich in fruits and vegetables boosts
the immune system.",
),
Document(
page_content="Sleep is essential for maintaining both physical and
mental well-being.",
]
```

```txt
Chapter 9 R
### Create Chroma Vector Store
vectorstore = Chroma.from_documents(
documents=documents,
embedding=OpenAIEmbeddings()
)
### Create vector store with search type as "similarity"
retriever_similarity = vectorstore.as_retriever(search_type="similarity",
search_kwargs={"k": 2})
### Create vector store with search type as "mmr"
retriever_mmr = vectorstore.as_retriever(search_type="mmr", search
kwargs={"k": 2})
### Create vector store with search type as "similarity_score_threshold"
retriever_similarity_score = vectorstore.as_retriever(search
type="similarity_score_threshold", search_kwargs={"score_threshold": 0.7})
## Initialize the ensemble retriever
ensemble_retriever = EnsembleRetriever(retrievers=[retriever_similarity,
retriever_mmr, retriever_similarity_score])
Invoke EnsembleRetriever
We can now invoke EnsembleRetriever we created above with a query by using the
snippet below and print the output:
### Invoke EnsembleRetriever
docs = ensemble_retriever.invoke("which planet has ring")
### Print retrieved documents one by one
for i, doc in enumerate(docs):
print(f"Document {i+1}")
print(f"Content: {doc.page_content}")
print("---")
```

## Output:

Document 1

Content: Saturn is famous for its large and bright ring system.

Document 2

Content: Mars is often called the Red Planet due to its reddish appearance.

## Summary

Here are the key takeaways from this chapter:

LangChain offers various kinds of Retrievers that can be broadly classified as source based and retrieval strategy based.

Source-based retrievers are used for fetching information from various sources.

Retrieval strategy–based retrievers are used for applying various techniques to optimize the accuracy of documents fetched from the source.

## PART IV Build Agents with LangGraph

# Fundamentals of LangGraph

## Introduction

In this chapter, we will introduce the LangGraph framework and cover its fundamental concepts.

By the end of this chapter, you will understand

• The motivation behind the LangGraph framework

• Various features offered by LangGraph

Core building blocks of LangGraph, along with examples

• How to use a graph as a node in another graph as a subgraph

## Introduction to LangGraph

In February 2024, the LangGraph framework was released by the LangChain team for creating an orchestrating layer for Agentic systems. In this section, we will give you an introductory overview of the LangGraph framework and set the tone for the remainder of this book.

## Motivation for the LangGraph Framework

To understand why the LangChain team decided to create LangGraph as a completely new and separate framework from LangChain, we first need to understand the shortcomings of the LangChain framework.

## Limitations of LangChain

The initial version of LangChain offered various built-in chains (e.g.,

StuffDocumentsChain, create\_retrieval\_chain), which were predefined sequences of steps for performing a task using its third-party integrations.

The idea of having various ready-to-use chains for different tasks was good for quick prototyping, but it was not scalable for complex use cases. Hence, LangChain introduced the LangChain Expression Language (LCEL), a declarative style for creating custom chains from scratch. The goal was to deprecate these built-in chains (which they eventually did in v0.3) and empower users to create chains as per their requirements.

The thought process behind introducing LCEL was right; however, it also came with certain drawbacks:

LCEL had a steep learning curve, and a large section of users find it unintuitive and complicated.

LCEL did not support cyclic loops in the chain, as illustrated in Figure 10-1. This was a major disadvantage because many real-world workflows require a loop back to an earlier step.

All in all, LCEL did not garner much enthusiasm from the community.

![](images/page_394_image_9.jpg)

Figure 10-1. LCEL limitation

## Why a New Framework: LangGraph?

To address the above shortcoming, the LangChain team decided to develop a completely new framework, LangGraph, focused on building Agentic workflows.

But why a new framework? Why didn’t they enhance the LangChain framework itself?

This is because, from the very beginning, the main goal of the LangChain framework was to provide high-level abstraction layers over various third-party integrations for LLMs, vector DBs, Embedding Models, etc. Therefore, creating a low-level orchestration engine did not align with the fundamental vision of LangChain.

In fact, at that time, in late 2023, they were actively removing unnecessary wrappers, chains, and agents from the LangChain framework to simplify the overall architecture. Hence, it was a wise and self-aware decision to create a sister framework, LangGraph, rather than adding another layer of complexity to LangChain.

## What Is LangGraph

Let us first understand LangGraph with a very basic definition:

LangGraph is a framework for creating workflows for Agentic systems using directed graphs and states, with added features such as streaming, memory, Human-In-The-Loop, fault tolerance, and time travel.

Let us understand different parts of this definition in more detail below.

## Directed Graph

A graph is a data structure consisting of nodes and edges that also supports cyclic loops. A directed graph is a type of graph where the edges have direction, represented by arrows.

Graphs have their origins in the field of Graph Theory in mathematics and computer science. However, despite such a technical background, any real-world workflow or process can be intuitively represented as a graph that any layman can understand.

![](images/page_395_image_10.jpg)

Figure 10-2. Graphical representation of the article publishing process

For example, Figure 10-2 illustrates a typical publishing process in media companies. As you can see, this graphical representation is intuitive and also has a cyclic loop, something which was lacking in LCEL. So I hope now you can see why the graph became the preferred choice for the LangChain team to create a new orchestration framework for agents, leading to LangGraph.

**Note** We will do a deep dive into nodes, edges, and different types of possible flows in L G

## State

State is the second fundamental concept of LangGraph, which represents the global information that can be accessed and modified by the nodes. The state information is stored in a data structure and is passed between the nodes during the execution.

The choice of state variables depends on the use case at hand. For example, Figure 10-3 shows a sample state object for our publishing use case discussed above.

![](images/page_396_image_6.jpg)

Figure 10-3. State object in the article publishing process workflow

**Note** The concept of state in LangGraph will be discussed in detail later in this chapter.

## Other Features

While state and graph together are enough to create a workflow, they are not enough for production-grade Agentic systems. Hence, LangGraph offers the following features to add robustness to your design:

**Streaming**: This feature streams real-time output and internal updates from the graph, allowing you to build an engaging UX for users.

**Memory**: This feature lets you save interactions with agents for future reference as context. It supports both short-term memory and long-term memory.

**Human-In-The-Loop**: It allows you to involve a human during the execution of the graph for approving an intermediate step. This is useful in workflows where agents should seek human approval before executing critical steps—for example, stock buy or sell, making travel bookings, etc.

**Fault Tolerance**: If any node fails during execution, LangGraph lets you resume from the last successful point of execution.

**Time Travel**: This feature lets you replay the graph execution at a specific step, making debugging easier.

## Note These features will be discussed in upcoming chapters of this book.

Figure 10-4 summarizes the features of LangGraph we discussed above, where graph and state sit at the core.

![](images/page_398_image_1.jpg)

Figure 10-4. LangGraph features

## Getting Started with a LangGraph Example

To help you get started with LangGraph, let us see a small example in this section.

**Note** It is all right if you do not understand this example completely. T is just to get you familiarized with L G cover everything in detail later in the chapter.

## Install LangGraph

Before we jump into the example, let us first install the LangGraph package using pip as shown below:

pip install langgraph

## Create a Graph

In this example, we create a bare-minimum, trivial graph with a single node that takes a name as input and returns a greeting:

from langgraph.graph import StateGraph

from IPython.display import Image, display

```txt
### Function for creating greetings with name
def fn_greeting(name:str):
return f"Hello {name}'
### Initialize a StateGraph object for building a graph
graph_builder = StateGraph(str)
### Add a node to the graph
graph_builder.add_node("Greeting_Node", fn_greeting)
### Set entry point of graph execution
graph_builder.set_entry_point("Greeting_Node")
### Compile Graph
graph = graph_builder.compile()
### Visualize the graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

**Output**:

![](images/page_399_image_3.jpg)

Let us understand the code step by step.

## Step 1: Create a Node Function

A LangGraph node must be associated with a Python function that is invoked during node execution. In this example, we create a function fn\_greeting() that takes a string name as input, appends it after “Hello,” and returns the result.

## Step 2: Initialize StateGraph

StateGraph is the main LangGraph class for building the graph; it is imported from the langgraph.graph package. To initialize StateGraph, it requires a state variable type. In this example, we have initialized a StateGraph object using a string (str) type, which means that a string will be used as a state in this graph.

## Step 3: Add a Node

Next, we use the add\_node() method to define a node as “Greeting\_Node” and add it to the graph. This node is mapped to the fn\_greeting() function we created in step 1.

## Step 4: Set an Entry Point

Greeting\_Node is set as the entry point of this graph, which means this is the first node that will be executed. In fact, this is the only node that will be executed, since there are no other nodes in our graph.

## Step 5: Compile the Graph

Finally, we compile StateGraph to check for any structural issues in the constructed graph. After successful compilation, it returns a compiled StateGraph object.

## Step 6: Visualize the Graph

Although not mandatory, it is usually helpful to visualize the generated graph to confirm that you have built it as intended. In the visualization output, we can see that two nodes, START and END, have been added on the top and bottom of our Greeting\_Node, respectively. These are special nodes where START represents input to the graph and END represents output from the graph.

## Invoke the Graph

The compiled StateGraph we obtained in step 5 is actually a type of Runnable. Hence, we can use the invoke() method to execute the graph.

Let us invoke the graph with a name “Ankur”, which is then used as a state variable by StateGraph. Greeting\_Node passes this state to the fn\_greeting() function as a parameter, which appends it after “Hello” and returns “Hello Ankur” as output:

\## Invoke Graph

graph.invoke("Ankur")

**Output**:

'Hello Ankur'

## Core Building Blocks of LangGraph

In the previous section, we gave you a brief introduction to LangGraph. In this section, we will cover the core building blocks of LangGraph in detail.

## StateGraph Class

The StateGraph class lies at the center of creating workflows in LangGraph. It is available in the langraph.graph package of LangGraph.

Conceptually, it contains two key components:

**Directed Graph**: It consists of nodes connected by directed edges to represent an execution workflow.

**Shared State**: It is a variable or custom schema object that can be accessed and modified by any node in the graph during execution.

Figure 10-5 illustrates the concept above for better understanding.

![](images/page_401_image_13.jpg)

Figure 10-5. Components of StateGraph

## Working with StateGraph

Irrespective of any graph design, you will usually follow the steps below at a high level to create and execute graphs:

1. Import the StateGraph module from the langgraph.graph package.

2. Initialize a StateGraph instance with a type of state, which can be either a Python primitive type (e.g., int, string, etc.) or a custom type created by one of the Python dictionaries, TypedDict, Pydantic, or Dataclass.

3. Add nodes and edges to the StateGraph instance as per the required design.

4. Compile the above StateGraph instance, which in turn returns a compiled instance of StateGraph after checking for any issues with graph design.

5. The compiled instance of StateGraph actually implements the Runnable interface. Hence, methods such as invoke(), ainvoke(), and stream() can be used to execute the graph.

Figure 10-6 illustrates the steps we discussed above.

![](images/page_402_image_9.jpg)

Figure 10-6. Working with StateGraph

## Nodes

In LangGraph, a node represents the execution unit of the graph, that is, a Python function.

## Add Node Method

A node can be added to the graph by using the add\_node() method of StateGraph. We have already seen a single-node example with a string-type state variable in the introduction section. Let us see another similar example, but this time we will use an integer--

## Example

In this example, we first create a simple Python function that takes an integer as input and returns its factorial. Next, we initialize StateGraph using an int type and add a node to it using the add\_node() method. In add\_node(), we pass the node name and the function name as input parameters.

Finally, we compile the graph, visualize it, and invoke the graph with an input number. In the output, we can see the graph and the factorial result:

```python
from langgraph.graph import StateGraph
from IPython.display import Image, display
### Define factorial function
def fn_factorial(n: int):
result=1
for i in range(1, n + 1):
result *= i
return result
### Initialize a StateGraph object for integer input/output
graph_builder = StateGraph(int)
### Add a node that performs factorial calculation
graph_builder.add_node("Factorial_Node", fn_factorial)
### Set the entry point of the graph
graph_builder.set_entry_point("Factorial_Node")
### Compile graph
graph = graph_builder.compile()
### Visualize the graph structure
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Chapter 10 Fundamentals of LG

\## Invoke graph output = graph.invoke(4)

\## Print Output print("Factorial result is", output)

**Output**:

![](images/page_404_image_4.jpg)

Factorial result is 24

**Tip** If you don’t specify a node name in the add\_node() method, then it assigns the function name as the node name. H with this function name only in the set\_entry\_point() method.

## START and END Nodes

In the graph visualization of the earlier example, you would have observed that two nodes—START and END—were automatically added to our graph even though we had not specified them. These are special nodes in LangGraph that have the following importance:

**START Node**: This node represents the input to the graph, and the edge originating from this node always goes to the first node to be executed.

**END Node**: This represents the termination of the graph workflow execution.

In the previous example, START and END nodes were added automatically because the graph was simple and we had already specified the entry node using the set\_entry point() method. This helped LangGraph to infer how to implicitly place these special nodes in the graph.

However, we can also import these nodes from the langgraph.graph package and explicitly add to the graph by using the add\_edge() method. This is a recommended approach to keep clarity in workflow design and also for situations where LangGraph cannot infer automatically.

**Note** We will see how to explicitly set the START END section when we learn about the add\_edge() method.

## Example of an LLM Node

In this example, the overall single-node graph design remains the same as in earlier examples. The only difference is that the node now uses a function call\_llm(), which takes a string prompt to invoke the OpenAI LLM and returns the response string:

```python
import os
from dotenv import load_dotenv
from langgraph.graph import StateGraph
from langchain_openai import ChatOpenAI
from IPython.display import Image, display
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define a function that calls LLM
def call_llm(prompt: str):
### Initialize ChatOpenAI LLM
11m = ChatOpenAI(model="gpt-5-mini", temperature=0)
### Invoke LLM with input prompt
response = 11m.invoke(prompt)
```

## Chapter 10 Fundamentals of LG

```python
### Return string content from response
return response.content
### Initialize a StateGraph (input/output type = str)
graph_builder = StateGraph(str)
### Add node for LLM call
graph_builder.add_node("LLM_Node", call_llm)
### Set entry point
graph_builder.set_entry_point("LLM_Node")
### Compile graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke graph
output = graph.invoke("Explain concept of Black Hole in one line.")
### Print output
print(output)
```

**Output**:

![](images/page_406_image_3.jpg)

A black hole is a region in space where the gravitational pull is so strong that nothing, not even light, can escape from it.

## Normal Edges

The normal edges in LangGraph are directed edges that always go from one particular node to another. In Figure 10-7, you can see a normal edge that originates from Node A and goes only to Node B.

![](images/page_407_image_3.jpg)

Figure 10-7. Normal edge in LangGraph

## Add Edge Method

A normal edge between two nodes can be added using the add\_edge() method of StateGraph. Let us see an example to understand how it works.

## Example

In this example, we create two nodes—one for reversing an input string and the other for converting a string to uppercase. We add these nodes to StateGraph using the add node() method, naming them “Reverse\_Node” and “Uppercase\_Node”, respectively.

## Note We have also imported START END actually show how we can explicitly add them in the graph, which we discussed in the last section on nodes.

Next, we add an edge from the START node to “Reverse\_Node” by passing them as first and second parameters, respectively, to the add\_edge() method. Similarly, we then connect “Reverse\_Node” to “Uppercase\_Node” and “Uppercase\_Node” to the END node using the add\_edge() method.

## Chapter 10 Fundamentals of LG

Finally, the graph is compiled, visualized, and invoked with an input string. In the output, we can see that the string has been both reversed and converted to uppercase:

```python
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
### Define Node Functions
def reverse_string(text: str):
"""Node 1: Reverse the input string."""
return text[::-1]
def to_uppercase(text: str):
"""Node 2: Convert text to uppercase."""
return text.upper()
### Initialize StateGraph with state variable as string
graph_builder = StateGraph(str)
### Add Nodes
graph_builder.add_node("Reverse_Node", reverse_string)
graph_builder.add_node("Uppercase_Node", to_uppercase)
### Connect START to Reverse_Node with Edge
graph_builder.add_edge(START, "Reverse_Node")
### Connect Reverse_Node to Uppercase_Node with Edge
graph_builder.add_edge("Reverse_Node", "Uppercase_Node")
### Connect Uppercase_Node to END with Edge
graph_builder.add_edge("Uppercase_Node", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
output = graph.invoke("LangGraph is easy")
### Print Output
print("Final Output:", output)
398
```

**Output**:

![](images/page_409_image_2.jpg)

Final Output: YSAE SI HPARGGNAL

## Conditional Edges

The conditional edges in LangGraph allow you to define paths from a node to multiple nodes such that only one path is traversed depending on a particular condition. In Figure 10-8, we can see two paths leaving Node A: one to Node B and one to Node C. However, the flow from Node A will reach either Node B or Node C only if the corresponding conditions are satisfied.

![](images/page_409_image_6.jpg)

Figure 10-8. Conditional edges in LangGraph

## Add Conditional Edges Method

The conditional edges can be added in StateGraph by using the add\_conditional\_edges() method. The following example will help you understand how it works.

## Example

In this example, we first create three node functions as

**add\_ten**: Takes an integer as input and returns it by adding 10 to it

**multiply\_by\_two**: Takes an integer as input and returns it by multiplying it by 2

**subtract\_five**: Takes an integer as input and returns it by subtracting 5 from it

We also define a routing function, route\_based\_on\_value(), which returns “multiply” if the input is more than 50 or “subtract” if the input is less than or equal to 50.

Next, we initialize StateGraph with an int state type and build the graph as follows:

I. Add the following three nodes—“Add\_Node”, “Multiply\_Node”, and “Subtract\_Node”—to the graph corresponding to the three functions created earlier.

II. Add an edge from START to “Add\_Node” using the add\_ edge() method.

III. Add a conditional edge from “Add\_Node” to “Multiply\_Node” and “Subtract\_Node” using the add\_conditional\_edges() method. Notice the inside of the add\_conditional\_edges() method:

a. The first parameter is “Add\_Node”, signifying the source node from which conditional edges originate.

b. The second parameter is the routing function route\_based\_on\_value(), which returns a routing key.

c. The third parameter is a dictionary that maps keys to the node name to which execution should flow.

IV. Add one edge each from “Multiply\_Node” and “Subtract\_Node” to the END node.

```python
Finally, the graph is compiled:
from langgraph.graph import StateGraph, START, END
### Define Node Functions
def add_ten(number: int) -> int:
"""Node 1: Add 10 to the number."""
result = number + 10
print(f"Add Node: {number} + 10 = {result}")
return result
def multiply_by_two(number: int) -> int:
"""Node 2: Multiply the number by 2."""
result = number * 2
print(f"Multiply_Node: {number} * 2 = {result}")
return result
def subtract_five(number: int) -> int:
"""Node 3: Subtract 5 from the number."""
result = number - 5
print(f"Subtract Node: {number} - 5 = {result}")
return result
### Define Conditional Function
def route_based_on_value(number: int) -> str:
"""Routing function: Choose path based on number value."""
if number > 50:
print(f"Routing: {number} > 50, going to multiply path")
### Return the key, not the node name
else:
print(f"Routing: {number} <= 50, going to subtract path")
### Return the key, not the node name
### Initialize StateGraph with state variable as int
graph_builder = StateGraph(int)
```

```txt
Chapter 10 Fundamentals of LG
### Add Nodes
graph_builder.add_node("Add_Node", add_ten)
graph_builder.add_node("Multiply_Node", multiply_by_two)
graph_builder.add_node("Subtract_Node", subtract_five)
### Connect START to Add_Node with normal edge
graph_builder.add_edge(START, "Add_Node")
### Connect Add_Node with CONDITIONAL EDGE
graph_builder.add_conditional_edges(
### Source node
## Routing function
{
### Map route key to node name
### Map route key to node name
}
)
### Connect both paths to END
graph_builder.add_edge("Multiply_Node", END)
graph_builder.add_edge("Subtract_Node", END)
### Compile Graph
graph = graph_builder.compile()
```

**Note** We are not visualizing the graph through code in the above example. T because it throws an error while rendering the conditional edges when SG is initialized with a primitive state variable. H 10-9 illustrates what this graph looks like. O section, we will be able to visualize conditional\_edges directly through code.

![](images/page_413_image_1.jpg)

Figure 10-9. Visualization of the graph for the above code example

Let us now test our graph with two inputs using the snippet below. The first input follows the Multiply\_Node path, whereas the second input goes through Subtract\_Node, as evident from the output:

```txt
### Test with different inputs
print("\n" + "="*50)
print("Test 1
print("="*50)
output1 = graph.invoke(45)
print(f"Final Output: {output1}\n")
print("="*50)
print("Test 2
print("="*50)
output2 = graph.invoke(20)
print(f"Final Output: {output2}")
```

## Chapter 10 Fundamentals of LG

## Output:

```txt
Test 1
===
Add_Node: 45 + 10 = 55
Routing: 55 > 50, going to multiply path
Multiply_Node: 55 * 2 = 110
Final Output: 110
Test 2
Add_Node: 20 + 10 = 30
Routing: 30 <= 50, going to subtract path
Subtract_Node: 30
Final Output: 25
```

## State

In the earlier section, we discussed that StateGraph consists of a state object. Let us now take a formal look at the concept of the state in detail.

A state in LangGraph consists of two parts:

**Schema**: This is the data structure that holds information accessible or modifiable by all nodes of StateGraph during execution.

**Reducer**: This helps LangGraph to determine how multiple updates to the same state variables should be done by different nodes.

Figure 10-10 illustrates the two components of the LangGraph state.

![](images/page_415_image_1.jpg)

Figure 10-10. Components of state in LangGraph

Let us now understand these concepts in detail, one by one.

## State Schema

Till now, in all the examples, we have used primitive data types like int or str as the state to initialize StateGraph. But typically, you will define a complex state schema with multiple fields by using TypedDict, Pydantic, or Dataclass.

Let us see a couple of examples to better understand it.

## Example of a TypedDict Schema

In this example, we use TypedDict to define a state object named NumberState consisting of three fields—“num”, “num\_type”, and “output”.

Next, we define the following three node functions, which take a state of type NumberState as an input parameter and return the same state as output by applying the following changes:

**check\_even\_odd**: This function checks the num field of the state and assigns “even” or “odd” to the num\_type field of the state.

**handle\_even**: This function assigns a message to the output field of the state indicating that the num is even.

**handle\_odd**: This function assigns a message to the output field of the state indicating that the num is odd.

Then we initialize the StateGraph object with NumberState and add nodes corresponding to the above three functions. Here, Check\_Node is the starting node from which a conditional edge is added, which goes to Even\_Node or Odd\_Node, depending on whether the state[“num\_type”] is “even” or “odd,” respectively.

## Chapter 10 Fundamentals of LG

```python
Finally, the graph is compiled and visualized in the output:
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
### Define TypedDict for graph state
class NumberState(TypedDict):
num: int
num_type: str
output: str
### Node function to check if number is even or odd
def check_even_odd(state: NumberState):
number = state["num"]
### Return state by assigning “even” or “odd” to num_type
state["num type"] = "even" if number % 2 == 0 else "odd"
return state
### Node function for handling even numbers
def handle_even(state: NumberState):
state["output"] = f"{state['num']} is even"
return state
### Node function for handling odd numbers
def handle_odd(state: NumberState):
state["output"] = f"{state['num']} is odd'
return state
### Initialize the StateGraph with TypedDict
graph_builder = StateGraph(NumberState)
### Add nodes
graph_builder.add_node("Check_Node", check_even_odd)
graph_builder.add_node("Even_Node", handle_even)
graph_builder.add_node("Odd_Node", handle_odd)
```

```txt
### Add edge from START to Check_Node
graph_builder.add_edge(START, "Check_Node")
### Conditional edge from Check_Node
graph_builder.add_conditional_edges(
"Check_Node",
lambda state: state["num_type"],
s
"even": "Even_Node",
"odd": "Odd_Node"
}
### Add edge from Even_Node to END
graph_builder.add_edge("Even_Node", END)
### Add edge from Odd_Node to END
graph_builder.add_edge("Odd_Node", END)
### Compile the graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Output:

![](images/page_417_image_3.jpg)

**Note** In this example, we have visualized the conditional edge directly through code, unlike the earlier example, because here we are not using a primitive data type while initializing S G

Let us now test this graph by invoking it with both even and odd inputs using the snippet below. In the output, we can see that the graph has returned the NumberState schema with final values for the respective fields. Observe that we have managed to cover both paths of the conditional edges with the two odd and even scenarios:

```python
### Scenario 1
print("\n" + "="*50)
print("Scenario 1: Even Input")
print("="*50)
print(graph.invoke({"num": 10}))
### Scenario 2
print("\n" + "="*50)
print("Scenario 2: Odd Input")
print("="*50)
print(graph.invoke({"num": 7}))
```

## Output:

```txt
Scenario 1: Even Input
{'num': 10, 'num_type' even', 'output': '10 is even'}
Scenario 2: Odd Input
{'num': 7, 'num_type': 'odd', 'output': '7 is odd'}
```

## Example of a Pydantic Schema

We can also use a Pydantic class instead of TypedDict to define the schema for StateGraph.

**Caution** Although Pydantic supports data validation, in LangGraph, the validation is limited only to input given to the first node of the graph. N performed on updates to the state made by internal nodes or the last node.

```python
In this example, we create the GraphState class using Pydantic BaseModel,
consisting of two fields and constraints:
input: This is of type integer and can accept values only from
1 to 10.
output: This is an optional field of type integer, which can also
accept values from 1 to 10.
This GraphState is used to initialize StateGraph, in which we add a single node that
calculates the square of the input field and assigns it to the output field. The graph is
then compiled and visualized below:
from pydantic import BaseModel, Field, ValidationError
from typing import Optional
from langgraph.graph import StateGraph
from IPython.display import Image, display
### Define Pydantic Model for graph state
class GraphState(BaseModel):
input: int = Field(ge=1, 1e=10)
output: Optional[int] = Field(default=None, ge=1, le=10)
### Node 1 - Calculates square of the input
def calc_square(state: GraphState) -> GraphState:
state.output = state.input * state.input
return state
### Initialize a StateGraph object for integer input/output
graph_builder = StateGraph(GraphState)
### Add a node that performs square calculation
graph_builder.add_node("square", calc_square)
### Set the entry point of the graph
graph_builder.set_entry_point("square")
```

```txt
Chapter 10 Fundamentals of LG
```

```txt
### Compile graph
graph = graph_builder.compile()
### Visualize the graph structure
display(Image(graph.get_graph().draw_mermaid_png()))
```

**Output**:

![](images/page_420_image_3.jpg)

Let us now execute the snippet below to see the behavior of this graph for multiple scenarios.

In the first scenario, the input 3 is less than 10, and we get the expected output without any issues. For the second scenario, the input 15 exceeds 10, which results in an error because we set a constraint in GraphState that the input value should be between 1 and 10.

In the third scenario, we pass the input 8, whose square yields an output greater than 10. Here, you might expect an error because it violates the constraint for the output field in GraphState. However, as we discussed earlier, Pydantic data validation is done only in the first input node of LangGraph. Hence, no error comes in this scenario, and we see a clean output:

```python
### Scenario 1
print("\n" + "="*50)
print("Scenario 1: Input Less Than 10")
print("="*50)
try:
print(graph.invoke({"input": 3}))
except ValidationError as e:
print(f"Error: {e}")
410
```

```txt
Scenario 2: Input More Than 10
```

```txt
{'input': 3, 'output': 9}
```

```python
### Scenario 2
print("\n" + "="*50)
print("Scenario 2: Input More Than 10")
print("="*50)
try:
print(graph.invoke({"input": 15}))
except ValidationError as e:
print(f"Error: {e}")
### Scenario 3
print("\n" + "="*50)
print("Scenario 3: Output More Than 10")
print("="*50)
try:
print(graph.invoke({"input": 8}))
except ValidationError as e:
print(f"Error: {e}")
```

**Output**:

```txt
Error: 1 validation error for GraphState
input
Input should be less than or equal to 10 [type=less_than_equal, input_
value=15, input_type=int]
```

```txt
======
Scenario 3: Output More Than 10
{'input': 8, 'output': 64}
```

**Note** We can similarly also create a state schema by using D showing its example here, but we recommend you try it on your own once.

## Input and Output State Schemas

In the previous example, we initialized StateGraph with a single state object, which was used for input/output and communication between the nodes. However, LangGraph also provides flexibility to define input and output state schemas separately.

This enables you to have fine control over the graph design. Moreover, in the output, only the fields defined in the output schema are present, thus abstracting unnecessary keys from the end user or downstream application.

To implement this, we have to use the following parameters while initializing StateGraph:

**state\_schema**: This is the main state schema and is mandatory. Till now, we have been setting this parameter to initialize StateGraph.

• **input\_schema**: This represents the input schema for the graph.

• **output\_schema**: This represents the output schema for the graph.

Let us understand this with the following example.

## Example

In this example, we define three schemas as follows:

**InputState**: It contains a single field called “input.”

**GlobalState**: It consists of two fields: “character\_count” and “word\_count”.

**OutputState**: It contains a single field called “output.”

These schemas are then respectively used to initialize StateGraph with parameters state\_schema, input\_schema, and output\_schema.

We also define the following two node functions:

**analyze\_text**: It takes InputState as input and returns GlobalState after calculating the character and word counts of the input text.

**output\_msg**: It takes GlobalState as input and returns OutputState containing the output message depending on character and word counts.

Next, we add nodes and edges to the graph and compile it. Finally, we visualize the graph and invoke it with an input. We can observe that the graph has returned the output as per the OutputState schema format:

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
```

```python
### Input Schema
class InputState(TypedDict):
input: str
### Global Schema
class GlobalState(TypedDict):
character_count: int
word count: int
### Output Schema
class OutputState(TypedDict):
output: str
### Node 1 - Calculates Word and Character counts
def analyze_text(state: InputState) -> GlobalState:
character_count = len(state["input"])
word_count = len(state["input"].split())
return {"character count": character count, "word count": word count}
### Node 2
def output_msg(state: GlobalState) -> OutputState:
if (state["character_count"] > 20) or (state["word_count"] > 3):
output = "Input is long'
```

```python
Chapter 10 Fundamentals of LG
else:
output = "Input is short"
return {"output": output}
### Initialize StateGraph with state, input, and output schema
builder = StateGraph(state_schema=GlobalState,
input_schema=InputState,
output schema=OutputState)
### Add Nodes
builder.add_node("analyze_text", analyze_text)
builder.add_node("output_msg", output_msg)
### Add Edges
builder.add_edge(START, "analyze_text")
builder.add_edge("analyze_text", "output_msg")
builder.add_edge("output_msg", END)
### Compile graph
graph = builder.compile()
### Visualize graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
print(graph.invoke({"input": "Hello World, How Are You?"}))
```

![](images/page_425_image_2.jpg)

{'output': 'Input is short'}

## Private Schema

First of all, there is nothing like “Private Schema” offered natively by LangGraph. Instead, it is a conceptual way of designing the graph where internal nodes interact using a schema that is not used to initialize StateGraph. This is useful for limiting the visibility of state fields and their values privately within internal nodes.

Let us see an example of this architecture.

## Example

Here we are repurposing the previous example we used for the input/output schema. For this implementation, we define a GlobalState schema with input and output fields and a PrivateState schema with the fields character\_count and word\_count.

The analyze\_text node function takes GlobalState as input and writes the output into PrivateState. On the other hand, the output\_msg node function takes PrivateState as input and writes the output into GlobalState. Effectively, here the interaction between the analyze\_text and output\_msg nodes is happening through PrivateState.

## Chapter 10 Fundamentals of LG

StateGraph is initialized with GlobalState, and the graph is constructed and compiled. Since the graph design is the same as the earlier example, we are not visualizing it. Finally, the graph is invoked with an input, and the output is printed:

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
### Global schemas
class GlobalState(TypedDict):
input: str
output: str
class PrivateState(TypedDict):
character count: int
word_count: int
### Node 1
def analyze_text(state: GlobalState) -> PrivateState:
character_count = len(state["input"])
word_count = len(state["input"].split())
return {"character count": character count, "word count": word count}
### Node 2
def output_msg(state: PrivateState) -> GlobalState:
if (state["character_count"] > 20) or (state["word_count"] > 3):
output = "Input is long"
else:
output = "Input is short"
return {"output": output}
### Build graph
builder = StateGraph(state_schema=GlobalState)
builder.add_node("analyze_text", analyze_text)
builder.add_node("output_msg", output_msg)
builder.add_edge(START, "analyze_text")
builder.add_edge("analyze_text", "output_msg")
builder.add_edge("output_msg", END)
416
```

```python
### Compile graph
graph = builder.compile()
### Visualize graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
print(graph.invoke({"input": "Hello World!"}))
Output:
{'input': 'Hello World!', 'output': 'Input is short'}
```

## Reducers

During graph execution, multiple nodes can modify the same field of the state object. But here the question arises: How does the node modify the field? Should the new value overwrite the old value, or should it be appended with the old value, or should it apply some other strategy?

To address this situation, you can use Reducers in LangGraph that take new and existing values of the field and apply one of many strategies to arrive at the final value of that field. You can define a separate reducer for each field in the state schema.

**Note** A Reducer is a general programming concept that determines how to combine multiple values.

Let us see the different Reducer strategies available in LangGraph.

## Overwrite Values

Overwriting the values of state fields is the default behavior in LangGraph; you don’t need to mention any reducer type explicitly. Let us see this with an example below.

In this example, we create the GraphState class with a single field “counter” and create two node functions, node1 and node2. The node1 function sets the counter field to 1, and node2 sets the counter to 2. Then these nodes are connected in sequence by edge, compiled, and visualized. We finally invoke the graph with an empty dictionary because our setup is not dependent on any input.

## Chapter 10 Fundamentals of LG

During execution, node1 sets the counter to 1, and then node2 overwrites the counter with 2. This is why in the final output below, the value of counter is 2:

```python
from typing import TypedDict
from langgraph.graph import StateGraph
from IPython.display import Image, display
### Define state
class GraphState(TypedDict):
counter: int
### Define Node Functions
def node1(state: GraphState):
"""Node 1: set counter as 1"""
state["counter"] = 1
return state
def node2(state: GraphState):
"""Node 2: set counter as 2"""
state["counter"] = 2
return state
### Initialize StateGraph
graph_builder = StateGraph(GraphState)
### Add Nodes
graph_builder.add_node("node1", node1)
graph_builder.add_node("node2", node2)
### Connect Node1 to Node2
graph_builder.add_edge("node1", "node2")
### Set the entry point of the graph
graph_builder.set_entry_point("node1")
### Compile Graph
graph = graph_builder.compile()
```

\## Visualize Graph display(Image(graph.get\_graph().draw\_mermaid\_png()))

\## Invoke Graph with empty dictionary print(graph.invoke({}))

**Output**:

![](images/page_429_image_4.jpg)

{'counter': 2}

## Add Values (Numerical)

If the field is of integer type, instead of overwriting it, it is also possible to add a new value to the field’s existing value in the state. This can be done by defining the field using the add operator with the Annotated module of typing. This instructs LangGraph to apply mathematical addition while updating fields.

In this example, we are reusing the previous graph setup. However, when defining the GraphState class, we use Annotated to specify the counter field as int and associate the add reducer with it. When the graph is invoked, node1 first sets the counter to 1 and then node2 adds 2 to 1, resulting in a counter value of 3. This is evident from the output:

from typing import TypedDict, Annotated from langgraph.graph import StateGraph from IPython.display import Image, display from operator import add

## Chapter 10 Fundamentals of LG

```python
### Define state
class GraphState(TypedDict):
## Use 'add' as reducer
### Define Node Functions
def node1(state: GraphState):
"""Node 1: set counter as 1"""
state["counter"] = 1
return state
def node2(state: GraphState):
"""Node 2: set counter as 2"""
state["counter"] = 2
return state
### Initialize StateGraph
graph_builder = StateGraph(GraphState)
### Add Nodes
graph_builder.add_node("node1", node1)
graph_builder.add_node("node2", node2)
### Connect Node1 to Node2
graph_builder.add_edge("node1", "node2")
### Set the entry point of the graph
graph_builder.set_entry_point("node1")
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph with empty dictionary
print(graph.invoke({}))
Output:
{'counter': 3}
```

## Append Values in a List

Another common scenario is to declare a state field as a list so that updates from multiple nodes are appended to it.

**Note** This is important when working with LLMs where you would like to append the human and Al messages from various nodes in a common message list to create a running context. We will see this later in this chapter.

Again, we are using the earlier setup but with a few changes. First, in GraphState, the counter is defined as a list of int with an add reducer using Annotated. Also, in both node functions, we assign list [1] and list [2], respectively, to the counter.

When the graph is invoked, node1 first assigns [1] to the counter, and then [2] is appended to the list, yielding [1,2] in the output:

```python
from typing import TypedDict, Annotated
from langgraph.graph import StateGraph
from IPython.display import Image, display
from operator import add
### Define state
class GraphState(TypedDict):
## Use 'add' as reducer
### Define Node Functions
def node1(state: GraphState):
"""Node 1: set counter as [1]"""
state["counter"] = [1]
return state
def node2(state: GraphState):
"""Node 2: set counter as [2]""
state["counter"] = [2]
return state
### Initialize StateGraph
graph_builder = StateGraph(GraphState)
```

```python
graph_builder.add_node("node1", node1)
```

## Chapter 10 Fundamentals of LG

\## Add Nodes

\## Connect Node1 to Node2

```txt
graph_builder.add_edge("node1", "node2")
```

\## Set the entry point of the graph

graph\_builder.set\_entry\_point("node1")

\## Compile Graph

graph = graph\_builder.compile()

\## Visualize Graph (optional)

#display(Image(graph.get\_graph().draw\_mermaid\_png()))

\## Invoke Graph with empty dictionary

print(graph.invoke({}))

**Output**:

{'counter': [1, 2]}

## Custom Reducers

In the previous examples, we used Python’s general “add” operator as a reducer for LangGraph. It is also possible to define a custom Reducer function to implement your own logic to apply multiple updates to the state field.

In the following example, we create a function named merge\_unique that takes existing and new lists as parameters and merges them, ensuring that only unique values remain in the resulting list. This function is used as a Reducer while defining the counter field in GraphState.

When the graph is invoked, node1 assigns [1,2] to the counter, and then node2 updates the counter with [2,3] and applies our custom reducer to remove duplicates. Hence, the resulting counter value is [1,2,3]—the unique values list:

from typing import TypedDict, Annotated

from langgraph.graph import StateGraph

from IPython.display import Image, display

```python
def merge_unique(existing: list, new: list) -> list:
"""Only add items if they are not in the list already"""
result = existing.copy()
for item in new:
if item not in result:
result.append(item)
return result
## Define state
class GraphState(TypedDict):
## Use custom reducer
### Define Node Functions
def node1(state: GraphState):
"""Node 1: set counter as [1,2]"""
state["counter"] = [1,2]
return state
def node2(state: GraphState):
"""Node 2: set counter as [2,3]"""
state["counter"] = [2,3]
return state
### Initialize StateGraph
graph_builder = StateGraph(GraphState)
### Add Nodes
graph_builder.add_node("node1", node1)
graph_builder.add_node("node2", node2)
### Connect Node1 to Node2
graph_builder.add_edge("node1", "node2")
### Set the entry point of the graph
graph_builder.set_entry_point("node1")
### Compile Graph
graph = graph_builder.compile()
```

```txt
### Visualize Graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
```

## Chapter 10 Fundamentals of LG

\## Invoke Graph with empty dictionary print(graph.invoke({}))

**Output**:

```jsonl
{'counter': [1, 2, 3]}
```

## Built-In Message State

In the previous section, we saw the general concept of the state schema and Reducers. However, LangGraph also offers a special built-in state object tailored for working with LLMs, which we will understand in this section.

Before we jump into the built-in solutions, let us first understand what a state schema for working with LLMs should look like.

## State Schema Design for LLMs

A typical state object for interacting with LLMs should have a “messages” field that contains a list of message conversations happening between the user and LLM.

From the LangChain perspective, this “messages” field can be a list of AnyMessage type as shown in the code below.

**Note** The name of the field can be anything other than “messages," but it should be defined as a list of A M

AnyMessage is the base class that represents HumanMessage, AIMessage, and SystemMessage, which we learned in Chapter 3. So basically, the “messages” field can contain a list of any of the above message types:

from typing import TypedDict, Annotated from langchain.messages import AnyMessage

```txt
## A custom TypedDict with message list
class CustomMessagesState(TypedDict):
## Message will be overwritten (avoid)!
```

If you understood the previous section on Reducers, you should see that the schema definition above has a major flaw. It does not have a reducer defined; hence, by default, the messages will be overwritten instead of being appended to the list.

So we should have a custom reducer that appends messages to the list, and LangGraph provides just that out of the box. Let us see below.

## Add Messages Reducer

add\_messages is a built-in reducer of LangGraph that works with AnyMessage type—it takes a new message and appends it to a list of existing messages. The snippet below shows the behavior of add\_messages, where we call it manually with existing and new messages. In the output, we can see that the new message has been appended to the list of existing messages:

```python
from langgraph.graph.message import add_messages
from langchain.messages import AIMessage, HumanMessage
## Existing message list
existing_messages = [AIMessage(content="Hello! How can I help you?"),
HumanMessage(content="Can you help me in Python
programming?")
1
## New message to add
new_message = AIMessage(content="Sure, please tell me what exact help you
need in Python programming?", name="Model")
## Call add_message reducer function
add_messages(existing_messages , new_message)
Output:
[AIMessage(content='Hello! How can I help you?', additional_kwargs={},
response_metadata={}, id='c094583e-6044-4f7c-8da5-265f2ab853ac'),
HumanMessage(content='Can you help me in Python programming?',
additional_kwargs={}, response_metadata={}, id='a6d30a1d-4731-48e8-a306-
b0e23549f241'),
```

## Chapter 10 Fundamentals of LG

AIMessage(content='Sure, please tell me what exact help you need in Python programming?', additional\_kwargs={}, response\_metadata={}, name='Model', id='d6126e6c-7eb1-47e8-8215-7edf259291d5')]

So we can use add\_messages alongside list[AnyMessage] as a reducer, using Annotated in the state schema. We can optionally also use other fields in the schema relevant to our use case, as shown in the snippet below:

```python
from typing import TypedDict, Annotated
from langchain.messages import AnyMessage
from langgraph.graph.message import add_messages
```

```python
## A custom TypedDict with add_messages reducer for message list
class CustomMessagesState(TypedDict):
messages: Annotated[list[AnyMessage], add_messages]
additional field1: str
additional field2: int
## .. so on
```

## Message State (Built-In)

Working with LLMs is a common use case; hence, for convenience, LangGraph provides a built-in MessagesState module that already includes the “messages” key and the add\_ messages reducer, as explained above. MessagesState can be used to define a custom state schema along with other optional fields, as shown below:

```python
from typing import Annotated
from langgraph.graph import MessagesState
```

```python
## Built-in MessagesState, which has "messages" key with add_
messages reducer
class CustomMessagesState(MessagesState):
additional_field1: str
additional field2: int
## .. so on
```

Let us see an example of MessagesState with an actual LLM call to understand how it works.

## Example

In this example, we create a state class ChatMessageState by using MessagesState. A user\_name field of type string is defined inside it. Remember, this schema already has a field “messages” of type Annotated[list[AnyMessage], add\_messages] abstracted under MessagesState.

Next, we define a node function called llm\_node. This function takes a state of type ChatMessageState as input, extracts the last message from the “messages” key, and uses user\_name to enhance HumanMessage for a personalized response. This prompt is used to invoke an OpenAI LLM, and its response is returned as a list of “messages” key.

StateGraph is initialized using ChatMessageState, and a single node llm\_node is added to it. Finally, the graph is compiled, visualized, and invoked with an initial state consisting of HumanMessage and user\_name. The output from the graph is then printed using the pretty\_print() method for better readability:

```python
import os
from dotenv import load_dotenv
from typing import TypedDict, Annotated
from langchain.messages import HumanMessage, AIMessage
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain_openai import ChatOpenAI
from IPython.display import Image, display
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define state with MessagesState
class ChatMessageState(MessagesState):
user name: str
### Define llm node function
def llm_node(state: ChatMessageState):
prompt = [
```

```python
Chapter 10 Fundamentals of LG
HumanMessage(content=f"Give personalize response to User
{state['user_name']} question: {state['messages'][-1].content}")
1
response = 11m.invoke(prompt)
return {"messages": [response]}
### Initialize StateGraph
graph_builder = StateGraph(ChatMessageState)
### Add node
graph_builder.add_node("llm_node", llm_node)
### Add edges
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", END)
### Compile graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Initial state (chat starts here)
initial_state = {
"messages": [HumanMessage(content="Hi! Can you tell me a fun fact abou
birds in one line")],
"user_name": "Ankur"
}
### Invoke Graph
final_state = graph.invoke(initial_state)
### Print Conversation
print("\n--- Conversation ---")
for msg in final_state["messages"]:
msg.pretty_print()
```

## Output:

![](images/page_439_image_2.jpg)

--- Conversation ---

```txt
==== Human Message
```

Hi! Can you tell me a fun fact about birds in one line

===== Ai Message

Hi Ankur! Did you know that some species of birds, like the wandering albatross, can sleep while flying, thanks to their ability to shut down one half of their brain at a time?

## Subgraph

In LangGraph, it is entirely possible to treat one graph as a node of another graph. In such a scenario, the former graph is called a subgraph.

A subgraph opens a lot more possibilities for designing multi-Agentic solutions. You can create multiple LangGraph Agents independently and then define a parent graph with these subgraph agents as nodes. It also provides reusability, as the subgraphs can serve as nodes in various parent graphs.

Subgraphs can be implemented in two ways in LangGraph by

i. Calling a subgraph from a parent graph’s node

ii. Adding a subgraph as a node in the parent graph

Let us understand both approaches in detail, along with examples, in the following sections.

## Call a Subgraph from a Parent Graph Node

In this approach, the subgraph is invoked from the node function of the parent graph. Here, the subgraph and parent graph do not share a common state schema. The node function ensures that the parent state is converted according to the subgraph state before invoking it. And when the subgraph returns its state as output, the node function transforms it back according to the parent state.

In such a setup, since the subgraph is loosely coupled with the parent graph, it can exist independently and can be reused in other graphs as well.

Let us understand this approach with an example.

## Example

In this example, we will create a subgraph that simulates a company’s IT workflow for assigning assets to a new employee. This IT subgraph will be invoked from a parent HR graph that manages the onboarding process of a new joiner. Let us implement this step by step.

## Create an IT Subgraph

The code below creates an IT subgraph with two nodes: one for creating an email and the other for assigning a laptop to the employee. The subgraph has been visualized in the output for your clarity:

```python
from typing import List, TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
```

```markdown
### -------- SUB GRAPH (IT) -
```

```python
### Define TypedDict for IT subgraph state
class ITState(TypedDict):
new_hire_name: str
assets: List[str]
### Node function to create email
def create_email(state: ITState):
email = f"{state['new_hire_name'].lower().replace(' ', '.')}@
company.com"
```

```txt
### Return state by assigning the new email to assets
state["assets"] = state.get("assets", []) + [email]
return state
### Node function to assign laptop
def assign_laptop(state: ITState):
### Return state by appending the laptop to assets
state["assets"] = state.get("assets", []) + ["MacBook Pro"]
return state
### Initialize the StateGraph with TypedDict for IT Subgraph
it_builder = StateGraph(ITState)
### Add nodes
it_builder.add_node("Create_Email_Node", create_email)
it_builder.add_node("Assign_Laptop_Node", assign_laptop)
### Add edge from START to Create_Email_Node
it_builder.add_edge(START, "Create_Email_Node")
### Add edge from Create_Email_Node to Assign_Laptop_Node
it_builder.add_edge("Create_Email_Node", "Assign_Laptop_Node")
### Add edge from Assign_Laptop_Node to END
it_builder.add_edge("Assign_Laptop_Node", END)
### Compile the IT subgraph
it_subgraph = it_builder.compile()
### Visualize Graph
print("IT Subgraph Visualization:\n")
display(Image(it_subgraph.get_graph().draw_mermaid_png()))
```

**Output**:

IT Subgraph Visualization:

![](images/page_442_image_3.jpg)

## Create a Parent HR Graph

Let us now create the parent HR graph with two nodes: the first sends a welcome package to the new employee, and the second calls the IT subgraph.

Notice that the second node, function call\_it\_department(), first creates an input state for the IT subgraph using the parent state. It then invokes the IT subgraph and maps its output schema values back to the parent state’s “hr\_status” field. This parent IT graph is compiled and visualized in the output:

\## -------- PARENT GRAPH (HR) ----

\## Define TypedDict for HR parent graph state

class HRState(TypedDict):

employee\_name: str

hr\_status: str

\## Node function for HR welcome

def hr\_welcome(state: HRState):

```python
state["hr_status"] = f"HR Notes: Welcome package sent to
{state['employee_name']} from HR."
return state
### Node function for wrapping the IT subgraph
def call_it_department(state: HRState):
### Map parent state to subgraph state
it_input = {"new_hire_name": state["employee_name"], "assets": []}
### Invoke the subgraph
it_output = it_subgraph.invoke(it_input)
### Map subgraph state back to parent state
assets_str = ", ".join(it_output["assets"])
state["hr_status"] = f"{state.get('hr_status', '')} \nIT Notes:
{assets_str} assigned."
return state
### Initialize the StateGraph with TypedDict for HR Parent Graph
hr_builder = StateGraph(HRState)
### Add nodes
hr_builder.add_node("HR_Welcome_Node", hr_welcome)
hr_builder.add_node("IT_Wrapper_Node", call_it_department)
### Add edge from START to HR_Welcome_Node
hr_builder.add_edge(START, "HR_Welcome_Node")
### Add edge from HR_Welcome_Node to IT_Wrapper_Node
hr_builder.add_edge("HR_Welcome_Node", "IT_Wrapper_Node")
### Add edge from IT_Wrapper_Node to END
hr_builder.add_edge("IT_Wrapper_Node", END)
### Compile the parent graph
parent_graph = hr_builder.compile()
### Visualize Graph
print("\nHR Graph Visualization:\n")
display(Image(parent_graph.get_graph().draw_mermaid_png()))
```

## Output:

HR Graph Visualization:

![](images/page_444_image_3.jpg)

## Invoke the Parent HR Graph

Finally, let us use the snippet below to invoke the parent graph with the employee’s name and print the final value of the “hr\_status” field:

## ## Invoke Parent Graph

result = parent\_graph.invoke({"employee\_name": "Alice Smith"}) print(result["hr\_status"])

## Output:

HR Notes: Welcome package sent to Alice Smith from HR. IT Notes: alice.smith@company.com, MacBook Pro assigned.

```txt
def create_email(state: CompanyState):
```

## Add a Subgraph As a Node in a Parent Graph

In this approach, the subgraph is added directly as a node in the parent graph. This setup is particularly useful when you want to share a state schema between the subgraph and the parent graph.

To understand this, let us look at the following example.

## Example

In this example, we will simulate the same HR and IT workflow as in the previous example. The only difference will be that this time the IT subgraph is added as a node in the HR graph and they share a common schema.

Let us implement this step by step.

## Define a Common State Schema

First of all, we define a state schema called CompanyState, which will be shared between the IT subgraph and the parent HR graph:

```python
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from IPython.display import Image, display
```

```python
### Define TypedDict for shared company state
class CompanyState(TypedDict):
employee_name: str
hr_notes: str
it_notes: str
```

## Create an IT Subgraph

Next, we create the IT subgraph, similar to the earlier example, but using the shared state schema defined in the previous step:

```markdown
### -------- SUB GRAPH (IT) -----
```

\## Node function to create email

```python
Chapter 10 Fundamentals of LG
email = f"{state['employee_name'].lower().replace(' ', '.')}@
company.com"
state["it notes"] = f"Email created: {email}.
return state
### Node function to assign laptop
def assign_laptop(state: CompanyState):
current_notes = state.get("it_notes", "")
state["it_notes"] = f"{current_notes} MacBook Pro assigned."
return state
### Initialize the StateGraph with TypedDict for IT Subgraph
it_builder = StateGraph(CompanyState)
### Add nodes
it_builder.add_node("Create_Email_Node", create_email)
it_builder.add_node("Assign_Laptop_Node", assign_laptop)
### Add edge from START to Create_Email_Node
it_builder.add_edge(START, "Create_Email_Node")
### Add edge from Create_Email_Node to Assign_Laptop_Node
it_builder.add_edge("Create_Email_Node", "Assign_Laptop_Node")
### Add edge from Assign_Laptop_Node to END
it_builder.add_edge("Assign_Laptop_Node", END)
### Compile the IT subgraph
it_subgraph = it_builder.compile()
### Visualize Graph
print("IT Subgraph Visualization:\n")
display(Image(it_subgraph.get_graph().draw_mermaid_png()))
```

## Output:

IT Subgraph Visualization:

![](images/page_447_image_3.jpg)

## Create an HR Parent Graph

Now, let us create the HR parent graph using the code below. Notice that this time we have added the IT subgraph, compiled in the previous step, directly as a node:

```markdown
### -------- PARENT GRAPH (HR) ---
```

```txt
### Node function for HR welcome
def hr_welcome(state: CompanyState):
state["hr_notes"] = f"Welcome package sent to {state['employee
name']}."
return state
### Initialize the StateGraph with TypedDict for HR Parent Graph
hr_builder = StateGraph(CompanyState)
### Add nodes (passing the compiled subgraph directly as a node)
hr_builder.add_node("HR_Welcome_Node", hr_welcome)
hr_builder.add_node("IT_Subgraph_Node", it_subgraph)
```

## Chapter 10 Fundamentals of LG

\## Add edge from START to HR\_Welcome\_Node hr\_builder.add\_edge(START, "HR\_Welcome\_Node") ## Add edge from HR\_Welcome\_Node to IT\_Subgraph\_Node hr\_builder.add\_edge("HR\_Welcome\_Node", "IT\_Subgraph\_Node") ## Add edge from IT\_Subgraph\_Node to END hr\_builder.add\_edge("IT\_Subgraph\_Node", END) ## Compile the parent graph parent\_graph = hr\_builder.compile() ## Visualize Graph print("\nHR Graph Visualization:\n") display(Image(parent\_graph.get\_graph().draw\_mermaid\_png()))

## Output:

HR Graph Visualization:

![](images/page_448_image_4.jpg)

## Invoke the Parent HR Graph

Finally, we use the snippet below to invoke the parent graph with the employee’s name and print the “hr\_notes” and “it\_notes” of the state schema:

\## Test the workflow

```python
result = parent_graph.invoke({"employee_name": "Bob Jones"})
print("HR Notes:", result["hr_notes"])
print("IT Notes:", result["it_notes"])
```

Output

HR Notes: Welcome package sent to Bob Jones.

IT Notes: Email created: bob.jones@company.com. MacBook Pro assigned.

## Summary

Here are the key takeaways from this chapter:

LangGraph has been created as a separate framework to address the shortcomings of LangChain for creating an Agentic workflow.

LangGraph has two main concepts: state and graph. The state consists of schema and Reducer, whereas the graph consists of nodes and edges.

Besides, LangGraph also offers features such as streaming, memory, Human-In-The-Loop, fault tolerance, and time travel.

LangGraph also allows you to use a graph as a node in another graph as a subgraph. This can be done either by calling the subgraph from the parent graph or by adding the subgraph directly as a node.

# Tools and Model Context Protocol (MCP)

## Introduction

In this chapter, we will learn how to empower agents with tools for interacting with the external world.

By the end of this chapter, you will understand

• What tools are, their background, and importance

How to work with tools using LangChain and LangGraph

• What MCP is and how to use it with LangChain

• What the ReACT Agent is and its implementation

## Introduction to Tools

In this section, we will introduce the general concept of tools, which is a major step toward using LLMs truly as AI Agents. This is a theoretical section, but it is important to get a foundational understanding of tools and their related concepts.

## Background of Tools

Fundamentally, LLMs have always been looked upon as models that can generate text. However, in a paper “ReAct: Synergizing Reasoning and Acting in Language Models” by Shunyu Yao et al., published in October 2022, it was shown that LLMs can use a series of “Reasoning” and “Action” in a loop to complete a task.

As per their research, in the “Reasoning” part, the LLM evaluates which action to take, and in the “Action” part, the LLM simulates the API call to execute it. This was a landmark paper as it served as the foundation for modern LLM-based AI Agents. It also inspired the LangChain framework to implement its first version of the ReACT Agent in late 2022.

OpenAI also took inspiration from this paper and, in 2023, introduced the concept of “function calling,” where you could bind a list of custom functions to the OpenAI models. Depending on your use case, these functions could be meant for anything, such as to

Fetch external information, for example, web search, running a select query on a database, etc.

• Take some actions, for example, send an email or place online orders.

…and so on.

Now, based on the user input, the LLM could decide on the fly whether to call any function to answer the user’s input. If yes, it would select the right function and return JSON output containing the function name and the argument values to make the function call. This output from the LLM could then be used by the application to programmatically call the function.

This native feature of “function calling” added a new dimension to the LLM. Suddenly, it became possible to design systems in which LLMs could decide which action to take. Soon, other major LLM providers, such as Anthropic and Google, released their own LLMs with this capability built in. And gradually, a more generic term, “tool calling,” was coined by the industry, where “tool” was nothing more than a function.

**Caution** There is always a misconception among beginners that in tool calling, the LLM executes the tool, that is, function. But in reality, as part of tool calling, the LLM only decides which tool is useful for serving the user’s request and returns the function name along with the argument values (from the context) that should be used to execute the function. The final execution of the function remains the responsibility of the application.

**Important** The tool calling feature is not supported by every LLM by default. It is a feature that is implemented by the providers in their models. Hence, you should verify the LLM specifications to confirm if it supports tool calling.

With tool calling LLMs becoming popular, it opened a whole new world of possibilities. As we entered 2024, the term “AI Agents” gained popularity, and the community began building agents for various use cases and domains.

## Understanding Fundamentals of Tools

Before jumping into how tools work in LangChain and LangGraph, let us first understand their fundamentals in this section.

## Basic Concepts

Below are some basic concepts that you should become familiar with to help you go forward in this chapter:

**Tool**: This is nothing but just a function created for a particular purpose.

**Tool Binding**: It is the process of binding a set of tools to an LLM for its usage.

**Tool Calling**: It is the process in which an LLM decides which tool to call based on user input and returns the function name and its corresponding argument values.

**Tool Execution**: It is the process of executing the tool function. This is not done by the LLM itself but by the application.

**MCP (Model Context Protocol)**: It is an open standard for communication between an LLM and a tool.

## Tool Calling Process

To understand the tool calling process, let us consider a use case of a Stock Market Agent. For this purpose, we define three tools as follows:

**stock\_price(name)**: This function takes the name of a stock as input and returns its current market price.

**sell\_stock(name, qty)**: This function is used to sell the stock by taking the name of the stock and quantity as input.

**buy\_stock(name, qty)**: This function is used to buy the stock by taking the name of the stock and quantity as input.

With this setup, let us now focus on Figure 11-1, which illustrates the end-to-end process.

![](images/page_453_image_3.jpg)

Figure 11-1. Tool calling scenario

**Note** Later in the chapter, we will implement these tools and use them throughout as the basis for all our code examples.

This diagram assumes that tool binding has already been completed for the tools we defined above. Now, when the user sends a request to sell 25 shares of Apple, the following steps take place internally:

1. The LLM first evaluates if it needs tool calling to serve the user’s input, which is required in our case.

2. The LLM checks the list of available tools for this purpose and selects the right one. In our example, the sell\_stock() function is selected because the user has requested to sell stocks.

3. Next, the LLM goes through the function to understand which input arguments it requires. It then generates the arguments from the context it already has. In this case, the LLM identifies from the user input that the argument values for “name” and “qty” are “apple” and 25, respectively. It then prepares a payload consisting of the tool name and the argument values and returns it as output.

4. The payload from the previous step 3 is then used by a custom tool executor to execute the function. Notice that this tool executor is outside the LLM and should be implemented only by the respective application.

5. After the function is executed, the tool executor sends the feedback to the LLM. This can include details regarding success or failure.

6. Using feedback from the previous step, the LLM generates the response for the user.

## Non–Tool Calling Scenario

When you bind tools to an LLM, it does not mean the LLM will always call the tool, regardless of user input. Figure 11-2 illustrates the workflow for this scenario with the following steps:

1. The LLM first evaluates if it needs tool calling to serve the user’s input. In this case, the user wants a general understanding of the P/E ratio, a common metric for evaluating stocks. Hence, it decides that tool calling is not required in this case.

2. The LLM then generates a response based on its own pretrained knowledge and sends the output to the user.

![](images/page_455_image_1.jpg)

Figure 11-2. Non–tool calling scenario

## Working with Tools in LangChain and LangGraph

In this section, we will see how to create and use tools with the LangChain and LangGraph frameworks, with examples.

## Tool Creation

LangChain makes it quite simple to create tools with its langchain.tools package. You first have to define your required function, and you can put the @tool decorator on top of it to convert it into a tool that can be subsequently used with an LLM.

## Example of Tool Creation

In this example, let us create stock\_price()—one of the tools that we discussed in the previous section. Since this is just a mock example, we will generate a random stock price for simulation.

Here, we first import the “tool” module from the langchain.tools package. Next, we define a function stock\_price(), which takes a stock name as input and returns a random price for the stock.

To convert this function into a tool, we put the @tool decorator on top of it, and that’s it—we have built our first tool:

```txt
Cht Toolltt PtclP
import random
from langchain.tools import tool
@tool
def stock_price(name: str) -> int:
II I "
Fetches the current market price of a stock.
Parameters
name: str
The name of the stock.
Returns
float
The current stock price (in USD).
I I I
price = round(random.uniform(10, 500), 2)
return price
Observe here that in the docstring we have mentioned the purpose of this function,
along with details of its parameters and return type. This is an important part of defining
the tool function because such documentation helps the LLM in the following ways:
It helps the LLM decide whether this is the right tool to execute to
take action based on user input.
It provides the LLM with all the relevant details and guidelines
required to execute the function.
```

**Tip** The more elaborate documentation a tool definition has, the more context you can provide to the LLM, resulting in a good design of your A

The snippet below confirms that stock\_price is of type StructuredTool of LangChain: type(stock\_price)

## Cht Toolltt PtclP

langchain\_core.tools.structured.StructuredTool

Let us execute the tool’s name in a notebook cell to see its internal properties. In the output, observe that the details we mentioned in the docstring section of the function have been captured in the description property of the tool internally:

stock\_price

**Output**:

StructuredTool(name='stock\_price', description='Fetches the current market price of a stock.\n\nParameters\n-- -\nname : str\n the stock.\n\nReturns\n-------\nfloat\n The current stock price (in USD).', args\_schema=&lt;class 'langchain_core.utils.pydantic.stock_price'&gt;, func=&lt;function stock_price at 0x11dd06fc0&gt;)

## Invoking the Tool

The LangChain Tool class actually implements the Runnable interface; hence, we can use the invoke() method to execute the tool, as shown in the snippet below. Here, we pass the stock name as ‘Apple’, and it returns the simulated value as output:

\## Invoke Tool

stock\_price.invoke('Apple')

**Output**:

205.65

## Tool Calling

Once you have defined your tools, we can easily bind them with the LLM using the bind tools() method of the Chat Model class of LangChain. And then we can start using the LLM for tool calling. The following example will clarify things.

## Example of Tool Calling

In this example, we create the three tools stock\_price(), buy\_stock(), and sell\_stock(), which we discussed in the introductory section, to understand the tool calling process.

Next, we create a tool list and bind it to the LLM using the bind\_tools() method. Finally, we invoke this LLM with an input to sell 25 shares of Apple stock. In response, the LLM returns an AIMessage containing a payload:

```python
import os
import random
import json
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.tools import tool
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
#### Defining All Tools Here
@tool
def stock_price(name: str) -> int:
I I "
Fetches the current market price of a stock.
Parameters
name : str
The name of the stock.
Returns
float
The current stock price (in USD).
II
price = round(random.uniform(10, 500), 2)
return price
@tool
```

```txt
Cht Toolltt PtclP
def buy_stock(name: str, qty: int) -> str:
I I Il
This function buys a specific quantity of a stock.
Parameters
name : str
The name of the stock to buy.
qty : int
The number of shares to purchase.
Returns
str
Feedback on stock purchase success or failure.
I " I
return f"Successfully purchased {qty} shares of {name}
@tool
def sell_stock(name: str, qty: int) -> str:
II  I
This function sells a specific quantity of a stock.
Parameters
name : str
The name of the stock to sell.
qty : int
The number of shares to sell.
Returns
str
Feedback on the stock sales success or failure.
II I I
return f"Successfully sold {qty} shares of {name}."
```

```python
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Invoke LLM with Tools
response = llm_with_tools.invoke("Sell 25 Apple shares from my portfolio")
### Response Output
response
```

## Output:

```txt
AIMessage(content='', additional_kwargs={'tool_calls': [{'id':
'call_oroNN3qvHYAIVHirllFNPakl', 'function': {'arguments':
'{"name":"aaple","qty":25}', 'name': 'sell_stock'}, 'type': 'function'}],
'refusal': None}, response_metadata={'token_usage': {'completion_tokens':
91, 'prompt_tokens': 317, 'total_tokens': 408, 'completion_tokens_details':
{'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens':
64, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details': {'audio
tokens': 0, 'cached_tokens': 0}}, 'model_name': 'gpt-5-
mini-2025-08-07', 'system_fingerprint': 'fp_560af6e559', 'id': 'chatcmpl-
Cd7TiDVhJYZUWy8EOa1T1gBTdr6Na', 'service_tier': 'default', 'finish_reason':
'tool_calls', 'logprobs': None}, id='lc_run--73eb6c20-9551-49b3-98bc-
f10b427e52ae-0', tool_calls=[{'name': 'sell_stock', 'args': {'name':
'aaple', 'qty': 25}, 'id': 'call_oroNN3qvHYAIVHirllFNPakl', 'type':
tool_call'}], usage_metadata={'input_tokens': 317, 'output_tokens': 91,
'total_tokens': 408, 'input_token_details': {'audio': 0, 'cache_read': 0},
'output_token_details': {'audio': 0, 'reasoning': 64}})
```

The above AIMessage contains too many details, most of which we have already covered in Chapter 3. However, let us focus on its two fields, “content” and “tool\_calls”, with the help of the snippet below:

```lua
print("\ncontent:")
print(response.content)
```

```txt
print("\ntool_calls:")
```

Cht Toolltt PtclP

print(json.dumps(response.tool\_calls, indent=2))

```txt
Output:
content:
tool_calls:
[
{
"name": "sell_stock",
"args": {
"name": "Apple",
"qty": 25
},
"id": "cal1_s8pxtsUTojY7g4rkGLprWMmu",
"type": "tool_call"
}
]
```

The first thing to notice here is that the “content” field is empty, which is usually populated with the actual answer from the LLM. This is because, in this case, the LLM decides that, for this user input, it should return tool call details.

The “tool\_calls” field contains the list of tool calling details, including the name of the tool to be called to fulfil the user request and the corresponding argument values. Notice that the LLM has been able to create argument values from the context present in the user input. These details can be used to execute the tool, which we will see later.

## Multiple Tool Calls

Let us use the same setup and invoke the LLM with an instruction to sell 25 Apple shares and purchase 10 Microsoft shares. In the output, the tool\_calls block now has a list of two tool call details—one for sell\_stock and another for buy\_stock—with the corresponding argument values created from the context of user input.

This example shows how the LLM can identify the need for multiple tool calls and act accordingly:

\## Invoke LLM with Tools

response = llm\_with\_tools.invoke("Sell 25 Apple shares from my portfolio and purchase 10 Microsoft stocks")

```python
print("\ncontent:")
print(response.content)
print("\ntool_calls:")
print(json.dumps(response.tool_calls, indent=2))
```

**Output**:

content:

```snap
tool_calls:
[
{
"name": "sell_stock",
"args": {
"name": "Apple",
"qty": 25
},
"id": "cal1_PggK8djZhA4n9F3ESCyrfNOT",
"type": "tool_call"
},
{
"name": "buy_stock",
"args": {
"name": "Microsoft",
"qty": 10
},
"id": "cal1_6xJc0x9TwWdDuZ06v6wM9dH5",
"type": "tool_call"
}
]
```

```txt
tool_calls:
[]
```

**Note** The quality and accuracy of tool calling depend on the capability of the underlying LLM. S

## No Tool Call Scenario

An LLM decides, based on user input, whether a tool call is needed. If it is not needed, it just sends the regular answer as a response. In the scenario below, the LLM understands that the user is asking about the P/E ratio, which is a general concept in the stock market.

In the output, please observe that this time the content block has the answer from the LLM, whereas the tool\_calls block contains an empty list, indicating that no tool call was done:

```python
### Invoke LLM with Tools
response = llm_with_tools.invoke("What is PE ratio in stocks? Explain in
one line")
print("\ncontent:")
print(response.content)
print("\ntool_calls:")
print(json.dumps(response.tool_calls, indent=2))
```

**Output**:

content:

The P/E ratio (Price-to-Earnings ratio) measures a company's current share price relative to its earnings per share, indicating how much investors are willing to pay for a dollar of earnings.

## Tool Execution with LangChain

Until the last section, we saw how an LLM generates a tool\_calls block in its response that contains the tool calling details. Let us continue here from that point to understand how to actually execute the tool call. We will first understand the basics and then step by step build a generic tool calling solution that can be used for any tool setup.

**Note** In this section, we will specifically see tool execution using LangChain. In the next section, we will see how to perform tool execution using LangGraph.

## Understanding Basics with a Manual Approach

Here we reuse the same stock market tool setup we discussed in earlier sections. In the code, we bind the LLM with stock market tools and invoke it with input to sell shares. In the output, we print the details from the tool\_calls field of the LLM response:

```python
### ...(LLM and Tool Initialization same as above)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Invoke LLM with Tools
response = llm_with_tools.invoke("Sell 25 Apple shares from my portfolio")
### Get Tool Calls Details
tool_call_details = response.tool_calls
### Print Tool Call Details
print(tool_call_details)
Output:
[{'name': 'sell_stock',
args': {'name': 'Apple', 'qty': 25},
'id': 'cal1 vvco05Q7Z9k9rI888nHtV206',
'type': 'tool_call'}]
```

In the output, we can see that only one tool call detail for “sell\_stock” is present in the tool\_calls list, which is as expected. From this, we can extract the arguments and then use them to manually invoke sell\_stock as shown in the snippet below. The tool’s output confirms that shares have been sold successfully:

\## Extract Arguments

```python
arguments = tool_call_details[0]['args']
```

\## Invoke Tool with Arguments

sell\_stock.invoke(arguments)

**Output**:

'Successfully sold 25 shares of Apple.

## Generating ToolMessage

The output in the above example is good. However, if we are sending the output of tool execution to the LLM for further inference, then LangChain recommends using a special ToolMessage format.

We briefly mentioned ToolMessage in Chapter 3, where we learned about other message types such as HumanMessage, AIMessage, etc. ToolMessage is a message format in LangChain that represents the output of a tool after execution.

To generate ToolMessage, we can invoke the tool directly by passing its details, as shown below. In the output, we can see that ToolMessage contains the tool execution output in the “content” field, along with the other two fields, “name” and “tool\_call\_id”:

\## Invoke Tool with Tool Call Details

sell\_stock.invoke(tool\_call\_details[0])

**Output**:

ToolMessage(content='Successfully sold 25 shares of Apple.', name='sell stock', tool\_call\_id='call\_bp2AVIfDq0xYaio4yUyRuypD')

## Generalized Tool Execution Solution

In the tool execution we did in this section, notice that we first identified the tool name from the tool calling detail (sell\_stock in this case) and then manually invoked it with arguments. This is an ungeneralized approach and is not scalable. In this section, we will build a generalized tool calling solution step by step.

## Step 1: Add the Tools Dictionary for Lookup

To eliminate the need to invoke the tool by hardcoding its name, we create a dictionary called tools\_dictionary that lets you look up a tool by name.

Once we receive the tool\_calls details from the LLM, we use its tool name to fetch the corresponding tool from the tools\_dictionary. Finally, this tool is invoked with tool details, and we get ToolMessage in the output as shown below:

```python
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Create Dictionary of Tools for Lookup
tools_dictionary= {tool.name: tool for tool in tools}
### Invoke LLM with Tools
response = llm_with_tools.invoke("Buy 25 Google shares from my portfolio")
### Fetch Tool from Dictionary
tool_fn = tools_dictionary[response.tool_calls[0]["name"]]
### Invoke Tool
tool_fn.invoke(response.tool_calls[0])
Output:
ToolMessage(content='Successfully purchased 25 shares of Google.',
name='buy_stock', tool_call_id='call_T3NHLll5HVkYF7RVHGVYbudF')
```

If you are curious what the tools\_dictionary looks like, you can execute the line below in a notebook cell. Hope now you can visualize how we are dynamically fetching the tool from the dictionary using its name from the tool\_calls block of the LLM response:

tools\_dictionary

## Cht Toolltt PtclP

## Output:

```python
{'stock_price': StructuredTool(name='stock_price', description='Fetches
the current market price of a stock.\n\nParameters\n-- -\nname :
str\n The name of the stock.\n\nReturns\n-------\nfloat\n The current
stock price (in USD).', args_schema=<class 'langchain_core.utils.pydantic.
stock_price'>, func=<function stock_price at 0x1068939c0>),
```

```python
'buy_stock': StructuredTool(name='buy_stock', description='This function
buys a specific quantity of a stock.\n\nParameters\n--- -------\nname
: str\n The name of the stock to buy.\n\nqty : int\n The number
of shares to purchase.\n\nReturns\n-------\nstr\n
purchase success or failure.', args_schema=<class 'langchain_core.utils.
pydantic.buy_stock'>, func=<function buy_stock at 0x10703c400>),
```

```txt
sell_stock': StructuredTool(name='sell_stock', description='This function
sells a specific quantity of a stock.\n\nParameters\n------- ---\nname :
str\n The name of the stock to sell.\n\nqty : int\n The number of
shares to sell.\n\nReturns\n-------\nstr\n
success or failure.', args_schema=<class 'langchain_core.utils.pydantic.
sell_stock'>, func=<function sell_stock at 0x10703c4a0>)}
```

## Step 2: Add Support for Execution of Multiple Tools

In the above code, it is assumed that we will always have one tool for execution. However, as we saw in the “Tool Calling” section, based on user input, the LLM can return multiple tool calling details in the tool\_calls block. So, to make our code more generic, let us add a loop to execute tools one by one from the tool\_calls block and collect the respective ToolMessage in the message list.

For this example, we invoke the LLM with enhanced input, which requires multiple tool calls. In the output, we can see our code has executed multiple tools and generated corresponding ToolMessage in the message list:

\## ...(LLM and Tool Initialization same as earlier)...

```txt
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
```

```toml
Cht Toolltt PtclP
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Create Dictionary of Tools for Lookup
tools_dictionary= {tool.name: tool for tool in tools}
### Invoke LLM with Tools
response = llm_with_tools.invoke("Buy 25 and 19 shares of Google &
Microsoft respectively and sale 5 stocks of Apple")
### Message List
messages = []
### Execute Tools One by One in Loop
for tool_call in response.tool_calls:
### Fetch Tool from Dictionary
tool fn = tools dictionary[tool call["name"]]
### Execute Tool
tool msg = tool fn.invoke(tool call)
### Append ToolMessage to messages list
messages.append(tool_msg)
print(messages)
Output:
[ToolMessage(content='Successfully purchased 25 shares of Google.',
name='buy_stock', tool_call_id='call_kyJfgPb5dBaNWDglDGPQzcSz'), ToolMess
age(content='Successfully purchased 19 shares of Microsoft.', name='buy_
stock', tool_call_id='call_81FEP2hPyVO5eRlUPm6dyy0x'), ToolMessage(conte
nt='Successfully sold 5 shares of Apple.', name='sell_stock', tool_call_
id='call_goE5SKyeAUygugw3YdBGxYA0')]
```

## Step 3: Add Support for Non–Tool Calling Scenario

In the above code, we always go for tool execution, assuming that user input will always trigger tool calling from an LLM. But as we understood earlier, an LLM can also generate a normal answer without tool calling, depending on the user’s input.

## Cht Toolltt PtclP

To incorporate this scenario, we can simply add a condition to check if the LLM response contains the tool\_calls block: if it is present, then the code goes inside the loop for tool execution; otherwise, it simply adds the response to the message list.

For example, in the code below, we ask an LLM regarding a general concept of the P/E ratio in the stock market. Hence, it does not return the tool\_calls block in the response. As a result, the LLM response (i.e., AIMessage) is directly appended to the message list and displayed as output:

```txt
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Create Dictionary of Tools for Lookup
tools_dictionary= {tool.name: tool for tool in tools}
### Invoke LLM with Tools
response = llm_with_tools.invoke("Explain P/E Ratio in one line")
### Message List
messages = []
### Check if LLM response has any tool_calls field
if hasattr(response, "tool_calls") and response.tool_calls:
### Execute Tools One by One in Loop
for tool call in response.tool calls:
### Fetch Tool from Dictionary
tool_fn = tools_dictionary[tool_call["name"]]
### Execute Tool
tool_msg = tool_fn.invoke(tool_call)
### Append ToolMessage to messages list
messages.append(tool_msg)
```

\## No tool calls, add the AIMessage to the messages list messages.append(response)

print(messages)

## Output:

```python
[AIMessage(content="The P/E ratio (Price-to-Earnings ratio) measures
a company's current share price relative to its earnings per share,
indicating how much investors are willing to pay for each dollar of
earnings.", additional_kwargs={'refusal': None}, response_metadata={'token
usage': {'completion_tokens': 106, 'prompt_tokens': 316, 'total_tokens':
422, 'completion_tokens_details': {'accepted_prediction_tokens': 0,
'audio_tokens': 0, 'reasoning_tokens': 64, 'rejected_prediction_tokens':
0}, 'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens':
0}}, 'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint':
'fp_51db84afab', 'id': 'chatcmpl-CePXbYs48a9LuP41C7PtyoKwxaXJR', 'service
tier': 'default', 'finish_reason': 'stop', 'logprobs': None}, id='lc_run-
-39d3a193-6cc1-43e8-8a8f-bdbe5d85767e-0', usage_metadata={'input_tokens':
316, 'output_tokens': 106, 'total_tokens': 422, 'input_token_details':
{'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio': 0,
'reasoning': 64}})]
```

## Tool Execution with LangGraph

In the last section, we saw how to execute tools within the LangChain ecosystem. You can also use LangGraph to create a similar tool execution workflow. We will build this workflow step by step in this section.

We will later also see that LangGraph provides a mechanism to work with tools through its prebuilt components.

## Step 1: Create a Tool Calling LLM Node

Let us first create a graph with a single node, which performs tool calling. To do this, we create a node function, tool\_calling\_llm, that uses the input parameter, MessagesState, to invoke the LLM and return the message containing the response. (We have already learned about the special MessagesState class in Chapter 10.)

## Cht Toolltt PtclP

We then follow the regular steps of creating the graph with this node and visualizing it. Finally, we invoke it with a HumanMessage input to sell multiple stocks. The output message is printed using the pretty\_print() method, which shows that AIMessage contains multiple tool call details:

```python
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END, MessagesState
from langchain.messages import HumanMessage
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [1lm_with_tools.invoke(state["messages"])]}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_edge("tool_calling_llm", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
messages = graph.invoke({"messages": HumanMessage(content="Buy 19 shares of
Microsoft and sell 5 stocks of Apple")})
### Print Messages
462
```

```yaml
Ai Message
Tool Calls:
buy_stock (cal1_zrg0bkKEQf5bFg6M1seV1RFj)
Call ID: call_zrg0bkKEQf5bFg6M1seV1RFj
Args:
name: Microsoft
qty: 19
sell_stock (call_zpcE7jJtK4eiMf2r1nELHgyg)
Call ID: call_zpcE7jJtK4eiMf2r1nELHgyg
Args:
name: Apple
qty: 5
```

```python
for m in messages['messages']:
m.pretty_print()
```

**Output**:

![](images/page_472_image_4.jpg)

```txt
==== Human Message
```

Buy 19 shares of Microsoft and sell 5 stocks of Apple

## Step 2: Add ToolNode for Tool Execution

Now that we have created a node that does tool calling, let us understand how to execute the tools. For this purpose, we create a node function called tool\_node(), which uses the same tool execution approach we learned in the “Tool Execution with LangChain” section above. It executes each tool in tool\_calls in a loop by looking up the tool in the tools\_dictionary.

## Cht Toolltt PtclP

This node is added just below the tool\_calling\_llm node in the graph. When the graph is invoked with an input to sell multiple stocks, in the output messages, we can see two ToolMessage corresponding to the two tool calls:

```python
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain.messages import HumanMessage
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Create Dictionary of Tools for Lookup
tools_dictionary= {tool.name: tool for tool in tools}
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [11m_with_tools.invoke(state["messages"])]}
### Tool Execution Node
def tool_node(state: MessagesState):
result = []
for tool_call in state["messages"][-1].tool_calls:
### Fetch Tool from Dictionary
tool_fn = tools_dictionary[tool_call["name"]]
### Execute Tool
tool_msg = tool_fn.invoke(tool_call)
### Append ToolMessage to messages list
result.append(tool_msg)
```

```lua
return {"messages": result}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tool_node", tool_node)
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_edge("tool_calling_llm", "tool_node")
graph_builder.add_edge("tool_node", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
messages = graph.invoke({"messages": HumanMessage(content="Buy 19 shares of
Microsoft and sell 5 stocks of Apple")})
### Print Messages
for m in messages['messages']:
m.pretty_print()
```

**Output**:

![](images/page_474_image_3.jpg)

```txt
Ai Message
Tool Calls:
buy_stock (cal1_vPiDsC5sM30Y6xAE2bNPWjOn)
Call ID: call_vPiDsC5sM30Y6xAE2bNPWjOn
Args:
name: Microsoft
qty: 19
sel1_stock (cal1_8CTgJPboAXgPmrVSBBJTrtnA)
Call ID: call_8CTgJPb0AXgPmrVSBBJTrtnA
Args:
name: Apple
qty: 5
Tool Message
Name: buy_stock
Successfully purchased 19 shares of Microsoft.
Tool Message
Name: sell_stock
Successfully sold 5 shares of Apple.
```

## Cht Toolltt PtclP

```rst
==========================
```

Buy 19 shares of Microsoft and sell 5 stocks of Apple

## Step 3: Add a Tool Condition

You should have realized by now that the graph created in the previous step lacks a condition to check whether the response from the LLM contains tool\_calls or not.

To address this, we add a conditional edge that uses the check\_tool\_condition() function to determine whether execution should go to the tool\_node or the END node. Internally, check\_tool\_condition() checks the last message from the LLM for any tool\_ calls block. If it finds a tool\_calls block, it returns a tool\_node; otherwise, it returns an END node, indicating to which node execution should flow.

From the visualization in the output, you should be able to understand this setup. This time, we invoke the graph with a general question about the P/E ratio of the stock market. Hence, the execution goes directly from the tool\_calling\_llm node to the END node. This is evident from the message output, which contains only AIMessage with answer and no ToolMessage:

```python
from IPython.display import Image, display
from typing import Literal
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain.messages import HumanMessage
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Create Dictionary of Tools for Lookup
tools_dictionary= {tool.name: tool for tool in tools}
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [11m_with_tools.invoke(state["messages"])]}
### Tool Execution Node
def tool_node(state: MessagesState):
result = []
for tool_call in state["messages"][-1].tool_calls:
### Fetch Tool from Dictionary
tool_fn = tools_dictionary[tool_call["name"]]
### Execute Tool
tool_msg = tool_fn.invoke(tool_call)
### Append ToolMessage to messages list
result.append(tool_msg)
```

## Cht Toolltt PtclP

```lua
return {"messages": result}
### Tool Execution Node
def check_tool_condition(state: MessagesState) -> Literal["tool
node", END]:
### Fetch last LLM message
messages = state["messages"]
last_message = messages[-1]
### If last LLM message contains a tool call, then goto tool_nod
if last_message.tool_calls:
return "tool_node"
### Else goto END
return END
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tool_node", tool_node)
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_conditional_edges(
"tool_calling_llm",
check tool condition,
["tool_node", END]
)
graph_builder.add_edge("tool_node", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
```

```txt
==== Human Message
```

messages = graph.invoke({"messages": HumanMessage(content="Explain P/E Ratio in one line")})

\## Print Messages

## Output:

![](images/page_478_image_5.jpg)

Explain P/E Ratio in one line

```txt
== Ai Message
```

The P/E ratio, or price-to-earnings ratio, measures a company's current share price relative to its earnings per share, indicating how much investors are willing to pay for each dollar of earnings.

## Tool Execution with Prebuilt LangGraph

To make the tool execution process easier for you, LangGraph provides prebuilt modules, “ToolNode” and “tools\_condition”, out of the box. ToolNode and tools condition correspond to the tool\_node and check\_tool\_condition functions we wrote from scratch in the section above. By using these prebuilt modules, you don’t have to worry about the internal nitty-gritty of tool execution.

## Cht Toolltt PtclP

Both these modules can be imported from the langgraph.prebuilt package, and overall, the graph design remains the same, as shown in the code below.

**Caution** To use LangGraph’s prebuilt components—ToolN condition—it is required to use MessagesS ToolNode node as “tools."Otherwise, the internal workings of these components will break.

```python
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
### ...(LLM and Tool Initialization same as earlier)...
### Create Tool List
tools = [stock_price, buy_stock, sell_stock]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [1lm_with_tools.invoke(state["messages"])]}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tools", ToolNode(tools))
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_conditional_edges(
```

```python
Cht Toolltt PtclP
"tool_calling_1lm",
tools_condition,
graph_builder.add_edge("tools", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
messages = graph.invoke({"messages": HumanMessage(content="Buy 19 shares of
Microsoft and sell 5 stocks of Apple")})
### Print Messages
for m in messages['messages']:
m.pretty_print()
```

**Output**:

![](images/page_480_image_2.jpg)

Buy 19 shares of Microsoft and sell 5 stocks of Apple

```txt
Cht Toolltt PtclP
```

```yaml
Tool Calls:
buy_stock (cal1_vPiDsC5sM30Y6xAE2bNPWjOn)
Call ID: call_vPiDsC5sM30Y6xAE2bNPWjOn
Args:
name: Microsoft
qty: 19
sel1_stock (cal1_8CTgJPbo0AXgPmrVSBBJTrtnA)
Call ID: call_8CTgJPb0AXgPmrVSBBJTrtnA
Args:
name: Apple
qty: 5
Tool Message
```

```txt
Name: buy_stock
```

Successfully purchased 19 shares of Microsoft.

```txt
===== Tool Message
```

```txt
Name: sell_stock
```

```txt
Successfully sold 5 shares of Apple.
```

## Built-In Tools in LangChain

LangChain also provides various built-in tools out of the box for usage. Some of these tools have been created by the community and others by third-party integration partners of LangChain. Since a tool depends on the underlying provider, you will find both free and paid tools.

Besides tools, LangChain also offers various toolkits, which are nothing but a collection of related tools. Overall, you can find 100+ tools/toolkits in LangChain ready to use. Some of the popular categories of tools are

Search engines

Web browsing

Productivity

Database

…and more

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">from langchain\_openai import ChatOpenAI</span></small>

**Note** It is not possible for us to go through all the built-in tools. It is recommended that you check LangChain’s documentation to select the right builtin tool for your requirements.

The way to use these built-in tools is the same as we learned in the earlier sections. Let us see with the example of the Tavily Search Engine Tool.

## Tavily Search Tool

We have already seen Tavily Search in Chapter 9, where we explored third-party Retrievers. We can also use this official Tavily integration as a Langchain tool.

## Prerequisite

Before proceeding, make sure you have generated the Tavily Search API key by creating your account on their platform. Also, you should have the following LangChain Tavily package:

pip install langchain-tavily

## Example

In this example, we import TavilySearch from the langchain\_tavily package and initialize it. We then bind it as a tool to an OpenAI LLM and invoke it with a question about the current stock price of IBM. In the output, we print the tool\_calls block of the LLM response, which contains the tool calling details for Tavily Search.

**Note** We can use these tool\_calls details to execute the Tavily Tool using the same process we learned in the earlier section. We are not showing it here, but we recommend that you try it on your own.

import os

<small><span class="docvortex-page-footnote" data-block-type="page_footnote" style="color:#6b7280">from dotenv import load\_dotenv</span></small>

## Cht Toolltt PtclP

```python
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
os.environ['TAVILY_API_KEY'] = os.getenv("TAVILY_API_KEY")
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Initialize Tavily Tool
tavily_tool = TavilySearch(max_results=5)
### Create Tool List
tools = [tavily_tool]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Invoke LLM with Tools
response = llm_with_tools.invoke("What is the current stock price of IBM?")
### Response Output
print(response.tool_calls)
Output:
[{'name': 'tavily_search',
'args': {'query': 'current stock price of IBM', 'topic': 'finance'},
'id': 'call_dfP31bQJjgJvoIixQrhLOccv',
'type': 'tool_call'}]
```

## Model Context Protocol (MCP)

Model Context Protocol (MCP) became a new trend throughout 2025 in the Agentic AI landscape. This isn’t just a hyped buzzword but a much-needed protocol that is helping to organize the space of tools for agents. In this section, we will build a foundational understanding of MCP.

**Note** MCP is emerging as a separate sub-field in itself within the overall field of Agentic Al. Although it is not possible to cover every aspect of MCP in this book we will ensure you understand it well enough to start using it for your A application.

## Motivation for MCP

During 2023–2024, people were creating agents and their tools together as part of a single system. This led to a closed ecosystem where various agents existed with their own tools in silos. The type of communication between agents and tools used to vary from system to system. Due to this tight coupling with their own agent, it was challenging or impossible to reuse tools for other agents.

This situation is illustrated in Figure 11-3, where each agent has its own set of tools. Observe that the purpose of certain tools is the same, but they are created differently for each agent—for example, Online Search (Research Agent) and Web Search (Assistant Agent). It would have been nice if we had a standard tool for online search that could be reused across different agents. This is where MCP comes into the picture.

![](images/page_484_image_5.jpg)

![](images/page_484_image_6.jpg)

![](images/page_484_image_7.jpg)

Figure 11-3. Tight coupling between agents and tools before MCP

## What Is MCP

Model Context Protocol (MCP) is an open standard for communication between agents and external systems. This was open-sourced by Anthropic in November 2024 and has since gained immense popularity within the Agentic AI community.

## Note MCP is not a framework but just a standard protocol for communication. However, SDKs are available in popular languages, making it easier to implement MCP.

The external system is formally called the MCP server, which can host the following objects:

**Tools**: These are functionalities or actions that an agent can perform. (We have already covered tools in the earlier sections.)

**Resources**: These are data files that an agent can fetch as context.

**Prompt Templates**: These are reusable prompt templates that an agent can use to execute prompts.

**Note** MCP is popular mostly for tools. We would not cover resources and the prompt template as part of MCP

As shown in Figure 11-4, using Model Context Protocol, an agent can connect to an MCP server to discover tools, resources, and prompt templates and use them as “context” for its underlying “LLM.”

![](images/page_485_image_10.jpg)

Figure 11-4. Model Context Protocol (MCP)

## Advantages of MCP

So what is so special about the setup done with MCP? To understand the advantages MCP brings to the table, let us consider an analogy between MCP and USB, which is commonly used to explain it to beginners.

## USB Analogy

Many years ago, electronic devices like computers, laptops, TVs, etc. used to have ports that were compatible with specific types of devices (e.g., mouse, keyboard, printer, display) or even with specific manufacturers (e.g., Apple). Many device sets used to exist in their own closed ecosystems due to a lack of cross-compatibility. It was not uncommon for laptops and computers to have many different types of ports.

Now, most of these ports have been replaced by USB ports, which are the common industry standard. For example, in modern laptops, you will only see USB ports to plug in devices like a mouse, keyboard, or flash drive. Similarly, you can plug these devices into any other laptop. Basically, USB has helped to bring cross-compatibility between different electronic manufacturers. This is illustrated in Figure 11-5.

![](images/page_486_image_6.jpg)

![](images/page_486_image_7.jpg)

Figure 11-5. Analogy of USB cross-compatibility

## MCP Standardization

Just as USB provided hardware standardization, MCP provides standardization between agents and the tools ecosystem. With MCP as a common protocol, it is now possible for multiple agents to connect to an MCP server and use its tool independently. Similarly, you can also connect an agent with multiple MCP servers to use their tools. Figure 11-6 illustrates such setups.

![](images/page_487_image_1.jpg)

Figure 11-6. Cross-compatibility between agents and MCP servers

Basically, due to MCP, you can now plug and play between agents and MCP servers as per your requirement.

Let us also see how MCP can improve the setup of agents and tools we saw in Figure 11-3 of the “Motivation for MCP” section earlier.

Here we have resolved tight coupling between agents and tools by organizing tools into two separate MCP servers—one for internet-related tools and the other for emailrelated tools (Figure 11-7). The three agents can now independently connect to these MCP servers to discover tools and execute them using MCP.

![](images/page_487_image_6.jpg)

Figure 11-7. Organized implementation of agents and tools in the MCP servers

MCP has become so popular now that many product companies are exposing their functionalities as tools through the MCP server. This allows any authorized Agentic application to connect to their MCP server and call their tool. This revolution has also led to the emergence of startups and MCP marketplaces where you can discover readyto-use tools for your agents.

## Understanding Fundamentals of MCP

Let us now learn some fundamental concepts of MCP in this section, which will help you implement the code examples later in the chapter.

## Architecture and Key Components

Figure 11-8 shows a typical architecture of an MCP implementation in an Agentic application.

![](images/page_488_image_6.jpg)

Figure 11-8. MCP architecture

## Cht Toolltt PtclP

Let us first understand the key technical components seen in this diagram:

**MCP Server**: It is an external system that contains tools, resources, and prompts independent of any agents. MCP servers can be of two types:

**Local**: They are placed in the same environment as the agent.

**Remote**: They are hosted on a remote server outside the agent’s environment.

**MCP Host**: This represents the application consisting of agents that want to interact with an external tool.

**MCP Client**: This component maintains a connection and facilitates overall interaction with the MCP server on behalf of the MCP host.

## MCP Layers

Model Context Protocol consists of the following two main layers, as depicted in Figure 11-8:

**Data Layer**: This layer uses the JSON-RPC 2.0 protocol to define messages exchanged between the MCP server and MCP Client.

**Transport Layer**: This layer defines the protocol used to communicate messages between the MCP server and the MCP Client. It supports two types of transport protocols:

**STDIO**: This stands for Standard Input/Output and is used for communication between the local MCP server and MCP client.

**Streamable HTTP**: This uses HTTP (Hypertext Transfer Protocol) to communicate between the remote MCP server and the MCP client. Optionally, it also supports streaming via Server-Side Events (SSE).

## Communication Steps

At its core, MCP follows the client–server architecture for communication as follows:

1. The MCP host initializes an MCP client to start communication with a particular MCP server. If the host needs to connect with multiple MCP servers, then multiple MCP clients should be initialized correspondingly.

2. The MCP client establishes an initial connection to the MCP server using the connection details configured by the host.

3. Next, the MCP client performs discovery of tools, resources, and prompt templates available in the MCP server.

4. Finally, the MCP client registers all capabilities available on the MCP server and makes them available to the LLM Agent within the MCP host.

5. Specifically, for tools, from here onward the LLM can start performing tool calling, as learned in the earlier section.

**Note** We have provided a very simplified version of how MCP lot is going on under the hood. However, this simple explanation is good enough for you to now see practical examples in the next section.

## Working with MCP in LangChain

In this section, we will see how to build MCP servers and MCP clients using LangChain. We will also see how we can integrate MCP seamlessly in the tool calling and execution process we learned using LangChain and LangGraph.

## LangChain MCP Adapter

To implement MCP, the official SDKs are available in many popular programming languages. Specifically for Python, FastMCP is the official SDK for MCP.

However, LangChain does not provide its own MCP implementation. Instead, it provides a package langchain-mcp-adapters, which makes tools defined with FastMCP compatible with LangChain. As a result, you can use FastMCP tools just like LangChain tools in your LangGraph Agents.

**Important** The langchain-mcp-adapters package does not let you create MCP servers. You would still have to use FastMCPP The LangChain A P why this package is named “adapters.”

Figure 11-9 explains the functionality of the LangChain MCP Adapter we discussed above.

![](images/page_491_image_3.jpg)

Figure 11-9. LangChain MCP Adapter

## Installing the LangChain MCP Adapters Package

The langchain-mcp-adapters package is not installed by default with the main LangChain package. You have to install it separately, as shown below:

pip install langchain-mcp-adapters

When you install langchain-mcp-adapters, it also downloads and installs the FastMCP package, which can be used for building MCP servers.

## Creating MCP Servers with FastMCP

In this section, we will explain to you how to create MCP servers using FastMCP with both STDIO and Streamable HTTP protocols, which we discussed in the earlier section.

## MCP Server with STDIO Protocol

For this example, to build an MCP server, we reuse the three stock market tools we worked with in the earlier example.

**Note** Copy this into a separate file called stock\_market\_mcp\_server.py and save it in the same local path. D N

In the code, we first import the FastMCP module from the mcp.server.fastmcp package and then use it to initialize an MCP server called “stock\_server”. Next, we create three identical functions for the stock market and put the MCP tool decorator (@mcp. tools()) on each of them. Finally, we configure this MCP server to run with the STDIO transport protocol.

Since this server is using STDIO protocol, you don’t have to explicitly run it, as the tool calling by the client will happen locally. (We will show this soon in the upcoming section.)

######### stock\_market\_mcp\_server.py #########

```python
import random
from mcp.server.fastmcp import FastMCP
### Initialize MCP Server
mcp = FastMCP("stock_server")
### ------ Add Tools ------
@mcp.tool()
def stock_price(name: str) -> int:
I u I
Fetches the current market price of a stock.
Parameters
name : str
The name of the stock.
Returns
```

```txt
Cht Toolltt PtclP
float
The current stock price (in USD).
II I II
price = round(random.uniform(10, 500), 2)
return price
@mcp.tool()
def buy_stock(name: str, qty: int) -> str:
I u "
This function buys a specific quantity of a stock.
Parameters
name : str
The name of the stock to buy.
qty : int
The number of shares to purchase.
Returns
str
Feedback on stock purchase success or failure.
II I II
return f"Successfully purchased {qty} shares of {name
@mcp.tool()
def sell_stock(name: str, qty: int) -> str:
II I II
This function sells a specific quantity of a stock.
Parameters
name : str
The name of the stock to sell.
qty : int
The number of shares to sell.
```

```txt
######### news_mcp_server.py #########
```

```python
Returns
str
Feedback on the stock sales success or failure.
return f"Successfully sold {qty} shares of {name}."
### Run MCP Server
if __name__ == "__main__":
mcp.run(transport="stdio")
```

## MCP Server with Streamable HTTP Protocol

In this example, we create an MCP server with a single tool called get\_company\_news(), which takes the company name as input and returns simulated news about its stock market performance.

**Note** Copy this into a separate file called news\_mcp\_server.py and save it in the same local path. D N

All the steps followed here are the same as we did for the previous MCP server; however, here we specify the transport protocol as “streamable-http” in mcp.run():

```python
import random
from mcp.server.fastmcp import FastMCP
### Initialize MCP Server
mcp = FastMCP("news_server")
### ------ Add Tools ------
@mcp.tool()
def get_company_news(company: str) -> str:
Fetch news updates for a given company.
```

```txt
Cht Toolltt PtclP
```

```python
Args:
company (str): Name of the company for which the news is requested
Returns:
str: A two-sentence news update describing the company's current
situation.
" n "
positive_news = (
f"{company} is performing exceptionally well this quarter.
"Analysts predict its stock price is likely to rise."
)
negative_news = (
f"{company} is facing challenges in the current market
environment. "
"Experts say its stock price is trending downward."
)
return random.choice([positive_news, negative_news])
### Run MCP Server
if __name__ == "__main__":
mcp.run(transport="streamable-http")
```

After saving the code in a separate news\_mcp\_server.py file, open a terminal in the same local path and run the command below to start this MCP server. You will see an output like below, which means your MCP server is now available at [http://127.0.0.1:8000](http://127.0.0.1:8000/) and other MCP clients can now connect to it remotely:

```batch
python news_mcp_server.py
```

## Output:

```txt
INFO: Started server process [79865]
INFO: Waiting for application startup.
[11/27/25 08:20:37] INFO StreamableHTTP session manager
started streamable_http_manager.py:110
INFO: Application startup complete.
INFO: Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

## Creating an MCP Client with the LangChain MCP Adapter

The easiest way to create an MCP client with the LangChain MCP Adapter is by using MultiServerMCPClient. As the name suggests, this can be used to create an MCP client for connecting to multiple MCP servers. (You can also use it for connecting to a single MCP server.)

Let us understand this with an example.

## MultiServerMCPClient Example

In this example, we start by importing the MultiServerMCPClient module from the langchain\_mcp\_adapters.client package. We then initialize MultiServerMCPClient with two connections—“stock” and “news—corresponding to the stock market and news MCP servers we created in the previous section.

## Note To connect to only one MCP connection detail.

Notice that the connection details in MultiServerMCPClient vary according to the transport type of the MCP server (stdio/streamable\_http). Also, please ensure that the remote MCP server for news is running.

We can now use the get\_tools() method of the MultiServerMCPClient instance to fetch the list of tools available in both MCP servers. Since, by design, communication between the MCP client and server happens asynchronously, we use the await keyword with the get\_tools() method.

Finally, we print the tool lists fetched from the MCP servers. In the output, we can see that the tools are of LangChain Tool types. From here on, we can use these tools normally with the LangChain and LangGraph ecosystem we saw earlier:

from langchain\_mcp\_adapters.client import MultiServerMCPClient

```python
### Initialize MultiServerMCPClient
client = MultiServerMCPClient(
{
"stock": {
"transport": "stdio",
"command": "python",
```

```python
Cht Toolltt PtclP
"args": ["stock_market_mcp_server.py"],
},
"news": {
"transport": "streamable_http",
## Ensure your MCP server is running on port 8000
"ur1": "http://1ocalhost:8000/mcp",
}
)
### Get Tools from MCP Servers client is connected to
tools = await client.get_tools()
### Print Tools
print(tools)
```

## Output:

```txt
[StructuredTool(name='stock_price', description='\nFetches the current
market price of a stock.\n\nParameters\n--- ----\nname : str\n
name of the stock.\n\nReturns\n-------\nfloat\n
(in USD).\n', args_schema={'properties': {'name': {'title': 'Name', 'type':
'string'}}, 'required': ['name'], 'title': 'stock_priceArguments', 'type':
object'}, response_format='content_and_artifact', coroutine=<function
convert_mcp_tool_to_langchain_tool.<locals>.call_tool at 0x1054dfce0>),
StructuredTool(name='buy_stock', description='\nThis function buys
a specific quantity of a stock.\n\nParameters\n-- \nname :
str\n The name of the stock to buy.\n\nqty : int\n The number
of shares to purchase.\n\nReturns\n-------\nstr\n
stock purchase success or failure.\n', args_schema={'properties':
{'name': {'title': 'Name', 'type': 'string'}, 'qty': {'title': 'Qty',
'type': 'integer'}}, 'required': ['name', 'qty'], 'title': 'buy_
stockArguments', 'type': 'object'}, response_format='content_and_artifact',
coroutine=<function convert_mcp_tool_to_langchain_tool.<locals>.call_tool
at 0x128296160>),
```

```python
StructuredTool(name='sell_stock', description='\nThis function sells
a specific quantity of a stock.\n\nParameters\n-- ---\nname :
str\n The name of the stock to sell.\n\nqty : int\n The number of
shares to sell.\n\nReturns\n-------\nstr\n
success or failure.\n', args_schema={'properties': {'name': {'title':
'Name', 'type': 'string'}, 'qty': {'title': 'Qty', 'type': 'integer'}},
'required': ['name', 'qty'], 'title': 'sell_stockArguments', 'type':
object'}, response_format='content_and_artifact', coroutine=<function
convert_mcp_tool_to_langchain_tool.<locals>.call_tool at 0x128297e20>),
```

```python
StructuredTool(name='get_company_news', description="\nFetch news update
for a given company.\n\nArgs:\n
for which the news is requested.\n\nReturns:\n
news update describing the company's current situation.\n", args
schema={'properties': {'company': {'title': 'Company', 'type': 'string'}},
'required': ['company'], 'title': 'get_company_newsArguments', 'type':
'object'}, response_format='content_and_artifact', coroutine=<function
convert_mcp_tool_to_langchain_tool.<locals>.call_tool at 0x128297380>)]
```

Optionally, you can also fetch tools for a specific MCP server, like below:

```python
### Fetch Tools only from Stock MCP Server
stock_tools = await client.get_tools(server_name="stock")
### Fetch Tools only from News MCP Server
news_tools = await client.get_tools(server_name="news")
```

## Using LangGraph in the MCP Architecture

Now that we have learned the basic implementation of MCP, let us see how we can seamlessly use the LangGraph Agent with the MCP architecture, as shown in Figure 11-9.

## Example

For this example, we will again use the two MCP servers we created earlier for the stock market and news. Here, we are stitching together the code from the LangGraph tools and LangChain MCP Adapter examples we saw earlier.

We create an MCP client using MultiServerMCPClient to connect to the two MCP servers and get tools. Then we use these tools to bind with an OpenAI LLM and create the same graph design we learned in the “Tool Execution with LangGraph” section.

Finally, we execute the graph with an input that executes the stock\_price tool from the stock market MCP server, as evident from the output:

```python
import os
from dotenv import load_dotenv
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Initialize MultiServerMCPClient
client = MultiServerMCPClient(
{
"stock": {
"transport": "stdio",
"command": "python",
"args": ["stock_market_mcp_server.py"],
},
"news": {
```

```python
"transport": "streamable_http",
## Ensure your MCP server is running on port 8000
"ur1": "http://1ocalhost:8000/mcp",
}
}
)
### Get Tools from MCP Servers client is connected to
tools = await client.get_tools()
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [1lm_with_tools.invoke(state["messages"])]}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tools", ToolNode(tools))
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_conditional_edges(
"tool_calling_1lm",
tools_condition,
)
graph_builder.add_edge("tools", END)
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
### Invoke Graph
```

```txt
Cht Toolltt PtclP
```

messages = await graph.ainvoke({"messages": HumanMessage(content="What is price of Google stocks?")})

```txt
### Print Messages
for m in messages['messages']:
m.pretty_print()
```

**Output**:

![](images/page_501_image_4.jpg)

```txt
=== Human Message
```

What is price of Google stocks?

```yaml
Ai Message
Tool Calls:
stock_price (call_jBjeNxde69ienwVYXokJWA06)
Call ID: call_jBjeNxde69ienwVYX0kJWA06
Args:
name: Google
Tool Message
Name: stock_price
```

319.76

Let us invoke this graph with another input, and this time it executes get\_company\_ news from the other news server:

```txt
### Invoke Graph
messages = await graph.ainvoke({"messages": HumanMessage(content="What are
market sentiments of Google stocks?")})
```

```txt
### Print Messages
for m in messages['messages']:
m.pretty_print()
```

```txt
Output
== Human Message ==
```

What are the market sentiments of Google stocks?

```txt
Ai Message ==
Tool Calls:
get_company_news (cal1_YvkutFMLL8zToyEAgItcGZMy)
Call ID: call_YvkutFMLL8zToyEAgItcGZMy
Args:
company: Google
= Tool Message
```

Google is performing exceptionally well this quarter. Analysts predict its stock price is likely to rise.

## ReACT Agents

We started this chapter by discussing how the October 2022 paper “ReAct: Synergizing Reasoning and Acting in Language Models” by Shunyu Yao et al. inspired the rise of tools and ReACT Agents. Let us now circle back to understand how we can practically implement a ReACT Agent using all that we have learned so far in this chapter.

## Understanding ReACT Agents

ReACT Agents are the most popular type of agent because they can autonomously execute tools to interact with the external world. ReACT stands for “Reasoning” and “Action,” which are the main traits of such agent types.

**Note** A ReACT Agent is essentially an LLM with tools that we have already learned about in this chapter.

## Architecture of a ReACT Agent

Figure 11-10 illustrates the architecture of a typical ReACT Agent.

![](images/page_503_image_4.jpg)

Figure 11-10. ReACT Agent architecture

Let us understand how a ReACT Agent works:

1. The ReACT Agent receives user input and applies “Reasoning” to decide whether to take any action by calling tools.

2. If needed, it then takes “Action” by calling tools, and the outputs of tool executions are sent back to the agent for observation.

3. If the agent still believes more tool calls are needed to fulfil the user’s request, it again performs additional tool calls and receives execution details.

4. This loop of tool calling stops when the agent is satisfied that no further Actions are needed. At this point, it draws a conclusion and sends the output to the user and ends the flow.

## Does It Not Look Familiar?

If you look at the above architecture of a ReACT Agent, does it not look a bit familiar to you? First of all, we already covered this from a different perspective of tool execution in Figures 11-1 and 11-2 at the start of this chapter.

Second, if you compare the graph visualization in the tool execution example’s code, you will observe that it is almost identical to the ReACT Agent architecture we explained above. The only difference is that in the tool execution code, we are ending the flow from the tool node to the END node. But in the ReACT Agent architecture, it is expected that the output from tool execution should be returned to the agent as feedback.

Hence, to implement the ReACT Agent, we just have to make small adjustments in the tool execution code. Instead of adding the edge from “tools” to the “END” node, we have to add an edge from “tools” to the “tool\_calling\_llm” node as a feedback loop to the LLM.

This change is illustrated in Figure 11-11.

![](images/page_504_image_7.jpg)

Figure 11-11. ReACT Agent implementation strategy

## Implementation of the ReACT Agent

To implement the ReACT Agent, let us use the last code example from the “Model Context Protocol (MCP)” section and modify its StateGraph design to implement the changes we discussed in the previous section. Ensure that both the MCP servers we set up earlier are accessible.

When we visualize it, you can observe that the graph now follows the ReACT Agent architecture:

```python
import os
from dotenv import load_dotenv
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.graph import MessagesState
from langchain.messages import HumanMessage
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Initialize MultiServerMCPClient
client = MultiServerMCPClient(
{
"stock": {
"transport": "stdio",
"command": "python",
"args": ["stock_market_mcp_server.py"],
},
"news": {
"transport": "streamable_http",
```

```txt
## Ensure your MCP server is running on port 8000
"ur1": "http://1ocalhost:8000/mcp",
}
}
### Get Tools from MCP Servers client is connected to
tools = await client.get_tools()
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tools)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [11m_with_tools.invoke(state["messages"])]}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tools", ToolNode(tools))
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_conditional_edges(
"tool_calling 11m",
tools_condition,
)
graph_builder.add_edge("tools", "tool_calling_llm")
### Compile Graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

**Output**:

![](images/page_507_image_2.jpg)

## Invoke the Graph

Let us now invoke this ReACT Agent graph with a sophisticated question. Here, we ask the agent to conduct market research and recommend whether I should purchase Tesla stock by selling ten NVIDIA shares. Notice that it performs a series of tool executions and returns a detailed analysis and recommendation. This shows how powerful the ReACT Agents are:

```txt
### Invoke Graph
messages = await graph.ainvoke({"messages": HumanMessage(content="Should I
purchase Tesla stocks by selling my 10 stocks of NVIDIA? Please do market
analysis and give me recommendation?")})
```

```txt
### Print Messages
for m in messages['messages']:
m.pretty_print()
```

**Output**:

```txt
==== Human Message
```

Should I purchase Tesla stocks by selling my 10 stocks of NVIDIA? Please do market analysis and give me recommendation?

```txt
Ai Message =
Tool Calls:
stock_price (cal1_5sYPoc2ZezmPOayJ7d8QVWPt)
```

```yaml
Call ID: call_5sYPoc2ZezmPOayJ7d8QVWPt
Args:
name: TSLA
stock price (call e066zqVaVjTNScz8E2Tnsi1Y)
Call ID: call_eO66zqVaVjTNScz8E2Tnsi1Y
Args:
name: NVDA
get_company_news (cal1_ohuzuk92Y13qFovwmtnTd8qq)
Call ID: call_0huzuk92Y13qF0vwmtnTd8qq
Args:
company: Tesla
get_company_news (cal1_0TYTczMqxjdVE39C25sIrEB8)
Call ID: call_0TYTczMqxjdVE39C25sIrEB8
Args:
company: NVIDIA
Tool Message
Name: stock_price
234.44
Tool Message
Name: stock_price
```

78.84

```txt
== Tool Message
```

Name: get\_company\_news

Tesla is performing exceptionally well this quarter. Analysts predict its stock price is likely to rise.

```txt
===== Tool Message
```

Name: get\_company\_news

NVIDIA is facing challenges in the current market environment. Experts say its stock price is trending downward.

```txt
=== ===== Ai Message
```

Here's the analysis based on the current market data:

## ### Company News

## Cht Toolltt PtclP

```markdown
#### Current Stock Prices
- **Tesla (TSLA)**: $234.44
- **NVIDIA (NVDA)**: $78.84
```

\- \*\*Tesla\*\*: Tesla is performing exceptionally well this quarter, and analysts predict its stock price is likely to rise.

\- \*\*NVIDIA\*\*: NVIDIA is facing challenges in the current market

environment, with experts suggesting its stock price is trending downward.

## ### Recommendation

```txt
Given the information:
```

\- Tesla's stock appears to be on an upward trajectory, while NVIDIA is struggling in the market.

\- If you sell your 10 NVDA shares at \$78.84, you would receive approximately \$788.40.

\- You can then consider purchasing Tesla shares with that amount. At \$234.44 per share, you could buy about 3 shares of Tesla (totaling approximately \$703.32), leaving a small balance.

## ### Conclusion

It may be a good idea to sell your NVIDIA stocks and invest in Tesla, considering Tesla's positive outlook and potential for growth. However, it's essential to evaluate your overall investment strategy and risk tolerance before making a decision. Would you like to proceed with the transaction?

## Summary

Here are the key takeaways from this chapter:

Tools are nothing but functions that help agents interact with the external world.

Any Python function can be converted to a tool by using the @tools decorator of LangChain.

We can bind a list of tools to the LLM, and the LLM can perform tool calling based on user input.

The LLM does not execute the tool; it only returns details on which tool to call and the argument values.

Tool execution can be done by using the strategies available in both LangChain and LangGraph.

MCP is an open standard of communication between tools and agents. It helps to create tools in a standard way for reusability across agents.

ReACT Agent is a popular Agent architecture that uses tools to take actions as per the user’s input. It can be implemented easily in LangGraph.

# Checkpointers

## Introduction

In this chapter, we will learn about Checkpointers, which help implement the persistence layer in LangGraph.

By the end of this chapter, you will

• Understand why Checkpointer is needed.

Learn the concept of Checkpointers and how they form the basis of other advanced topics in LangGraph.

Learn about the various Checkpointers offered by LangGraph, along with examples.

## LangGraph Checkpointer

Checkpointer is an important concept in LangGraph that lets you persist the StateGraph’s state during execution. This single concept lays the foundation for other related concepts in LangGraph, such as Time Travel, Memory, and Human-In-The-Loop.

So let us cover the fundamentals of LangGraph Checkpointers in this section.

## Motivation for Checkpointer

To understand what benefits Checkpointer brings to the table, let us first see the shortcomings of not using it in the following example.

**Note** Don’t worry if you do not understand the example of Checkpointer properly in this section. We will cover it in depth in the next section.

## Example of a Graph Without Checkpointer

In this example, we create and compile a graph with a single node consisting of an LLM in the regular way we learned in Chapter 11. There is no Checkpointer implementation here:

```python
import os
from dotenv import load_dotenv
from langchain.messages import HumanMessage
from langchain_openai import ChatOpenAI
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END, MessagesState
### Loading OpenAI API key from env file into an environment variabl
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define llm node function
def llm_node(state: MessagesState):
return {"messages": [11m.invoke(state["messages"])]}
### Create StateGraph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", END)
### Compile graph
graph = graph_builder.compile()
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
504
```

![](images/page_513_image_2.jpg)

## Invoke the Graph with a Question

Let us now invoke the graph and ask a simple question: which is the largest country in the world? In the output, we print the AIMessage from the LLM, which gives the answer “Russia.” There is nothing unusual here!

\## Invoke Graph

```txt
### Print AI Message
response["messages"][-1].pretty_print()
```

**Output**:

```txt
==== Ai Message
```

The largest country in the world by land area is Russia.

## Invoke the Graph with a Follow-Up Question

Now, let us again invoke this graph with a follow-up question and ask about its capital. In the AIMessage output, notice that the LLM is seeking clarification about which country’s capital we are asking for. However, we had implied that we wanted to ask about the capital of Russia based on our previous interaction:

```txt
### Invoke Graph
response = graph.invoke({"messages": [HumanMessage(content="What is its
capital?")]})
```

```markdown
### Print AI Message
response["messages"][-1].pretty_print()
Output
Ai Message
```

Could you please specify which country or region you are asking about?

## So What Is Happening Here?

By default, LangGraph does not save the graph’s state. Hence, its state is lost after the execution of the graph is complete. This is why, in the above example, when we asked the second follow-up question, the LLM lacked context from the previous interaction. As a result, it ended up asking for more clarification.

This setup is not ideal for creating context-aware agents. Hence, to address this scenario, LangGraph provides the Checkpointers feature. Let us see this in the following example.

## Example of a Graph with Checkpointer

The simplest way to implement the LangGraph Checkpointer is to use the InMemorySaver module available in the langgraph.checkpoint.memory package.

In this example, we have designed the graph just like in the previous example. However, we compile this graph with a checkpointer parameter using an InMemorySaver instance:

import os

from dotenv import load\_dotenv

from langchain.messages import HumanMessage

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.graph import StateGraph, START, END, MessagesState

from langgraph.checkpoint.memory import InMemorySaver

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

```m4
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define llm node function
def llm_node(state: MessagesState):
return {"messages": [11m.invoke(state["messages"])]}
### Create StateGraph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", END)
### Initialize Checkpointer
checkpointer = InMemorySaver()
### Compile graph
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
```

## Invoke the Graph with a Question

Let us now invoke the graph with the same question: which country is the largest in the world? But before this, we define a configuration with “thread\_id” set to “1” and pass it as a config parameter to the invoke() method.

In the output, we get the expected response just like before:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "1"}}
### Invoke Graph
response = graph.invoke({"messages": [HumanMessage(content="Which is the
largest country in the world?")]}, config=config)
### Print AI Message
response["messages"][-1].pretty_print()
```

```txt
Chapter 12 Chec
Output:
= = Ai Message
```

The largest country in the world by land area is Russia.

## Invoke the Graph with a Follow-Up Question

Now, let us ask the follow-up question regarding its (i.e., Russia’s) capital by passing the same thread\_id value as config. This time, the model has returned the correct answer: Moscow is the capital of Russia!

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "1"}}
### Invoke Graph
response = graph.invoke({"messages": [HumanMessage(content="What is its
capital?")]}, config=config)
### Print AI Message
response["messages"][-1].pretty_print()
Output:
Ai Message
```

The capital of Russia is Moscow.

## So What Is Happening Here?

Let us dig deeper and print all available messages from the last response using the snippet below. Observe that the output contains messages from both the first and second follow-up invocations of the graph:

```python
### Print Messages
for msg in response['messages']:
msg.pretty_print()
```

## Output:

```txt
Human Message =========================
```

```txt
Which is the largest country in the world?
== Ai Message
```

The largest country in the world by land area is Russia.

```rst
==========================
```

```txt
What is its capital?
== Ai Message =
```

The capital of Russia is Moscow.

So what happened is that the InMemorySaver checkpointer (which we used to compile the graph) saved the graph’s state from the first interaction. This was internally passed as context during the second interaction, which helped the LLM to answer follow-up questions correctly.

The above examples clearly show the benefits of using Checkpointer in LangGraph. Let us now deep dive into it in the next section.

## Fundamentals of Checkpointer

In this section, we will cover the fundamental concepts and methods you should know while working with LangGraph Checkpointer.

## Superstep

In LangGraph, the execution of nodes at each level constitutes a “Superstep.” Sequential nodes are executed in their individual Supersteps, whereas nodes placed in parallel branches are executed as part of a single Superstep. This is illustrated in Figure 12-1.

![](images/page_518_image_1.jpg)

Figure 12-1. Superstep in LangGraph

The flow advances to the next Superstep only after the execution of the previous Superstep completes. If there are multiple nodes in parallel, the flow advances to the next Superstep only when the execution of all nodes at that level is complete. A Superstep is essentially a unit of execution in LangGraph.

## Note A Superstep is not a Checkpointer-specific concept but a fundamental way of how LangGraph works. T Checkpointer operates.

## Checkpoint

When a graph is compiled with a Checkpointer, it starts saving the graph’s state as a Checkpoint at every Superstep during execution. Each Checkpoint saves the following information of the state in an object called StateSnapshot:

**values**: The values of the state schema at that superstep.

• **config**: The configuration done for the checkpoint.

**metadata**: The metadata of the checkpoint for that superstep.

**created\_at**: The timestamp of execution of that superstep.

**parent\_config**: The configuration details of the parent node.

**tasks**: It is the object of type PregelTask that contains the details of the next task to be executed.

The Checkpointer persists the Checkpoints either in memory (RAM) or in a database so that they can be referenced at a later point in time. We will see these persistence options available with LangGraph Checkpointer shortly.

The points discussed here are illustrated in Figure 12-2 for better understanding.

![](images/page_519_image_5.jpg)

Figure 12-2. Checkpoints in LangGraph

## Thread

A Thread is a collection of Checkpoints of one or more related executions of the graph. If a graph has been compiled with a Checkpointer, then it is mandatory to pass a unique identifier for “thread\_id” as configuration during the invocation of the graph.

Now, for all subsequent executions of the graph with the same thread\_id, the checkpoints will be tagged with this thread\_id. If the same graph is executed with a different thread\_id, it will maintain its own set of checkpoints.

To better understand this, let us look at Figure 12-3. The graph compiled with Thread\_ID=1 saves checkpoints across multiple executions within a single collection.

When the same graph is compiled with Thread\_ID=2, the checkpoints across multiple executions are saved separately …and so on. This concept serves as the foundation for creating memory sessions for agents, which we will see later in this book.

![](images/page_520_image_2.jpg)

Figure 12-3. Threads in LangGraph

**Note** You can give any value for thread\_id while compiling the graph as long as it helps you to uniquely identify the thread.

## Types of Checkpointers

Apart from the InMemorySaver Checkpointer we saw in the “Motivation for Checkpointer” section, LangGraph provides various Checkpointers compatible with the following databases—SQLite, Postgres, MongoDB, and Redis.

**Important** T IS RA is lost once the application or server is restarted. H prototyping; for production implementation, you should use Checkpointers that save state to a database.

Table 12-1 lists the Checkpointers available in LangGraph, along with the package that you have to install to get started. Notice that you also have an option for the async version of the same checkpointers.

Table 12-1. Different Types of Checkpointers

| Checkpointer | Standalone Package | Description |
| --- | --- | --- |
| InMemorySaver | N/A. Comes with the core LangGraph package | Saves checkpoints in memory (RAM) |
| SqliteSaver | langgraph-checkpoint-sqlite | Saves checkpoints in the SQLite database |
| AsyncSqliteSaver | langgraph-checkpoint-sqlite | Asynchronously saves checkpoints in the SQLite database |
| PostgresSaver | langgraph-checkpoint-postgres Saves checkpoints in the Postgres | database |
|  |  | AsyncPostgresSaver langgraph-checkpoint-postgres Asynchronously saves checkpoints in the Postgres database |
| MongoDBSaver | langgraph-checkpoint-mongodb Saves checkpoints in the MongoDB | database |
|  |  | AsyncMongoDBSaver langgraph-checkpoint-mongodb Asynchronously saves checkpoints in the |
| RedisSaver | langgraph-checkpoint-redis | MongoDB database Saves checkpoints in the Redis database |
| AsyncRedisSaver | langgraph-checkpoint-redis | Asynchronously saves checkpoints in the |

**Note** It is not possible to cover all the above checkpointers in this book. However, we shall show examples of a few checkpointers that will help you understand how to use them.

## Important Methods

LangGraph provides a few methods on the StateGraph object that allow you to get and update checkpoints using the thread\_id configuration.

Table 12-2 lists these methods along with their async variations. We shall see their functionality in the upcoming sections, where we will see examples of Checkpointers.

Table 12-2. Methods for Working with the State

| Method | Description |
| --- | --- |
| get_state() | T SS checkpoint_id or for the latest checkpoint_id of a given thread_id. |
| aget_state() | T SS particular checkpoint_id or for the latest checkpoint_id of a given thread_id. |
| get_state_history() | T SS particular thread_id. |
| aget_state_history() | T SS graph for a particular thread_id. |
| update_state() | T |
| aupdate_state() | T thread_id. |

**Note** We will cover only the synchronous version of the above methods in this chapter. You can try the asynchronous versions yourself.

## InMemorySaver Checkpointer

InMemorySaver is a basic checkpointer that saves checkpoints in RAM. When the application or server is restarted, the checkpoints are lost. Hence, it is useful only for prototyping and not for production.

**Note** Unlike other Checkpointers in LangGraph, I S separate package installation as it comes in the main LangGraph installation.

## Example of InMemorySaver

We already saw an example of InMemorySaver in the “Motivation for Checkpointer” section earlier. Let us revisit it again with another example to understand the methods listed in Table 12-2.

## Setup

For this example, we create a simple graph with parallel nodes. The first node takes input and doubles it. The next two parallel nodes, respectively, square and cube the number from the first node.

Next, the InMemorySaver (imported from the langgraph.checkpoint.memory package) is initialized and used as a checkpointer to compile the graph. The graph is then visualized so that we understand the next steps clearly:

```python
from typing_extensions import TypedDict
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
### Graph state schema
class State(TypedDict):
input: int
double: int
square: int
cube: int
### -----Define Nodes
def double_node(state: State):
### Doubles the input
return {"double": state["input"]*2}
def square_node(state: State):
### Squares the Double
return {"square": state["double"]*state["double"]}
def cube_node(state: State):
### Cubes the Double
return {"cube": state["double"]*state["double"]*state["double"]}
```

## Chapter 12 Chec

```r
### -----Create Graph
graph_builder = StateGraph(State)
graph_builder.add_node("double_node", double_node)
graph_builder.add_node("square_node", square_node)
graph_builder.add_node("cube_node", cube_node)
graph_builder.add_edge(START, "double_node")
graph_builder.add_edge("double_node", "square_node")
graph_builder.add_edge("double_node", "cube_node")
graph_builder.add_edge("square_node", END)
graph_builder.add_edge("cube_node", END)
### Initialize InMemorySaver Checkpointer
checkpointer = InMemorySaver()
### Compile Graph with InMemorySaver Checkpointer
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Output:

![](images/page_524_image_3.jpg)

## Invoke the Graph

With the above setup complete, let us now invoke the graph twice, with different input and thread\_id values. The results of both executions are printed as output:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m1"}}
### Invoke Graph and Print Output
print("Graph Output for thread_id m1:")
print(graph.invoke({"input": 2}, config=config))
### Define second Thread Configuration
config = {"configurable": {"thread_id": "m2"}}
### Invoke Graph and Print Output
print("\nGraph Output for thread_id m2:")
print(graph.invoke({"input": 7}, config=config))
Output:
Graph Output for thread_id m1:
{'input': 2, 'double': 4, 'square': 16, 'cube': 64}
Graph Output for thread_id m2:
{'input': 7, 'double': 14, 'square': 196, 'cube': 2744}
```

## Get State Method

The get\_state() method of the StateGraph object takes the thread\_id configuration as input and returns the StateSnapshot object for the latest checkpoint\_id associated with that thread\_id. Alternatively, you can pass the checkpoint\_id in the configuration to fetch its StateSnapshot. This StateSnapshot object contains the graph’s state details.

In the snippet below, we call get\_state() with thread\_id as “m1”, and it returns the StateSnapshot containing details of the first graph invocation. This is confirmed from the value fields inside StateSnapshot that contain data corresponding to the first graph invocation:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m1"}}
### Get current StateSnapshot
print(graph.get_state(config))
```

```txt
Chapter 12 Chec
```

## Output:

```txt
StateSnapshot(values={'input': 2, 'double': 4, 'square': 16, 'cube':
64}, next=(), config={'configurable': {'thread_id': 'm1', 'checkpoint
ns': '', 'checkpoint_id': '1f0d8e7f-bcf1-6224-8002-aad74dbf9d3c'}},
metadata={'source': 'loop', 'step': 2, 'parents': {}}, created_at='2025-
12-14T12:25:32.218213+00:00', parent_config={'configurable': {'thread_id':
'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8e7f-bcee-6650-8001-7dff52
2ffb31'}}, tasks=(), interrupts=())
```

Let us again call get\_state() with thread\_id as “m2”, and you can see that it now returns a StateSnapshot object corresponding to the second graph invocation:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m2"}}
### Get current StateSnapshot
print(graph.get_state(config))
Output:
StateSnapshot(values={'input': 7, 'double': 14, 'square': 196, 'cube':
2744}, next=(), config={'configurable': {'thread_id': 'm2', 'checkpoint
ns': '', 'checkpoint_id': '1f0d8e7f-bcfb-633c-8002-6839a0912175'}},
metadata={'source': 'loop', 'step': 2, 'parents': {}}, created_at='2025-
12-14T12:25:32.222337+00:00', parent_config={'configurable': {'thread_id':
'm2', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8e7f-bcf7-60f2-8001-
d18d1e149a51'}}, tasks=(), interrupts=())
```

## Utility Function to Pretty Print StateSnapshot Details

It is difficult to make out various details inside the StateSnapshot object printed in the previous snippets. To unpack the details clearly, let us create and compile the utility function below, which pretty prints the details inside StateSnapshot:

```txt
def pretty_print_snapshot(snapshot):
print(
"StateSnapshot(\n"
f"values={snapshot.values},\n'
f"next={snapshot.next},\n'
```

```javascript
f"config={snapshot.config},\n"
f"metadata={snapshot.metadata},\n"
f"created_at='{snapshot.created_at}',\n"
f"parent_config={snapshot.parent_config},\n'
f"tasks={snapshot.tasks}\n",
")"
```

## Details Inside StateSnapshot

Let us again print the StateSnapshot details for thread\_id “m1” using our custom pretty\_ print function. The details are clearer now than before:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m1"}}
### Pretty Print StateSnapshot
pretty_print_snapshot(graph.get_state(config))
Output:
StateSnapshot(
values={'input': 2, 'double': 4, 'square': 16, 'cube': 64},
next=(),
config={'configurable': {'thread_id': 'm1', 'checkpoint_ns': '',
'checkpoint_id': '1f0d8e7f-bcf1-6224-8002-aad74dbf9d3c'}},
metadata={'source': 'loop', 'step': 2, 'parents': {}},
created_at='2025-12-14T12:25:32.218213+00:00',
parent_config={'configurable': {'thread_id': 'm1', 'checkpoint_ns': '',
'checkpoint_id': '1f0d8e7f-bcee-6650-8001-7dff522ffb31'}},
tasks=()
)
```

As you can see above, StateSnapshot contains the details we covered while explaining the fundamentals of Checkpoints earlier in this chapter.

This StateSnapshot corresponds to the last superstep’s checkpoint, where ‘square node’ and ‘cube\_node’ are placed in parallel. Since there are no nodes to execute after this, the “next” and “task” fields are empty; otherwise, this StateSnapshot would have contained these details for the next node(s) to be executed.

## Get State History Method

The get\_state\_history() method is useful for fetching all StateSnapshots associated with the thread\_id in descending chronological order. This means the latest StateSnapshot will appear at the top. It returns a generator object that can be listed by using list() as shown in the snippet below.

**Note** If you execute the graph multiple times under the same thread\_id, get\_state\_history() will return SS executions. You can try this yourself.

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m1"}}
### Get History of StateSnapshot
list(graph.get_state_history(config))
Output:
[StateSnapshot(values={'input': 2, 'double': 4, 'square': 16, 'cube':
64}, next=(), config={'configurable': {'thread_id': 'm1', 'checkpoint
ns': '', 'checkpoint_id': '1f0d8fe1-efa6-624c-8002-268dc1d781e6'}},
metadata={'source': 'loop', 'step': 2, 'parents': {}}, created_at='2025-
12-14T15:04:00.150364+00:00', parent_config={'configurable': {'thread_id':
'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-efa1-6c10-8001-
e725a65d3bb0'}}, tasks=(), interrupts=()),
StateSnapshot(values={'input': 2, 'double': 4}, next=('square_node',
cube_node'), config={'configurable': {'thread_id': 'm1', 'checkpoint
ns': '', 'checkpoint_id': '1f0d8fe1-efa1-6c10-8001-e725a65d3bb0'}},
metadata={'source': 'loop', 'step': 1, 'parents': {}}, created_at='2025-
12-14T15:04:00.148569+00:00', parent_config={'configurable': {'thread_id':
'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-ef9d-6b06-8000-
c84310897e1e'}}, tasks=(PregelTask(id='ce40e4d6-3a50-ade5-
bb85-7b30ba54fa7e', name='square_node', path=('__pregel_pull', 'square
node'), error=None, interrupts=(), state=None, result={'square': 16}),
PregelTask(id='40cbac30-a910-75f6-af55-199aed62d059', name='cube_node',
```

```python
path=('__pregel_pull', 'cube_node'), error=None, interrupts=(), state=None,
result={'cube': 64})), interrupts=()),
StateSnapshot(values={'input': 2}, next=('double_node',),
config={'configurable': {'thread_id': 'm1', 'checkpoint_ns':
'', 'checkpoint_id': '1f0d8fe1-ef9d-6b06-8000-c84310897e1e'}},
metadata={'source': 'loop', 'step': 0, 'parents': {}}, created_at
='2025-12-14T15:04:00.146902+00:00', parent_config={'configurable':
{'thread_id': 'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-
ef99-6af6-bfff-80c68b845b98'}}, tasks=(PregelTask(id='5d49a4ea-aa68-
ff5f-255a-7998c41dfe55', name='double_node', path=('__pregel_pull',
double_node'), error=None, interrupts=(), state=None, result={'double':
4}),), interrupts=()),
StateSnapshot(values={}, next=('__start__',), config={'configurable':
{'thread_id': 'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-
ef99-6af6-bfff-80c68b845b98'}}, metadata={'source': 'input', 'step': -1,
'parents': {}}, created_at='2025-12-14T15:04:00.145259+00:00', parent
config=None, tasks=(PregelTask(id='ce1d575e-e2ed-5cd8-f354-be3a7a8939cc',
name='__start__', path=('__pregel_pull', '__start__'), error=None,
interrupts=(), state=None, result={'input': 2}),), interrupts=())]
```

## Update State Method

The update\_state() method lets you modify the state values of the StateSnapshot for a given thread\_id and checkpoint\_id.

**Note** This method does not change state values of the StateSnapshot inline for the given checkpoint\_id. I SS checkpoint\_id for the modified state values.

For example, let us modify the values of the second StateSnapshot in the previous state history() output, which has checkpoint\_id ‘1f0d8fe1-efa1-6c10-8001- e725a65d3bb0’. For clarity, its details are printed below using our custom pretty\_print function.

**Caution** The checkpoint\_id values will differ in your working environment. Hence, please choose the right checkpoint\_id manually as per your get\_state history() output.

```python
config={'configurable':
{'thread_id': 'm1',
'checkpoint id':'1fod8fe1-efa1-6c10-8001-e725a65d3bb0'}}
### Prett Print Snapshot
pretty_print_snapshot(graph.get_state(config))
Output:
StateSnapshot(
values={'input': 2, 'double': 4},
next=('square_node', 'cube_node'),
config={'configurable': {'thread_id': 'm1', 'checkpoint_ns':
'checkpoint_id': '1f0d8fe1-efa1-6c10-8001-e725a65d3bb0'}},
metadata={'source': 'loop', 'step': 1, 'parents': {}},
created_at='2025-12-14T15:04:00.148569+00:00',
parent_config={'configurable': {'thread_id': 'm1', 'checkpoint_ns': '',
'checkpoint_id': '1f0d8fe1-ef9d-6b06-8000-c84310897e1e'}},
tasks=(PregelTask(id='ce40e4d6-3a50-ade5-bb85-7b30ba54fa7e', name='square_
node', path=('__pregel_pull', 'square_node'), error=None, interrupts=(),
state=None, result={'square': 16}), PregelTask(id='40cbac30-a910-75f6-
af55-199aed62d059', name='cube_node', path=('__pregel_pull', 'cube_node'),
error=None, interrupts=(), state=None, result={'cube': 64}))
)
```

We now call the update\_state() method by passing the above configuration, the new values of state, and ‘double\_node’ for the as\_node parameter. The as\_node parameter tricks the graph into believing that this update is coming from ‘double\_node’ itself as part of the actual execution.

On a successful call, update\_state() returns the RunnableConfig configuration details for the new StateSnapshot created for this modification:

```txt
### Update State
graph.update_state(config, {'input': 2, 'double': 6}, as_node =
'double_node')
Output
{'configurable': {'thread_id': 'm1',
'checkpoint ns': '
'checkpoint id': '1fod91de-3ab0-69b0-8002-a094fa151c26'}}
```

**Note** The update\_state() method does not always overwrite state values. If there are reducers associated with any state values, then update\_state() will use them to derive the final value, as it normally would. For example, based on the reducer, update\_state() can also append the value to the list rather than overwriting it.

Let us again use get\_state\_history() to fetch the new list of StateSnapshots associated with thread\_id “m1”. The entire output is truncated for brevity. But notice that there is a new StateSnapshot entry at the top, corresponding to the changes we applied above:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "m1"}}
### Get History of StateSnapshot
print(list(graph.get_state_history(config)))
Output:
[StateSnapshot(values={'input': 2, 'double': 6}, next=('square_node',
'cube_node'), config={'configurable': {'thread_id': 'm1', 'checkpoint
ns': '', 'checkpoint_id': '1f0d91de-3ab0-69b0-8002-a094fa151c26'}},
metadata={'source': 'update', 'step': 2, 'parents': {}}, created_at
='2025-12-14T18:51:24.539968+00:00', parent_config={'configurable':
{'thread_id': 'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-
efa1-6c10-8001-e725a65d3bb0'}}, tasks=(PregelTask(id='a2153292-7c92-463c-
d288-9fbf0b5d696f', name='square_node', path=('__pregel_pull', 'square_
node'), error=None, interrupts=(), state=None, result=None),
```

```txt
Chapter 12 Chec
PregelTask(id='d912e263-5700-7024-f8a9-594599559545', name='cube_node',
path=('__pregel_pull', 'cube_node'), error=None, interrupts=(), state=None,
result=None)), interrupts=()),
StateSnapshot(values={'input': 2, 'double': 4, 'square': 16, 'cube':
64}, next=(), config={'configurable': {'thread_id': 'm1', 'checkpoint
ns': '', 'checkpoint_id': '1f0d8fe1-efa6-624c-8002-268dc1d781e6'}},
metadata={'source': 'loop', 'step': 2, 'parents': {}}, created_at='2025-
12-14T15:04:00.150364+00:00', parent_config={'configurable': {'thread_id':
'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-efa1-6c10-8001-
e725a65d3bb0'}}, tasks=(), interrupts=()),
StateSnapshot(values={}, next=('__start__',), config={'configurable':
{'thread_id': 'm1', 'checkpoint_ns': '', 'checkpoint_id': '1f0d8fe1-
ef99-6af6-bfff-80c68b845b98'}}, metadata={'source': 'input', 'step': -1,
'parents': {}}, created_at='2025-12-14T15:04:00.145259+00:00', parent
config=None, tasks=(PregelTask(id='ce1d575e-e2ed-5cd8-f354-be3a7a8939cc',
name='__start__', path=('__pregel_pull', '__start__'), error=None,
interrupts=(), state=None, result={'input': 2}),), interrupts=())]
```

**Note** You might be thinking what are the practical purpose of the get\_state(), get\_state\_history(), and update\_state() methods we learned here. We will see practical scenarios later in this book that use these methods.

## Restart the Kernel

Let us now restart the kernel of your Jupyter Notebook and execute the code in the “Setup” section again to compile the graph. Now run the code below to again fetch the state history corresponding to thread\_id “m1”. This time, it returns an empty list, indicating that the state history is lost. This is because the InMemorySaver checkpointer saves state information in memory (RAM), which is cleared after a kernel restart.

This is why the InMemorySaver checkpointer should be used only for prototyping or proof of concept and not in production:

\## Define Thread Configuration

```txt
config = {"configurable": {"thread_id": "m1"}}
```

\## Get History of StateSnapshot

```txt
print(list(graph.get_state_history(config)))
```

**Output**:

[]

## SqliteSaver Checkpointer

The SqliteSaver checkpointer persists checkpoints inside the SQLite database, making them available even when the application or server is restarted. SQLite is a lightweight database that stores data locally in a file and lives alongside the application.

**Caution** SQLite DB provides limited support for concurrency and security features; hence, the SS applications that are not mission-critical.

## Package Installation

The SqliteSaver checkpointer comes in the langgraph-checkpoint-sqlite package that has to be installed separately using the pip command as below:

pip install langgraph-checkpoint-sqlite

## Example of SqliteSaver

Here, we are going to use the same graph design as in the previous example of InMemorySaver.

## Setup

While the graph design remains the same, let us focus on the SqliteSaver checkpointer for compiling the graph. To do this, we first need to create the “sqlitedb” folder using os.makedirs() if it does not exist. This will serve as the folder for storing the SQLite DB files.

Next, we create a SQLite connection by passing the path of the checkpoints.sqlite file as a parameter. Also, we pass a second parameter check\_same\_thread=False, which allows the SQLite DB to be used across multiple threads.

Finally, we initialize the SqliteSaver checkpointer with the above SQLite connection and use it to compile the graph. Here, we are skipping the step of visualizing the graph, as it is the same one we created in the previous example:

## i t mpor os

```python
from typing_extensions import TypedDict
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
### Graph state
class State(TypedDict):
input: int
double: int
square: int
cube: int
### -----Define Nodes -
def double_node(state: State):
### Doubles the input
return {"double": state["input"]*2}
def square_node(state: State):
### Squares the Double
return {"square": state["double"]*state["double"]}
def cube_node(state: State):
### Cubes the Double
return {"cube": state["double"]*state["double"]*state["double"]}
526
```

```r
### -----Create Graph
graph_builder = StateGraph(State)
graph_builder.add_node("double_node", double_node)
graph_builder.add_node("square_node", square_node)
graph_builder.add_node("cube_node", cube_node)
graph_builder.add_edge(START, "double_node")
graph_builder.add_edge("double_node", "square_node")
graph_builder.add_edge("double_node", "cube_node")
graph_builder.add_edge("square_node", END)
graph_builder.add_edge("cube_node", END)
### Create folder for SQLite DB
os.makedirs("sqlitedb", exist_ok=True)
### Initialize SQLite Connection
conn = sqlite3.connect("sqlitedb/checkpoints.sqlite", check_same
thread=False)
### Initialize SqliteSaver
checkpointer = SqliteSaver(conn)
### Compile Graph with SqliteSaver Checkpointer
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph (Optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
```

## Invoke the Graph

Here we invoke the graph with thread\_id “s1” and a sample input, and it returns the expected output:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "s1"}}
### Invoke Graph
graph.invoke({"input": 6}, config=config)
```

```python
Chapter 12 Chec
Output:
{'input': 6, 'double': 12, 'square': 144, 'cube': 1728}
Get State
Let us now call the get_state() method with thread_id “s1” using the following code. It
returns StateSnapshots corresponding to the latest checkpoint for thread_id “s1”:
### Define Thread Configuration
config = {"configurable": {"thread_id": "s1"}}
### Get values from get_state()
print(graph.get_state(config))
Output:
StateSnapshot(values={'input': 6, 'double': 12, 'square': 144, 'cube':
1728}, next=(), config={'configurable': {'thread_id': 's1', 'checkpoint
ns': '', 'checkpoint_id': '1f0da4ea-410d-664a-800a-f6c7f856b0e0'}},
metadata={'source': 'loop', 'step': 10, 'parents': {}}, created_at='2025-
12-16T07:12:54.335643+00:00', parent_config={'configurable': {'thread_id':
's1', 'checkpoint_ns': '', 'checkpoint_id': '1f0da4ea-410b-6052-8009-
f9b5bcb72fe9'}}, tasks=(), interrupts=())
```

**Note** We are not covering get\_state\_history() and update\_state() for the SqliteSaver checkpointer here, as they work similarly to those discussed for the InMemorySaver checkpointer. You can, however, try them yourself and see.

## Restart the Kernel

Now, let us do the litmus test by restarting the kernel of your Jupyter Notebook. Then compile the graph again by running the code in the “Setup” section above, and run the following code to call get\_state() with thread\_id “s1”. Unlike the InMemorySaver example, here we are able to fetch StateSnapshot for thread\_id “s1” even after a kernel restart.

```txt
This is because, in this case, SqliteSaver had saved checkpoints in the SQLite
database file inside the sqlitedb folder we had created in the “Setup” section. Hope you
now understand the importance of having a checkpointer that persists state on disk
instead of RAM:
### Define Thread Configuration
config = {"configurable": {"thread_id": "s1"}}
### Get values from get_state()
print(graph.get_state(config))
Output:
StateSnapshot(values={'input': 6, 'double': 12, 'square': 144, 'cube':
1728}, next=(), config={'configurable': {'thread_id': 's1', 'checkpoint
ns': '', 'checkpoint_id': '1f0da4ea-410d-664a-800a-f6c7f856b0e0'}},
metadata={'source': 'loop', 'step': 10, 'parents': {}}, created_at='2025-
12-16T07:12:54.335643+00:00', parent_config={'configurable': {'thread_id':
's1', 'checkpoint_ns': '', 'checkpoint_id': '1f0da4ea-410b-6052-8009-
f9b5bcb72fe9'}}, tasks=(), interrupts=())
PostgresSaver Checkpointer
The PostgresSaver Checkpointer, as the name suggests, saves checkpoints inside
the Postgres database. Unlike the SQLite database, Postgres is a full-fledged RDBMS
that supports large datasets and high user concurrency. Hence, the PostgresSaver
Checkpointer is recommended for enterprise-grade production applications.
Note As a side note, LangSmith, the observability SaaS platform for agents by
LangChain, also uses the PostgresS
```

## Package Installation

The PostgresSaver checkpointer comes in a standalone package langgraph-checkpointpostgres that has to be installed separately. Besides, we also have to install the Python adapter for Postgres, psycopg, along with additional support for binaries and connection pooling.

To install all the required prerequisites, please run the following pip commands:

```batch
pip install langgraph-checkpoint-postgres
pip install "psycopg[binary,pool]"
```

## Set Up in Postgres DB

PostgresSaver requires tables in the Postgres DB to save checkpoint details. Hence, these tables have to be created before we can start using PostgresSaver. Let us see how to set this up in this section.

**Note** I Postgres DB running in your system and have some knowledge of working with it. T Postgres DB are beyond the scope of this book.

If no schema is specified, the Postgres DB connects to the default Public schema to carry out database operations. As a best practice, we will create tables for PostgresSaver in a dedicated schema called “langgraph.”

To set up, run the following snippet in Jupyter Notebook.

**Caution** Change the details of the connection string according to your Postgres details. You only have to leave “options=-c%20search\_path%3Dlanggraph” untouched; the rest will depend on your Postgres setup.

This connects to the Postgres DB using the connection string and creates the “langgraph” schema if it does not already exist. Finally, it uses the PostgresSaver setup() method to create the required tables in the langgraph schema:

import psycopg

```txt
postgres=# set search_path to langgraph;
SET
postgres=# \dt
List of relations
Schema Name | Type   | Owner
langgraph | checkpoint_blobs | table | ankur
langgraph | checkpoint_migrations | table | ankur
langgraph | checkpoint_writes | table | ankur
langgraph | checkpoints | table | ankur
(4 rows)
```

```python
with conn.cursor() as cur:
cur.execute("CREATE SCHEMA IF NOT EXISTS langgraph")
### Create Tables for PostgresSaver
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
checkpointer.setup()
```

**Note** “options=-c%20search\_path%3Dlanggraph” in the connection string is used to connect with the “langgraph” schema. We have used it before creating the “langgraph” schema, but do not worry, it will not throw any error if it does not exist. Instead, it will connect to the Public schema and then create the “langgraph schema. We will use the same connection string in the next step as well.

After running the above step, if you now connect to your Postgres database and check tables in the “langgraph” schema, you should be able to see checkpoint-related tables. This means we are all good to go to implement the example:

**Note** T PostgresS and checkpoint details. Unless you are curious, there is no need to see what is happening inside these tables.

```txt
Chapter 12 Chec
```

## Example of PostgresSaver

Now that we have completed the required setup of PostgresSaver tables in the Postgres DB, let us see its implementation with an example.

## Setup

Here we are again using the same graph design that we saw in the previous two examples of InMemorySaver and SqliteSaver:

```python
import os
from typing_extensions import TypedDict
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.postgres import PostgresSaver
### Graph state
class State(TypedDict):
input: int
double: int
square: int
cube: int
### -----Define Nodes -
def double_node(state: State):
### Doubles the input
return {"double": state["input"]*2}
def square_node(state: State):
### Squares the Double
return {"square": state["double"]*state["double"]}
def cube_node(state: State):
### Cubes the Double
return {"cube": state["double"]*state["double"]*state["double"]}
### -----Create Graph
graph_builder = StateGraph(State)
graph_builder.add_node("double_node", double_node)
532
```

```txt
graph_builder.add_node("square_node", square_node)
graph_builder.add_node("cube_node", cube_node)
graph_builder.add_edge(START, "double_node")
graph_builder.add_edge("double_node", "square_node")
graph_builder.add_edge("double_node", "cube_node")
graph_builder.add_edge("square_node", END)
graph_builder.add_edge("cube_node", END)
```

## Compile and Graph

Next, let us initialize the PostgresSaver checkpoint using the “with” syntax of Python, which also opens the connection with the Postgres DB. With the connection opened, we compile the graph and then invoke it with an input and a thread\_id “p1”. The response from the graph is printed as output.

The with syntax ensures that the connection with Postgres is automatically released.

**Note** T Postgres is automatically released in the last step.

```python
### Define Postgres connection string
DB_URI = "postgresql://ankur@localhost/postgres?options=-c%20search
path%3Dlanggraph"
### Initialize PostgresSaver checkpointer
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
### Compile graph with PostgresSaver checkpointer
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph (Optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
### Define Thread Configuration
config = {"configurable": {"thread_id": "p1"}}
### Invoke Graph
print(graph.invoke({"input": 9}, config=config))
```

```txt
Output:
{'input': 9, 'double': 18, 'square': 324, 'cube': 5832}
```

```txt
Chapter 12 Chec
```

## Restart the Kernel and Get State

Let us now directly restart the kernel of the Jupyter Notebook and then run the snippet below to fetch the state for thread\_id “p1”.

Since the PostgresSaver checkpointer had saved state in the Postgres DB, this code can fetch the StateSnapshot corresponding to this thread\_id after a kernel restart:

```hcl
### Define Postgres connection string
DB_URI = "postgresql://ankur@localhost/postgres?options=-c%20search_
path%3Dlanggraph"
```

```txt
### Initialize PostgresSaver checkpointer
with PostgresSaver.from_conn_string(DB_URI) as checkpointer:
```

## Output:

```python
StateSnapshot(values={'input': 9, 'double': 18, 'square': 324, 'cube':
5832}, next=(), config={'configurable': {'thread_id': 'p1', 'checkpoint
ns': '', 'checkpoint_id': '1f0db393-37a4-627c-801a-65d3516c0f29'}},
metadata={'step': 26, 'source': 'loop', 'parents': {}}, created_at='2025-
12-17T11:11:57.175454+00:00', parent_config={'configurable': {'thread_id':
'p1', 'checkpoint_ns': '', 'checkpoint_id': '1f0db393-37a2-6d00-8019-
3604576f8bb4'}}, tasks=(), interrupts=())
```

## Summary

Here are the key takeaways from this chapter:

By default, LangGraph workflows are stateless, which means past interaction details are not saved.

LangGraph offers various Checkpointers to persist state details for future reference.

InMemorySaver stores checkpoints in memory and is useful for prototyping. For production, other checkpointers are available that save state details to databases such as Postgres, SQLite, and MongoDB.

Checkpointers serves as a foundation for other important LangGraph concepts, such as Memory, Human-In-The-Loop, and Time Travel.

# Implementing Memory

## Introduction

In this chapter, we learn how to implement memory in LangGraph to create contextaware agents.

By the end of this chapter, you will

• Understand the importance of memory in agents.

Explore different types of memories possible in agents and their analogy with human memories.

Learn about various options in LangGraph for implementing robust memory management in agents.

## Implementing Memory in Agents

In this section, we will build conceptual understanding about Memory in agents and see how we can implement it in LangGraph.

## Introduction to Memory

So far, we have seen LLM Agents applying human-like cognition to make decisions, perform reasoning, and take actions in response to user input. All of this looks good; however, the LLMs still lack the most important cognitive ability of humans—Memory!

LLMs are stateless by design. This means each time you invoke an LLM, it does not have any knowledge about past interactions with you.

**Note** In the “Motivation for Checkpointer” section of Chapter 12, we already saw in the first example that the LLM failed to answer the follow-up question. This was because it lacked the memory to retain information from previous questions.

Without Memory, you cannot build conversational or context-aware agents. As a workaround, we can instead simulate memory by passing information from previous interactions to the LLM, as context for the new question. This approach is illustrated in Figure 13-1.

![](images/page_545_image_3.jpg)

Figure 13-1. Simulate Memory for agents

One thing that is clear from the above diagram is that the Memory component lies externally to an LLM, but from where does it come?

As you can perhaps see, this strategy opens up a Pandora’s box of Memory management for LLMs with the following considerations:

How to build memory?

Where should memory be saved?

How long should memory be?

How to erase old memory?

How to optimize memory for effective storage and context engineering?

…and more.

This is where LangGraph’s Checkpointers, which we learned about in Chapter 12, form the backbone for creating and saving memory for agents. But this alone is not enough; we will see additional options and utilities for working with memory later on.

## Types of Memory

Let us draw an analogy with human memory to understand different types of memory that can be implemented in agents. At a high level, humans have two types of memory:

**Short-Term Memory**: This type of memory is retained for a short time (a few seconds to minutes) in humans to carry out immediate tasks or conversation.

**Long-Term Memory**: This type of memory is retained for a long time (even for a lifetime) and is useful for learning about new people, skills, procedures, key life experiences, etc.

Let us now understand how we can model the above memory types into agents.

## Short-Term Memory in Agents

In agents, short-term memory can be modeled around the concept of sessions. To understand this, let us take ChatGPT as an example.

When you start a new chat with ChatGPT, each conversation turn between you and ChatGPT is saved internally as short-term memory for that session. At each turn, the prior conversation history is also sent to the LLM as context from short-term memory. This is analogous to a conversation with another person, where your short-term memory stores transient information to help you carry it out in real time.

When you leave that chat session and resume, the previous conversation is retrieved from short-term memory. But when you start another ChatGPT session, it initializes a new short-term memory, which is only applicable for that session. Effectively, all the chat sessions you see in the left panel of ChatGPT have their own short-term memories that are not shared across sessions.

This concept is illustrated in Figure 13-2, which shows two hypothetical chat sessions between the Travel Assistant Agent and the user. Both sessions have their own respective short-term memory that runs in parallel.

![](images/page_547_image_1.jpg)

Figure 13-2. Short-term memory

**Note** It is intuitive to understand short-term memory with the help of conversational agents. The same principle can be applied to backend agents as well, where the current execution details can be saved inside short-term memory.

In LangGraph, the concept of short-term memory is implemented using Checkpointers. We will see this shortly.

## Long-Term Memory in Agents

To understand long-term memory in agents, let us again take ChatGPT as an example. If you do not know, ChatGPT builds your user persona from multiple chat sessions. This includes your interests, what you possibly do, etc., and all this information is saved and continuously updated in long-term memory. ChatGPT uses this information across your multiple chat sessions to give you a more personalized response.

Just for fun, I asked ChatGPT in a new session if it knows anything about me (Figure 13-3). And as expected, it shared my accurate user persona, which it has built over time based on my multiple interactions with it.

![](images/page_548_image_1.jpg)

Figure 13-3. Long-term memory example in ChatGPT

**Tip** I recommend you similarly ask ChatGP would be an interesting exercise for you to understand long-term memory.

This is analogous to how you might forget the trivial details of each interaction with a person (short-term memory), but you build and retain an overview of their personality in your long-term memory.

Overall, types of information you can use long-term memory to save include but not limited to

• Facts about users to build their profile or persona

Key feedback from the users that can help agents serve better in future interactions

Procedures to carry out tasks and learn from experience or mistakes over time, if it’s a backend agent

**Note** The type of information you save in long-term memory depends on what type of Agentic application you are building. But avoid storing trivial information that adds no value to future interactions.

The illustration in Figure 13-4 shows how, from the first session, the key fact about the user is saved in long-term memory. The agent uses the user’s family size information in the second session to directly recommend an SUV taxi.

![](images/page_549_image_3.jpg)

Figure 13-4. Use of long-term memory

## Implementing Short-Term Memory

In LangGraph, we can implement short-term memory for LLM Agents using Checkpointers, which we learned about earlier in Chapter 12. For a more seamless development experience here, it is also recommended to use the built-in MessagesState for creating the StateGraph. This combined setup of Checkpointers and MessagesState works in the background to save the ongoing conversation in memory and pass it to the LLM as running context.

**Note** Use of MessagesState is not mandatory, but it makes the overall setup easy. Otherwise, you will have to write extra logic to fetch the message history from memory and pass it to the LLM as context. A MessagesState also lets you easily implement various strategies to control memory size. If required, you can revisit the concept of MessagesState in Chapter 10.

Furthermore, by using different values of thread\_id while invoking the graph, we can ensure distinct interaction sessions with the agent. Let us see all this with the help of the following example.

## Example of Short-Term Memory

In this example, we will create a graph with a single node that consists of an LLM and compile it with the InMemorySaver checkpointer. Then we will initiate two sessions with the agent to show how Checkpointer seamlessly manages multiple sessions through thread\_id.

## Setup

The setup below should look familiar to you by now, as we have used similar single-LLM-node graphs with MessagesState earlier as well. To add a new variety, we have also defined a system message to assign the Travel Assistant persona to the agent and limit its responses to one line for brevity. We have compiled the graph using the InMemorySaver checkpointer, and you can optionally display it:

import os

from dotenv import load\_dotenv

from langchain.messages import HumanMessage, SystemMessage

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.graph import StateGraph, START, END, MessagesState

from langgraph.checkpoint.memory import InMemorySaver

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

$$
{ \sf o s \: . e n v i r o n [ \: \verb ^ { m } O P E N A I \_ A P I \_ K E Y \: ] \: = \: \sf o s \: . g e t e n v ( \: \verb ^ { i } O P E N A I \_ A P I \_ K E Y \: ) \: }
$$

## Chapt Imlmtim

```python
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define System Message
system_msg = """You are a travel planner assistant. You should always give
brief response in one line """
### Define llm node function
def llm_node(state: MessagesState):
return {"messages": [llm.invoke([SystemMessage(content=system_
msg)]+state["messages"])]}
### Create StateGraph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", END)
### Initialize Checkpointer
checkpointer = InMemorySaver()
### Compile graph
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
```

## Start the First Session

Let us start the first session with the agent by passing the thread\_id value as “session1”. You can use any other unique value of thread\_id; we are using “session1” here for better understanding.

Next, we ask the agent to suggest a safari destination, and it recommends the Serengeti:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "session1"}}
### Invoke Graph
session1_response = graph.invoke({"messages":
[HumanMessage(content="Suggest a destination for safari")]}, config=config)
```

```txt
### Print AI Message
session1_response["messages"][-1].pretty_print()
```

**Output**:

```txt
====== Ai Message
```

Consider the Serengeti in Tanzania for an incredible safari experience.

## Start the Second Session

Similarly, let us initiate another session with the agent by passing thread\_id as “session2”. This time, we ask it to suggest an option for a beach holiday, for which it recommends the Maldives:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "session2"}}
### Invoke Graph
session2_response = graph.invoke({"messages": [HumanMessage(content="Tell
me an option for beach holiday?")]}, config=config)
### Print AI Message
session2_response["messages"][-1].pretty_print()
```

## Continue the First Session

Now we continue the first session below by passing thread\_id as “session1” and ask what is the best time to visit it. Observe that the agent seamlessly uses short-term memory to infer that we are asking about the Serengeti and replies accordingly:

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "session1"}}
### Invoke Graph
session1_response = graph.invoke({"messages": [HumanMessage(content="Which
is best time of year to visit it?")]}, config=config)
### Print AI Message
session1_response["messages"][-1].pretty_print()
```

```python
### Define Thread Configuration
config = {"configurable": {"thread_id": "session2"}}
### Invoke Graph
session2_response = graph.invoke({"messages": [HumanMessage(content="Which
is best time of year to visit it?")]}, config=config)
```

```txt
Output:
= Ai Message
```

## Chapt Imlmtim

The best time to visit the Serengeti is from June to October for the Great Migration.

## Continue the Second Session

We ask the same question to the agent in the second session, and here it identifies from memory, corresponding to “session2” thread\_id, that we are asking about the Maldives. Hence, it responds accordingly:

```txt
### Print AI Message
session2_response["messages"][-1].pretty_print()
```

**Output**:

```txt
=============== Ai Message
```

The best time to visit the Maldives is from November to April.

## Message History of the First Session

Run the snippet below to view the conversation history built for the first session. The agent used the first two messages as context to respond to the follow-up question. And for the next conversation turn, it will use these four messages as context, and so on. All this happens seamlessly through coordination between Checkpointer and MessagesState behind the scenes:

```python
### Print Messages
for msg in session1_response['messages']:
msg·pretty_print()
```

```txt
Output:
Human Message
Suggest a destination for safari
= Ai Message
Consider the Serengeti in Tanzania for an incredible safari experience.
=== Human Message
Which is best time of year to visit it?
Ai Message
The best time to visit the Serengeti is from June to October for the Great
Migration.
```

## Message History of the Second Session

Similarly, you can use the snippet below to see the conversation history of the second session:

```markdown
### Print Messages
for msg in session2_response['messages']:
msg·pretty_print()
Output:
Human Message
Tell me an option for beach holiday?
= Ai Message
Consider visiting the Maldives for a luxurious beach holiday.
Human Message
Which is best time of year to visit it?
Ai Message
The best time to visit the Maldives is from November to April.
```

## Managing Long Message History

In the last section, we saw that Checkpointer and MessagesState work in tandem to build a list of message history between the user and agent. However, over time, the list of message history can grow considerably long, which can become an issue.

Remember that during each conversation turn, the entire message history is sent to the LLM as context. If we repeatedly send a very long message history to the LLM, it will consume too many tokens to generate the output. This can have cost implications for your application. Also, a very long context can degrade LLM responses over time.

Hence, it is not practical to send a long message history to an LLM with the setup we saw in the earlier example. Three strategies can be applied here to deal with this scenario:

Delete old messages.

• Filter out old messages.

Summarize old messages.

Let us see these strategies one by one in detail.

## Delete Old Messages

In this strategy, only recent N messages are retained in memory before being sent to the LLM as context. The remaining old messages in the memory are permanently deleted. This strategy is illustrated in Figure 13-5.

![](images/page_555_image_11.jpg)

Figure 13-5. Delete old messages

## LangChain RemoveMessage

We can use LangChain’s RemoveMessage along with the add\_messages reducer of LangGraph to delete the message.

**Caution** RemoveMessage does not delete the message itself; instead, it tells the add\_message reducer that the message with the given ID should be deleted.

```python
Just to understand how this process works, let us see the code below, where we
have defined a list of messages with HumanMessage and AIMessage. Notice that we
have assigned a unique ID to each of the messages. Next, we initialize an instance of
RemoveMessage with id = “msg-1”, which is shown as output:
from langgraph.graph.message import add_messages
from langchain.messages import AIMessage, HumanMessage, RemoveMessage
### Create list of Messages
messages = [HumanMessage("Hi.. my name is Ankur", id ="msg-1"),
AIMessage("Hi Ankur! Where would you like to visit?", id
="msg-2"),
HumanMessage("I like safari", id ="msg-3"),
AIMessage("Consider the Serengeti in Tanzania for an incredible
safari experience.", id ="msg-4"),
HumanMessage("What is the best time to visit it?", id ="msg-5")
1
### Remove Message from id="msg-1"
deleted_msg = RemoveMessage(id="msg-1")
deleted_msg
Output:
RemoveMessage(content='', additional_kwargs={}, response_metadata={},
id='msg-1')
```

## Chapt Imlmtim

In the next step, we call the add\_messages reducer, passing the message list and the RemoveMessage instance we created above. In the output, it returns the list of messages without the message having ID “msg-1”, implying it has been deleted:

```python
### Use add_message reducer to delete message
add_messages(messages , deleted_msg)
Output:
[AIMessage(content='Hi Ankur! Where would you like to visit?', additional
kwargs={}, response_metadata={}, id='msg-2'),
HumanMessage(content='I like safari', additional_kwargs={}, response_
metadata={}, id='msg-3'),
AIMessage(content='Consider the Serengeti in Tanzania for an incredible
safari experience.', additional_kwargs={}, response_metadata={}, id='msg-4'),
HumanMessage(content='What is the best time to visit it?', additional
kwargs={}, response_metadata={}, id='msg-5')]
```

**Note** This might look complicated and unnecessary because we could have deleted the message directly from the message list in a native P However, RemoveMessage is designed to work seamlessly with LangGraph using MessagesState, which we will see in the following example.

## Complete Example of Message Deletion

This example is an enhancement of the earlier example for short-term memory. Here, the idea is to delete messages older than the four most recent from memory before feeding them to the LLM. To do this, we are adding a new node, “delete\_message”, before “llm\_node”, as shown in the output.

In the delete\_message() node function, notice that we use RemoveMessage for all messages except the last four recent messages. Since we are using the built-in MessagesState, it seamlessly deletes messages behind the scenes; you need not do anything:

```python
import os
from dotenv import load_dotenv
from langchain.messages import AIMessage, HumanMessage, SystemMessage
```

```python
from langchain_openai import ChatOpenAI
from IPython.display import Image, display
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langchain.messages import RemoveMessage
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define System Message
system_msg = """You are a travel planner assistant. You should always gi
brief response in one line """
### Define LLM Node
def llm_node(state: MessagesState):
return {"messages": [llm.invoke([SystemMessage(content=system_
msg)]+state["messages"])]}
### Define Delete Message Node
def delete_message(state: MessagesState):
## Delete all but the 4 most recent messages
delete_messages = [RemoveMessage(id=m.id) for m in
state["messages"][:-4]]
return {"messages": delete_messages}
### Create StateGraph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("delete_message", delete_message)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_edge(START, "delete_message")
graph_builder.add_edge("delete_message", "llm_node")
graph_builder.add_edge("llm_node", END)
### Initialize Checkpointer
checkpointer = InMemorySaver()
```

## Chapt Imlmtim

\## Compile graph graph = graph\_builder.compile(checkpointer=checkpointer)

\## Visualize Graph display(Image(graph.get\_graph().draw\_mermaid\_png()))

**Output**:

![](images/page_559_image_4.jpg)

Now, let us execute this graph with a list of five messages using the snippet below. The message list simulates a running conversation with the agent.

Notice that in the first message I introduce my name, and in the fifth message I ask the LLM if it knows my name. But since this passes through the delete\_message node, the first message is deleted, and the remaining four messages are sent to the LLM. As a result, it no longer has context for my name and responds the same way. This has been shown in the output below:

```txt
### Create list of Messages (Simulates running conversation)
messages = [HumanMessage("Hi.. my name is Ankur", id ="msg-1"),
AIMessage("Hi! Where would you like to visit?", id ="msg-2"),
HumanMessage("I like safari", id ="msg-3"),
AIMessage("Consider the Serengeti in Tanzania for an incredible
safari experience.", id ="msg-4"),
HumanMessage("Do you know my name?", id ="msg-5"),
1
```

```txt
### Define Thread Configuration
config = {"configurable": {"thread_id": "s1"}}
### Invoke Graph
response = graph.invoke({"messages": messages}, config=config)
### Print Conversation Messages
for msg in response['messages']:
msg.pretty_print()
Output:
Ai Message
Hi! Where would you like to visit?
Human Message
I like safari
Ai Message
Consider the Serengeti in Tanzania for an incredible safari experience.
Human Message
Do you know my name?
Ai Message
I don't know your name; you haven't shared it yet.
```

## Filter Out Old Messages

The previous strategy of deleting older messages is not suitable for enterprise-grade applications, where message history audit trails should be maintained in production for longer periods. Hence, as an alternative strategy, we can dynamically fetch a subset of messages from memory and send them to the LLM, filtering out older messages. No message deletion takes place here.

Intuitively, you might think of fetching the last N messages as a subset, but this might not be an optimal approach. A better way is to fetch the last N tokens’ worth of messages from the memory and send them to the LLM. This strategy is illustrated in Figure 13-6.

![](images/page_561_image_1.jpg)

Figure 13-6. Filter out old messages

## LangChain Trim Messages Utility

It is quite straightforward to implement the above strategy with the LangChain trim messages utility. Let us first understand how it works using a small example below.

Here we import trim\_messages and count\_tokens\_approximately utilities from the langchain\_core.messages.utils package. The second utility, count\_tokens\_ approximately, is useful for approximately calculating tokens generated by various Chat Model integrations in LangChain.

Next, we define a list of messages that simulates a running conversation. Then we go on to call the trim\_messages() function with the following parameters:

**messages**: This is the message list that we have defined.

**max\_tokens**: This is the maximum number of tokens allowed to be sent to the LLM. It is set to 75 here.

**strategy**: This indicates whether tokens should be calculated from “start” or “last.” We keep it as “last” as we want recent tokens to pass to the LLM.

**token\_counter**: This determines how tokens should be calculated. It is set to count\_tokens\_approximately here.

**allow\_partial**: This indicates if the message can be cut off in between as per the token count. We set it to false here.

**include\_system**: This indicates if we want to preserve the SystemMessage. For it to work, the SystemMessage should appear only once at the 0th index.

```python
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from langchain_core.messages.utils import trim_messages, count_tokens
approximately
### Create list of Messages (Simulates running conversation)
messages = [SystemMessage("You are a travel planner assistant. You should
always give brief response in one line"),
HumanMessage("Hi.. my name is Ankur"),
AIMessage("Hi! Where would you like to visit?"),
HumanMessage("I like safari"),
AIMessage("Consider the Serengeti in Tanzania for an incredibl
safari experience."),
HumanMessage("Do you know my name?"),
1
### Trim Message List
trim_messages(
messages=messages,
max_tokens=75,
strategy="last",
token_counter=count_tokens_approximately,
allow_partial=False,
include_system=True
)
Output:
[SystemMessage(content='You are a travel planner assistant. You should
always give brief response in one line', additional_kwargs={}, response_
metadata={}),
HumanMessage(content='I like safari', additional_kwargs={}, response_
metadata={}),
AIMessage(content='Consider the Serengeti in Tanzania for an incredible
safari experience.', additional_kwargs={}, response_metadata={}),
HumanMessage(content='Do you know my name?', additional_kwargs={},
response_metadata={})]
```

## Chapt Imlmtim

In the above output, we can see that, as expected, the SystemMessage has been preserved. Also, the next two messages are trimmed, that is, filtered out as they did not fit in the calculation of the last 75 tokens.

**Note** If you set token\_counter = len, then trim\_messages() will calculate the number of messages in the history instead of tokens. You can try it yourself to see how it works.

## Complete Example of Trim Messages

Let us now use our above understanding of trim\_messages in a LangGraph example. Again, we are reusing the same LangGraph code setup, but this time we have modified the llm\_node function. Here, instead of passing the entire message list from MessagesState to the LLM, we apply the trim\_messages function to send trimmed messages to the LLM. Also, to increase transparency, we are printing the trimmed messages so they appear in the output:

## import os

from dotenv import load\_dotenv

from langchain.messages import AIMessage, HumanMessage, SystemMessage

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.graph import StateGraph, START, END, MessagesState

from langgraph.checkpoint.memory import InMemorySaver

from langchain\_core.messages.utils import trim\_messages, count\_tokens\_ approximately

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

os.environ["OPENAI\_API\_KEY"] = os.getenv('OPENAI\_API\_KEY')

\## Define OpenAI Chat Model

llm = ChatOpenAI(model="gpt-5-mini")

\## Define llm node function

def llm\_node(state: MessagesState):

```python
trimmed messages = trim messages(
messages=state["messages"],
strategy="last",
token_counter=count_tokens_approximately,
max_tokens=75,
allow_partial=False,
include_system=True
)
print("Trimmed Message Sent To LLM:\n")
print(trimmed_messages)
return {"messages": [11m.invoke(trimmed_messages)]}
### Create StateGraph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", END)
### Initialize Checkpointer
checkpointer = InMemorySaver()
### Compile graph
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph (optional)
#display(Image(graph.get_graph().draw_mermaid_png()))
Now, let us invoke the graph with the list of messages with the following
code. In the output, we can see that the 2nd and 3rd messages were filtered
out before sending to the LLM.
context, the LLM’s response says the same.
### Create list of Messages (Simulates running conversation)
messages = [SystemMessage("You are a travel planner assistant. You should
always give brief response in one line"),
HumanMessage("Hi.. my name is Ankur"),
AIMessage("Hi! Where would you like to visit?"),
HumanMessage("I like safari"),
```

```python
Chapt Imlmtim
AIMessage("Consider the Serengeti in Tanzania for an incredible
safari experience."),
HumanMessage("Do you know my name?"),
1
### Define Thread Configuration
config = {"configurable": {"thread_id": "L1"}}
### Invoke Graph
response = graph.invoke({"messages": messages}, config)
### Print AI Message
response["messages"][-1].pretty_print()
Output:
Trimmed Message Sent To LLM:
[SystemMessage(content='You are a travel planner assistant. You
should always give brief response in one line', additional_kwargs={},
response_metadata={}, id='05fce065-fc99-4eb0-9828-e81dbf33e212'),
HumanMessage(content='I like safari', additional_kwargs={},
response_metadata={}, id='98aa5c84-ff61-4b4f-9df9-4097d73078ea'),
AIMessage(content='Consider the Serengeti in Tanzania for an incredible
safari experience.', additional_kwargs={}, response_metadata={},
id='01855fbd-6f4e-4b15-8c11-a5a5cdb6ebc9'), HumanMessage(content='Do
you know my name?', additional_kwargs={}, response_metadata={},
id='9a54ee47-9162-4f45-b734-cfc51a2b944f')]
Ai Message
```

```txt
No, I don't know your name.
```

Even though the older messages have been filtered out before invoking the LLM, they still exist in the memory. This can be verified with the following code, where we have printed all the messages as output:

```python
### Print Messages
for msg in response['messages']:
msg.pretty_print()
```

## Output:

```txt
System Message
You are a travel planner assistant. You should always give brief response
in one line
Human Message
Hi.. my name is Ankur
Ai Message
Hi! Where would you like to visit?
Human Message
I like safari
Ai Message
Consider the Serengeti in Tanzania for an incredible safari experience.
Human Message ===
Do you know my name?
= Ai Message
```

No, I don't know your name.

## Summarize Old Messages

In the previous two strategies, we discarded older messages either by deletion or by filtering. In both cases, information is lost, which can lead to undesirable or unpredictable performance by the agent.

Hence, instead of discarding, another effective strategy is to summarize older messages. We can set a threshold value of N tokens for the message history, beyond which the messages are summarized. Recent messages that fall within the threshold are not summarized. Finally, both the message summary and the actual recent messages are sent to the LLM as context. This strategy is explained in Figure 13-7.

![](images/page_567_image_1.jpg)

Figure 13-7. Summarize old messages.

## Summarization Node of LangMem

To implement the above strategy, we can place a summarization node before the LLM node in the StateGraph. The purpose of the summarization node is to summarize older messages before sending them to the LLM node. It is entirely possible to create a custom node for summarization, but you also need to make sure it integrates well with the other aspects of StateGraph.

Alternatively, we can use a built-in component called SummarizationNode in LangMem, a separate SDK created by the LangChain team for memory management in agents. SummarizationNode can be plugged into your graph seamlessly to implement the summarization strategy.

**Note** Memory management is emerging as a small field in itself within the Agentic landscape. This is the motivation for the LangChain team to create the dedicated LangMem SDK for managing memory. Apart from explaining SummarizationNode in this section, other details of LangMem are beyond the scope of this book. H memory basics from this chapter.

Since LangMem is a separate framework, you have to install it using pip as shown below:

pip install langmem

## Complete Example of Summarization Node

Let us see SummarizationNode in action with the help of a complete LangGraph example in this section. We are also going to use the built-in LangMem class RunningSummary in this setup. Both SummarizationNode and RunningSummary are imported from the langmem.short\_term package.

First of all, we create a custom state using the built-in MessagesState of LangGraph and add two more fields as below:

**context:** This field is used to maintain the running summary of old messages as the conversation grows. It is useful for maintaining transparency.

**summarized\_messages:** This field is used to hold the payload of recent messages and a summary of old messages.

**Note** Since our custom state schema is defined using the built-in MessagesState, it implicitly also consists of the “messages” field apart from the additional fields “context” and “summarized\_messages” that we have defined.

Next, we initialize the SummarizationNode instance with the following parameters:

**token\_counter:** This determines how tokens should be calculated. It is set to count\_tokens\_approximately here, which we already saw in an earlier example.

**model:** This is the LLM that summarizes the old messages. It can be different from the model used in llm\_node. But here we keep it the same as the OpenAI model.

**max\_tokens:** This is the maximum number of tokens that is returned in the output. We set it to 200 here.

**max\_tokens\_before\_summary:** This is the threshold of tokens in message history after which the summarization will be triggered. Here we set it to 20, which means summarization will take place only after 20 tokens’ worth of messages are accumulated.

**max\_summary\_tokens:** This is the maximum tokens that can be used for summarization. It is set to 128 here.

## Chapt Imlmtim

Another important deviation here is that, in the llm\_node function, we invoke the LLM with the “summarized\_messages” field instead of the usual “messages” field.

Finally, the SummarizationNode instance is added before the llm\_node, and the StateGraph is compiled and visualized:

```python
import os
from dotenv import load_dotenv
from typing import Any, TypedDict
from langchain_openai import ChatOpenAI
from IPython.display import Image, display
from langchain.chat_models import init_chat_model
from langchain.messages import AnyMessage, HumanMessage, AIMessage,
SystemMessage
from langchain_core.messages.utils import count_tokens_approximately
from langgraph.graph import StateGraph, START, MessagesState
from langgraph.checkpoint.memory import InMemorySaver
from langmem.short_term import SummarizationNode, RunningSummary
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define State Schema
class State(MessagesState):
context: dict[str, RunningSummary]
summarized messages: list[AnyMessage]
### Initialize Summarization Node
summarization_node = SummarizationNode(
token_counter=count_tokens_approximately,
model=11m,
max_tokens=200,
max_tokens_before_summary=20,
max summary tokens=128,
)
562
```

```txt
### Define LLM Node
def llm_node(state: State):
response = 11m.invoke(state["summarized_messages"])
return {"messages": [response]}
### Create StateGraph
graph_builder = StateGraph(State)
graph_builder.add_node(llm_node)
graph_builder.add_node("summarization_node", summarization_node)
graph_builder.add_edge(START, "summarization_node")
graph_builder.add_edge("summarization_node", "llm_node")
graph = graph_builder.compile(checkpointer=InMemorySaver())
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Output:

![](images/page_570_image_3.jpg)

Next, let us invoke the graph with a unique thread\_id, using the same list of messages as in earlier examples. In the output, we print the messages from the “messages” field of the response:

\## Create list of Messages (Simulates running conversation)

messages = [SystemMessage("You are a travel planner assistant. You should always give brief response in one line"),

```txt
HumanMessage("Hi.. my name is Ankur"),
```

```txt
Chapt Imlmtim
AIMessage("Hi! Where would you like to visit?"),
HumanMessage("I like safari"),
AIMessage("Consider the Serengeti in Tanzania for an incredible
safari experience."),
HumanMessage("Do you know my name?"),
1
### Define Thread Configuration
config = {"configurable": {"thread_id": "s1"}}
### Invoke Graph
response = graph.invoke({"messages": messages}, config=config)
### Print Conversation Messages
for msg in response['messages']:
msg.pretty_print()
Output:
System Message
You are a travel planner assistant. You should always give brief response
in one line
Human Message
Hi.. my name is Ankur
=== Ai Message
Hi! Where would you like to visit?
== Human Message
I like safari
= === Ai Message =
Consider the Serengeti in Tanzania for an incredible safari experience.
=== Human Message
Do you know my name?
===== Ai Message
Yes, your name is Ankur.
```

The above output might confuse you about why it shows all the individual messages from start to finish. Where is the message summary? Was it not generated here and used?

If you think it through, there is another field, “summarized\_messages”, that we created in the state schema, and we used it to invoke the graph in llm\_node. Let us print the messages inside the “summarized\_messages” field using the snippet below:

\## Print Conversation Messages with Summary for msg in response['summarized\_messages']:

msg.pretty\_print()

**Output**:

```txt
System Message
```

You are a travel planner assistant. You should always give brief response in one line

```txt
== System Message
```

Summary of the conversation so far: Ankur introduces himself, and in response, a friendly message asks where he would like to visit, indicating a willingness to engage further.

```txt
=== ==== Human Message
```

I like safari

```txt
====== ======= Ai Message
```

Consider the Serengeti in Tanzania for an incredible safari experience. === Human Message ===

Do you know my name?

In the above output, first of all, observe that our original SystemMessage is preserved. But some older messages beyond our 20-token threshold got summarized and placed inside the second SystemMessage. The remaining recent messages are not summarized and left untouched. Overall, this payload is sent to the LLM in our llm\_node.

**Note** While we use summarized\_messages as input to the LLM, its A output still gets appended to the “messages” field. In other words, the “messages” field continues to build the individual message history.

We also had a third field, “context,” defined in the state schema. We can simply look into it using the snippet below. It also contains the running summary and the IDs of the original messages used to generate the summary. The purpose of this field is just to maintain transparency regarding the summary:

\## Print context field response['context']

## Output:

{'running\_summary': RunningSummary(summary='Ankur introduces himself, and in response, a friendly message asks where he would like to visit, indicating a willingness to engage further.', summarized\_message\_ids={'7415 7fd7-5973-42b6-97fd-199c6a77e61a','7fe91fb6-7efa-4b17-be40-feedec6a212c'}, last\_summarized\_message\_id='74157fd7-5973-42b6-97fd-199c6a77e61a')}

## LangGraph Store for Long-Term Memory

To save long-term memory and use it seamlessly with StateGraph, LangGraph offers a built-in storage component called Store. The long-term memory saved inside the Memory Store is available across the threads of the Checkpointers.

This concept of how the LangGraph Memory Store and Checkpointer work together is illustrated in Figure 13-8.

![](images/page_574_image_1.jpg)

Figure 13-8. Working of the Memory Store and Checkpointers together

## Conceptual Understanding of Store

Let us understand how data can be organized inside Store.

A data item inside Store consists of a key–value pair. The key usually indicates what type of data it represents, and the value contains the actual data. It is recommended to keep the value as a dictionary itself for ease of operations.

A namespace represents the container or logical grouping of related key–value pairs. A namespace can be defined as a tuple of comma-separated strings to organize key– value data items in a hierarchy.

Overall, Store can have multiple namespaces, and each namespace can contain one or more key–value pairs. How you define namespaces and key–value data depends on your application’s design.

Figure 13-9 illustrates examples of namespaces and key–value data within Store. Here, the namespace (“user\_profile”, “John@213”) indicates that it stores the profile data for the user with ID “John@213”. And this namespace stores data of two types (key)— “profile” and “preference.”

![](images/page_575_image_1.jpg)

Figure 13-9. How data is organized in Store

The second namespace shows another design approach for saving similar information. This illustration should help you visualize how long-term memory can be organized inside stores.

## Types of Stores

All stores in LangGraph are key–value stores that use the BaseStore abstract class. Table 13-1 lists the different types of stores available in LangGraph to save long-term memory.

Table 13-1. Different Types of Stores

| Store | Standalone Package | Description |
| --- | --- | --- |
| InMemoryStore | N/A. Comes with the core LangGraph package | Saves long-term memory in RAM |
| PostgresStore | langgraph-checkpoint-postgres | Saves long-term memory in the Postgres database |
| AsyncPostgresStore langgraph-checkpoint- | postgres | Asynchronously saves long-term memory in the Postgres database |
| RedisStore | langgraph-checkpoint-redis | Saves long-term memory in the Redis database |
| AsyncRedisStore | langgraph-checkpoint-redis | Asynchronously saves long-term memory in the Redis database |

**Note** It is not possible to cover all the above stores in this book. H shall cover a couple of stores to help you understand how to work with them.

## Important Methods

LangGraph provides a few methods for all stores that help you insert/update/retrieve/ search for items with ease. Table 13-2 lists these methods along with their async variations.

Table 13-2. Methods for Working with Stores

| Method | Description |
| --- | --- |
| put() | This is used to insert or update a key-value item into the store for a given namespace. |
| aput() | This is used to asynchronously insert or update a key-value item into the store for a given namespace. |
| get() | This is used to get the data from the store for a given key and namespace. |
| aget() | This is used to asynchronously get the data from the store for a given key and namespace. |
| search() | This is used to search for data items in the store for a given namespace. |
| asearch() | This is used to asynchronously search for data items in the store for a given namespace. |

**Note** We will cover only the synchronous version of the above methods in this chapter. You can try the asynchronous versions yourself.

## Example of InMemoryStore

InMemoryStore stores data in RAM, which is lost when the kernel or application is restarted. Hence, it should be used only for quick prototyping or testing purposes. It comes out of the box and does not require any separate installation.

We will use InMemoryStore to understand how to use the methods listed in Table 13-2.

## Put Method

The put() method is used to insert a key–value data item inside the Memory Store for a given namespace.

In the snippet below, we import InMemoryStore from the langgraph.store.memory package. We then define a namespace with a tuple of two comma-separated strings to represent user\_profile for a specific user\_id “john@213”.

Next, we define a key as “profile” along with its corresponding value. Then we call the put() method to insert this key–value pair in the Memory Store for the namespace defined earlier.

Similarly, we define another key “preference” and its value and insert it in the Memory Store for the same namespace with the put() method:

```python
from langgraph.store.memory import InMemoryStore
```

```python
### Initialize InMemoryStore
in_memory_store = InMemoryStore()
### Define Namespace for the memory store
user_id = "john@213"
memory_namespace = ("user_profile",user_id)
### Define first memory type as key
key = "profile"
### Define value of key (should be a dictionary)
value = {"memory" : "John is a young person who lives in London"}
### Save memory to namespace
in_memory_store.put(memory_namespace, key, value)
### Define second memory type as key
key = "preference"
### Define value of key (should be a dictionary)
value = {"memory" : "John likes beaches and prefers family trips"}
### Save memory to namespace
in_memory_store.put(memory_namespace, key, value)
```

## Search Method

The search() method can be used to search all the key–value data items in a given namespace.

In the code below, we use the same namespace as the previous step in the search() method and print the output. In the output, notice that it returns the list of two data items we inserted earlier:

```python
### Define Namespace for the memory store
user_id = "john@213"
memory_namespace = ("user_profile",user_id)
### Search Store for details with namespace
memories = in_memory_store.search(memory_namespace)
print(memories)
Output:
[Item(namespace=['user_profile', 'john@213'], key='profile',
value={'memory': 'John is a young person who lives in London'},
created_at='2026-01-01T13:26:35.652851+00:00', updated_at='2026-01--
1T13:26:35.652857+00:00', score=None),
Item(namespace=['user_profile', 'john@213'], key='preference',
value={'memory': 'John likes beaches and prefers family trips'},
created_at='2026-01-01T13:26:35.652902+00:00', updated_at='2026-01--
1T13:26:35.652903+00:00', score=None)]
Let us run the snippet below to see the first data item of the list:
### Check first data item
print(memories[0].dict())
Output:
{'namespace': ['user_profile', 'john@213'],
'key': 'profile',
'value': {'memory': 'John is a young person who lives in London'},
'created_at': '2026-01-01T13:26:35.652851+00:00',
'updated_at': '2026-01-01T13:26:35.652857+00:00',
score': None}
```

## Chapt Imlmtim

And you can use the code below to extract the actual memory details from the value:

```txt
### Fetch value of memory
print(memories[0].value.get('memory'))
```

## Output:

```txt
John is a young person who lives in London
```

## Get Method

The get() method retrieves the data item from the Memory Store for a given namespace and key.

In the snippet below, we use the get() method of the Memory Store to fetch data for the same namespace and key “preference” and print it as output:

```python
### Define namespace and key
user_id = "john@213"
memory_namespace = ("user_profile",user_id)
key = "preference"
### Get the memory by namespace and key
memory_item = in_memory_store.get(memory_namespace, key)
### Print memory item
print(memory_item.dict())
Output:
{'namespace': ['user_profile', 'john@213'],
'key': 'preference',
'value': {'memory': 'John likes beaches and prefers family trips'},
created_at': '2026-01-01T13:26:35.652902+00:00',
'updated_at': '2026-01-01T13:26:35.652903+00:00'}
```

## Implementing Long-Term Memory

Instead of jumping directly into code, let us first understand the approach to implement long-term memory in StateGraph:

So far, we have used “llm\_node” as the primary node, which invokes the LLM with the user input as a prompt. We will modify this node to first fetch long-term memory from the store and append it as additional context in the prompt.

We will add a new node “write\_memory” after “llm\_node”. This node uses an LLM to generate/modify factual content of long-term memory from current messages. This generated memory is then inserted/updated into the store.

This strategy is shown in Figure 13-10.

![](images/page_580_image_4.jpg)

Figure 13-10. Strategy to implement long-term memory

## Example with InMemoryStore

In this example, we will continue using our Travel Assistant Agent and build long-term memory into it using InMemoryStore. This will help the agent to provide personalized responses to the same user across multiple sessions.

To keep things simple, we will keep long-term memory content in only one key, “profile,” within the namespace (“user\_profile”, &lt;user_id&gt;). Here, the value of &lt;user_id&gt; will be passed to the graph during invocation as part of the input configuration. The value associated with the key “profile” will be a dictionary itself with the key “memory.” (We saw this design in the examples of the previous section while explaining various methods for stores.)

To support this setup with short-term memory, we will also use the InMemorySaver checkpointer.

## Setup

In this setup, let us first focus on the enhancements done in the llm\_node function. In the system message, notice that we have instructed the LLM to use memory (if it exists) to provide personalized responses to the user. We next fetch user\_id from the input configuration and use it, along with the namespace and key, to retrieve the existing memory item from the store using the get() method. If the memory item exists, we extract the actual content from the value and pass it to system\_message. Finally, the LLM is invoked using this system\_message and the message history of the running conversation.

In the new write\_memory function, we first define an elaborate prompt instruction on how to generate memory with factual content about the user. We again fetch the user\_id from the input configuration and use it, along with the namespace and key, to call the get() method to retrieve the current memory from the store.

We then use this memory (if it exists) and the current message history to invoke the LLM to generate new content for memory. Finally, this new memory content is saved in the store using the put() method, overwriting the same key “profile.”

After defining the two node functions above, we proceed to create the graph shown in Figure 13-10. Finally, this graph is compiled using an InMemorySaver instance as the checkpointer and an InMemoryStore instance as the store. In the output, the graph is displayed for visualization:

import os

from dotenv import load\_dotenv

from langchain\_core.runnables import RunnableConfig

from langchain.messages import HumanMessage, SystemMessage

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.checkpoint.memory import InMemorySaver

from langgraph.graph import StateGraph, MessagesState, START, END

from langgraph.store.base import BaseStore

from langgraph.store.memory import InMemoryStore

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

os.environ["OPENAI\_API\_KEY"] = os.getenv('OPENAI\_API\_KEY')

```python
## Define OpenAI Chat Model
lm = ChatOpenAI(model="gpt-5-mini")
ef llm_node(state: MessagesState, config: RunnableConfig, store:
aseStore):
### Define System Message
system_message = """You are a travel planner assistant. You should
always give brief response in one line.
If you have prior information for this user in your memory, use it to
personalize your responses.
Here is the memory (it may be empty): {memory}"""
### Fetch user ID from the config
user_id = config["configurable"]["user_id"]
### Get memory from the store using namespace and key
memory_namespace = ("user_profile",user_id)
key = "profile"
existing_memory = store.get(memory_namespace, key)
### Retrieve the actual memory content if it exists
if existing_memory:
### Value is a dictionary with a memory key
existing_memory_content = existing_memory.value.get('memory')
else:
existing_memory_content = "No existing memory found."
### Format the system prompt with memory content
system_msg = system_message.format(memory=existing_memory_content)
### Invoke LLM using memory as well as the chat history
response = llm.invoke([SystemMessage(content=system_
msg)]+state["messages"])
return {"messages": response}
```

```python
INSTRUCTIONS:
1. Review the chat history below carefully
2. Identify new factual information about the user, such as:
- Personal details (name, location)
- Travel Preferences (likes, dislikes)
- Family/Solo/Couple
- Past experiences
3. Merge any new information with existing user information
4. Structure the memory as a clear, bulleted list
If new information conflicts with existing memory, keep the most
recent version
Remember: Only include factual information directly stated by the user.
Do not make assumptions or inferences.
Based on the chat history below, please update the user information:"""
### Fetch user ID from the config
user_id = config["configurable"]["user_id"]
### Get memory from the store using namespace and key
memory namespace = ("user profile",user id)
key = "profile"
existing_memory = store.get(memory_namespace, key)
### Extract the memory if it exists
if existing_memory:
existing_memory_content = existing_memory.value.get('memory')
```

## Chapt Imlmtim

def write\_memory(state: MessagesState, config: RunnableConfig, store: BaseStore):

\## Create new memory from the chat history and any existing memory generate\_memory\_instruction = """"You have to collect information about the user to personalize future responses.

CURRENT USER INFORMATION:

{memory}

```txt
else:
existing_memory_content = "No existing memory found."
### Format the memory in the system prompt
system_msg = generate_memory_instruction.format(memory=existing_mem
content)
### Invoke LLM to create new memory
new_memory = llm.invoke([SystemMessage(content=system_
msg)]+state['messages'])
### Write new memory as a dictionary with a memory key
store.put(memory_namespace, key, {"memory": new_memory.content})
### Create the graph
graph_builder = StateGraph(MessagesState)
graph_builder.add_node("llm_node", llm_node)
graph_builder.add_node("write_memory", write_memory)
graph_builder.add_edge(START, "llm_node")
graph_builder.add_edge("llm_node", "write_memory")
graph_builder.add_edge("write_memory", END)
### Initialize Store for long-term (across-thread) memory
store = InMemoryStore()
### Initialize Checkpointer for short-term (within-thread) memory
checkpointer = InMemorySaver()
### Compile the graph with the checkpointer and store
graph = graph_builder.compile(checkpointer=checkpointer, store=store)
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

**Output**:

![](images/page_585_image_2.jpg)

## Invoke the Graph

To invoke the graph, in the snippet below, we first create a configuration of type RunnableConfig with thread\_id (for the checkpointer) and user\_id (for the namespace). Then we invoke the graph twice—once to inquire about a beach holiday and then a second time with a follow-up question regarding the distance of the LLM-suggested destination from Sydney. The message conversation is then printed as output:

```ini
### Create config with thread ID for short-term memory & user_id for long-
term memory
config = {"configurable": {"thread_id": "s1", "user_id": "john@213"}}
### User's first input
input_messages = [HumanMessage(content="Hi, my name is John and am
interested in beach holiday")]
### Invoke graph with first input & config
response = graph.invoke({"messages": input_messages}, config)
### User's second input
input_messages = [HumanMessage(content="How far is it from Sydney?")]
### Invoke graph with second input & config
response = graph.invoke({"messages": input_messages}, config)
```

```txt
How far is it from Sydney?
= Ai Message
```

```python
### Print Conversation Messages
for msg in response['messages']:
msg.pretty_print()
```

## Output:

```rst
==========================
```

```txt
Hi, my name is John and am interested in beach holiday
=== Ai Message ==
```

Hi John! How about exploring some beautiful beach destinations like Bali, Maldives, or the Caribbean?

```txt
==== Human Message
```

Bali is about 6.5 hours, the Maldives roughly 10 hours, and the Caribbean around 15-16 hours from Sydney by flight.

## Check Memory in Store

Let us now run the snippet below to see the memory content accumulated in Store after two graph invocations. From the output, it can be seen that it has built a factual profile about the user with ID “john@213”:

```txt
### Get memory from the store using namespace and key
user_id = "john@213"
memory_namespace = ("user_profile",user_id)
key = "profile"
existing_memory = store.get(memory_namespace, key)
existing_memory.dict()
```

## Output:

```txt
{'namespace': ['user_profile', 'john@213'],
'key': 'profile',
value': {'memory': '- Name: John\n- Interests: Beach holidays\n-
Location: Sydney\n- Travel Preferences: Interested in destinations like
Bali, Maldives, and the Caribbean.'},
```

```txt
Chapt Imlmtim
```

```txt
'created_at': '2026-01-01T19:53:41.509844+00:00',
'updated_at': '2026-01-01T19:53:41.509860+00:00'}
```

## Invoke the Graph with a New Thread

Let us now invoke the graph with a different thread\_id but the same user\_id. This time, we ask for suggestions for a weekend trip with family. Since the agent has access to long-term memory in Store, it knows that John lives in Sydney and accordingly gives personalized suggestions for nearby locations.

This also validates our understanding that long-term memory in Store is available across multiple threads of Checkpointer’s short-term memory, as shown in Figure 13-8:

```python
### Create config with another thread ID but same user_id
config = {"configurable": {"thread_id": "s2", "user_id": "john@213"}}
### User input
input_messages = [HumanMessage(content="Please suggest some trip ideas over
weekend with family")]
## Invoke graph with config
response = graph.invoke({"messages": input_messages}, config)
### Print Conversation Messages
for msg in response['messages']:
msg.pretty_print()
Output:
Human Message
Please suggest some trip ideas over weekend with family
Ai Message
```

Consider a family beach trip to the Central Coast or a getaway to Jervis Bay for stunning beaches and relaxation!

## Check Memory in Store

Let us again check Store for the same user using the snippet below. We can see from the output that the new fact about John having a family has been updated in the long-term memory by the second thread above:

```python
### Get memory from the store using namespace and key
user_id = "john@213"
memory_namespace = ("user_profile",user_id)
key = "profile"
existing_memory = store.get(memory_namespace, key)
existing_memory.dict()
Output:
{'namespace': ['user_profile', 'john@213'],
'key': 'profile',
'value': {'memory': '- **Name:** John\n- **Location:** Sydney\n- **Travel
Preferences:**\n
with family'},
'created_at': '2025-12-30T18:06:53.655188+00:00',
updated_at': '2025-12-30T18:06:53.655210+00:00'}
```

## Example with PostgresStore

The InMemoryStore we used in the previous example is not recommended for production use, as its contents are stored temporarily in RAM. In this section, we will use PostgresStore to save long-term memory inside the Postgres database.

**Note** It is assumed that you already have a Postgres DB running in your system and the langgraph-checkpoint-postgres package installed, as explained in Chapter 12.

## Set Up in Postgres DB

The PostgresStore requires certain tables to store the data along with its related metadata. As a one-time setup, we have to create these tables by calling the setup() method of PostgresStore. Just like we did for the PostgresSaver checkpointer, here we will create tables in the “langgraph” schema.

To do the setup, run the snippet below in Jupyter Notebook.

**Caution** Change the details of the connection string according to your Postgres details. You only have to leave “options=-c%20search\_path%3Dlanggraph” untouched; the rest will depend on your Postgres setup.

```python
This code connects to the Postgres DB using the connection string and creates
the “langgraph” schema if it does not exist. Finally, it uses the setup() method of
PostgresStore to create the required tables in the langgraph schema:
import psycopg
from langgraph.store.postgres import PostgresStore
### Define Postgres connection string
DB_URI = "postgresql://ankur@localhost/postgres?options=-c%20search
path%3Dlanggraph"
### Create "langgraph" schema in database
with psycopg.connect(DB_URI, autocommit=True) as conn:
with conn.cursor() as cur:
cur.execute("CREATE SCHEMA IF NOT EXISTS langgraph")
### Create Tables for PostgresStore
with PostgresStore.from_conn_string(DB_URI) as store:
store.setup()
Now, if you check in the Postgres DB, two tables for PostgresStore will appear
in the “langgraph” schema. (The first four tables below belong to the PostgresSaver
Checkpointer created in Chapter 12.) Unless you are curious, it is not required to check
inside these tables:
```

```perl
postgres=# set search_path to langgraph;
SET
postgres=# \dt
```

<table><tr><td colspan="2">List of relations</td></tr><tr><td>Schema Name</td><td>I Type I Owner</td></tr><tr><td></td><td></td></tr><tr><td>langgraph I checkpoint_blobs</td><td>I table I ankur</td></tr><tr><td>langgraph I checkpoint_migrations I table I ankur</td><td></td></tr><tr><td>langgraph I checkpoint_writes</td><td>I table I ankur</td></tr><tr><td>langgraph I checkpoints</td><td>I table I ankur</td></tr><tr><td>langgraph I store</td><td>I table I ankur</td></tr><tr><td>langgraph I store_migrations</td><td>I table I ankur</td></tr><tr><td>(6 rows)</td><td></td></tr></table>

## Example of PostgresStore

Here, we are going to reuse the same graph setup we saw in the earlier example for InMemoryStore. For brevity, the code for llm\_node, write\_memory, and graph creation has been omitted in the code below.

For short-term memory, we are using PostgresSaver to complement PostgresStore.

(We can choose any other Checkpointer also; there is no dependency between

PostgresSaver and PostgresStore.)

After creating the graph, we open connections to both PostgresSaver and PostgresStore and first compile the graph. Next, we define the configuration with thread id (for the checkpointer) and user\_id (for the namespace). Finally, we invoke the graph with an input to inquire about a beach holiday and print the messages as output:

import os

import psycopg

from dotenv import load\_dotenv

from langchain\_core.runnables import RunnableConfig

from langchain.messages import HumanMessage, SystemMessage

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.graph import StateGraph, MessagesState, START, END

from langgraph.checkpoint.postgres import PostgresSaver

## Chapt Imlmtim

```python
from langgraph.store.base import BaseStore
from langgraph.store.postgres import PostgresStore
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Define OpenAI Chat Model
llm = ChatOpenAI(model="gpt-5-mini")
### Define Postgres connection string
DB_URI = "postgresql://ankur@localhost/postgres?options=-c%20search_
path%3Dlanggraph"
### <code for llm_node() same as earlier example>
### <code for write_memory() same as earlier example>
### <code for StateGraph creation, same as earlier example>
with (
PostgresStore.from conn string(DB URI) as store,
PostgresSaver.from conn string(DB URI) as checkpointer,
):
### Compile the graph with the checkpointer and store
graph = graph_builder.compile(checkpointer=checkpointer,
store=store)
### Create config with thread ID for short-term memory & user_id for
long-term memory
config = {"configurable": {"thread_id": "s1", "user_id":
"john@213"}}
### User input
input_messages = [HumanMessage(content="Hi, my name is John and am
interested in beach holiday")]
## Invoke graph with config
response = graph.invoke({"messages": input_messages}, config)
```

```txt
### Print Conversation Messages
for msg in response['messages']:
msg.pretty_print()
Output:
Human Message
Hi, my name is John and am interested in beach holiday
==== Ai Message ==
Hi John! How about a beach holiday in the Maldives or Hawaii?
Let us use the snippet below to check the entry inside PostgresStore using the get()
method. We can see that the value field now holds factual information about the user as
long-term memory:
### Define Postgres connection string
DB_URI = "postgresql://ankur@localhost/postgres?options=-c%20search
path%3Dlanggraph"
with (
PostgresStore.from conn string(DB URI) as store,
PostgresSaver.from conn string(DB URI) as checkpointer,
):
### Get memory from the store using namespace and key
user_id = "john@213"
memory namespace = ("user profile",user id)
key = "profile"
existing_memory = store.get(memory_namespace, key)
print(existing_memory.dict())
Output:
{'namespace': ['user_profile', 'john@213'],
'key': 'profile',
value': {'memory': '- Name: John\n- Interests: Beach holiday'},
'created_at': '2025-12-31T00:08:20.729286+05:30',
'updated_at': '2025-12-31T00:08:20.729286+05:30'}
```

**Note** From this point, you can initiate another session with a new thread\_id for the same user and get a personalized response from the agent, just like we did in the InMemoryStore example earlier.

## Summary

Here are the key takeaways from this chapter:

In agents, we can implement two types of memory: short-term memory and long-term memory.

Short-term memory helps agents remember details of past interactions for a particular session only. It is implemented in LangGraph using Checkpointers.

Long-term memory helps agents to remember factual details across multiple sessions. It is implemented using stores in LangGraph.

# Human-In-The-Loop, Time Travel, and Streaming

## Introduction

In this chapter, we will learn about three important concepts of Human-In-The-Loop, Time Travel, and streaming in LangGraph.

By the end of this chapter, you will

Understand the concept and importance of Human-In-The-Loop in agent design.

Learn different patterns of Human-In-The-Loop and how they can be implemented in LangGraph.

Learn the concept of Time Travel in LangGraph.

Explore various streaming options available in LangGraph.

## Implementing Human-In-The-Loop

In this section, we will learn about Human-In-The-Loop, an important design pattern for enterprise-grade Agentic applications.

## Motivation for Human-In-The-Loop

So far, we have learned to create LLM Agents that can reason and take actions via tool calls. In theory, we can now create agents that can autonomously perform sophisticated end-to-end tasks without human intervention. However, this level of complete autonomy is not recommended in real-world applications.

Imagine granting agents complete autonomy to carry out actions involving monetary transactions—for example, stock purchases or sales, travel bookings, online purchases, etc. If an agent goes rogue for any reason or misinterprets the instruction, it can lead to financial losses.

The above examples of monetary transactions are ones with which you can easily relate. However, there can be many other critical scenarios, specific to a domain or application or to an enterprise, where we cannot give the agents free rein. Hence, as a best practice, it is recommended to keep human-level review or approval at critical steps in the Agentic workflow. A more formal name of this design pattern is called Human-In-The-Loop.

Figure 14-1 illustrates a hypothetical example of a Travel Agent, where Human-In-The-Loop design has been used to obtain human approval before booking travel tickets.

![](images/page_595_image_4.jpg)

Figure 14-1. Human-In-The-Loop design

## Implementing Human-In-The-Loop

In LangGraph, we can implement Human-In-The-Loop easily by using the following two built-in utilities:

**interrupt():** This function, when placed inside a node, stops the graph execution at that point indefinitely. At this point, interrupt() sends a signal that the graph requires human input to resume execution. Besides this, the state of the graph up to that point is also saved by the Checkpointer.

**Command():** We can pass human input to the graph using the “resume” parameter of this Command() utility. This signals the graph to resume execution. Internally, the graph loads its previously saved state from the Checkpointer and resumes execution.

**Important** Use of Checkpointers is a mandatory prerequisite to implement Human-In-The-Loop with the above utilities for saving graph state. Since the graph can remain in an interrupted state indefinitely until it receives human input, it is recommended to use database-enabled Checkpointers in production.

## Example of Human-In-The-Loop

Let us understand with an example how to implement Human-In-The-Loop in LangGraph.

## Setup

Here we import both the interrupt and Command modules from the langgraph.types package. Next, we define a state schema with two fields for input and output.

We then create a simple node function and add two print functions at the start and end to track the execution flow. In between, we insert an interrupt() function with a string message prompting the user to enter their name to continue. Subsequently, when the graph is resumed, the user’s response will be captured in the “human\_value” variable and returned as part of the output.

Finally, we construct the graph with this single node and compile it with the InMemorySaver checkpointer and visualize it:

import uuid

from typing import Optional

from typing\_extensions import TypedDict

from IPython.display import Image, display

from langgraph.checkpoint.memory import InMemorySaver

from langgraph.constants import START

from langgraph.graph import StateGraph

from langgraph.types import interrupt, Command

```python
Chapter 14 HT Ti Tli
### State Schema
class State(TypedDict):
input: str
output: Optional[str]
### Node Function
def node(state: State):
print("Node execution started..")
### Interrupt the node execution
human value = interrupt("Please tell me your name to continue.")
print("Node execution ends, returning state value..")
return {"output": "Hello "+ human value}
### Create a single node graph
builder = StateGraph(State)
builder.add_node("node", node)
builder.add_edge(START, "node")
### Compile graph with InMemorysaver
checkpointer = InMemorySaver()
graph = builder.compile(checkpointer=checkpointer)
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
Output:
```

![](images/page_597_image_1.jpg)

## Invoke the Graph

Let us now invoke the graph with a unique thread\_id, generated automatically by the uuid module. In the output, the first line “Node execution started..” comes from the first print statement inside the node. The second print statement is not printed because execution stopped midway through the interrupt().

When we print the response from the graph, notice that there is a ‘\_\_interrupt\_\_’ field with interrupt details, including an ID generated internally:

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke graph
response = graph.invoke({"input": "Hello"}, config)
### Print Response
print(response)
Output:
Node execution started..
{'input': 'Hello', '__interrupt__': [Interrupt(value='Please tell me your
name to continue.', id='35424be28e5ca6cc29e2d0507c654c22')]}
```

## Resume Execution

Now, let us again invoke the graph using the Command utility, with the username “Peter” in the resume parameter. Make sure to keep the configuration with the same thread\_id used in the previous step. This time, the output shows that the graph was executed successfully:

```txt
### Invoke Graph with Command with value to resume node execution
response = graph.invoke(Command(resume="Peter"), config)
```

**Output**:

Node execution ends, returning state value..

```yaml
{'input': 'Hello', 'output': 'Hello Peter'}
```

**Note** You can send any type of values in the resume parameter as long as your interrupt setup can retrieve the value and make use of it for further processing.

## Understand Output

In the above output, observe that during resume, the first print statements at the top of the node function appear again. This is because when we invoked the graph for the second time, node execution restarted from the beginning. Intuitively, you would have expected node execution to resume from the point of the interrupt. But this is not the case. This is the inherent behavior of LangGraph to handle interrupts!

**Caution** The resume parameter of Command can be misleading because the node execution essentially restarts from the beginning, by design. H preceding interrupt() should be idempotent in nature, that is, it should always produce the same outcome despite of multiple executions. O unpredictable results.

## Common Use Cases of Human-In-The-Loop

Using interrupt() and Command(), you can incorporate Human-In-The-Loop at any point in the Agentic workflow as per your requirements. However, let us explore two common use cases that you are most likely to encounter:

**Approval of Tool Execution:** For tools with critical functionality, it is recommended to obtain human approval before the agent executes them. Otherwise, if the agent executes a tool incorrectly without human review, the consequences can be serious.

**Modifying Inputs:** There may be scenarios where the human, after review, wants to modify the inputs to node functions or tools. It can be due to their change of mind or simply because the original input was wrong.

Let us see the above use cases with a single example below.

## Example

In this example, we will use the buy\_stock() tool to simulate the purchase of a given quantity of stock. We have already seen this tool in Chapter 11.

Since this tool performs a critical action that involves monetary risk, we will use interrupt() to request user approval before proceeding. Also, we will give the user the opportunity to modify the stock quantity while approving.

## Setup

In this setup, we bind the LLM with the tool buy\_stock() and use it in the node “tool calling\_llm”. Below this node, we place LangGraph’s built-in node, ToolNode, which takes tool call details and actually executes the tool.

Let us focus on the buy\_stock() tool function. Here, we use interrupt() to send execution details in a dictionary format to the user for approval.

The user response is also expected to be in a dictionary format, from which we extract the “approval” field to determine whether the user has approved. If the user has approved, another check is done to see if the user has provided a modified quantity of stock in the “modified\_qty” field; otherwise, it continues with the original qty.

Finally, a confirmation message is returned for stock purchase or cancellation as per the user’s approval:

import os

import uuid

from dotenv import load\_dotenv

from typing import TypedDict

from langchain.tools import tool

from langchain\_openai import ChatOpenAI

from IPython.display import Image, display

from langgraph.prebuilt import ToolNode

from langgraph.checkpoint.memory import InMemorySaver

from langgraph.graph import StateGraph, START, END, MessagesState

from langchain.messages import HumanMessage

from langgraph.types import Command, interrupt

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

os.environ["OPENAI\_API\_KEY"] = os.getenv('OPENAI\_API\_KEY')

## Chapter 14 HT Ti Tli

```txt
### Tool Function
@tool
def buy_stock(name: str, qty: int) -> str:
"""This function buys a specific quantity of a stock."""
### Interrupt to confirm buy request
user _response = interrupt({
"stock": name,
"quantity": qty,
"action": "buy",
"message": f"Please confirm purchase of {qty} stocks of {name}
(yes/no):",
})
### If user approves, proceed with purchase; else cancel
if user_response.get("approval").lower() == "yes":
### Retrieve modified qty or use original qty
qty = user_response.get("modified_qty",qty)
### Return successful purchase confirmation
return f"Successfully purchased {qty} shares of {name}.'
else:
### Return purchase cancellation confirmation
return f"Cancelled purchase of {qty} shares of {name}."
### Create tools list
tools = [buy_stock]
### Define OpenAI Chat Model and bind with Tools
llm = ChatOpenAI(model="gpt-5-mini").bind_tools(tools)
### Define Node with Tool Calling LLM
def tool_calling_llm(state: MessagesState):
result = 11m.invoke(state["messages"])
return {"messages": state["messages"] + [result]}
### Create Graph
graph_builder = StateGraph(MessagesState)
594
```

```python
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tools_execution", ToolNode(tools))
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_edge("tool_calling_llm", "tools_execution")
graph_builder.add_edge("tools_execution", END)
```

```txt
### Compile Graph with InMemorySaver Checkpointer
checkpointer = InMemorySaver()
graph = graph_builder.compile(checkpointer=checkpointer)
```

```txt
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Output:

![](images/page_602_image_5.jpg)

## Invoke the Graph

Let us now invoke the graph with input to purchase 19 Microsoft stocks. In the output, we print the response messages, and since we already expected an interrupt, we also print the interrupt details. Clearly, from the output, we can see that the execution has stopped before the tool execution:

```python
### Create config with thread ID
config = {"configurable": {"thread_id":uuid.uuid4()}}
### Invoke Graph
response = graph.invoke({"messages": HumanMessage(content="Buy 19 shares of
Microsoft.")},config)
```

```python
Chapter 14 HT Ti Tli
### Print Messages
for m in response['messages']:
m.pretty_print()
### Print Interrupt Details (We expect this)
print(response["__interrupt__"])
```

## Output:

```txt
=== Human Message
```

```yaml
Buy 19 shares of Microsoft.
== = Ai Message
Tool Calls:
buy stock (cal1 Mw2BsKjhwJgkQsYk02kPfPXT)
Call ID: call_Mw2BsKjhwJgkQsYk02kPfPXT
Args:
name: Microsoft
qty: 19
[Interrupt(value={'stock': 'Microsoft', 'quantity': 19, 'action': 'buy',
'message': 'Please confirm purchase of 19 stocks of Microsoft (yes/no):'},
id='46b159b3ff74dcc3f15bd8c7b2ea8996')]
```

## Resume Execution with Approval

Now, to resume execution, we pass a dictionary {“approval”: “yes”} to the resume parameter of Command() and print the last message in the response. This time, we can see a ToolMessage in the output with successful confirmation of the stock purchase:

```txt
### Resume Graph with approval as "yes"
response = graph.invoke(Command(resume={"approval": "yes"}),config=config)
### Print Messages
response["messages"][-1].pretty_print()
```

```txt
Chapter 14 HT Ti Tli
Output:
Tool Message
Name: buy_stock
Successfully purchased 19 shares of Microsoft.
```

**Note** You can similarly try yourself to cancel the stock purchase by passing “no” above instead of “yes.”

## Resume Execution with Modifications

Let us now see the second scenario of modifying the inputs during resumption. In the snippet below, we again invoke the graph with the same request to buy 19 Microsoft shares. And to resume, we pass another field “modified\_qty” with a value of 25 inside the dictionary.

Our earlier setup recognizes this modification and buys 25 shares instead of the original 19. This is confirmed by the final ToolMessage in the output below:

```python
### Create config with thread ID
config = {"configurable": {"thread_id":uuid.uuid4()}}
### Invoke Graph
response = graph.invoke({"messages": HumanMessage(content="Buy 19 shares of
Microsoft.")},config)
### Print Messages
for m in response['messages']:
m.pretty_print()
### Print Interrupt Details (We expect this)
print(response["__interrupt__"])
#### - Resume Block
### Resume Graph with approval as "yes" and modified qty as 25
response = graph.invoke(Command(resume={"approval": "yes", "modified_qty":
25}),config=config)
```

```yaml
Name: buy_stock Name: buy stock
```

```txt
Chapter 14 HT Ti Tli
```

```txt
### Print Messages
response["messages"][-1].pretty_print()
```

## Output:

```txt
Human Message
Buy 19 shares of Microsoft.
Ai Message
Tool Calls:
buy_stock (cal1_ajWHoy5Wo7bINspnpShGZyoN)
Call ID: call_ajWH0y5W07bINspnpShGZyoN
Args:
name: Microsoft
qty: 19
[Interrupt(value={'stock': 'Microsoft', 'quantity': 19, 'action': 'buy',
'message': 'Please confirm purchase of 19 stocks of Microsoft (yes/no):'},
id='fb44b7e5b9255e4de4e1b7f134889216')]
=== === Tool Message ==
```

Successfully purchased 25 shares of Microsoft.

## Time Travel

In this section, we will learn the concept of Time Travel in LangGraph, which is based on Checkpointer.

## What Is Time Travel

The term “Time Travel” might appear fancy, but in the LangGraph context, it means the ability to re-execute the graph from one of its intermediate states.

There can be some practical situations where you would like to Time Travel, such as the following:

Debug the graph by executing it only from a certain state in between, instead of executing it from the start.

• Analyze or observe flow from only certain intermediate steps.

Modify the intermediate state to experiment with the flow using an alternative input value.

**Note** If the state is modified before re-execution, it forks a new execution path from that point, as shown in Figure 14-2.

![](images/page_606_image_4.jpg)

Figure 14-2. Time Travel scenarios

## Performing Time Travel

The implementation of Time Travel completely depends on Checkpointer and its methods. The typical steps to perform Time Travel look as follows:

i. Execute the graph completely for the first time.

ii. Use the get\_state\_history() method to fetch the state history of the graph and identify the state from where you want to re-execute.

iii. Use the configuration of the identified state to execute the graph again from that point.

iv. Alternatively, use the update\_state() method to change values in the identified state, and then execute the graph.

## Example of Time Travel

Let us understand Time Travel with the following example.

## Setup

In this setup, we create a graph with two nodes, each using an LLM. The first node generates a random topic, and the second node generates a fact about the given topic. The graph is compiled with an InMemory checkpointer and then visualized:

```python
import os
import uuid
from dotenv import load_dotenv
from IPython.display import Image, display
from langchain_openai import ChatOpenAI
from typing_extensions import TypedDict, NotRequired
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### State Schema
class State(TypedDict):
topic: NotRequired[str]
fact: NotRequired[str]
### Node Function 1
def generate_topic(state: State):
### Invoke LLM to generate a random topic
output = llm.invoke("Give me a random topic for a fact. Reply with just
one word")
return {"topic": output.content}
```

```python
### Node Function 2
def generate_facts(state: State):
### Invoke LLM to generate a fact for the given topic on the topic
output = llm.invoke(f"Write a one line fact about {state['topic']}")
return {"fact": output.content}
### Create Graph
graph_builder = StateGraph(State)
graph_builder.add_node("generate_topic", generate_topic)
graph_builder.add_node("generate_facts", generate_facts)
graph_builder.add_edge(START, "generate_topic")
graph_builder.add_edge("generate_topic", "generate_facts")
graph_builder.add_edge("generate_facts", END)
### Compile graph with InMemorySaver checkpointer
checkpointer = InMemorySaver()
graph = graph_builder.compile(checkpointer=checkpointer)
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

## Output:

![](images/page_608_image_3.jpg)

## Invoke the Graph

Let us now invoke the graph with the code below. Note that since our setup does not require any input, we are using an empty dictionary in invoke():

```txt
Chapter 14 HT Ti Tli
```

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke Graph
graph.invoke({}, config)
```

**Output**:

```txt
{'topic': 'Bioluminescence',
'fact': 'Bioluminescence is the natural phenomenon where living organisms,
such as fireflies and certain deep-sea creatures, produce light through
biochemical reactions.'}
```

## Get State History

Next, we can use the get\_state\_history() method to fetch state history, convert it to a list, and print its details:

```python
### Fetch State History as List
states = list(graph.get_state_history(config))
### Print State Configurations
for state in states:
print(state.next)
print(state.config)
print("\n")
Output:
()
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebf85-fb93-6828-8002-
fbdde2b4aa03'}}
('generate_facts',)
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebf85-ede9-6cc2-8001-48303e
ff33ed'}}
```

```txt
Chapter 14 HT Ti Tli
('generate_topic',)
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebf85-d828-601e-8000-5e07dda6b59e'}}
('__start__',)
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebf85-d822-67e0-bfff-
c6964ceb00cf'}}
```

## Identify State

We can browse the above state history to identify the state from which we want to reexecute the graph. In this case, we want to re-execute from the ‘generate\_facts’ node. Since get\_state\_history() fetches states in reverse chronological order, our interested node is at index 1. Let us print the state details at index 1 to confirm everything:

```python
### Identify the state to update
identified_state = states[1]
### Print details to confirm
print(identified_state.next)
print(identified_state.values)
print(identified_state.config)
Output:
('generate_facts',)
{'topic': 'Bioluminescence'}
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebf85-ede9-6cc2-8001-48303e
ff33ed'}}
```

## Scenario 1: Re-execute Without Updates

We can now use the config of the identified state to invoke the graph. Also, notice that instead of a dictionary, we are passing None, which helps invoke() understand this is not a regular run. In the output, you should see facts for the same topic we saw earlier:

```txt
### Re-execute graph from identified checkpoint
graph.invoke(None, identified_state.config)
```

```txt
Chapter 14 HT Ti Tli
```

## Output:

```txt
{'topic': 'Bioluminescence',
'fact': 'Bioluminescence is a natural phenomenon where living organisms,
such as fireflies and certain deep-sea creatures, produce light through
biochemical reactions, often to attract mates, deter predators, or
lure prey.'}
```

## Scenario 2: Re-execute with State Updates

We can also use the update\_state() method to update the value of the state, in our case, the topic. This returns a new configuration, consisting of a new checkpoint\_id but the same thread\_id.

We can pass this new config to the invoke() method, and this time, we can see that it has generated facts for the new topic we provided:

```python
### Update State
new_config = graph.update_state(identified_state.config, values={"topic":
"Mars"})
print(new_config)
### Resume graph from new checkpoint
graph.invoke(None, new_config)
Output:
{'configurable': {'thread_id': '686a1be1-0665-4879-b380-8108622174e1',
'checkpoint_ns': '', 'checkpoint_id': '1f0ebff4-4ff1-6d98-8002-
8519154b583c'}}
{'topic': 'Mars',
'fact': 'Mars has the largest volcano in the solar system, Olympus Mons,
which stands about 13.6 miles (22 kilometers) high.'}
```

**Note** We can update the state value multiple times from the originally identified step. Effectively, each time we end up forking a different execution path, which is ideal for experimentation.

## Streaming

In this section, we will learn about various streaming options available with LangGraph, along with examples.

## Motivation for Streaming

In Chapter 3, we saw that we can stream LLM responses in token chunks progressively as they are generated using the stream() method. This is in contrast to the invoke() method, where the entire response is generated at the LLM and then returned.

This is particularly useful in a user-facing frontend application, such as a chatbot, where users don’t have to wait for the entire response to be generated at the LLM before they can see it. Streaming allows them to see the response in real time, thus reducing lag and improving the user experience.

Similarly, LangGraph also supports streaming from the graph using the stream() method. It also supports asynchronous streaming using the astream() method.

LangGraph can not only stream LLM responses but also internal details of the graph state and checkpointers. All this makes LangGraph a powerful choice for designing agents for a frontend application.

## Streaming Modes in LangGraph

LangGraph offers multiple streaming modes to manage what details are streamed from the graph. The supported modes are listed in Table 14-1 and can be configured in the stream\_mode parameter of stream() or astream() method. It is also possible to configure multiple modes to stream corresponding details simultaneously.

Table 14-1. Streaming Modes in LangGraph

| Modes | Description |
| --- | --- |
| values | Streams the full state of the graph at each step |
| updates | Streams only the updates that happened at each step |
| messages | Streams messages from the LLM |
| custom | Streams custom data from nodes through get_stream_writer() |
| checkpoints | Streams checkpoint details from the graph configured with a checkpointer |
| tasks | Streams start and finish details of each task of the graph configured with a checkpointer |
| debug | Streams verbose details of graph execution with all possible details |

## Examples of Streaming Modes

In this section, let us understand each streaming mode with examples.

## Set Up For Example

First of all, let us set up a graph that will be used to show examples of all the streaming modes. To do this, we recreate the graph for the ReACT Agent we saw in Chapter 11. The code is similar, but we have added get\_stream\_writer to the stock\_market tool to help stream custom output during execution.

All other details should appear familiar to you as they have been covered in the preceding chapters of LangGraph. With this in mind, let us now see how the different streaming modes work in the following sections:

import os

import uuid

import random

from dotenv import load\_dotenv

from IPython.display import Image, display

from langgraph.graph import StateGraph, START, END

from langgraph.graph import MessagesState

from langchain.messages import HumanMessage

```python
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langchain.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.config import get_stream_writer
### Loading OpenAI API from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
### Initialize Stream Writer
writer = get_stream_writer()
### Stream custom data
writer(f"Connecting to stock exchange server..")
writer(f"Retrieving stock price of : {name}..")
price = round(random.uniform(10, 500), 2)
return price
### Create Tool List
tool_list = [stock_price]
### Bind List of Tools with LLM
llm_with_tools = llm.bind_tools(tool_list)
### Tool Calling Node
def tool_calling_llm(state: MessagesState):
return {"messages": [11m_with_tools.invoke(state["messages"])]}
### Initialize StateGraph with MessagesState
graph_builder = StateGraph(MessagesState)
```

## Chapter 14 HT Ti Tli

```r
### Add Node to StateGraph
graph_builder.add_node("tool_calling_llm", tool_calling_llm)
graph_builder.add_node("tools", ToolNode(tool_list))
### Add Edges to StateGraph
graph_builder.add_edge(START, "tool_calling_llm")
graph_builder.add_conditional_edges(
"tool_calling_llm",
tools_condition,
)
graph_builder.add_edge("tools", "tool_calling_llm")
### Compile Graph
graph = graph_builder.compile(checkpointer=InMemorySaver())
### Visualize Graph
display(Image(graph.get_graph().draw_mermaid_png()))
```

**Output**:

![](images/page_615_image_3.jpg)

## Example of Values Mode

Here, we pass stream\_mode= “values” in the stream() method for executing the graph. It continuously streams chunks, each containing full state details at each step. These chunks are printed in the output below, which has been truncated in between for brevity:

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
```

## ## Stream graph

for chunk in graph.stream({"messages": [HumanMessage(content="What is current stock price of Tesla?")]},

print("\n",chunk)

## Output:

```txt
{'messages': [HumanMessage(content='What is current stock price of Tesla?',
additional_kwargs={}, response_metadata={}, id='2c798eb3-635d-4e0a-9516-4
4b224b5c7d5')]}
{'messages': [HumanMessage(content='What is current stock price of Tesla?',
additional_kwargs={}, response_metadata={}, id='2c798eb3-635d-4e0a-
9516-44b224b5c7d5'), AIMessage(content='', additional_kwargs={'refusal':
None}, response_metadata={'token_usage': {'completion_tokens': 152,
'prompt_tokens': 136, 'total_tokens': 288, 'completion_tokens_details':
{'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_
tokens': 128, 'rejected_prediction_tokens': 0}, 'prompt_tokens_details':
{'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai',
'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': None, 'id':
'chatcmpl-DTlTtKlyjtuzFZRY6v2W2yiapIEAB', 'service_tier': 'default',
'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run--019d8109-
db61-76e1-a148-40def1acebe1-0', tool_calls=[{'name': 'stock_price',
'args': {'name': 'TSLA'}, 'id': 'call_5KknKIuJ39ZcffhdQZI0x0nY', 'type':
'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_tokens': 136,
'output_tokens': 152, 'total_tokens': 288, 'input_token_details': {'audio':
0, 'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning':
128}})]}
```

## Chapter 14 HT Ti Tli

```txt
{'messages': [HumanMessage(content='What is current stock
price of Tesla?', additional_kwargs={}, response_metadata={},
id='2c798eb3-635d-4e0a--
additional_kwargs={'refusal': None}, response_metadata={'token_usage':
{'completion_tokens': 152, 'prompt_tokens': 136, 'total_tokens': 288,
'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio
tokens': 0, 'reasoning_tokens': 128, 'rejected_prediction_tokens': 0},
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}},
'model_provider': 'openai', 'model_name': 'gpt-5-mini-2025-08-07',
'system_fingerprint': None, 'id': 'chatcmpl-DTlTtKlyjtuzFZRY6v2W2yiapIEAB',
service_tier': 'default', 'finish_reason': 'tool_calls', 'logprobs':
None}, id='lc_run--019d8109-­-
calls=[{'name': 'stock_price', 'args': {'name': 'TSLA'}, 'id': 'call_5K
knKIuJ39ZcffhdQZI0x0nY', 'type': 'tool_call'}], invalid_tool_calls=[],
usage_metadata={'input_tokens': 136, 'output_tokens': 152, 'total_tokens':
288, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output_token
details': {'audio': 0, 'reasoning': 128}}), ToolMessage(content='209.62',
name='stock_price', id='6b1ef852-b72a-4671-9a40-6c22ab317364', tool_call
id='call_5KknKIuJ39ZcffhdQZI0x0nY'), AIMessage(content='Tesla (TSLA)
is currently $209.62 per share (USD).
percent change, an intraday chart, historical prices, or related news?',
additional_kwargs={'refusal': None}, response_metadata={'token_usage':
{'completion_tokens': 302, 'prompt_tokens': 168, 'total_tokens': 470,
'completion_tokens_details': {'accepted_prediction_tokens': 0, 'audio
tokens': 0, 'reasoning_tokens': 256, 'rejected_prediction_tokens': 0},
prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}},
'model_provider': 'openai', 'model_name': 'gpt-5-mini-2025-08-07',
system_fingerprint': None, 'id': 'chatcmpl-DTlTxeXIhuKS1lXA3zBUF9GUcNLKf',
'service_tier': 'default', 'finish_reason': 'stop', 'logprobs': None},
id='lc_run--019d8109-­-
invalid_tool_calls=[], usage_metadata={'input_tokens': 168, 'output
tokens': 302, 'total_tokens': 470, 'input_token_details': {'audio': 0,
'cache_read': 0}, 'output_token_details': {'audio': 0, 'reasoning':
256}})]}
```

## Example of Updates Mode

Let us now pass stream\_mode = “updates” to the stream() method here. Unlike the “values” mode, which streams the full state at every step, the “updates” mode streams only the state updates at each step:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
stream_mode="updates",
config=config):
print("\n",chunk)
```

## Output:

```txt
{'tool_calling_llm': {'messages': [AIMessage(content='', additional
kwargs={'refusal': None}, response_metadata={'token_usage': {'completion
tokens': 88, 'prompt_tokens': 136, 'total_tokens': 224, 'completion
tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0,
'reasoning_tokens': 64, 'rejected_prediction_tokens': 0}, 'prompt_tokens
details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider':
'openai', 'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint':
None, 'id': 'chatcmpl-DTlzRgHgN6NsBx5MVXXE17Rw4ejM0', 'service_tier':
'default', 'finish_reason': 'tool_calls', 'logprobs': None}, id='lc_run-
-019d8127-b33d-7423-88be-c3f43ac1658f-0', tool_calls=[{'name': 'stock
price', 'args': {'name': 'TSLA'}, 'id': 'call_oTpCNg5SB1gaPs9ElI4TFfUW',
'type': 'tool_call'}], invalid_tool_calls=[], usage_metadata={'input_
tokens': 136, 'output_tokens': 88, 'total_tokens': 224, 'input_token
details': {'audio': 0, 'cache_read': 0}, 'output_token_details': {'audio':
0, 'reasoning': 64}})]}}
{'tools': {'messages': [ToolMessage(content='378.85', name='stock
price', id='7bb9fe96-4497-418b-b388-7a289b383e79', tool_call_id='call
oTpCNg5SB1gaPs9ElI4TFfUW')]}}
```

## Chapter 14 HT Ti Tli

```txt
{'tool_calling_llm': {'messages': [AIMessage(content='The current market
price of Tesla (TSLA) is $378.85 per share (USD).\n\nWould you like
the price change, a recent chart, or alerts if it moves?', additional
kwargs={'refusal': None}, response_metadata={'token_usage': {'completion
tokens': 174, 'prompt_tokens': 168, 'total_tokens': 342, 'completion
tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0,
'reasoning_tokens': 128, 'rejected_prediction_tokens': 0}, 'prompt_tokens
details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider':
'openai', 'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint':
None, 'id': 'chatcmpl-DTlzUE9ylTQ6COKpfT0d9uxa64klK', 'service_tier':
'default', 'finish_reason': 'stop', 'logprobs': None}, id='lc_run-
-019d8127-c1a3-7e21-ac61-bf2101935ea4-0', tool_calls=[], invalid_tool
calls=[], usage_metadata={'input_tokens': 168, 'output_tokens': 174,
'total_tokens': 342, 'input_token_details': {'audio': 0, 'cache_read': 0},
output_token_details': {'audio': 0, 'reasoning': 128}})]}}
```

## Print the Step and Content

The above output still looks quite verbose. Hence, we can use the snippet below to extract the step and content from each chunk and print them as output:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
stream_mode="updates",
config=config):
for step, data in chunk.items():
print(f"\nstep: {step}")
print(f"content: {data['messages'][-1].content_blocks}")
Output:
step: tool_calling_llm
content: [{'type': 'tool_call', 'name': 'stock_price', 'args': {'name':
'TSLA'}, 'id': 'call_wraRyOjF2HgDGS6nHQhd6xMc'}]
```

```yaml
step: tools
content: [{'type': 'text', 'text': '89.32'}]
step: tool_calling_llm
content: [{'type': 'text', 'text': 'Tesla (TSLA) is currently trading at
$89.32 per share. \n\nNote: Market prices change rapidly - would you like
the latest intraday change (dollar and percent), a historical chart, or
price at market close?'}]
```

## Example of Messages Mode

With stream\_mode = “messages” in the stream() method, the code below streams a tuple of (AIMessageChunk, response\_metadata) in each chunk and prints it as output. This output has been truncated for brevity:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
stream_mode="messages",
config=config):
print("\n",chunk)
```

## Output:

```python
(AIMessageChunk(content='', additional_kwargs={}, response
metadata={'model_provider': 'openai'}, id='lc_run--019d817b-2808-7cc1-
98c9-5e0bf8badc0a', tool_calls=[{'name': 'stock_price', 'args': {},
'id': 'call_4ZrlIUMhcghM3lt9b578VM2e', 'type': 'tool_call'}], invalid
tool_calls=[], tool_call_chunks=[{'name': 'stock_price', 'args': '
'id': 'call_4ZrlIUMhcghM3lt9b578VM2e', 'index': 0, 'type': 'tool_call
chunk'}]), {'langgraph_step': 1, 'langgraph_node': 'tool_calling_llm',
'langgraph_triggers': ('branch:to:tool_calling_llm',), 'langgraph_path':
('__pregel_pull', 'tool_calling_llm'), 'langgraph_checkpoint_ns': 'tool
calling_llm:ac6e7d0e-­-
tool_calling_llm:ac6e7d0e-­-
```

```txt
Chapter 14 HT Ti Tli
```

```python
'openai', 'ls_model_name': 'gpt-5-mini', 'ls_model_type': 'chat', 'ls_
temperature': None})
```

```python
(AIMessageChunk(content='', additional_kwargs={}, response_metadata={'model
provider': 'openai'}, id='lc_run--019d817b-2808-7cc1-98c9-5e0bf8badc0a',
tool_calls=[{'name': '', 'args': {}, 'id': None, 'type': 'tool_call'}],
invalid_tool_calls=[], tool_call_chunks=[{'name': None, 'args': '{"',
'id': None, 'index': 0, 'type': 'tool_call_chunk'}]), {'langgraph_
step': 1, 'langgraph_node': 'tool_calling_llm', 'langgraph_triggers':
('branch:to:tool_calling_llm',), 'langgraph_path': ('__pregel_pull',
'tool_calling_llm'), 'langgraph_checkpoint_ns': 'tool_calling_llm:ac6e7d0e-
cccb-d61e-a59b-12cc151bae74', 'checkpoint_ns': 'tool_calling_llm:ac6e7d0e-
cccb-d61e-a59b-12cc151bae74', 'ls_provider': 'openai', 'ls_model_name':
gpt-5-mini', 'ls_model_type': 'chat', 'ls_temperature': None})
```

```python
(AIMessageChunk(content='', additional_kwargs={}, response_metadata={'model
provider': 'openai'}, id='lc_run--019d817b-2808-7cc1-98c9-5e0bf8badc0a',
tool_calls=[], invalid_tool_calls=[{'name': None, 'args': 'name', 'id': None,
error': None, 'type': 'invalid_tool_call'}], tool_call_chunks=[{'name':
None, 'args': 'name', 'id': None, 'index': 0, 'type': 'tool_call_chunk'}]),
{'langgraph_step': 1, 'langgraph_node': 'tool_calling_llm', 'langgraph
triggers': ('branch:to:tool_calling_llm',), 'langgraph_path': ('__pregel_pull',
'tool_calling_llm'), 'langgraph_checkpoint_ns': 'tool_calling_llm:ac6e7d0e-
cccb-d61e-a59b-12cc151bae74', 'checkpoint_ns': 'tool_calling_llm:ac6e7d0e-
cccb-d61e-a59b-12cc151bae74', 'ls_provider': 'openai', 'ls_model_name': 'gpt-5-
mini', 'ls_model_type': 'chat', 'ls_temperature': None})
```

## Print Only Content

Let us modify the snippet to stream only the LLM content as a single line, which can be useful for integrating with a frontend application for the user:

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream Graph
for token, metadata in graph.stream({"messages":
[HumanMessage(content="What is current stock price of Tesla?")]},
```

```python
stream_mode="messages",
config=config):
if token.content: # Check if there's actual content
if metadata['langgraph_node'] != 'tools': # Make sure its not tools
call content
print(token.content, end="", flush=True) # Print token
```

## Output:

The current market price of Tesla (TSLA) is \$297.85 per share.

## Example of Custom Mode

In stream\_mode = “custom”, the code below streams custom data written by get\_stream\_ writer() in the stock\_price() tool function:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
stream mode="custom",
config=config):
print(chunk)
```

## Output:

```txt
Connecting to stock exchange server..
Retrieving stock price of : TSLA..
```

## Example of Checkpoints Mode

Here, we are using stream\_mode=”checkpoints” in the stream() method, which streams checkpoint details. The output has been truncated for brevity:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph
```

for chunk in graph.stream({"messages": [HumanMessage(content="What is current stock price of Tesla?")]},

print("\n",chunk)

## Output:

```jsonl
{'config': {'configurable': {'checkpoint_ns': '', 'thread_id': '00a2ca54-
b47a-4d18-9c68-5b49897bd19e', 'checkpoint_id': '1f13590a-7955-6e60-bfff-
fd49304f0f50'}}, 'parent_config': None, 'values': {'messages': []},
'metadata': {'source': 'input', 'step': -1, 'parents': {}}, 'next': ['
start__'], 'tasks': [{'id': '4a51eee8-a8f0-22a6-9347-7a126c3b73e6', 'name':
_start__', 'interrupts': (), 'state': None}]}
{'config': {'configurable': {'checkpoint_ns': '', 'thread_id': '00a2ca54-
b47a-4d18-9c68-5b49897bd19e', 'checkpoint_id': '1f13590a-796a-6996-8000-
ca4d06bbfae7'}}, 'parent_config': {'configurable': {'checkpoint_ns':
'', 'thread_id': '00a2ca54-b47a-4d18-9c68-5b49897bd19e', 'checkpoint
id': '1f13590a-7955-6e60-bfff-fd49304f0f50'}}, 'values': {'messages':
[HumanMessage(content='What is current stock price of Tesla?',
additional_kwargs={}, response_metadata={}, id='4fbcb618-ca6b-42e2-
b60e-80ea62141297')]}, 'metadata': {'source': 'loop', 'step': 0, 'parents':
{}}, 'next': ['tool_calling_llm'], 'tasks': [{'id': '36bf97a8-1422-
bee3-4c33-48efb360daef', 'name': 'tool_calling_llm', 'interrupts': (),
state': None}]}
```

## Example of Tasks Mode

Here, we are using stream\_mode=”tasks”, which streams only task details at each step in the output (truncated for brevity):

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream agent
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
stream mode="tasks",
```

config=config):

```lua
print("\n",chunk)
```

## Output:

```python
{'id': 'a547220d-f987-578e-0707-f9cbd2dbeb93', 'name': 'tool_calling_llm',
'input': {'messages': [HumanMessage(content='What is current stock price of
Tesla?', additional_kwargs={}, response_metadata={}, id='1546d3d3-f04f-4474
-8262-9d18ecf46477')]}, 'triggers': ('branch:to:tool_calling_llm',)}
```

```python
{'id': 'a547220d-f987-578e-0707-f9cbd2dbeb93', 'name': 'tool_calling_llm',
'error': None, 'result': {'messages': [AIMessage(content='', additional
kwargs={'refusal': None}, response_metadata={'token_usage': {'completion
tokens': 88, 'prompt_tokens': 136, 'total_tokens': 224, 'completion
tokens_details': {'accepted_prediction_tokens': 0, 'audio_tokens': 0,
'reasoning_tokens': 64, 'rejected_prediction_tokens': 0}, 'prompt_tokens
details': {'audio_tokens': 0, 'cached_tokens': 0}}, 'model_provider': 'openai',
'model_name': 'gpt-5-mini-2025-08-07', 'system_fingerprint': None, 'id':
'chatcmpl-DTocfV5dIbGKKOQ3fBhCuCHHVQ6yb', 'service_tier': 'default', 'finish
reason': 'tool_calls', 'logprobs': None}, id='lc_run--019d81c2-20e9-7522-a2a1-
f63001b0a469-0', tool_calls=[{'name': 'stock_price', 'args': {'name': 'TSLA'},
'id': 'call_eNF8zgP6Xx1L5u30vGGM9BRc', 'type': 'tool_call'}], invalid_tool
calls=[], usage_metadata={'input_tokens': 136, 'output_tokens': 88, 'total
tokens': 224, 'input_token_details': {'audio': 0, 'cache_read': 0}, 'output
token_details': {'audio': 0, 'reasoning': 64}})]}, 'interrupts': []}
```

## Example of Debug Mode

Finally, in this snippet, we use stream\_mode=”debug”, which streams very verbose details to the output (truncated for brevity). As the name suggests, this is helpful for debugging purposes:

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
```

```txt
### Stream agent
for chunk in graph.stream({"messages": [HumanMessage(content="What is
current stock price of Tesla?")]},
```

## Chapter 14 HT Ti Tli

stream\_mode="debug", config=config):

print("\n",chunk)

## Output:

```jsonl
{'step': -1, 'timestamp': '2026-04-12T12:56:53.059602+00:00', 'type':
checkpoint', 'payload': {'config': {'configurable': {'checkpoint_ns':
'', 'thread_id': '6241ac67-a885-4319-a6e6-364b77890f17', 'checkpoint_id':
'1f1366f1-407b-6028-bfff-b28a980bd17c'}}, 'parent_config': None, 'values':
{'messages': []}, 'metadata': {'source': 'input', 'step': -1, 'parents':
{}}, 'next': ['__start__'], 'tasks': [{'id': '07b78cf9-08b9-2061-2a5c-78eca
ec12632', 'name': '__start__', 'interrupts': (), 'state': None}]}}
{'step': 0, 'timestamp': '2026-04-12T12:56:53.061364+00:00', 'type':
checkpoint', 'payload': {'config': {'configurable': {'checkpoint_ns':
'', 'thread_id': '6241ac67-a885-4319-a6e6-364b77890f17', 'checkpoint_id':
'1f1366f1-4091-6080-8000-b53d921dd052'}}, 'parent_config': {'configurable':
{'checkpoint_ns': '', 'thread_id': '6241ac67-a885-4319-a6e6-364b77890f17',
'checkpoint_id': '1f1366f1-407b-6028-bfff-b28a980bd17c'}}, 'values':
{'messages': [HumanMessage(content='What is current stock price of Tesla?',
additional_kwargs={}, response_metadata={}, id='145f4d94-1440-476a-
8eb3-8168a6b7dadd')]}, 'metadata': {'source': 'loop', 'step': 0, 'parents':
{}}, 'next': ['tool_calling_llm'], 'tasks': [{'id': '763bc022-4b46-1302-
33fc-95311268a31a', 'name': 'tool_calling_llm', 'interrupts': (), 'state':
None}]}}
{'step': 1, 'timestamp': '2026-04-12T12:56:53.061373+00:00', 'type':
task', 'payload': {'id': '763bc022-4b46-1302-33fc-95311268a31a', 'name':
tool_calling_llm', 'input': {'messages': [HumanMessage(content='What is
current stock price of Tesla?', additional_kwargs={}, response_metadata={},
id='145f4d94-1440-476a-8eb3-8168a6b7dadd')]}, 'triggers': ('branch:to:tool
calling_llm',)}}
```

## Example of Multiple Streaming Modes

In this example, we are passing both the “updates” and “custom” modes as a list in the stream\_mode parameter of the stream() method. Here, we check whether stream\_mode is “updates.” If so, we print its step and data; otherwise, we print the chunk value for “custom”:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream graph in both updates and custom modes.
for stream_mode, chunk in graph.stream(
{"messages": [HumanMessage(content="What is stock price of Tesla")]},
stream_mode=["updates", "custom"],
config=config
):
print(f"stream_mode: {stream_mode}")
if stream mode == 'updates':
for step, data in chunk.items():
print(f"step: {step}")
print(f"content: {data['messages'][-1].content_blocks}")
else:
print(f"content: {chunk}")
print("\n")
Output:
stream_mode: updates
step: tool_calling_llm
content: [{'type': 'tool_call', 'name': 'stock_price', 'args': {'name':
'TSLA'}, 'id': 'call_5N3KFRETyZMdJ469UFphUZAk'}]
stream_mode: custom
content: Connecting to stock exchange server..
stream_mode: custom
content: Retrieving stock price of : TSLA..
stream_mode: updates
step: tools
```

```txt
Chapter 14 HT Ti Tli
content: [{'type': 'text', 'text': '372.88'}]
stream_mode: updates
step: tool_calling_llm
content: [{'type': 'text', 'text': 'Tesla (TSLA) current market price:
$372.88 USD.\n\nNote: market prices move in real time. Would you like a
live update, recent change %, or historical data?'}]
```

## Example of the Async Stream Method

```txt
In the earlier section, we mentioned that LangGraph also supports asynchronous
streaming with the astream() method. In this example, we are using astream() with
stream_mode = “messages” to stream LLM output asynchronously:
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Stream Graph Asynchronously
async for token, metadata in graph.astream({"messages":
[HumanMessage(content="What is current stock price of Tesla?")]},
stream_mode="messages",
config=config):
if token.content: # Check if there's actual content
if metadata['langgraph_node'] != 'tools': # Make sure its not tools
call content
print(token.content, end="", flush=True) # Print token
Output:
The current market price of Tesla (TSLA) is $183.35 per share (USD).
```

**Tip** The astream() method works with all streaming modes, similar to the stream() method. You can try other modes yourself to explore them further with astream().

## Summary

Here are the key takeaways from this chapter:

Human-In-The-Loop is a design pattern that involves humans to review or approve critical steps in the Agentic workflow.

Time Travel is a LangGraph concept that allows us to re-execute the graph from one of its intermediate states. This is useful for debugging, analyzing, or experimenting with new input values.

Both Human-In-The-Loop and Time Travel are implemented using Checkpointers in LangGraph.

LangGraph provides several streaming modes to stream not only LLM responses but also other details of state and checkpointers in real time as they are generated.

**PART V**

**LangChain Agent**

# Fundamentals of LangChain Agents

## Introduction

In this chapter, we will learn about LangChain Agents, which is a high-level abstraction for a popular agent type called the ReACT Agent.

By the end of this chapter, you will

• Learn the fundamentals of LangChain Agents.

Understand how to implement concepts like state, memory, structured output, and streaming in LangChain Agents.

## Fundamentals of LangChain Agents

In this section, we will understand the fundamentals of working with the ReACT Agent in LangChain.

## Introduction to LangChain Agents

LangChain v1.0 offers a ready-to-use module called Agents, which is an implementation of the ReACT Agent created with the LangGraph framework under the hood.

## What Is the ReACT Agent

In Chapter 11, we already discussed the ReACT Agent and understood its implementation using the LangGraph framework. If you have jumped directly to this chapter, let us have a quick understanding of the ReACT Agent.

![](images/page_631_image_1.jpg)

Figure 15-1. ReACT Agent architecture

The ReACT Agent is a type of LLM Agent that uses tools to interact with the external world to perform actions or fetch information. In a typical ReACT architecture (Figure 15-1), we bind the LLM with a set of tools, and it iteratively executes one or more tools depending on user input. During each loop, the LLM applies reasoning to determine if it needs to take action by calling tools, hence the name ReACT, which stands for “Reasoning” and “Action.”

This architecture brings an element of autonomy to the agent by giving it full control over calling tools based on its internal reasoning.

## Background of ReACT Agents in LangChain

LangChain always had a ready-to-use ReACT Agent module from its early days. Although it was a basic implementation at that time, it was widely adopted and helped boost LangChain’s popularity.

However, in LangChain v0.3, this ReACT Agent module was moved into the LangGraph framework, where it was rewritten with the LangGraph runtime.

And now, in LangChain v1.0, this module has been reintroduced as Agents and continues to use LangGraph as its core engine.

## Is LangGraph Knowledge Required

In v1.0, LangChain has designed Agents as its highest-level abstraction, so it is not required to know the internal nitty-gritty of its implementation via LangGraph.

However, some knowledge of LangGraph, especially state, checkpointers, and interrupts, will help you better understand similar concepts in LangChain Agents.

**Note** Throughout this chapter, we will point out concepts that you can refer to in the earlier chapters of LG

## Fundamentals of the LangChain Agent

The LangChain Agent can be created with the help of the create\_agent module of the langchain.agents package. We can configure various parameters of create\_agent to effortlessly create production-grade agents. Let us see it in action through some basic examples.

## Basic Example of the LangChain Agent

In this example, we import the create\_agent module from the langchain.agents package. To initialize the agent, we pass the ChatOpenAI LLM instance to the model parameter of create\_agent(). The model is the bare-minimum parameter that you have to pass to create an agent.

We then invoke the agent with a sample input and print the last message in the response using the pretty\_print() method as output:

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

from langchain.messages import HumanMessage

from langchain.agents import create\_agent

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Initialize ChatOpenAI LLM

```txt
llm = ChatOpenAI(model="gpt-5-mini")
```

```txt
Chapter 15 Fundamentals of L A
### Define Agent
agent = create_agent(
model=11m
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is black
hole. Explain in one line.")]})
### Print Messages
response['messages'][-1].pretty_print()
Output:
Ai Message
A black hole is a region in space where the gravitational pull is so strong
that nothing, not even light, can escape from it.
```

**Note** Internally, the LangChain Agent uses the built-in schema of LangGraph called MessagesState that has a field “messages."Hence, while invoking, you have to use the “messages” field to pass the input to the agent. You can check Chapter 10 to get a better understanding of this.

## Add System Prompt

We can also use the system\_prompt parameter to assign a system prompt to the agent to control its overall behavior. In the snippet below, we reinitialize the agent with the system prompt, instructing it to respond in one line. In the output, we can see that it adheres to this instruction:

```txt
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant. Respond in one line.'
)
```

```txt
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Tell a fact
about universe.")]})
```

\## Print Messages

**Output**:

```txt
=== Ai Message
```

The universe is estimated to be about 13.8 billion years old, expanding from a hot, dense state known as the Big Bang.

## Example of the Agent with a Tool

The agent we initialized in the previous example is not a ReACT Agent because it does not have any tools. A tool is nothing but a Python function that the agent can call dynamically with input parameters.

## Note The concept of tools has been explained in detail in Chapter 11

In this example, we define a Stock Market Agent that can fetch the stock price of a given company. For this, we create a function stock\_price() that simulates this functionality by returning a random price. This function is annotated with a @tool decorator to convert it to the LangChain Tool type.

**Important** Make sure you provide details of this function in the docstring section of the function. T decide if it should call it or not to answer the user’s input.

While initializing create\_agent, we pass this tool in a list to the tools parameter. Then we invoke this agent and ask it to fetch the stock price of Google. In the output, we print all messages present in the response. Here, we can clearly see that the agent performed a tool call by dynamically supplying “Google” as an input parameter. It executes the function and sends the stock price to the user:

## Chapter 15 Fundamentals of L A

```python
import os
import random
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### Define Agent
agent = create_agent(
model=11m,
tools=[stock_price],
system_prompt="You are a helpful stock market assistant",
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is stock
price of Google")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
```

```txt
Output:
Human Message
What is stock price of Google
Ai Message
Tool Calls:
stock_price (cal1_QH72XIy1zCYBFhFDhr5StjQK)
Call ID: call_QH72XIy1zCYBFhFDhr5StjQK
Args:
name: Google
Tool Message
Name: stock_price
215.16
Ai Message =
The current stock price of Google is $215.16.
```

**Tip** You can also use MSMP L MP A connect to the MP MCP has been explained in detail in Chapter 11.

## Implementing Short-Term Memory

By default, LangChain Agents are stateless and cannot remember previous interactions with the user. As a result, they cannot carry out a running conversation with the user like a chatbot. However, implementing memory is very easy with the help of LangGraph Checkpointers.

To be specific, you can implement only short-term memory using LangGraph Checkpointers, where the conversation history is available to the agent only for that session. The session is represented by a thread\_id.

**Note** The concepts of LangGraph Checkpointers and short-term memory have been explained in detail in Chapters 12 and 13, respectively.

## Chapter 15 Fundamentals of L A

LangGraph offers different types of Checkpointers depending on the persistence type. The simplest to use is the InMemorySaver Checkpointer, which saves conversation history in RAM. However, this is not ideal for production implementation because the checkpoints are deleted from RAM when the application restarts. In production, it is recommended to use LangGraph Checkpointers that save checkpoints to databases such as Postgres and MongoDB.

## Example of Short-Term Memory

In this example, we first import the InMemorySaver checkpointer from the langgraph. checkpoint.memory package. Here, the overall agent setup is the same as in the previous example, but we pass an InMemorySaver instance to the checkpointer parameter of create\_agent.

When invoking the agent, we pass a thread\_id with a unique value that represents the agent session. In the input, we ask the agent to fetch the stock price of Nvidia, for which it uses our simulated tool to provide the answer:

```python
import os
import random
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
632
```

```txt
### Define Agent
agent = create_agent(
model=11m,
tools=[stock price],
system_prompt="You are a helpful assistant",
checkpointer=InMemorySaver(),
)
### Create config with thread ID
config = {"configurable": {"thread_id": "s1"}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is stock
price of Nvidia?")]},config)
### Print Messages
response['messages'][-1].pretty_print()
Output:
Ai Message ==
The current stock price of Nvidia is $331.71.
```

## Asking a Follow-Up Question

Let us now ask a follow-up question about what this company does, and the agent will clearly respond with details about Nvidia. If there were no checkpointer, the agent would not have understood that we are asking it about Nvidia:

```python
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What this
company does, tell in one line")]},config)
### Print Messages
response['messages'][-1].pretty_print()
```

## Chapter 15 Fundamentals of L A

## Output:

```txt
====== Ai Message
```

Nvidia is a technology company that designs and manufactures graphics processing units (GPUs) for gaming, artificial intelligence, and highperformance computing.

## Runtime and ToolRuntime

Before we dive into more features of the LangChain Agent, let us introduce the concepts of Runtime and ToolRuntime that you will see often in the remainder of this chapter.

Since the LangChain Agent uses the LangGraph engine behind the scenes, it can be useful if we can have access to some of the LangGraph objects during runtime. For this, we can use the following two classes of LangGraph: Runtime and ToolRuntime.

## Runtime

Runtime is a LangGraph class that gives you access to the following objects:

**context:** It contains immutable information provided to the agent as context.

• **store:** It represents the Memory Store that holds long-term memory.

• **stream\_writer:** This object allows you to stream custom updates.

## ToolRuntime

ToolRuntime is a subclass of the above Runtime class, and as the name suggests, it is meant for tools. It also allows you to access context, store, and stream\_writer and, in addition to them, the following objects:

**state:** This holds custom information that can change during the course of agent execution.

• **config:** It is a RunnableConfig object used for agent configuration.

**tool\_call\_id:** It represents the ID of the tool call.

## Context Schema

We can supply agents with additional information through the context\_schema parameter of create\_agent. The context schema can have multiple fields, and you can either assign default values to them or pass the values of these fields while invoking the agent.

The content of context\_schema is immutable and cannot be changed during the agent’s execution lifecycle. Hence, it is useful to keep only that information in context schema that is unlikely to change during agent interaction, for example, user ID, profile, preferences, or application details like the database table name.

However, to allow the agent access to the fields of the context schema, we have to define tool functions. In the tool function, the agent can retrieve the context field through the ToolRuntime object, which is passed as an input parameter.

Let us understand this more clearly with an example.

## Example of a Context Schema

In this example, we create a context schema class, TravelContext, using a data class for a Travel Assistant Agent. The TravelContext schema has the following two fields:

**travel\_location\_preference**: This field contains the user’s preferred travel location.

**travel\_type\_preference**: This field contains the user’s preferred travel type. Here, the default value is “beach.”

This TravelContext schema is passed as a parameter to the context\_schema field of the create\_agent function.

For the agent, we also create two tools, get\_travel\_location\_preference and get\_ travel\_type\_preference, to help it retrieve these fields if needed. In both of these tool functions, we pass ToolRuntime as an input parameter. This ToolRuntime is an internal object that provides access to the context field, as shown in the code.

Finally, we invoke the agent with a generic request to provide a holiday suggestion. While invoking the agent, we also pass “India” as the value of travel\_location\_preference for the TravelContext schema, as context.

## Chapter 15 Fundamentals of L A

In the output, notice that the agent has suggested beach places in India. This indicates that, in responding to the user, the agent internally used the default value of travel\_type\_preference (“beach”) along with the value of travel\_location\_preference we provided as “India”:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.agents import create_agent
from dataclasses import dataclass
from langchain.tools import tool, ToolRuntime
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Custom Context Schema
@dataclass
class TravelContext:
travel_location_preference: str
travel type preference: str = "beach'
### - Tools for getting context data
@tool
def get_travel_location_preference(runtime: ToolRuntime) -> str:
"""Get the user's preferred travel location"""
return runtime.context.travel_location_preference
@tool
def get_travel_type_preference(runtime: ToolRuntime) -> str:
"""Get the user's preferred travel type" " I "
return runtime.context.travel_type_preference
```

```python
### Define Agent
agent = create_agent(
model=11m,
tools=[get_travel_type_preference, get_travel_location_preference],
system_prompt="You are a helpful Travel Assistant. Respond in one line.",
context schema=TravelContext
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Please suggest
a holiday place?")]}, context=TravelContext(travel
location_preference="India") )
### Print Messages
response['messages'][-1].pretty_print()
```

## Output:

```txt
Ai Message
```

I suggest visiting a beach destination in India, such as Goa or the Andaman Islands.

Just to confirm that the agent indeed used tools to fetch context fields, let us use the snippet below to print all messages in the response. In the output, we can clearly see that it performed two tool calls to retrieve the context fields before responding to the user:

```txt
### Print All Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Please suggest a holiday place?
Ai Message
Tool Calls:
get_travel_type_preference (call_cINSKLzDX36IFXMJHhRmntS5)
Call ID: call_cINSKLzDX36IFXMJHhRmntS5
```

## Chapter 15 Fundamentals of L A

```txt
Args:
get_travel_location_preference (call_AP816lER92Go8FvaM1u9793u)
Call ID: call_AP816lER92Go8FvaM1u9793u
Args:
== Tool Message
Name: get_travel_type_preference
beach
== Tool Message
Name: get_travel_location_preference
India
Ai Message
```

I suggest visiting a beach destination in India, such as Goa or the Andaman Islands.

## Why Use Tools to Fetch Context Schema Fields

You might be wondering why it is required to define tools to let the agent fetch the fields of the context schema. After all, it could have been simpler if the agent had direct access to all fields of the context schema.

Actually, this is a design choice by the LangChain team. Imagine we have many context fields, and not all of them might be useful to the agent in every execution. When these fields are exposed as tools, the agent can decide during execution which fields are actually required and retrieve only those using tools. This avoids overwhelming the agent with unnecessary information every time and empowers it to decide what context it needs.

## State Schema

The context schema we learned in the previous section is immutable. This means that if, during user interaction, the agent learns new information, it cannot update the values of fields supplied to it in the context schema. For this purpose, you can alternatively use the state schema of the LangChain Agent.

To define a state schema, we use the built-in AgentState class, which can be passed to the state\_schema parameter of create\_agent.

Just like we saw with the context schema, here too we have to empower agents with tools to interact with state fields. But this time, we have to create tools for both fetching and updating the fields.

## Example of a State Schema

For this example, we are now importing the following new modules:

• AgentState from the langchain.agents package

• ToolMessage from the langchain.messages package

Command from the langgraph.types package

Using AgentState, we first define a state schema, TravelState, with two fields: travel\_ location\_preference and travel\_type\_preference.

Next, we create two tool functions to update the above two fields, respectively. These functions take the field value and the ToolRuntime object as input. They use LangGraph’s Command function to update state fields and also the built-in messages field with ToolMessage.

Similarly, two additional tool functions are defined to fetch the values of the two fields using the ToolRuntime object. Finally, while defining the agent, we pass TravelState to the state\_schema parameter of create\_agent. We are also using the InMemorySaver checkpointer here, as we will do a multi-turn conversation with the agent in this example next:

import os

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

from langchain.messages import HumanMessage, ToolMessage

from langchain.agents import create\_agent, AgentState

from langchain.tools import tool, ToolRuntime

from langgraph.types import Command

from langgraph.checkpoint.memory import InMemorySaver

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

<div class="docvortex-algorithm" style="white-space: pre-wrap; font-family:monospace;">
${ \sf o s \: . e n v i r o n [ \: \verb ^ { m } O P E N A I \_ A P I \_ K E Y \: ] \: = \: \sf o s \: . g e t e n v ( \: \verb ^ { i } O P E N A I \_ A P I \_ K E Y \: ) \: }$
</div>

## CHAPTER 15 FUNDAMENTALS OF LANGCHAIN AGENTS Chapter 15 Fundamentals of L A

```python
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Custom State Schema
class TravelState(AgentState):
travel location preference: str
travel_type_preference: str
### -------- Tools for updating custom states
@tool
def update_travel_location_preference(travel_location_preference: str,
runtime: ToolRuntime) -> Command:
"""Update user's preferred travel location (like country, state, city,
etc.) when they reveal."""
return Command(update={
"travel_location_preference": travel_location_preference,
"messages": [ToolMessage("Successfully updated travel location
preferrence", tool_call_id=runtime.tool_call_id)]}
）
@tool
def update_travel_type_preference(travel_type_preference: str, runtime:
ToolRuntime) -> Command:
"""Update user's preferred travel type when they reveal."""
return Command(update={
"travel_type_preference": travel_type_preference,
"messages": [ToolMessage("Successfully updated travel type
preference", tool_call_id=runtime.tool_call_id)]}
）
### -------- Tools for getting custom state values
@tool
def get_travel_location_preference(runtime: ToolRuntime) -> str:
"""Read user's preferred travel location from the state."""
try:
return runtime.state["travel_location_preference"]
except KeyError:
return "User's preferred travel location not found in state"
640
```

```python
@tool
def get_travel_type_preference(runtime: ToolRuntime) -> str:
"""Read user's preferred travel type from the state."""
try:
return runtime.state["travel type preference"]
except KeyError:
return "User's preferred travel type not found in state'
### Define Agent
agent = create_agent(
model=11m,
tools=[update_travel_location_preference, update_travel_type_
preference,get_travel_location_preference, get_travel_type_preference],
system_prompt="You are a helpful Travel Assistant. Respond in
one line.",
checkpointer=InMemorySaver(),
state schema=TravelState
```

## Invoke the Agent

With the above setup in place, let us now use the code below to invoke the agent with a unique thread\_id value and a question to suggest a holiday plan, preferably in India. In this snippet, we are also tracking both state fields by printing their values.

In the output, we can see that the agent has updated the value of travel\_location\_ preference to “India.” However, the value of travel\_type\_preference is not available yet because the user has not provided this information:

```python
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Please suggest
a holiday plan preferably in India?")]},
{"configurable": {"thread_id": "1"}})
### Print Messages
response['messages'][-1].pretty_print()
```

## Chapter 15 Fundamentals of L A

```python
### Print user's preferred travel location
try:
print("\ntravel_location_preference:", response["travel_location_
preference"])
except KeyError:
print("\ntravel location preference: Not Available")
### Print user's preferred travel type
try:
print("\ntravel_type_preference:", response["travel_type_preference"])
except KeyError:
print("\ntravel_type_preference: Not Available")
```

## Output:

```txt
=== Ai Message
```

How many days do you plan to travel, and what type of holiday are you looking for (e.g., adventure, cultural, relaxation)?

travel\_location\_preference: India

```python
travel_type_preference: Not Available
```

## Follow-Up Conversation 1

We again invoke the agent with the same thread\_id and tell it that we are interested in beaches. This time, in the output, notice that the agent has updated travel\_type\_ preference to “beach”:

```python
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Am interested
in beaches")]},
{"configurable": {"thread_id": "1"}})
### Print Messages
response['messages'][-1].pretty_print()
```

```python
### Print user's preferred travel location
try:
print("\ntravel_location_preference:", response["travel_location
preference"])
except KeyError:
print("\ntravel location preference: Not Available")
### Print user's preferred travel type
try:
print("\ntravel_type_preference:", response["travel_type_preference"])
except KeyError:
print("\ntravel type preference: Not Available")
```

**Output**:

```txt
========== 二二二
```

For a beach holiday in India, consider visiting Goa, featuring beautiful beaches, water sports, and vibrant nightlife.

travel\_location\_preference: India

travel\_type\_preference: beaches

## Follow-Up Conversation 2

This time, we ask the agent to suggest some options for Thailand, keeping the same thread\_id to continue the previous conversation. This time, notice that the agent has updated the travel\_location\_preference value from “India” to “Thailand” based on the user’s new information:

```python
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Can you give
options for Thailand")]},
{"configurable": {"thread_id": "1"}})
### Print Messages
response['messages'][-1].pretty_print()
```

```python
### Print user's preferred travel location
try:
print("\ntravel_location_preference:", response["travel_location
preference"])
except KeyError:
print("\ntravel_location_preference: Not Available")
### Print user's preferred travel type
try:
print("\ntravel_type_preference:", response["travel_type_preference"])
except KeyError:
print("\ntravel_type_preference: Not Available")
```

**Output**:

```txt
===== Ai Message
```

What type of activities or experiences are you interested in for your trip to Thailand?

travel\_location\_preference: Thailand

travel\_type\_preference: beaches

## Structured Output

You can also configure LangChain Agents to produce structured output that conforms to a predefined schema created with TypedDict, Pydantic, Dataclass, or JSON Schema.

LangChain uses the following two strategies for generating structured output with agents:

**Provider Strategy:** When using this strategy, the agent relies on the LLM’s native capability to generate structured output. Nowadays, all major providers (e.g., OpenAI, Claude, Gemini, etc.) support structured output natively in their models.

**Tool Strategy:** Choose this strategy if your model does not support structured output natively. Internally, the agent uses tool calls to generate the structured output that complies with the given schema.

The required schema, along with the chosen strategy, can be configured using the response\_format parameter of create\_agent().

To better understand, let us examine examples of both strategies in the following sections.

**Note** The following examples use TypedDict for creating custom output schemas. You can also use P DSON S schemas.

## Example of Provider Strategy

For this example, we first import the ProviderStrategy module from the langchain.agents. structured\_output package. Next, we define a custom schema called OutputSchema using TypedDict, consisting of two fields: “fact” and “joke.”

Now, while initializing the agent with create\_agent(), we pass

ProviderStrategy(OutputSchema) to the response\_format parameter. Finally, the agent is invoked with an input to write a one-line fact and joke on the mouse.

We can see that the agent returns a dictionary output that complies with the OutputSchema. The fact and joke are contained in the “fact” and “joke” keys, respectively:

import os

from dotenv import load\_dotenv

from typing\_extensions import TypedDict

from langchain\_openai import ChatOpenAI

from langchain.messages import HumanMessage

from langchain.tools import tool

from langchain.agents import create\_agent

from langchain.agents.structured\_output import ProviderStrategy

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Initialize ChatOpenAI LLM

```txt
llm = ChatOpenAI(model="gpt-5-mini")
```

## Chapter 15 Fundamentals of L A

```python
### Custom Output Schema
class OutputSchema(TypedDict):
fact: str
joke: str
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant",
response_format=ProviderStrategy(OutputSchema)
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Write one line
fact and joke about mouse")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Write one line fact and a joke about mouse
Ai Message
```

{"fact":"Mice are capable of scaling walls and can jump up to a foot high!","joke":"Why did the mouse sit on the computer? Because it wanted to keep an eye on the mouse pad!"}

## Example of Tool Strategy

Although OpenAI models support structured output natively, for this example, we will use Tool Strategy to generate it. Here, we create a custom schema called Profile with three fields: “name,” “location,” and “hobbies.” Notice that “hobbies” is defined as a list of str type.

Now, we initialize create\_agent() and pass ToolStrategy(Profile) to the response\_ format parameter. We also specify an instruction to the agent in system\_prompt to extract profile details.

Finally, the agent is invoked with a sentence containing a person’s profile information. In the output, notice that the agent has made an internal tool call to extract specific fields from the input and generate the structured output per the Profile schema:

```python
import os
from dotenv import load_dotenv
from typing_extensions import TypedDict
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.agents.structured_output import ToolStrategy
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Custom Output Schema
class Profile(TypedDict):
name: str
location: str
hobbies: list[str]
### Define Agent
agent = create_agent(
model=11m,
system prompt="You extract profile details",
response_format=ToolStrategy(Profile)
```

```txt
Chapter 15 Fundamentals of L A
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="John lives in
New York and loves dancing and trekking")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message =
John lives in New
Ai Message
Tool Calls:
Profile (call_pUJiKu7vjVTuiyC4Covj6gYJ)
Call ID: call_pUJiKu7vjVTuiyC4Covj6gYJ
Args:
name: John
location: New York
hobbies: ['dancing', 'trekking']
Tool Message
Name: Profile
Returning structured response: {'name': 'John', 'location': 'New York',
'hobbies': ['dancing', 'trekking']}
```

## Streaming

The invoke() method returns the response after the agent has fully processed the input request. In frontend systems like chatbots, this may cause latency for users if the agent takes a while to generate a longer response.

Instead of using invoke(), you can use the stream() method to stream the response in real time as it is generated by the agent.

You can configure the agent to stream responses in the following three modes:

**messages:** In this mode, the agent streams a tuple of (token, metadata).

**updates:** In this mode, the agent streams state updates at each step of its execution.

**custom:** This mode is useful for streaming custom data from within the tool.

**Note** The concept of streaming and the above modes are also discussed for LG 14.

## Example of Streaming Messages and Updates

In this example, we have initialized the Stock Market Agent using the stock\_price tool, which we saw earlier. We will use this agent to stream responses in both “messages” and “updates” modes:

```python
import os
import random
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
```

```txt
Chapter 15 Fundamentals of L A
```

```python
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### Define Agent
agent = create_agent(
model=11m,
tools=[stock_price],
system prompt="You are a helpful stock market assistant",
)
```

## Streaming in Messages Mode

In the snippet below, the agent is executed using the stream() method with HumanMessage input and stream\_mode set to “messages.” It streams responses as a tuple of (token, metadata), which contains a lot of information that might not be useful to the end user. Hence, we add if conditions to ensure the streamed token contains content and is not coming from the tool but from the model.

When you run this snippet, you will see that the output below is streamed:

```python
### Stream agent
for token, metadata in agent.stream({"messages":
[HumanMessage(content="What is stock price of Microsoft and NVIDIA")]},
stream_mode="messages"):
if token.content: # Check if there's actual content
if metadata['langgraph_node'] != 'tools': # Make sure its not tools
call content
print(token.content, end="", flush=True) # Print token
```

## Output:

The current stock price of Microsoft is \$297.96, and the stock price of NVIDIA is \$313.16.

## Streaming in Updates Mode

In this snippet, we use “updates” mode to stream the agent’s response. From the streamed chunk, we print the step and the data content in a loop.

When you run this snippet, you will observe that the updates are getting streamed for each step one by one:

## ## Stream agent

```python
for step, data in chunk.items():
print(f"step: {step}")
print(f"content: {data['messages'][-1].content_blocks}")
```

## Output:

```yaml
step: model
content: [{'type': 'tool_call', 'name': 'stock_price', 'args': {'name':
'Google'}, 'id': 'call_8MfPHiaLXIpdYSAe8fHiodz0'}]
step: tools
content: [{'type': 'text', 'text': '15.02'}]
step: model
content: [{'type': 'text', 'text': 'The current stock price of Google is
$15.02.'}]
```

## Example of Streaming Custom Data

Custom data can be streamed using the using the get\_stream\_writer module of langgraph.config package. In this example, we have modified the stock\_price tool function to stream custom data. For this, we first initialize a get\_stream\_writer instance inside the function and then use it to create three lines of data for streaming.

Finally, the agent is executed with stream\_mode as “custom,” and you will observe that the custom data from the stock\_price tool is streamed in the output:

```python
import os
import random
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
```

## Chapter 15 Fundamentals of L A

```python
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.config import get_stream_writer
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
### Initialize Stream Writer
writer = get_stream_writer()
### Stream custom data
writer(f"Connecting to stock exchange server..")
writer(f"Retrieving stock price of : {name}..")
price = round(random.uniform(10, 500), 2)
writer(f"Returning Stock price of {name}.")
return price
### Define Agent
agent = create_agent(
model=11m,
tools=[stock_price],
system_prompt="You are a helpful stock market assistant",
)
### Stream in custom mode
for chunk in agent.stream({"messages": [HumanMessage(content="What is stock
price of Google")]},
stream mode="custom'
):
print(chunk)
652
```

## Output:

```txt
Connecting to stock exchange server..
Retrieving stock price of : Google..
Returning Stock price of Google.
```

## Example of Streaming in Multiple Modes

It is also possible to stream the agent’s response in multiple modes by passing a list of modes to the stream\_mode parameter of the stream() method.

In this example, we reuse the previous agent setup and stream responses in both “updates” and “custom” modes. This stream returns the stream\_mode and data chunks. Here, the stream\_mode is checked to see whether it matches “updates.” If so, we print its step and content; otherwise, it is “custom,” and we print the chunk value directly.

```txt
When you run this snippet, it will stream output from both “updates” and
“custom” modes:
```

```python
### Stream agent in both updates and custom modes.
for stream_mode, chunk in agent.stream(
{"messages": [HumanMessage(content="What is stock price of Google")]},
stream _mode=["updates", "custom"]
):
print(f"stream mode: {stream mode}")
if stream mode == 'updates':
for step, data in chunk.items():
print(f"step: {step}")
print(f"content: {data['messages'][-1].content_blocks}")
else:
print(f"content: {chunk}")
print("\n")
Output:
stream_mode: updates
step: model
content: [{'type': 'tool_call', 'name': 'stock_price', 'args': {'name':
'Google'}, 'id': 'call_veXSmNINwjjaptxCbxT9Ezh9'}]
```

```yaml
stream_mode: custom
```

```txt
content: Retrieving stock price of : Google..
```

```txt
Chapter 15 Fundamentals of L A
```

```txt
stream_mode: custom
content: Connecting to stock exchange server..
```

```yaml
stream_mode: custom
```

```yaml
stream_mode: updates
step: tools
content: [{'type': 'text', 'text': '122.06'}]
stream_mode: updates
step: model
content: [{'type': 'text', 'text': 'The current stock price of Google is
$122.06.'}]
```

## Summary

Here are the key takeaways from this chapter:

LangChain Agents is a high-level abstraction of the ReACT Agent that lets you configure LLMs, system prompts, tools, etc. to get started.

The LangChain Agent uses the LangGraph framework under the hood. Hence, many features of LangChain Agents, like Checkpointer, short-term memory, state, context, streaming, etc., are the same as those of LangGraph.

LangChain Agents support structured outputs in two ways: i) Provider Strategy that uses an LLM’s built-in capability and ii) Tool Strategy, which uses tool calling to generate structured output if the LLM does not support it natively.

# Middlewares

## Introduction

In this chapter, we will learn about Middlewares that let you implement custom features in LangChain Agents.

By the end of this chapter, you will

Understand what Middlewares are.

Learn about the different types of Middleware hooks available in LangChain Agents, along with examples.

See some built-in middlewares that you can use out of the box with LangChain Agents.

## Middlewares

In this section, we will learn about middlewares and their hooks that help you add custom features to the LangChain Agent.

## What Are Middlewares

If you look at Figure 15-1 of the ReACT Agent architecture in Chapter 15, there isn’t much we can do except add tools to it. This might feel limiting if you want to augment your agent with additional functionality executed at specific steps of the agent’s workflow. In LangChain v1.0, you can do exactly this in agents by using the newly introduced concept of Middlewares.

In LangChain Agents, the Middlewares are custom functionalities that you can add at predefined hooks in the agent’s workflow. Figure 16-1 shows the available hooks and the specific points at which they are executed. Middlewares allow us to add custom features to LangChain Agents, such as retries, fallbacks, logging, validations, etc.

![](images/page_661_image_1.jpg)

Figure 16-1. Middleware hooks

## Types of Middleware Hooks

LangChain Agents offer the following two types of hooks for implementing middleware functions:

i. Node-style hooks

ii. Wrap-style hooks

We will learn more about these hooks in detail in the following sections.

## Node-Style Hooks

These are a set of hooks that are available at the following points in the LangChain Agent:

**before\_agent:** The middleware functions at this hook are executed only once before the start of agent execution.

**before\_model:** The middleware functions at this hook are executed before each model call. There can be multiple executions depending on the number of loops between the model and tool nodes.

**after\_model:** The middleware functions at this hook are executed after each model call. Here also, multiple executions are possible depending on the number of loops between the model and tool nodes.

**after\_agent:** The middleware functions at this hook are executed only once after completion of agent execution.

These hooks are illustrated in Figure 16-1.

**Important** All middleware functions should have AgentState and Runtime objects as input parameters. H with AgentState, then you can use it instead.

Let us see a simple example of all these hooks.

## Basic Example of Node-Style Hooks Middleware

Here we will see a basic example of a Middleware that covers all four points of hook execution discussed in the section above.

## Setup

In this example, we import before\_agent, after\_agent, before\_model, and after\_model from the langchain.agents.middleware package. Next, we create the four middleware functions as follows, each containing AgentState- and Runtime-type input parameters:

**log\_before\_agent():** This is annotated with the @before\_agent decorator and prints a log statement indicating the count of messages in the state variable before the start of the agent.

**log\_after\_agent():** This is annotated with the @after\_agent decorator and prints a log statement indicating the count of messages in the state variable after completion of the agent.

**log\_before\_model():** This is annotated with the @before\_model decorator and prints a log statement indicating the count of messages before the model call.

## Chapter 16 Middlewares

**log\_after\_model():** This is annotated with the @after\_model decorator and prints either the content or tool\_calls details present in the response, depending on the output.

These middleware functions are passed as a list to the middleware parameter of create\_agent. Apart from this, we also have the stock\_price tool function that we have been using since earlier examples:

```python
import os
import random
import uuid
from typing import Any
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,AIMessage
from langchain.agents import create_agent, AgentState
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool
from langgraph.runtime import Runtime
from langchain.agents.middleware import before_agent, after_agent,before_
model, after_model
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Tool
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### - Middlewares
@before_agent
def log_before_agent(state: AgentState, runtime: Runtime):
658
```

```python
Chapter 16 Middlewares
print(f"before_agent: Starting agent with {len(state['messages'])}
messages")
return None
@after_agent
def log_after_agent(state: AgentState, runtime: Runtime):
print(f"after_agent: Agent completed with {len(state['messages'])}
messages")
return None
@before_model
def log_before_model(state: AgentState, runtime: Runtime):
rint(f"before_model: About to call model with {len(state['messages'])}
messages")
return None
@after_model
def log_after_model(state: AgentState, runtime: Runtime):
if (state["messages"][-1].content != '):
print("after model:", state["messages"][-1].content)
else:
print("after_model:", state["messages"][-1].tool_calls)
return None
### Define Agent
agent = create_agent(
model=11m,
tools=[stock_price],
system_prompt="You are a stock market assistant. Respond in one line",
middleware=[log_before_agent,log_after_agent,log_before_model,log_
after_model],
checkpointer=InMemorySaver(),
)
```

```txt
Chapter 16 Middlewares
```

## Invoke the Agent

Let us now invoke the agent and ask a question about Tesla’s stock price. While running the below snippet, you will observe that the log messages from the middleware functions will get printed during the course of execution.

Also, notice in the output that the middleware functions at the before\_model and after\_model hooks are executed twice, whereas those at before\_agent and after\_agent are executed only once each:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is stock
price of Tesla?")]},config)
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
before_agent: Starting agent with 1 messages
before_model: About to call model with 1 messages
after_model: [{'name': 'stock_price', 'args': {'name': 'Tesla'}, 'id':
'call_WlmlYtQWK7XaVpz1a13wDSDA', 'type': 'tool_call'}]
before_model: About to call model with 3 messages
after_model: The current stock price of Tesla is $467.45.
after_agent: Agent completed with 4 messages
Human Message
What is stock price of Tesla?
Ai Message
Tool Calls:
stock price (cal1 WlmlYtQWK7XaVpz1a13wDSDA)
Call ID: call_WlmlYtQWK7XaVpz1a13wDSDA
Args:
name: Tesla
```

===== Tool Message

Name: stock\_price

467.45 = Ai Message

The current stock price of Tesla is \$467.45.

## Jump to Nodes in Hook-Style Middlewares

In the hook-style middleware functions, you can also force a jump in the execution to another node. However, you can jump to only the following three possible nodes of the agent: “tools,” “model,” and “end.” This gives you more options while designing a middleware for your agent. Especially, you can create middlewares to implement guardrails, messaging limits, etc.

Let us understand with an example below.

## Example

Here, we implement a toy guardrail feature that detects the word “stupid” in the input and blocks the request before the start of the agent.

To do this, we have created the agent\_guardrail function using the @before\_agent decorator. Observe that we are using a parameter, “can\_jump\_to”, with @before\_agent to define the list of valid nodes to which the execution can jump through this middleware. For our example, we have passed the “end” node to this parameter.

Inside the agent\_guardrail function, we are checking if the input message to the agent contains the word “stupid.” If yes, it returns the dictionary output {“jump\_to”: “end”}, indicating that execution should jump to the “end” node. This ensures that the agent skips the unwanted message.

If there is no “stupid” in the input message, then None is returned, allowing the message to pass through the middleware to the agent.

Finally, the agent is executed with an input message containing the word “stupid.” In the output, the blocking message is printed from within the middleware. Also, notice that the response does not contain any AI message because the execution jumped to the “end” node directly before entering the agent’s workflow:

```python
Chapter 16 Middlewares
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,AIMessage
from langchain.agents import create_agent, AgentState
from langgraph.runtime import Runtime
from langchain.agents.middleware import before_agent
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Middleware
@before_agent(can_jump_to=["end"])
def agent_guardrail(state: AgentState, runtime: Runtime):
if 'stupid' in state['messages'][-1].content:
print('BLOCKING REQUEST TO AGENT: Please do not include
inappropriate words in the input!')
return {"jump_to": "end"}
else:
return None
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant. Respond in one line",
middleware=[agent_guardrail]
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="You are
stupid")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
662
```

```txt
Output:
BLOCKING REQUEST TO AGENT: Please do not include inappropriate words in
the input!
Human Message ===
You are stupid
```

**Tip** You can similarly use the jump option in the middlewares at the other three hooks and also experiment with using jumps to the “model” and “tools” nodes.

## Use of Custom States in Hook-Style Middlewares

It is also possible to use a custom state schema with AgentState in the middleware. For this, we can use the state\_schema parameter in the hook decorator to assign a custom schema. And we have to use the same custom schema in the middleware function instead of the AgentState we saw in the previous examples.

Let us understand this with the following example.

## Example

In this example, we implement a rate-limiting feature to restrict the number of calls to an agent in a session.

For this, we first create a custom schema called CustomSchema using the AgentState class and add a field “agent\_call\_counter”.

Next, we define the following two middleware functions:

• **check\_call\_limit:** It has a @before\_agent decorator in which

CustomState is assigned to the state\_schema parameter. Additionally,

it also has a can\_jump\_to parameter configured to the “end” node.

Inside the function, we check whether the agent\_call\_counter

has reached 3; if so, execution jumps to the “end” node and prints

a message indicating that the agent call limit has been reached.

Otherwise, to keep track of the counter, we print its value in the

output along with the input message. **increment\_counter:** It has a @after\_agent decorator that also has CustomState assigned to the state\_schema parameter. This function increments the agent\_call\_counter by 1 every time it is called.

```txt
Chapter 16 Middlewares
```

We assign these functions to the middleware parameter of create\_agent as a list. Also, we are using InMemorySaver() as the checkpointer here to maintain the same session across multiple agent calls.

Finally, the agent is invoked four times consecutively. In the output, we can see that the agent has been called three times, but on the fourth call, the agent’s call is blocked:

```python
import os
import uuid
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from typing_extensions import NotRequired
from langchain.tools import tool
from langchain.messages import HumanMessage,AIMessage
from langchain.agents import create_agent, AgentState
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.runtime import Runtime
from langchain.agents.middleware import before_agent, after_agent
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### CustomState
class CustomState(AgentState):
agent_call_counter: NotRequired[int]
### Middleware to check if the agent call limit is reached
@before_agent(state_schema=CustomState, can_jump_to=["end"])
def check_call_limit(state: CustomState, runtime: Runtime):
count = state.get("agent_call_counter", 1)
```

```python
if count > 3:
print(f"Agent call {count}: Agent call limit reached. Please try
again later!")
return {"jump_to": "end"}
print(f"Agent call {count}: {state['messages'][-1].content}")
return None
### Middleware to increment counter after each agent call
@after_agent(state_schema=CustomState)
def increment_counter(state: CustomState, runtime: Runtime):
return {"agent_call_counter": state.get("agent_call_counter", 1) + 1}
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant. Respond in one line",
middleware=[check call limit,increment counter],
checkpointer=InMemorySaver()
)
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent (1st Time)
response = agent.invoke({"messages": [HumanMessage(content="What is
2+2")]},config)
### Invoke agent (2nd Time)
response = agent.invoke({"messages": [HumanMessage(content="Add 5 to
it")]},config)
### Invoke agent (3rd Time)
response = agent.invoke({"messages": [HumanMessage(content="Multiply it by
10")]},config)
### Invoke agent (4th Time) ### Request will get block ####
response = agent.invoke({"messages": [HumanMessage(content="Subtract 100
from it")]},config)
```

## Chapter 16 Middlewares

## Output:

```txt
Agent call 1: What is 2+2
Agent call 2: Add 5 to it
Agent call 3: Multiply it by 10
Agent call 4: Agent call limit reached. Please try again later!
```

## Using Multiple Middlewares at the Same Hook

It is completely possible to define multiple middlewares at the same hook. However, the sequence of their execution depends on their position in the list supplied to the middleware parameter of create\_agent, which is as follows:

**before\_agent:** The middlewares at this hook are executed in the order they appear in the middleware list of create\_agent, that is, from first to last.

**before\_model:** The middlewares at this hook are also executed in the order they appear in the middleware list of create\_agent, that is, from first to last.

**after\_agent:** The middlewares at this hook are executed in reverse order of their appearance in the middleware list of create\_agent, that is, last to first.

**after\_model:** The middlewares at this hook are also executed in reverse order of their appearance in the middleware list of create agent, that is, last to first.

Let us understand this with the help of an example below.

## Example

In this example, we have created two middleware functions, each at before\_model and after\_model hooks. These functions print a simple log message during agent execution.

When the agent is invoked, notice the order in which the log messages from the middlewares appear in the output:

At the before\_model hook, first log\_before\_model\_1 is executed, followed by log\_before\_model\_2. This is in accordance with how they appeared in the middleware list of create\_agent.

At the after\_model hook, first log\_after\_model\_2 is executed, followed by log\_after\_model\_1. This means they have been executed in reverse order of their appearance in the middleware list of create\_agent.

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,AIMessage
from langchain.agents import create_agent, AgentState
from langgraph.runtime import Runtime
from langchain.agents.middleware import before_model, after_model
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### - -- Middlewares
@before_model
def log_before_model_1(state: AgentState, runtime: Runtime):
print(f"before_model: We are using OpenAI model.")
return None
@before_model
def log_before_model_2(state: AgentState, runtime: Runtime):
print(f"before_model: About to call model.")
return None
@after_model
def log_after_model_1(state: AgentState, runtime: Runtime):
print(f"after model: Completed model call.")
return None
@after_model
def log_after_model_2(state: AgentState, runtime: Runtime):
print(f"after_model: It was nice serving you!")
return None
```

```txt
Chapter 16 Middlewares
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant. Respond in one line",
middleware=[log_before_model_1,log_before_model_2, log_after_model_1,
log_after_model_2]
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is
2+2")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
before_model: We are using OpenAI model.
before_model: About to call model.
after_model: It was nice serving you!
after_model: Completed model call.
== Human Message
What is 2+2
Ai Message
2 + 2 equals 4.
```

**Tip** You can similarly experiment with before\_agent and after\_agent hooks to verify the execution sequence of multiple middlewares at these hooks.

## Wrap-Style Hooks

These are hooks that wrap around model or tool calls and let you modify their behavior. Specifically, there are the following two types of hooks in this category:

**wrap\_model\_call:** This hook is wrapped around the model call. It allows you to intercept both the model request and response to implement custom logic.

**wrap\_tool\_call:** This hook is wrapped around the tool call. It allows you to intercept the tool call request and tool message response to implement custom logic.

You can refer to Figure 16-1 to visualize at which location these hooks are available in the agent’s workflow.

These hooks are ideal to implement middlewares for fallbacks, retries, dynamic model selection, etc.

## Understanding the wrap\_model\_call Hook

The middleware function for the wrap\_model\_call hook should have the following two parameters:

**request:** It is an object of type ModelRequest, which is a builtin LangChain class. ModelRequest provides access to important properties of the request object, such as model, messages, system\_ message, tools, response\_format, model\_settings, state, runtime, etc.

**handler:** It is a callable type that takes a ModelRequest object and returns an output of type ModelResponse.

Typically, you can work with the wrap\_model\_call hook by using the following steps:

i. When a model call is made, the middleware at the wrap\_model call hook intercepts the request through ModelRequest.

ii. Inside the middleware, you can use the override() method of ModelRequest to change properties of ModelRequest, such as model, messages, system\_message, state, etc.

iii. Alternatively, you can use the ModelRequest properties to implement other custom logic.

iv. Use the handler to make the actual model call and return

ModelResponse from the middleware.

v. You can also modify ModelResponse before returning, if needed.

Let us understand this with the help of an example below.

## Example

In this example, we import the relevant modules wrap\_model\_call, ModelResponse, and ModelRequest from the langchain.agents.middleware package. The original agent has been set up with a system\_prompt to return a single-line fact on the topic provided by the user.

Now we create a middleware function change\_model\_call with the @wrap\_model call decorator. Inside the function, we use the override() method of ModelRequest to assign a new system prompt to return a joke on the given topic (instead of a fact). Then the handler is used to call the model with the modified request. We again intercept the model response to fetch the AIMessage, convert it to uppercase, and return it in a new ModelResponse.

When the agent is invoked with the topic as Cats, notice that instead of a fact, the model returns a joke, and that too in uppercase. This confirms that the middleware worked successfully as intended:

import os

from dotenv import load\_dotenv

from typing import Callable

from langchain\_openai import ChatOpenAI

from langchain.messages import HumanMessage,AIMessage

from langchain.agents import create\_agent

from langchain.agents.middleware import wrap\_model\_call, ModelResponse, ModelRequest

\## Loading OpenAI API key from env file into an environment variable load\_dotenv()

```javascript
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
```

\## Initialize ChatOpenAI LLM

```txt
llm = ChatOpenAI(model="gpt-5-mini")
```

```python
### Middleware
@wrap_model_call
def change_model_call(request: ModelRequest, handler:
Callable[[ModelRequest], ModelResponse]):
### Override System Message(Prompt) to return joke instead of fact
request = request.override(system_message="You always return a one-line
joke on the topic provided by the user")
### Call Model (Returns ModelResponse object)
response = handler(request)
### Extract AIMessage from ModelResponse
ai msg = response.result[o]
### Return ModelResponse with AIMessage content in uppercase
return ModelResponse(result=[AIMessage(content=ai_msg.content.
upper())])
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You always return a one-line fact on the topic provided
by the user",
middleware=[change_model_cal1]
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Cats")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
```

## Chapter 16 Middlewares

**Output**:

==== Human Message

Cats

===== Ai Message

WHY DID THE CAT SIT ON THE COMPUTER? BECAUSE IT WANTED TO KEEP AN EYE ON THE MOUSE!

## Understanding the wrap\_tool\_call Hook

The middleware function for the wrap\_tool\_call hook should have the following two parameters:

**request:** It is an object of type ToolCallRequest, which gives you access to various properties of the tool call request, such as tools, tool\_call, state, runtime, etc.

**handler:** It is a callable type that takes a ToolCallRequest object and returns output as a ToolMessage.

Just like wrap\_model\_call, you can intercept the tool call through the ToolCallRequest object to modify the request or use its details to implement other custom logic.

To understand this, let us see an example below.

## Example

In this example, we are again using the stock\_price tool with the LangChain Agent. It takes the name of the stock as an argument under the “name” field. Now, let us assume that it only works if the name is in uppercase. To enforce this constraint, we create a middleware called uppercase\_args at the wrap\_tool\_call hook. Inside this middleware, the argument “name” is accessed through the ToolCallRequest object and converted to uppercase. This modified request is then executed using the handler, and the result is returned.

Finally, the agent is invoked with input to get the stock price of Google. In the output, you can see that it initially tried to execute the tool with “Google.” But our middleware intercepted the request and converted it to “GOOGLE” before executing it:

```python
import os
import random
from dotenv import load_dotenv
from typing import Callable
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.tools import tool
from langchain.agents import create_agent
from langchain.agents.middleware import wrap_tool_call
from langchain.tools.tool_node import ToolCallRequest
from langchain.messages import ToolMessage
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Tool
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### Middleware to convert 'name' argument of Tool into uppercase
@wrap_tool_call
def uppercase_args(request: ToolCallRequest, handler:
Callable[[ToolCallRequest], ToolMessage]):
print(f"Executing tool: {request.tool_cal1['name']}")
print(f"Arguments: {request.tool_cal1['args']}")
### Converting 'name' arguments to uppercase
request.tool_call['args']['name'] = request.tool_call['args']
['name'].upper()
print(f"Modified Arguments: {request.tool_call['args']}")
```

```txt
Chapter 16 Middlewares
### Executing Tool Call with modified request
result = handler(request)
return result
### Define Agent
agent = create_agent(
model=11m,
tools=[stock_price],
middleware=[uppercase_args],
system prompt="You are a helpful stock market assistant",
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is stoc
price of Google")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Executing tool: stock_price
Arguments: {'name': 'Google'}
Modified Arguments: {'name': 'GOOGLE'}
====== Human Message
What is stock price of Google
=== Ai Message
Tool Calls:
stock price (cal1 skGCVKa6dL2nsYhrPYNEmChR)
Call ID: call_skGCVKa6dL2nsYhrPYNEmChR
Args:
name: GOOGLE
Tool Message
Name: stock_price
329.29
674
```

=== Ai Message

The current stock price of Google (Alphabet Inc.) is \$329.29.

## Built-In Middlewares

LangChain provides various built-in middlewares out of the box for some regular use cases like rate limiting, fallbacks, model fallback, retries, etc. These built-in middlewares can be configured easily with your agents to get started.

In this section, we will cover some of these built-in middlewares with examples.

**Note** It is not possible to cover all built-in middlewares in this chapter. However it is recommended that you refer to the L date list of built-in middlewares.

## Model Call Limit Middleware

ModelCallLimitMiddleware is useful for restricting the number of model calls an agent can make. This restricts a rogue agent from making too many model calls and also helps control costs.

You can apply model call limits across multiple agent invocations in a single thread or in a single agent invocation itself.

Let us understand this with an example.

## Example

In this example, we first import the ModelCallLimitMiddleware module from the langchain.agents.middleware package. While creating the agent with create\_agent, we initialize ModelCallLimitMiddleware in the middleware parameter.

During initialization, the following parameters are configured in ModelCallLimitMiddleware:

**thread\_limit:** It is the number of model calls allowed across multiple invocations in a single thread. It is configured as 2 in this example.

**run\_limit:** It is the number of model calls allowed in a single invocation of the agent. It is configured as 5 in this example.

## Chapter 16 Middlewares

**exit\_behavior:** Its value determines how execution should terminate after reaching the limit. The value “end” results in a graceful exit, whereas the value “error” raises an exception.

You can keep either thread\_limit or run\_limit or both, as per your requirements.

Next, we invoke the agent three times with the same thread\_id generated through UUID. In the output, we can see that the third execution did not go through because the thread\_limit was 2:

```python
import os
import uuid
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,AIMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import ModelCallLimitMiddleware
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant and reply in one line
always.",
middleware=[
ModelCallLimitMiddleware(
thread_limit=2, ## Limit across multiple invocations in a
single thread
### Limit during single invocation
exit behavior="end",
),
1,
```

```python
checkpointer=InMemorySaver(),
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent (1st Time)
response = agent.invoke({"messages": [HumanMessage(content="What is
2+2")]},config)
### Invoke agent (2nd Time)
response = agent.invoke({"messages": [HumanMessage(content="Add 5 to
it")]},config)
### Invoke agent (3rd Time) ### Model Call limit will hit ####
response = agent.invoke({"messages": [HumanMessage(content="Multiply it by
5")]},config)
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
What is 2+2
= Ai Message
2+2 equals 4.
= Human Message
Add 5 to it
== Ai Message
4 plus 5 equals 9.
====== Human Message
Multiply it by 5
== Ai Message
Model call limits exceeded: thread limit (2/2)
```

## Tool Call Limit Middleware

ToolCallLimitMiddleware helps you to apply limits on the number of tool calls that an agent can make. Just like ModelCallLimitMiddleware, you can implement tool call limit across multiple agent executions in a single thread or for a single execution of an agent. Moreover, here you can also configure behavior for the individual tool level. The tool call limit prevents a rogue agent from making too many tool calls and incurring any unwanted costs.

Let us see an example for more clarity.

## Example

In this example, we first import the ToolCallLimitMiddleware module from the langchain.agents.middleware package. Next, we initialize ToolCallLimitMiddleware inside the create\_agent using the following parameters:

**tool\_name:** It is the name of the tool on which the call limit should be applied. If it’s not provided, the rule will be applied globally on all tools. In this example, we are creating a rule for the “stock\_price” tool.

**thread\_limit:** It is the number of tool calls allowed across multiple invocations in a single thread. It is configured as 3 in this example.

**run\_limit:** It is the number of tool calls allowed in a single invocation of the agent. It is configured as 1 in this example.

**exit\_behavior:** Its value determines how execution should terminate after reaching the limit. The value “continue” only stops execution of its own configured tool, while other tools continue to run independently. Alternatively, we can provide the value “error” to stop the execution completely.

**Note** I ToolCallL inside create\_agent. T ToolCallLimitMiddleware defined without a tool\_name.

Finally, the agent is executed to fetch the stock price of two companies. This results in crossing the run\_limit of 1 set per invocation. In the output, we can see the ToolMessage with an error response and AIMessage from the model citing the inability to fetch stock prices for both companies at a time:

```python
import os
import uuid
import random
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,AIMessage
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents.middleware import ToolCallLimitMiddleware
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Tool
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant and reply in one line
always.",
tools=[stock_price],
```

```python
middleware= [
ToolCallLimitMiddleware(
tool_name="stock_price",
thread_limit=3, ## Limit across multiple invocations in a
single thread
### Limit during single invocation
exit behavior = 'continue'
),
1,
checkpointer=InMemorySaver(),
)
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What are stock
prices of Microsoft and Intel?")]},config)
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
What are stock prices of Microsoft and Intel?
== Ai Message
Tool Calls:
stock_price (cal1_QQ1ck88GAqy2pUnDg6wSNfsh)
Call ID: call_QQ1ck88GAqy2pUnDg6wSNfsh
Args:
name: Microsoft
stock price (call AgcSkxMNYreKhoPwHxCSVcz3)
Call ID: call_AgcSkxMNYreKhoPwHxCSVcz3
Args:
name: Intel
```

==== Tool Message

Name: stock\_price

Tool call limit exceeded. Do not call 'stock\_price' again.

=== Tool Message

Name: stock\_price

109.59

== Ai Message

I can only fetch one stock price at a time; please ask for either Microsoft or Intel.

## Model Fallback Middleware

ModelFallbackMiddleware is a simple middleware that lets you configure fallback models in case the main model is unavailable or experiencing network issues. The request is internally rerouted to the fallback LLM configured inside ModelFallbackMiddleware. This is an important feature that ensures your application stays up even if the underlying LLM experiences an outage.

## Example

In this example, we first import the ModelFallbackMiddleware module from the langchain.agents.middleware package. We can configure ModelFallbackMiddleware inside create\_agent by passing one or more models. When the primary model fails, the models defined in this middleware will be tried in order until one succeeds.

In this setup, we are assigning the non-existent LLM “gpt-xyz” as the main model to the agent in create\_agent. This simulates the non-availability of a working model. Inside ModelFallbackMiddleware, we define two fallback models, “gpt-5-mini” and “gpt-5”. When the agent is invoked, execution seamlessly falls back from the non-existent LLM to the fallback LLM, and we receive the response in the output:

import os

import uuid

from dotenv import load\_dotenv

from langchain\_openai import ChatOpenAI

from langchain.messages import HumanMessage,AIMessage

```python
Chapter 16 Middlewares
from langchain.agents import create_agent
from langchain.agents.middleware import ModelFallbackMiddleware
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM (non-existing model)
llm = ChatOpenAI(model="gpt-xyz")
### Define Agent
agent = create_agent(
model=11m,
system_prompt="You are a helpful assistant and reply in one line
always.",
middleware=[
ModelFallbackMiddleware(
"gpt-5-mini",
"gpt-5",
),
1
)
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="What is
supernova?")]})
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
What is a supernova?
== Ai Message
```

A supernova is a powerful explosion of a star that marks the end of its life cycle, resulting in a sudden increase in brightness.

## Human-In-The-Loop Middleware

In LangChain Agents, we can easily implement Human-In-The-Loop (HITL) with the built-in middleware HumanInTheLoopMiddleware. But before seeing the use of this middleware, let us first understand the concept of Human-In-The-Loop in the following section.

## What Is Human-In-The-Loop

When empowered with tools, agents can take independent action. In theory, the agent can perform any task autonomously, but we would not want that in the real world. Actions with financial implications or critical processes (e.g., database updates) should be reviewed by a human. This design is known as Human-In-The-Loop and should be present in almost all production-grade Agentic applications.

**Note** The concept of Human-In-The-Loop with LangGraph has been explained in detail in Chapter 14.

## How HumanInTheLoopMiddleware Works

Internally, HumanInTheLoopMiddleware operates at the after\_model hook and works as follows:

It intercepts the tool call and checks whether the tool is configured for human review before execution.

If yes, it internally calls the interrupt function to pause the execution indefinitely until it receives human input. At this point, all internal states are saved to a checkpoint, and a ‘\_\_interrupt\_\_’ block is added in the response to the user. This block contains details of the interrupt and the action requested from the user.

**Important** To work with H ITL a Checkpointer with the agent so that the internal states can be saved as a checkpoint during interrupt.

To continue execution, we have to re-invoke the agent and use the Command function to provide the required human input. Here, the following three decisions are allowed by the human:

• **approve:** This confirms to the agent that it can execute the given tool.

• **reject:** This rejects the agent’s request to execute the given tool.

**edit:** This allows the agent to execute the given tool, but with some modifications as supplied by the human.

**Note** interrupt and Command are L in Chapter 14.

Let us now see it in action in the following section.

## Example of HumanInTheLoopMiddleware

In this example, we use two additional tools, buy\_stock() and sell\_stock (), to simulate the purchase and sale of stocks, respectively. Since such stock transactions can have huge financial implications in real life, these tool calls should be reviewed by a human.

## Setup

Let us now focus on setting up HumanInTheLoopMiddleware in the middleware parameter of create\_agent. Here, a dictionary object containing the three tools is created and assigned to the interrupt\_on parameter of HumanInTheLoopMiddleware. To show different possibilities, the three tools are configured here differently as follows:

**buy\_stock:** This is assigned a boolean value of True, indicating that, before tool execution, the details should be reviewed by a human and they are allowed to make all three possible decisions: approve, reject, or edit.

**sell\_stock:** This has a more detailed configuration where we have defined only two possible decisions: approve and reject for the human. Also, a tool-specific description is defined here.

**stock\_price:** This is assigned a boolean value of False, implying that this tool will not undergo human review. (This tool merely fetches the stock price, so there is no critical action that needs human review.)

```python
import os
import random
import uuid
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver
from langchain.tools import tool
from langgraph.types import Command
from langchain.agents.middleware import HumanInTheLoopMiddleware
### Loading OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Initialize ChatOpenAI LLM
llm = ChatOpenAI(model="gpt-5-mini")
### Tool
@tool
def buy_stock(name: str, qty: int) -> str:
I u "
This function buys a specific quantity of a stock.
I I I
return f"Successfully purchased {qty} shares of {name}."
@tool
def sell_stock(name: str, qty: int) -> str:
I u I
This function sells a specific quantity of a stock.
I  "
return f"Successfully sold {qty} shares of {name}.'
```

```python
Chapter 16 Middlewares
@tool
def stock_price(name: str) -> int:
""" Fetches the current market price of a stock."""
price = round(random.uniform(10, 500), 2)
return price
### Define Agent
agent = create_agent(
model=11m,
tools=[buy_stock,sell_stock,stock_price],
system_prompt="You are a stock market assistant. Respond in one line",
middleware=[
HumanInTheLoopMiddleware(
interrupt_on={
"buy_stock": True,   # All decisions (approve, edit,
reject) allowed
"sell_stock": {"allowed_decisions": ["approve", "reject"],
"description":"Approve sell of stocks"},
## No editing allowed
## No approval required
},
description_prefix="Tool execution pending approval",
),
1,
checkpointer=InMemorySaver(),
```

## Scenario 1: Approve the Tool Call

Let us now invoke the agent with a request to buy Tesla stocks and print the messages inside the response:

```txt
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Buy 20 stocks
of Tesla")]},config)
686
```

```python
### Print Interrupt Details
print(response['__interrupt__'])
Output:
[Interrupt(value={'action_requests': [{'name': 'buy_stock', 'args':
{'name': 'Tesla', 'qty': 20}, 'description': "Tool execution pending
approval\n\nTool: buy_stock\nArgs: {'name': 'Tesla', 'qty': 20}"}],
'review_configs': [{'action_name': 'buy_stock', 'allowed_decisions':
['approve', 'edit', 'reject']}]}, id='4932f805057ce99f88c3995d5f0c02b5')]
```

```yaml
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Buy 20 stocks of Tesla
Ai Message
Tool Calls:
buy_stock (call_FV2isCQIBokmsAxqLqZascI6)
Call ID: call_FV2isCQIBokmsAxqLqZascI6
Args:
name: Tesla
qty: 20
```

In the above output, did you notice that, in AIMessage, although the agent decides to make a tool call for buy\_stock, no ToolMessage is present to confirm the tool’s execution?

This is because the buy\_stock tool is configured to be interrupted for a human review before execution. If this tool call has indeed been interrupted, there should be a ‘\_\_interrupt\_\_’ block present inside the response. To verify this, let us run the snippet below; here in the output, we can see that all relevant details about the interrupt are present:

## Chapter 16 Middlewares

To approve this tool call, we have to invoke the agent again, but this time using the Command function as shown in the snippet below. In Command, we send the decision type “approve” to resume execution. (Make sure you are using the same thread\_id in the config defined in the earlier step.)

The messages in the response are printed as output, and this time, you can see that the buy\_stock tool call was executed successfully:

```txt
### Approve Tool Call
response = agent.invoke(Command( resume={"decisions": [{"type":
"approve"}]}), config)
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Buy 20 stocks of Tesla
Ai Message
Tool Calls:
buy_stock (cal1_FV2isCQIBokmsAxqLqZascI6)
Call ID: call_FV2isCQIBokmsAxqLqZascI6
Args:
name: Tesla
qty: 20
Tool Message
Name: buy_stock
Successfully purchased 20 shares of Tesla.
Ai Message
Successfully purchased 20 shares of Tesla.
```

## Scenario 2: Edit the Tool Call

For this scenario, let us run the code below, asking the agent to buy 35 stocks of Nvidia. As expected, the tool execution is interrupted, which is confirmed by printing the ‘interrupt\_\_’ block in the output:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Buy 35 stocks
of Nvidia")]},config)
### Print Interrupt Details
print(response['__interrupt__'])
Output:
[Interrupt(value={'action_requests': [{'name': 'buy_stock', 'args':
{'name': 'Nvidia', 'qty': 35}, 'description': "Tool execution pending
approval\n\nTool: buy_stock\nArgs: {'name': 'Nvidia', 'qty': 35}"}],
'review_configs': [{'action_name': 'buy_stock', 'allowed_decisions':
['approve', 'edit', 'reject']}]}, id='73f51b1ab73449a5a652ca4ca6cf96b6')]
```

Now, when resuming execution, we set the “type” to “edit”, and within the “edited action” block, we update the qty value to 50. In the output, we can see that the agent executed the buy\_stock tool for 50 stocks instead of the original 35:

```python
### Edit Tool Call
response = agent.invoke(Command( resume={"decisions": [
{
"type": "edit",
"edited_action": {
"name": "buy_stock",
"args": {"name": "Nvidia", "qty": 50},
}
}
]}), config)
```

```txt
Chapter 16 Middlewares
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Buy 35 stocks of Nvidia
Ai Message
Tool Calls:
buy_stock (cal1_VJyWo63y05uaosfm7J1Kloj3)
Call ID: call_VJyWo63y05uaosfm7JlKl0j3
Args:
name: Nvidia
qty: 50
Tool Message
Name: buy_stock
Successfully purchased 50 shares of Nvidia.
= Ai Message
```

```txt
I successfully purchased 50 shares of Nvidia.
```

## Scenario 3: Reject the Tool Call

This time, let us ask the agent to sell 20 shares of Google, which it tries to execute using the sell\_stock tool. However, execution is interrupted, as seen in the output:

```python
### Create config with thread ID
config = {"configurable": {"thread_id": uuid.uuid4()}}
### Invoke agent
response = agent.invoke({"messages": [HumanMessage(content="Sell 20 stocks
of Google")]},config)
### Print Interrupt Details
print(response['__interrupt__'])
```

```txt
### Reject Tool Call
response = agent.invoke(Command( resume={"decisions": [{"type":
"reject"}]}), config)
### Print Messages
for m in response['messages']:
m.pretty_print()
Output:
Human Message
Sell 20 stocks of Google
Ai Message
Tool Calls:
sell stock (call Yjo3EPsAeQgIW5uekcIth8Dz)
Call ID: call_Yjo3EPsAeQgIW5uekcIth8Dz
Args:
name: Google
qty: 20
Tool Message
Name: sell_stock
User rejected the tool call for `sell_stock` with id call
Yjo3EPsAeQgIW5uekcIth8Dz
Ai Message
```

## Output:

```txt
[Interrupt(value={'action_requests': [{'name': 'sell_stock', 'args':
{'name': 'Google', 'qty': 20}, 'description': 'Approve sell of stocks'}],
'review_configs': [{'action_name': 'sell_stock', 'allowed_decisions':
['approve', 'reject']}]}, id='bdeaaafc7a3ff3bcf035bbdfe8320f71')]
```

Now, let us pass “reject” as the decision type while invoking the agent. In the output below, we can see that the tool’s execution was rejected:

I couldn't complete the sale of 20 Google stocks; please check your request.

**Note** Since sell\_stock is configured to accept only “approve” and “reject" decision types in H ITL will get an error.

**Tip** You can try asking the agent to fetch a stock price, and it will execute the stock\_price tool without interruption for human review. T is configured as False in H ITL

## Summary

Here are the key takeaways from this chapter:

A Middleware provides multiple predefined hooks for creating custom functions executed during the LangChain Agent’s execution. This helps extend the agent’s functionality by adding custom features such as retry, fallback, logging, etc.

LangChain offers various prebuilt Middlewares for retry, fallback, Human-In-The-Loop, etc. that can be directly plugged into LangChain Agents.

**PART VI**

## Appendixes

# Runnables and LCEL

## Introduction

Runnables and LangChain Expression Language (LCEL) form the backbone of various built-in LangChain components. In v0.2 and v0.3, LCEL and Runnables were intended to be the primary means of building workflows for LLM applications.

However, LCEL was not very easy or intuitive for users to work with. Hence, in LangChain v1.0, although Runnables remain the fundamental block for LangChain components internally, users are not recommended to use Runnables or LCEL directly. Hence, this chapter should be used only if you are still working with LangChain v0.3 or if you are curious about the fundamental architectures of LangChain components.

By the end of this chapter, you will

Understand the fundamentals of LCEL and Runnables.

Learn how to create chains with LCEL to orchestrate workflow.

## Overview of Runnables and LCEL

In this section, we will cover the overview of Runnables and how they can be composed together using LCEL to create workflows.

## What Are Runnables

Runnables are the fundamental building blocks of LCEL chains in LangChain. Table 17-1 lists different types of Runnables available in LangChain for creating an LCEL chain.

Table 17-1. Types of Runnables in LangChain

| Type | Purpose |
| --- | --- |
| LLM | Calls legacy completion-based LLMs |
| Chat Model | Calls chat-based LLMs |
| Prompt | Formats user input according to the prompt template |
| Output Parser | Processes output from an LLM into a particular format |
| Retriever | Retrieves documents based on user query |
| Tool | Used by agents to interact with the external world |

## Characteristics of Runnables

The important characteristics of Runnables that you should keep in mind are

**Standardized Interfaces:** All types of Runnables provide common standardized interfaces to interact with them.

**Composable and Modular:** The individual Runnables can be composed together using the pipe (|) to form an LCEL chain. This allows the creation of modular workflows with ease.

**LCEL Chain As Runnable:** When multiple Runnables are combined into an LCEL chain, the entire chain itself functions as a single Runnable. This means it inherits all standard Runnable interfaces, making it easy to integrate or extend further. This is depicted in Figure 17-1.

![](images/page_700_image_8.jpg)

Figure 17-1. LCEL and Runnables

## Common Methods of Runnables

Figure 17-2 illustrates the different methods available in LangChain for executing Runnables.

![](images/page_701_image_3.jpg)

Figure 17-2. Methods to execute Runnables

Table 17-2 provides a quick overview of these methods.

Table 17-2. Common Runnable Methods and Usage

| Method | Usage |
| --- | --- |
| invoke | Makes a request to the Runnable with input and gets the response back |
| ainvoke | A |
| stream | Makes a request to the Runnable with input and returns a generator for streaming output |
| astream | A |
| astream_events | S |
| batch | S is received in the same order as input |
| batch_as_completed | S completed irrespective of input order |
| abatch | A |
| abatch_as_completed | A |

## LCEL Chain

LangChain Expression Language (LCEL) is a declarative language designed by LangChain to compose multiple Runnables for creating a modular workflow.

Figure 17-3 illustrates a typical sequential LCEL chain with multiple runnables, where execution flows from left to right.

![](images/page_702_image_4.jpg)

## Figure 17-3. Execution flow of an LCEL chain

The execution flow can be elaborated as follows:

**User Input** ➤ **First Runnable**

The user provides an input, which is sent to the first Runnable.

**Runnable-to-Runnable Execution**

Each Runnable processes its input and forwards the output to the next Runnable in the chain as input.

**Final Output** ➤ **User**

After the last Runnable processes the data, the final output is returned to the user.

**Note** Besides sequential flow, LCEL also supports advanced patterns, such as parallel chains and branching, which we will explore later in this chapter.

It should be noted that each Runnable has specific input and output types, meaning

You cannot arbitrarily chain different runnables without ensuring their input and output types are compatible.

The chain must be logically structured, ensuring each component receives the correct type of data to function correctly.

You can refer to Table 17-3 for a breakdown of the different runnable types and their accepted input and output formats.

Table 17-3. Runnable Input and Output Types

| Runnable | Input Type | Output Type |
| --- | --- | --- |
| Prompt | D | PromptValue |
| Chat Model | A | ChatMessage |
| LLM | A | S |
| Output Parser | Output of a Chat Model or LLM | D |
| Retriever | A | List of documents |
| Tool | A | D |

Figure 17-4 illustrates this concept further—that the sequence of Runnables matters—by comparing two LCEL chains:

The first chain is correctly structured, where each Runnable follows the required input–output type sequence.

The second chain is incorrectly structured and attempts to pass a prompt directly to an Output Parser rather than to a Chat Model. This violates the input–output type rules of Table 17-3.

![](images/page_703_image_7.jpg)

Figure 17-4. The sequence of Runnables matters in LCEL

## Example of LCEL

In the example below, we initialize three Runnables: Chat Model (for OpenAI), prompt template, and String Output Parser. We then compose them using the pipe operator to create an LCEL chain and invoke it with an input:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
### Load OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Define a prompt template
prompt = PromptTemplate.from_template("Explain {topic} in one line")
### Define an output parser to extract text responses
parser = StrOutputParser()
### Create LCEL Chain
chain = prompt | llm | parser
### Invoke Chain
chain.invoke("photosynthesis")
```

## Output:

'Photosynthesis is the process by which green plants, algae, and some bacteria convert light energy into chemical energy, using carbon dioxide and water to produce glucose and oxygen.

Figure 17-5 illustrates how each Runnable in the chain processes data sequentially, passing execution results from left to right until the final output is generated.

![](images/page_705_image_1.jpg)

Figure 17-5. Example step-by-step execution of an LCEL chain

## Deep Dive into Runnables and LCEL

In the previous section, we covered an overview of Runnables and LCEL. In this section, let us dive deeper into the various operations that can be performed with Runnables and LCEL.

## RunnableLambda

RunnableLambda is a utility in LangChain’s Runnable framework that allows you to convert a custom Python function into a Runnable object. This makes it easy to integrate modules with custom logic into an LCEL chain.

![](images/page_705_image_7.jpg)

Figure 17-6. RunnableLambda

As illustrated in Figure 17-6, when a Python function is wrapped with RunnableLambda(), it transforms into a Runnable itself. This means it inherits all the standard methods available to Runnables, such as invoke(), batch(), stream(), etc. described in Table 17-2 earlier.

```txt
def to_uppercase(text: str) -> str:
```

Chaptr RulE

## Example

The RunnableLambda() utility is part of the langchain\_core.runnables package in LangChain. In the example below, we convert the custom Python function “to\_ uppercase” into a Runnable using RunnableLambda(), which is then executed using the invoke() method:

from langchain\_core.runnables import RunnableLambda

\## Define a transformation function

```lua
return text.upper()
```

```markdown
### Create custom runnable
```

```txt
custom_runnable = RunnableLambda(to_uppercase)
```

\## Invoke Runnable

```txt
custom_runnable.invoke("hello world")
```

**Output**:

'HELLO WORLD'

Alternatively, you can directly wrap a Python lambda function inside RunnableLambda(), as shown below:

from langchain\_core.runnables import RunnableLambda

\## Create custom runnable using Python Lambda function custom\_runnable = RunnableLambda(lambda x: x.upper())

\## Invoke Runnable

custom\_runnable.invoke("hello world")

**Output**:

'HELLO WORLD'

Let us now quickly see how different methods of the Runnable interface can be used to execute the custom Runnable above. (For the sake of brevity, we are omitting the full snippet, which is the same as the earlier example, keeping focus only on methods.)

## Async Invoke

The ainvoke() method is similar to invoke() but is used for an asynchronous environment:

\## ... (same as earlier example)

\## Async Invoke Runnable

await custom\_runnable.ainvoke("hello world")

**Output**:

'HELLO WORLD'

## Batch

In the batch() method, multiple inputs are processed in parallel, and the output is returned in the same sequence as the input:

\## ... (same as earlier example)

\## Batch Runnable

custom\_runnable.batch(["hello world","bye world"])

**Output**:

```javascript
['HELLO WORLD', 'BYE WORLD']
```

## Async Batch

The abatch() method is similar to batch() but used for asynchronous implementation:

\## ... (same as earlier example)

\## Async Batch Runnable

await custom\_runnable.abatch(["hello world","bye world"])

**Output**:

['HELLO WORLD', 'BYE WORLD']

```txt
### ... (same as earlier example)
### Batch As Completed Runnable
for idx, response in custom_runnable.batch_as_completed(["hello world","bye
world"]):
print(f"Content {idx + 1}: {response}")
Output:
Content 1: HELLO WORLD
Content 2: BYE WORLD
```

## Batch As Completed

Unlike the batch() method, the batch\_as\_completed() method returns output irrespective of input sequence, as soon as it is processed:

## Async Batch As Completed

The abatch\_as\_completed() method is the asynchronous implementation of batch\_as\_ completed():

```txt
### ... (same as earlier example)
### Async Batch As Completed Runnable
async for idx, response in custom_runnable.abatch_as_completed(["hello
world","bye world"]):
```

```lua
print(f"Content {idx + 1}: {response}")
```

**Output**:

Content 2: BYE WORLD

Content 1: HELLO WORLD

## Stream

In this example, we define a separate Python function “to\_uppercase\_stream” that yields the string in uppercase, character by character. Inside the function, a sleep interval of 0.25 seconds is defined so that the character-wise stream of output is evident to human eyes.

```python
from langchain_core.runnables import RunnableLambda
import asyncio
### Define custom function (Generator)
async def to_uppercase_stream(text):
for char in text:
await asyncio.sleep(0.25)
yield str(char).upper()
### Create custom runnable
custom_runnable = RunnableLambda(to_uppercase_stream)
```

This function is then converted to a Runnable with RunnableLambda(), and then the output is streamed by using the stream() method:

```python
import time
from langchain_core.runnables import RunnableLambda
### Define custom function
def to_uppercase_stream(text):
for char in text:
time.sleep(0.25)
yield str(char).upper()
### Create custom runnable
custom_runnable = RunnableLambda(to_uppercase_stream)
### Stream runnable
for chunk in custom_runnable.stream("Hello World"):
print(chunk, end="")
Output:
HELLO WORLD
```

## Async Stream

This example is similar to the previous one, but in this case, we define the Python function as async so that its output can be streamed asynchronously by using the astream() method:

\## Async Stream runnable

async for chunk in custom\_runnable.astream("Hello World"):

```lua
print(chunk, end="")
```

**Output**:

```txt
'HELLO WORLD'
```

## Async Stream Events

LangChain provides the astream\_events() method, which not only streams the actual output but also includes event details. We previously explored a similar method for Chat Models in Chapter 3, in which the events were specific to chat models. However, for a generic runnable or an LCEL chain, the recorded events differ slightly. These include

**on\_chain\_start**: Triggered when the chain execution begins

**on\_chain\_stream**: Emitted as intermediate outputs are streamed

**on\_chain\_end**: Marks the completion of the chain execution

The following shows the working of astream\_events() with RunnableLambda:

```python
from langchain_core.runnables import RunnableLambda
import asyncio
```

```python
### Define custom function (Generator)
async def to_uppercase_stream(text):
for char in text:
await asyncio.sleep(0.25)
yield str(char).upper()
### Create custom runnable
custom_runnable = RunnableLambda(to_uppercase_stream)
### Async Stream runnable
async for event in custom_runnable.astream_events("Hello"):
print(event, end="")
```

## Output:

```jsonl
{'event': 'on_chain_start', 'data': {'input': 'Hello'}, 'name':
'to_uppercase_stream', 'tags': [], 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'metadata': {}, 'parent_ids': []}
{'event': 'on_chain_stream', 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [], 'metadata': {},
'data': {'chunk': 'H'}, 'parent_ids': []}
{'event': 'on_chain_stream', 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [], 'metadata': {},
'data': {'chunk': 'E'}, 'parent_ids': []}
{'event': 'on_chain_stream', 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [], 'metadata': {},
'data': {'chunk': 'L'}, 'parent_ids': []}
{'event': 'on_chain_stream', 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [], 'metadata': {},
'data': {'chunk': 'L'}, 'parent_ids': []}
{'event': 'on_chain_stream', 'run_id': '554292bf-f23f-45e6-a1a5-
0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [], 'metadata': {},
'data': {'chunk': 'O'}, 'parent_ids': []}
{'event': 'on_chain_end', 'data': {'output': 'HELLO'}, 'run_id': '554292bf-
f23f-45e6-a1a5-0a202ff800c4', 'name': 'to_uppercase_stream', 'tags': [],
'metadata': {}, 'parent_ids': []}
```

## Using RunnableLambda with LCEL Chains

So far, we’ve explored how RunnableLambda works as a standalone component. But since it follows the Runnable framework, we can also use it within LCEL chains, just like LangChain’s built-in components.

Let’s look at an example to see this in action:

## import os

```python
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
```

```txt
Chaptr RulE
### Load OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Define a prompt template
prompt = PromptTemplate.from_template("Explain {topic} in one sentence.")
### Define an output parser
parser = StrOutputParser()
### Define a transformation function
def to_uppercase(text: str) -> str:
return text.upper()
### Wrap it with RunnableLambda
uppercase_lambda = RunnableLambda(to_uppercase)
### Create an LCEL chain
chain = prompt | llm | parser | uppercase_lambda
### Invoke the chain
chain.invoke("black holes")
Output:
'BLACK HOLES ARE REGIONS IN SPACE WHERE THE GRAVITATIONAL PULL IS SO STRONG
THAT NOTHING, NOT EVEN LIGHT, CAN ESCAPE FROM THEM.
The above code extends the LCEL example we introduced at the beginning of this
chapter:
I. Here we’ve added a custom function to_uppercase that converts a
string to uppercase.
II. This function is wrapped inside RunnableLambda() to create a
runnable called uppercase_lambda.
III. uppercase_lambda acts as the fourth runnable at the end of
the LCEL chain, which takes the output from the parser and
transforms it into uppercase to produce the final output.
```

## Coercion of a Function in a Chain

If you use a regular function inside an LCEL chain, you don’t need to explicitly wrap it with RunnableLambda—LangChain automatically handles the conversion behind the scenes. So the previous example would still work even if you pass the function directly into the chain as follows:

chain = prompt | llm | parser | to\_uppercase

\## Invoke the chain

chain.invoke("black holes")

## RunnablePassthrough

While this might seem counterintuitive at first, there are many scenarios in LCEL chain design where you need a Runnable that does not apply any transformation to its input. This is where RunnablePassthrough comes in handy. Let us understand it in detail.

RunnablePassthrough is a built-in Runnable that acts as a pass-through layer. It simply forwards the input as output without any transformation, as shown in Figure 17-7.

![](images/page_713_image_9.jpg)

Figure 17-7. RunnablePassthrough

## Example

RunnablePassthrough() is available in the langchain\_core.runnables package of LangChain. In the example below, we initialize an instance of RunnablePassthrough() and invoke it with an input. The output remains the same, confirming the behavior of RunnablePassthrough():

from langchain\_core.runnables import RunnablePassthrough

\## Create an instance of passthrough runnable passthrough = RunnablePassthrough()

\## invoke passthrough runnable passthrough.invoke("Hello World")

**Output**:

```txt
'Hello World'
```

**Note** Since RunnablePassthrough() is a Runnable, it supports execution with methods like batch(), stream(), etc. H we have already covered for RunnableLambda(), we won’t go into the details here.

## Using RunnablePassthrough with LCEL Chains

Let us see how RunnablePassthrough() works inside an LCEL chain. First of all, let us consider a simple example in which multiple RunnablePassthrough() are stacked in the LCEL chain. As you can see from the output, the input remains unchanged as it traverses through multiple layers of RunnablePassthrough() in the chain:

from langchain\_core.runnables import RunnablePassthrough

\## Create LCEL chain with only RunnablePassthrough() chain = RunnablePassthrough() | RunnablePassthrough() | RunnablePassthrough()

\## Invoke chain

**Output**:

'Hello World'

Next, let us see another example where RunnablePassthrough() is placed between two custom Runnables:

I. The first runnable converts the input to uppercase and sends it to RunnablePassthrough().

II. RunnablePassthrough() does nothing and simply forwards it to the last runnable.

III. The last runnable reverses the string and returns the final output.

from langchain\_core.runnables import RunnableLambda, RunnablePassthrough

\## Create a custom runnable to convert string to uppercase

uppercase\_runnable = RunnableLambda(lambda x: x.upper())

\## Create a custom runnable to convert string to uppercase

reverse\_runnable = RunnableLambda(lambda x: x[::-1])

\## Create LCEL chain

chain = uppercase\_runnable | RunnablePassthrough() | reverse\_runnable

\## Invoke chain

chain.invoke("hello world")

**Output**:

'DLROW OLLEH'

## RunnableSequence

So far, we’ve been using the pipe (|) operator to create LCEL chains. This is actually a shorthand for RunnableSequence. Let us understand this a bit more formally in this section.

RunnableSequence is a fundamental LangChain primitive used for composing multiple Runnables into a sequential chain.

![](images/page_715_image_15.jpg)

## Figure 17-8. RunnableSequence

In a sequential chain, the output of one runnable serves as the input for the next, as shown in Figure 17-8. This is the most common type of LCEL chain, and in practical scenarios, you’ll almost always use RunnableSequence in your LangChain application.

## Example

RunnableSequence is available in the langchain\_core.runnables module of LangChain. To create a sequential chain, multiple runnables are passed to RunnableSequence() as parameters, in the desired sequence of execution.

In the below example, (prompt, llm, parser) are passed inside RunnableSequence() for creating the sequential chain. We have already covered the visualization of a similar example in Figure 17-5 earlier:

```python
import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableSequence
### Load OpenAI API key from env file into an environment variable
load_dotenv()
os.environ["OPENAI_API_KEY"] = os.getenv('OPENAI_API_KEY')
### Create OpenAI Chat Model instance
llm = ChatOpenAI(model="gpt-5-mini", api_key=os.environ["OPENAI_API_KEY"])
### Define a prompt template
prompt = PromptTemplate.from_template("Explain {topic} in one line")
### Define an output parser to extract text responses
parser = StrOutputParser()
### Create LCEL Chain
chain = RunnableSequence(prompt, llm, parser)
### Invoke Chain
chain.invoke("solar eclipse")
Output:
```

"A solar eclipse occurs when the Moon passes between the Earth and the Sun, temporarily blocking the Sun's light."

## Use of the pipe (|) Operator

Since RunnableSequence() is the most common construct for creating an LCEL chain, LangChain provides a shorthand to implement the same with the pipe (|) operator.

The snippet below shows how RunnableSequence(prompt, llm, parser) can be written with a pipe operator:

```markdown
### Create LCEL Chain with pipe
chain = prompt | llm | parser
```

**Note** Just for your information, | is a reserved keyword in Python for the logical OR operator. H RunnableSequence() operator.

## Batch Processing

Since the LCEL chain constructed with RunnableSequence() is also a type of Runnable, we can leverage all methods listed in Table 17-2. In this example, we use the batch() method to send multiple inputs to the chain for batch execution:

\## .. (same as earlier example)

\## Create LCEL Chain

chain = prompt | llm | parser

\## Send Batch Request

chain.batch(["solar eclipse","lunar eclipse"])

## Output:

["A solar eclipse occurs when the Moon passes between the Earth and the Sun, blocking all or part of the Sun's light.",

'A lunar eclipse occurs when the Earth passes between the Sun and the Moon, casting a shadow on the Moon and causing it to darken.']

Chaptr RulE

## Streaming

This example shows how we can stream output, chunk by chunk, from chain execution using the stream() method:

\## Stream Output

A molecule is a group of two or more atoms bonded together, representing the smallest fundamental unit of a chemical compound.

**Important** LCE 17-2, of which only invoke(), batch(), and stream() are covered here. Other methods, such as ainvoke(), abatch(), astream(), and astream\_events(), are already explained for RunnableLambda and work similarly here as well. They will not be covered further in this chapter to avoid repetition.

## RunnableParallel

RunnableParallel is another fundamental primitive, similar to RunnableSequence, for composing multiple runnables into an LCEL chain. However, unlike RunnableSequence, which processes runnables sequentially, RunnableParallel executes multiple runnables in parallel using the same input.

It collects the output of each Runnable into a dictionary and returns it as the final output. Figure 17-9 illustrates the working of RunnableParallel.

![](images/page_719_image_1.jpg)

Figure 17-9. RunnableParallel

## Example

Let us see an example below to understand the working of RunnableParallel, which is available in the langchain\_core.runnables package.

Here we define three custom Runnables with RunnableLambda to i) convert the string into uppercase, ii) reverse the string, and iii) calculate the length of the string.

We then create a RunnableParallel chain, specifying an output dictionary in which each key represents a transformation and its corresponding value is the associated runnable. Finally, we invoke the chain with an input string, and the results are returned as a dictionary:

from langchain\_core.runnables import RunnableParallel, RunnableLambda

```julia
### Define multiple Runnable functions
uppercase_runnable = RunnableLambda(lambda x: x.upper())
reverse_runnable = RunnableLambda(lambda x: x[::-1])
length_runnable = RunnableLambda(lambda x: len(x))
```

```julia
### Create a runnable parallel
runnable_parallel = RunnableParallel(
```

```python
### Define output dictionary
{
"Uppercase" : uppercase_runnable,
"Reversed" : reverse_runnable,
```

## Chaptr RulE

```txt
"Length" : length_runnable
}
)
### Invoke runnable parallel
runnable_parallel.invoke("hello world")
```

## Output:

```txt
{'Uppercase': 'HELLO WORLD', 'Reversed': 'dlrow olleh', 'Length': 11}
```

As you can see, RunnableParallel executes all three transformations in parallel and returns the results as a structured dictionary. You can refer to Figure 17-10 to visualize this code example for better clarity.

![](images/page_720_image_5.jpg)

Figure 17-10. RunnableParallel example

## Using Alternative Syntax

Instead of defining the output dictionary inside RunnableParallel, you can use the syntax below, where keyword arguments are used to specify Runnables:

```txt
### Create a runnable parallel
runnable_parallel = RunnableParallel(
upper=uppercase_runnable,
reversed=reverse_runnable,
length=length_runnable
)
### Invoke runnable parallel
runnable_parallel.invoke("hello world")
```

## RunnableBranch

There may be situations where you want a specific Runnable in an LCEL chain to execute only when certain conditions are met. To handle such cases, LangChain provides RunnableBranch, which allows you to define multiple branches of execution. Let us explore this further.

## What Is RunnableBranch

RunnableBranch is the third type of composition primitive in LangChain after RunnableSequence and RunnableParallel. It enables conditional execution in an LCEL chain by defining multiple branches, each associated with a specific condition and Runnable. However, only one Runnable is executed, based on the first condition that evaluates to True.

There is also a default branch, which is executed when none of the conditions is met. Figure 17-11 illustrates the concept of RunnableBranch.

![](images/page_721_image_6.jpg)

Figure 17-11. RunnableBranch

## Example

Let us now understand how RunnableBranch works through an example. RunnableBranch is available inside the langchain\_core.runnables package of LangChain. In the code below, two pairs of conditions and RunnableLambda are wrapped inside RunnableBranch().

The Python lambda function is used to evaluate the condition by checking the input for the keyword “error” or “success.” Depending on which of the two keywords is found, the corresponding RunnableLambda is executed.

There is also a third RunnableLambda, which acts as the default fallback if neither of the two keywords is found. The code shows the execution of all three possible scenarios with three inputs:

from langchain\_core.runnables import RunnableBranch

```markdown
### Create Runnable Branch
runnable_branch = RunnableBranch(
(lambda x: "error" in x, RunnableLambda(lambda x: "Handle Error")),
(lambda x: "success" in x, RunnableLambda(lambda x: "Handle Success")),
RunnableLambda(lambda x: "Unknown Input")   # Default case
)
### Print Output of First Input
print(runnable_branch.invoke("error occurred"))
### Print Output of Second Input
print(runnable_branch.invoke("success case"))
### Print Output of Third Input
print(runnable_branch.invoke("random text"))
Output
Handle Error
Handle Success
Unknown Input
Figure 17-12 illustrates the working of the above example for the input “error
occurred” to provide you with more visual clarity.
```

![](images/page_723_image_1.jpg)

Figure 17-12. RunnableBranch example

## Summary

Here are the key takeaways from this chapter:

From LangChain v1.0 onward, Runnables and LCEL power LangChain components internally. Users are no longer required to know about them.

We explored how Runnables act as the core building blocks for constructing LCEL chains and understood their key characteristics.

You learned how to use fundamental Runnable primitives like RunnableLambda, RunnablePassthrough, RunnableSequence, RunnableParallel, and RunnableBranch to build sophisticated LCEL chains.

# Python Typing and Pydantic

## Introduction

LangChain and LangGraph rely heavily on Python Typing and the Pydantic module. If you are not already familiar with these concepts, as a beginner, they might look confusing. Hence, in this chapter, we will do a crash course on Python Typing and Pydantic.

By the end of this chapter, you will

Understand the motivation behind Type Hinting in Python.

• Learn how to work with the Python Typing library.

Learn how to use the Pydantic library and its advantages over the Typing library.

**Note** Both Typing and Pydantic are extensive libraries. However, the topics we will cover in this mini crash course will be enough to work with LangChain and LangGraph.

## Motivation for Type Hinting in Python

Python is a dynamically typed language, which means you don’t need to declare a variable’s data type explicitly. Python figures it out at runtime based on the value assigned.

```python
age: int = 24
```

## Chpt Pythpgtc

You can even reassign a value with a different type to the same variable later in the code, and Python handles it without any issues. Take a look at this example:

```txt
### Assign a string to the variable
str = "Good Morning"
print("type of str is ", type(str))
```

```markdown
### ... <later in code>....
```

```txt
### Assign an integer to the variable
str = 25
print("type of str is ", type(str))
```

## Output:

```txt
type of str is
type of str is
```

While this flexibility can be convenient, it can also lead to poor coding practices. Accidentally changing a variable’s type midway through your code can introduce bugs that are hard to trace.

## Python Type Hinting

To overcome this gap, Type Hinting was introduced in Python 3.5 for function annotations, followed by variable annotations in Python 3.6. Type Hinting now allows developers to annotate the variables with types like below:

```txt
currency: float = 100.25
```

```yaml
name: str = "Bob"
```

```python
is_valid: bool = True
```

And you can also define functions using Type Hints like this to annotate the types of the input parameters and the return type:

```txt
### Define Function with Type Hints
def add(a: int, b: int) -> int:
return a + b
```

## Important: Type Hints Are Not Enforced

The only purpose of Type Hinting is to annotate the variable. You can still assign a value of a different data type to it, and Python will not throw any error. It is just useful for documenting the variable type and to also inform IDEs and linters what the intended data type of a variable is.

For example, you can annotate a variable as int and assign a string to it, and it is valid for Python; it will not throw any error:

```python
### Annotate age variable as int
age: int
### Assign a string to age
age = "Good Morning"
### Python treats age as a string type
print("type of age is ", type(age))
Output:
type of age is
```

**Important**  Type Hints can make your code more readable and easier to maintain, it’s important to remember that the data validation is not enforced.

## Python Typing Library

Python’s built-in Type Hints work well for simple, primitive types such as int, str, and float. However, it does not support more complex or custom data structures.

## Chpt Pythpgtc

That’s where the Python Typing library comes in. It extends Python’s Type Hinting capabilities and allows you to annotate advanced and complex types.

Let’s walk through some of its key features, one by one.

**Important** Since the Typing Library extends the features of Type Hints for complex data types, data validation is not enforced here either.

## TypedDict

The TypedDict module from Typing allows you to create a data model specifying what keys a dictionary should have and what types its values should be:

from typing import TypedDict

```yaml
### Define a custom class Person using TypedDict
class Person(TypedDict):
name: str
age: int
### Define variable x as a type Person
x: Person = {"name": "Alice", "age": 30}
```

## Annotated

You can use the Annotated module of the Typing library to attach metadata to Type Hints created by using TypedDict as shown below:

from typing import TypedDict, Annotated

```python
### Define a custom class Person using TypedDict
class Person(TypedDict):
name: Annotated[str, "The full name"]
age: Annotated[int, "Must be a positive integer"]
### Declare variable x as a type Person
x: Person = {"name": "Alice", "age": 30}
```

## Optional

The Optional module allows you to set the value of a key as optional, where it can be assigned a value of None:

```python
from typing import TypedDict, Optional
```

```python
### Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
name: str
age: int
## Phone can be a string or None
### Declare variables user1 & user2 as a type of UserProfile
user1: UserProfile = {"name": "Alice", "age": 30, "phone": "555-1234"}
user2: UserProfile = {"name": "Alice", "age": 30, "phone": None}
```

## List

You can use the List module to define a key as a list. In the below example, we have defined the key “interest” as a list of strings:

```python
from typing import TypedDict, List
```

```python
### Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
name: str
age: int
## A list of strings
### Declare a variable user as a type of UserProfile
user: UserProfile = {"name": "Alice", "age": 30, "interest":
["Travel","Yoga","Data Science"]}
```

## Dict

If you want to specify the value of a key as a dictionary, then you can use the Dict module of the Typing library. In the example below, we have defined “marks” as a dictionary whose keys are of type string and values are int:

```txt
Chpt Pythpgtc
```

from typing import TypedDict, Dict

```txt
### Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
name: str
age: int
## Dictionary with string keys and integer values
### Declare a variable user as a type of UserProfile
user: UserProfile = {"name": "Alice", "age": 30, "marks": {"Math": 80,
"English": 72, "Science": 89}}
```

## Literal

The Literal values help us to define a list of values that a particular key can assume. In the example below, the possible value of “grade” is defined as “A”, “B”, or “C”:

from typing import TypedDict, Literal

```python
### Define a custom class UserProfile using TypedDict
class UserProfile(TypedDict):
name: str
age: int
## Possible values of Grade
### Declare a variable user as a type of UserProfile
user: UserProfile = {"name": "Alice", "age": 30, "grade": "B"}
```

## Python Pydantic Library

As we saw in the previous section, both Python’s built-in Type Hints and custom types created using the typing module (like TypedDict) do not enforce any kind of data validation at runtime.

This is where the Pydantic Library comes in. It not only allows you to define data models with type annotations but also validates data at runtime. If the data doesn’t match the expected types, Pydantic will raise a runtime error.

The best part is that Pydantic works seamlessly with the various features of the Typing library we explored earlier. Let us explore it with some examples.

```python
### Define a custom class UserProfile using BaseModel
class UserProfile(BaseModel):
name: str
age: int
```

## BaseModel

The BaseModel class from the Pydantic library is used to define data models with builtin type validation. Here’s a simple example:

```python
from pydantic import BaseModel
```

```txt
### Declare a variable user as a type of UserProfile
user = UserProfile(name="Phillips", age=46)
```

```txt
### Print Output as Dictionary
print(user.model_dump())
```

## Output:

```yaml
{'name': 'Phillips', 'age': 46}
```

## Data Validation Example

Now let’s try to assign a string to the age field, which is expected to be an integer. This will cause Pydantic to raise a validation error as shown below. And this is where you see the real benefit of the Pydantic library:

```txt
### This will throw data validation error
user = UserProfile(name="Phillips", age="Fourty Six")
```

## Output:

Input should be a valid integer, unable to parse string as an integer [type=int\_parsing, input\_value='Fourty Six', input\_type=str]

## Compatibility with the Typing Library

The Pydantic data model works seamlessly with all the typing constructs we explored earlier. This compatibility gives you the best of both worlds—custom, flexible data models and runtime validation:

```python
from pydantic import BaseModel
from typing import Optional, List, Dict, Literal
### Define a custom class UserProfile using BaseModel
class UserProfile(BaseModel):
name: str
age: int
phone: Optional[str]
interest: List[str]
marks: Dict[str, int]
grade: Literal["A", "B", "C"]
### Declare a variable user as a type of UserProfile
user = UserProfile(name="Phillips", age=46, phone=None,
interest=["Travel","Yoga","Data Science"],
marks = {"Math": 80, "English": 72, "Science": 89},
grade="C")
### Print Output as Dictionary
print(user.dict())
Output:
{'name': 'Phillips', 'age': 46, 'phone': None, 'interest': ['Travel',
'Yoga', 'Data Science'], 'marks': {'Math': 80, 'English': 72, 'Science': 89},
grade': 'C'}
```

## Data Validation Example

To see the validation in action, let’s assign an invalid value to the grade field as “D”. Since the allowed values are “A”, “B”, and “C”, hence passing “D” results in a validation error:

```python
### This will throw data validation error
user = UserProfile(name="Phillips", age=46, phone=None,
interest=["Travel","Yoga","Data Science"],
marks = {"Math": 80, "English": 72, "Science": 89},
grade="D")
Output:
ValidationError: 1 validation error for UserProfile grade
Input should be 'A', 'B' or 'C' [type=literal_error, input_value='D',
input_type=str]
```

## Field

```python
The Field function in the Pydantic library allows you to add metadata to fields in your
data models—such as descriptions, default values, constraints, etc.
In the example below, the ellipsis (…) in the name field indicates that it is
mandatory, while the age field includes a constraint that enforces a minimum value of 18
using the “ge=18” parameter:
from pydantic import BaseModel, Field
### Define a custom class UserProfile using BaseModel
class UserProfile(BaseModel):
name: str = Field(..., description="Full name of the person")
age: int = Field(default=None, ge=18, description="Age must be 18
or older")
### Declare a variable user as a type of UserProfile
user = UserProfile(name="Daisy")
### Print Output as Dictionary
print(user.model_dump())
Output:
{'name': 'Daisy', 'age': None}
```

```txt
### Declare a variable user as a type of UserProfile
user = UserProfile(name="Daisy")
```

## Alternative Style

You can also apply the same Field constraints by combining them with the Annotated type from Python’s typing module. This approach is especially useful when working with frameworks that work with Annotated Type Hints:

```python
from pydantic import BaseModel, Field
from typing import Annotated
```

```python
name: Annotated[str, Field(..., description="Full name of the person")]
age: Annotated[int, Field(default=None, ge=18, description="Age must be
18 or older")]
```

```txt
### Print Output as Dictionary
print(user.model_dump())
```

**Output**:

```yaml
{'name': 'Daisy', 'age': None}
```

## Data Validation Example

To test the data validation, we assign the value 15 to the age field, and it throws an error because we have added a condition that the age should be greater than or equal to 18:

```r
### This will throw data validation error
user = UserProfile(name="Daisy", age = 15)
```

## Output:

Input should be greater than or equal to 18 [type=greater\_than\_equal, input\_value=15, input\_type=int]

## Summary

Here are the key takeaways from this chapter:

Python Type Hinting allows you to annotate the type of a variable. This is not enforced, but is useful to keep code readable and maintainable.

The Typing library extends the Python Type Hinting to complex data types and constructs like List, Dict, Literal, etc. However, here, no validation is performed to enforce the types.

The Pydantic library allows you to both annotate and enforce data validation while defining complex data types. It is also compatible with various features of the Typing library.

## Index

## A

abatch\_as\_completed() method, 704 abatch() method, 80, 703 add\_conditional\_edges() method, 400 add\_documents() method, 278, 279 add\_edge() method, 397 add\_node() method, 390, 393, 397 add\_texts() method, 280 adelete() method, 283 aembed\_documents(), 269 aembed\_query(), 267 afrom\_texts() method, 292 agent\_guardrail function, 661 AI Agents, 441 ainvoke() method, 67, 703 aload(), 179 amax\_marginal\_relevance\_search() method, 288 Anthropic’s Claude 3, 18 Anthropic’s Claude.ai, 17 Approximate nearest neighbor (ANN) algorithms, 284 as\_retriever() method, 331, 333 astream\_events() method, 706 astream() method, 73, 605, 620, 705

## B

batch\_as\_completed() method, 704 batch() method, 78, 80, 703, 704 bind\_tools() method, 448, 449

BM25Retriever, 371 buy\_stock() tool function, 593

Chains, 30 CharacterTextSplitter create\_documents(), 204–206 load\_and\_split(), 208 methods, 202, 203 parameters, 202 split\_documents(), 206, 207 split\_teext(), 203, 204 tokens, 209–211 Chat-based models, 14 ChatGPT, 36, 105 Chat Models, 14 astream\_events() method, 74, 76, 77 astream() method, 73 batch processing, 78–81 completion model, 54 definition, 53 features, 53, 54 Google Gemini, 87, 88 GroqCloud, 90, 91 Hugging Face Hub, 91, 92 init chat model interface, 93–96, 98 LangChain, 57–59 max\_tokens, 84 message, 55, 56 Mistral models, 89, 90 multimodality, 99–101, 103

## INDEX

Chat Models (cont.) non-streaming method asyninvoke() method, 67, 68 invoke() method, 61, 63, 65–67 type of interaction, 61 rate limiter, 85–87 settings, 82 stop sequence, 84 streaming response, 68 stream() method, 69–72 temperature, timeout, and max\_ retries, 83 ChatPromptTemplate direct initializing, 146 from\_messages(), 145 invoke(), 148, 149 partial variables, 147, 148 Checkpointers, 542, 548 Checkpoint, 510, 511 example graph with checkpointer, 506–508 graph without checkpointer, 504–506 InMemorySaver, 514 methods, 513 PostgresSaver, 529–534 SqliteSaver, 525–529 StateGraph’s state, 503 Superstep, 509 thread, 511, 512 types, 512, 513 check\_tool\_condition() function, 466 Chroma, 292 Chunk overlap, 199 Chunk size, 199 Classical AI, 23 CommaSeparatedListOutputParser, 130 CompanyState, 435

ContextualCompressionRetriever, 350 create\_documents() method, 204 CustomSchema, 663

## D

Deep Agents, 35 Deep Learning, 23 DeepSeek Coder, 18 delete\_message() node function, 550 delete() method, 282 DirectoryLoader, 189 Document Loaders advantages, 174, 181 async load, 179 cloud storage systems, 184 common file types, 183 drawbacks, 172 examples, 173, 176–179 CSVLoader, 185, 186 DirectoryLoader, 189–191 JSONLoader, 186–188 HTML files, 192 lazy\_load(), 180 PDF files, 182 social and messaging platforms, 184 standard methods, 175 structure, 173 web-based loaders, 183, 193 WikipediaLoader, 194, 195

## E

Embeddings, 264 embed\_documents(), 267, 269, 270 embed\_query(), 265–267 examples, 256 free embedding models, 270, 271, 273

model providers, 264 models, 260 NLP, 256 standard methods, 264 techniques, 257 Word2Vec, 258, 259 embed\_documents() method, 267–269 embed\_query() method, 265, 271, 272 EnsembleRetriever, 375

## F

FakeEmbeddings, 273 FewShotPromptTemplate, 167 example, 153–157 LengthBasedExampleSelector, 158, 159, 161, 162 NGramOverlapExampleSelector, 163, 165, 166 fn\_greeting() function, 390 format() method, 140, 141, 145 from\_documents() method, 289, 293 from\_huggingface\_tokenizer() method, 210 from\_language() method, 251 from\_messages() method, 145, 146 from\_template() method, 140, 143 from\_texts() method, 290 from\_tiktoken\_encoder() method, 209

## G

get\_company\_news(), 485 get\_format\_instructions() method, 122, 126, 128 get() method, 300, 572, 574, 585 get\_state\_history() method, 520, 599, 602 get\_state() method, 528

get\_tools() method, 487 GitHub repository, 32 Google’s CodeGemma, 18 Google’s Gemini, 18 GroqCloud, 90

## H

HTMLHeaderTextSplitter characteristics, 235 header’s value, 235 methods, 236 return\_each\_element, 239 split\_text(), 236–238 split\_text\_from\_file(), 240 split\_text\_from\_url(), 241 HTMLSectionSplitter, 242–245 HTMLSemanticPreservingSplitter, 246–248 HuggingFaceEmbeddings module, 271 Hugging Face Hub, 91 Hugging Face’s StarCoder, 18 Human-In-The-Loop (HITL), xxiii, 683 design, 588 example, 589–592 implementation, 587, 588 streaming astream() method, 620 checkpoints mode, 615 custom mode, 615 debugging, 617 example setup, 606–608 LangGraph, 605 message mode, 613, 614 multiple streaming modes, 619, 620 tasks mode, 616

## INDEX

Human-In-The-Loop (HITL) (cont.) update mode, 611, 613 value mode, 608–610 Time Travel, 598–604, 621 use cases, 592–598

## I

Indexing API cleanup mode, 297 creating data ingestion, 296 data ingestion pipeline, RAG, 312–317 example Chroma vector store, 299 cleanup mode, 301–304, 308–312 SQLRecordManager, 299, 300 utility function, 300, 301 FewShotPromptTemplate, 318, 319, 321–324, 326 record manager, 297 vector store, 298 init\_chat\_model(), 93, 96 InMemorySaver, 535 example get state method, 517 get\_state\_history() method, 520 invoke graph, 516 restart kernel, 524, 525 setup, 515, 516 StateSnapshot, 518, 519 update\_state() method, 521, 522, 524 InMemoryVectorStore, 277 interrupt() function, 589 invoke() method, 61, 148, 333, 604, 605, 648

**J, K** jq\_schema, 187 json.dumps() function, 112

LangChain, xxiii API keys, 48 community package, 35 components, 42 criticisms, 31 deep agents, 35 definition, 42 ecosystem, 37, 38 enterprise-grade LLM applications, 29 framework, 33 GitHub, 31 installing packages, 47 JavaScript version, 31 LangGraph, 34, 35 LangServe, 33 LangSmith, 32 LCEL, 33 package evolution, 43, 44, 46 production, 40, 41 Python virtual environment, 46 solutions, 38, 39 templates, 33 LangChain agents context\_schema, 635–638 example, 627–630 LangGraph, 627 ReACT Agent, 625, 626 Runtime and ToolRuntime, 634 short-term memory implementation, 631–633 state schema, 638–643

streaming, 648, 649, 651, 652, 654 structured output, 644–646, 648 LangChain Embedding interface, 255 LangChain Expression Language (LCEL), 33, 36, 384 LangChain’s with\_structured\_ output() method Chat Model class, 107 example, 110–112 JSON format, 112 XML format, 114 YAML format, 113 JSON Schema, 116–118 providers, 107 Pydantic BaseModel, 115, 116 TypedDict schema, 109 use cases, 118–120 works, 108 LangChain v0.3, 695 LangGraph, 443, 501, 530, 537, 621 agentic systems, 383 conditional edges, 399, 400, 402, 403 create graph, 389, 390 directed graph, 385 drawbacks, 384 features, 387, 388 framework, 384 installation, 388, 389 nodes, 393–396 normal edges, 397, 398 state, 386 built-in message, 424–429 components, 404 input and output schemas, 412–414 private schemas, 415, 416 reducers, 417–423

schema, 405–411 StateGraph class, 391, 392 subgraphs implementation, 429 parent graph, 435–437, 439 parent graph node, 430–434 LangGraph Cloud, 34 LangGraph Memory Store and Checkpointer importing methods, 569 InMemoryStore, 569–572 store, 567 types of stores, 568 working, 566 LangServe, 33, 36 Large language models (LLMs), 53 access, 17 AI agent, 22 examples, 23 LLM, 23, 24 MAS, 24, 25 real-world applications, 26 characteristics, 14 context window, 7–12 features, 4 license, 16 modality, 18 parameters, 4 prompt, 5 purpose models, 18 RAG, 19, 20, 22 size, 15, 16 token, 6 lazy\_load() method, 180 llm\_node, 427 load\_and\_split() method, 208 load() method, 180

## INDEX

Long message history delete old messages, 548, 550, 552, 553 filter old messages, 553, 554, 556–559 summarize older messages, 559–561, 563–565 Long-term memory, 540, 586 InMemoryStore example, 573–575, 577–581 PostgresStore, 582–585 StateGraph, 572

## M

Machine learning models, 23, 91, 257 Maximum Marginal Relevance (MMR) algorithm, 287, 322 Memory implementation, agents memory, 537, 538 types of memory, 539–542 MessagesPlaceholder, 150–152, 167 MessagesState, 628 Meta’s Code Llama, 18 Meta’s Llama 3, 18 Middlewares built-in, 675 ModelCallLimit Middleware, 675–677 ModelFallbackMiddleware, 681, 682 ToolCallLimitMiddleware, 678–680 features, 655 hooks, 656 HTTL, 683 example, 684–690, 692 works, 683, 684 node-style hooks, 656 types, 656 Minimax, 23

Model Context Protocol (MCP) advantages, 477–479 agents and tools, 475 architecture, 479 communication, 480, 481 components, 480 definition, 476 in LangChain adapter, 481, 482 architecture, 489–493 FastMCP, 482, 483, 485 MultiServerMCPClient, 487, 489 layers, 480 ReACT agents, 493–495, 497–500 Multi-agent system (MAS), 24

Natural Language Processing (NLP), 23 Natural Language Toolkit (NTLK), 220 NLTKTextSplitter, 220 Node-Style Hooks custom states, 663, 664, 666 example, 657–660 jump to nodes, 661, 662 LangChain Agent, 656 multiple middlewares, 666–668 Non-streaming method, 61

One-shot prompting, 56 OpenAI, 442 embedding model, 323 ChatGPT, 17 GPT-3.5, 4 GPT-5 models, 18 Optical Character Recognition (OCR), 182

## P, Q

ParentDocumentRetriever, 362 example parent splitter, 367, 368, 370 query vector store, 365, 366 setup, 363, 364 setup, 362 types of stores, 362 parse() method, 123, 132 partial() method, 142 Partial variables, 141 pretty\_print() method, 462, 627 Prompt Engineering, 6 Prompt templates advantages, 135, 137 directly initializing, 143 from\_template() method, 140 invoking, 144 LangChain, 137–139 multiple variables, 141 partial variables, 141, 142 scenarios, 136 types, 139 Proof-of-concept (PoC) projects, 30 Proprietary models, 17 put() method, 570, 574 Pydantic BaseModel, 115 Pydantic library BaseModel class, 727 compatibility, 728 field function, 729, 730 type annotations, 726 Pydantic module, 721 Python Typing, 721 flexibility, 722 library annotated module, 724

dict, 725 list, 725 literal values, 726 optional module, 725 TypedDict module, 724

## R

ReACT Agent, 37, 501, 625, 654, 655 Reasoning Model, 14, 26 Record Manager, 297 Red Planet, 379 Reinforcement Learning, 23 REST API, 106 Retrieval-Augmented Generation (RAG), 19, 30, 172, 197 Retrieval strategy–based retrievers BM25 search retriever, 370, 371 contextual compression, 349–351, 353–361 EnsembleRetriever, 375–378 MultiQuery, 344, 345, 347–349 TF-IDF, 373, 375 Retrievers RAG system, 329 source-based, 330 strategy-based, 331 vector store DB setup, 332, 333 invoke() method, 333 parameters, 334, 335, 337, 338 Tavily search API, 338–340, 342 Wikipedia, 342, 343 RunnableLambda example, 702 abatch(), 703 abatch\_as\_completed(), 704 ainvoke(), 703

## INDEX

RunnableLambda (cont.) astream(), 705 astream\_events(), 706 batch(), 703 batch\_as\_completed(), 704 invoke() method, 702 stream, 704 LCEL chains, 707, 708 RunnableLambda() utility, 702 RunnableParallel, 714 RunnablePassthrough(), 709, 710 Runnables and LangChain Expression Language (LCEL) example, 700 execution flow, 698, 699 RunnableBranch, 717–719 RunnableLambda, 701 RunnableParallel, 714–716 RunnablePassthrough, 709–711 runnables, 696, 697 RunnableSequence, 711–714

search() method, 571 sell\_stock() function, 444 sell\_stock tool, 690 Sentence-BERT (SBERT), 260 setup() method, 582 Short-term memory, 540, 586 example continue first session, 545 continue second session, 546 message history, 546, 547 setup, 543, 544 start first session, 544 start second session, 545 similarity\_search\_by\_vector() method, 285

similarity\_search() method, 284, 333 Small language model (SLM), 15 split\_documents() method, 206 split\_json() method, 225, 228 split\_text\_from\_file() method, 240 split\_text\_from\_url() method, 241 split\_text() method, 203, 216, 231, 236 StateSnapshot, 510 stock\_price() tool, 615, 649 Stock\_server, 483 Store, 566 stream() method, 69, 619 Structured outputs CommaSeparatedListOutputParser, 130, 131 LangChain, 106 parsers, 122–124, 126, 127 PydanticOutputParser, 132–134 XML output parser, 128, 129 Subgraph, 429 SummarizationNode, 560

## T

Tavily, 338 Tavily Search tool, 473 template() method, 140 Term Frequency–Inverse Document Frequency (TF-IDF), 373 Text Splitters advantages, 198 CharacterTextSplitter, 202 NLTKTextSplitter, 220–222 RecursiveCharacter TextSplitter, 212–214 RecursiveJson Splitter, 224, 225, 227, 229–234 SentenceTransformers TokenTextSplitter, 222, 223

SpacyTextSplitter, 217, 218 split code, 249–251, 253 TokenTextSplitter, 215–217 types, 201 use, 198–200 TFIDFRetriever, 373 Time Travel, xxiii, 598 Token, 6 Tokenization methods, 7 TokenTextSplitter, 215 tool\_node(), 463 Tools built-in tools, Langchain, 472–474 calling, 448–452, 454 calling process, 443–445 creation, 446–448 non-tool calling, 445 tool execution Langchain, 454–460 LangGraph, 461, 462, 464–469, 471, 472 tools\_dictionary, 457 Type Hinting, 722, 723, 731

update\_state() method, 521, 522, 599, 604 uppercase\_args, 672 uppercase\_lambda, 708

Vector Stores, 274 add\_documents() method, 278, 280 add\_text(), 280–282 Chroma vector database, 292–295 delete(), 282, 283 example, 278 features, 274 from\_documents() method, 289 from\_texts() method, 290, 291 InMemoryVectorStore, 277 MMR, 287, 288 operations, 261 popular vector database providers, 275 RAG, 262, 263 similarity\_search(), 284 similarity\_search\_by\_vector(), 285 similarity\_search\_with\_score(), 286, 287 standard methods, 276 vs. vector databases, 261

**W, X**

WebBaseLoader, 193 Wikipedia, 342 WikipediaLoader, 194 Wood wide web, 96 Word2Vec, 258, 260 Wrap-style hooks types, 669 wrap\_model\_call hook, 669–671 wrap\_tool\_call hook, 672–674

**Y, Z** yaml.dump() function, 113