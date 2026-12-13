![](images/page_0_image_0.jpg)

![](images/page_1_image_0.jpg)

## RAG with Python Cookbook

Learn principles of RAG with LLM and

agentic AI, with 120+ recipes

## Deepak Dhyani

![](images/page_2_image_4.jpg)

[www.bpbonline.com](https://www.bpbonline.com/)

## First Edition 2026

## Copyright © BPB Publications, India

## ISBN: 978-93-65895-735

All Rights Reserved. No part of this publication may be reproduced, distributed or transmitted in any form or by any means or stored in a database or retrieval system, without the prior written permission of the publisher with the exception to the program listings which may be entered, stored and executed in a computer system, but they can not be reproduced by the means of publication, photocopy, recording, or by any electronic and mechanical means.

**LIMITS OF LIABILITY AND DISCLAIMER OF WARRANTY** The information contained in this book is true and correct to the best of author’s and publisher’s knowledge. The author has made every effort to ensure the accuracy of these publications, but the publisher cannot be held responsible for any loss or damage arising from any information in this book.

All trademarks referred to in the book are acknowledged as properties of their respective owners but BPB Publications cannot guarantee the accuracy of this information.

![](images/page_4_image_0.jpg)

[www.bpbonline.com](https://www.bpbonline.com/)

## Dedicated to

To my wife, **Shubhra**, and my children, **Antara** and **Atharv** Your love, patience, and encouragement made this book possible

## About the Author

**Deepak Dhyani** is a senior technology leader with extensive experience in enterprise engineering, distributed systems, and intelligent automation. Over his 25+ years of experience, he has spearheaded product engineering, platform modernization, and cloud-native development across global organizations.

His technical strengths include expertise in modern programming languages, frameworks, and patterns, required to build enterprise applications. He is well-versed with AI technologies required to design and build/integrate AI solutions to get the best business outcome. Deepak has led high-performance engineering teams, contributed to technology strategy, and built scalable solutions across different domains. This book reflects his focus on engineering expertise, architectural clarity, and practical techniques for building real-world optimized RAG systems.

## About the Reviewers

**Venkata Kondepati** is a seasoned technology leader with over two decades of experience driving digital transformation and cloud architecture initiatives across global enterprises. As former director of software engineering at S&P Global, he led multi-million-dollar modernization projects, including migrating 60+ applications to AWS cloud infrastructure and developing AI-driven data platforms that delivered 70% in cost savings. Currently serving as manager of data architecture and engineering at Ascentt, Venkat specializes in cloudnative architectures, generative AI implementation, and building high-performance engineering teams across distributed global organizations. He holds multiple certifications, including AWS Solutions Architect and PMP, and has completed advanced studies in data science and generative AI for business transformation. **Debanshu Das** is a senior software engineer and technical lead at Google, where he focuses on generative AI driven solutions for largescale recommendation systems in the context of creative advertising on YouTube. His work spans generative AI, agentic workflows, largescale recommendation engines, and cloud-native distributed systems. He brings prior industry experience from Oracle and Apple, enabling him to bridge theoretical research and production-grade system design. An IEEE Senior Member, his research has been accepted at leading venues including AAAI and WSDM. He holds a master’s degree from Carnegie Mellon University.

## Acknowledgement

Writing this book has been an immensely rewarding journey, and I am deeply grateful to the many people who supported me along the way. First and foremost, I extend my heartfelt thanks to my family. To my wife, Shubhra, for her unwavering encouragement, patience, and constant belief in my work, and to my children, Antara and Atharv, for bringing joy, balance, and inspiration into my life. Their support made it possible for me to dedicate long hours to researching, writing, and refining this book. Special thanks to the engineers, developers, and practitioners who are building the next generation of AI-powered systems. Their hard work, challenges, and contributions in the field of AI helped me refine the examples, recipes, and practical solutions presented in this book. Finally, I am grateful to the editorial and publishing team for their guidance, patience, and commitment in maintaining high technical standards throughout the process. Their attention to detail and thoughtful review ensured that this book delivers meaningful value to its readers. To everyone who contributed directly or indirectly, thank you for helping in bringing this work to life.

## Preface

The rapid evolution of **large language models** (**LLMs**) has transformed how organizations retrieve, process, and utilize information. As enterprises increasingly adopt AI to enhance decision-making and automate complex workflows, **retrieval-augmented generation** (**RAG**) has emerged as one of the most practical and powerful architectures for building trustworthy, context-aware AI systems. In this landscape, engineering teams require not only conceptual understanding but also hands-on skills to build scalable, production-ready RAG systems.

This book provides a comprehensive, end-to-end guide to RAG engineering using Python. Each chapter is designed to give readers both theoretical insight and practical implementation experience. We begin with the foundational principles of RAG architecture before examining the essential components of any retrieval pipeline i.e. document loaders, text-splitting strategies, embeddings, and vector stores. You will explore different vector retrieval approaches, learn techniques for improving retrieval efficiency, and understand how LLMs generate grounded responses based on retrieved evidence. There are dedicated chapters focusing on prompt engineering for RAG, advanced search strategies, and building multi-step RAG pipelines with chains. The final chapter introduces agentic retrieval, showing how autonomous agents can adaptively decide what and how to retrieve, enabling more intelligent and dynamic RAG systems.

This book is written for engineers, architects, data scientists, and technical practitioners who want to build robust and production-grade RAG applications. By the end of this book, you will have the skills to design complete RAG pipelines, optimize retrieval workflows, integrate LLMs effectively, and implement advanced agentic retrieval strategies using modern Python libraries.

**Chapter 1: Foundation of Retrieval-augmented Generation—**RAG enhances AI systems by combining external knowledge with the generative power of large language models. This chapter introduces the core steps of the RAG pipeline, such as loading documents, splitting them into useful chunks, creating embeddings for vector search, and storing them in vector databases. It also explains how relevant information is retrieved and used by LLMs to generate accurate, context-aware responses. By the end, the readers will understand each component’s role in a complete RAG workflow.

**Chapter 2: Document Loaders for RAG Pipelines—**This chapter explores how to load documents effectively for RAG pipelines, focusing on the most common source types such as files, web pages, and structured data. It also explains how metadata is extracted and managed to improve retrieval accuracy and how preprocessing and text normalization prepare content for downstream steps.

**Chapter 3: Document Splitting Techniques—**This chapter focuses on the essential techniques for splitting documents into meaningful chunks for effective retrieval. It covers n-gram and regex-based splitting, topic-driven segmentation, and methods tailored for markdown, HTML tags, tables, and page-based formats. The readers will also learn how to group or split documents using metadata and apply time-based segmentation for chronological content. The chapter concludes with guidance on designing custom separators to handle specialized document structures. **Chapter 4: Embedding Strategies for Vector Retrieval—**This chapter explores how text is transformed into vector embeddings for efficient semantic retrieval. The readers will learn to embed individual texts and large document sets, use FAISS for high-performance indexing, and apply offline or custom embedding models in LangChain. The chapter also covers batching techniques, persistent storage, metadata-enhanced filtering, and strategies like summary-only embeddings and pre-normalization for noise resistance.

**Chapter 5: Vector Stores for Semantic Retrieval—**This chapter introduces vector stores as the backbone of semantic retrieval in RAG systems. The readers will learn to create, persist, and query FAISS and ChromaDB stores, apply hybrid search with metadata filtering, and

efficiently index documents using batch and async workflows. The chapter also covers integrating vector stores with document splitters, performing semantic search on auto-summarized chunks, evaluating retrieval quality, and using multi-vector strategies that combine dense and sparse representations for improved accuracy.

**Chapter 6: Efficient Retrieval from Vector Store—**This chapter focuses on techniques for achieving fast and accurate retrieval from vector stores. It covers building approximate nearest-neighbor indexes, optimizing chunk sizes, and caching frequent queries for improved latency. The readers will learn how to re-rank results with cross-encoders, tune retrieval parameters, and use dimensionality reduction for compact storage. The chapter also explores distributed indexing, topic-based partitioning, adaptive chunking strategies, and managing cold versus hot storage to balance performance and scalability in real-world RAG pipelines.

**Chapter 7: Response Generation with LLM in RAG Systems—**This chapter explores how large language models generate high-quality, contextaware responses within RAG systems. It covers direct answer generation, structured outputs, and chain-of-thought guided reasoning for improved transparency. The readers will learn techniques for cited and confidencescored responses, hybrid generation using multiple vectors or prompts, and methods for critical verification. The chapter also explains query decomposition, context enrichment, and progressive disclosure to produce accurate, reliable, and well-grounded responses across diverse use cases. **Chapter 8: Prompt Engineering for RAG Systems—**This chapter focuses on prompt engineering techniques tailored specifically for RAG systems. It explores context-grounded prompting, query reformulation, and multi-prompt ensembles to improve retrieval relevance and response quality. The readers will learn methods for confidence-aware and cited response prompting, along with strategies for generating structured outputs. The chapter also covers summarization prompts and evidence-highlighting techniques, enabling you to design precise, reliable, and traceable prompts that strengthen both retrieval performance and LLM-generated answers. **Chapter 9: Effective Search for RAG Systems—**This chapter explains effective search strategies that enhance retrieval accuracy and relevance in RAG systems. It covers dense retrieval, BM25 keyword search, and hybrid methods that combine semantic and lexical signals. The readers will explore query expansion, semantic filtering, and hierarchical retrieval for multi-level search. The chapter will further examine optimal chunking strategies, batch retrieval for efficiency, and metadata or time-aware retrieval techniques, enabling the readers to build highly precise, performant, and context-sensitive search pipelines.

**Chapter 10: Implementing RAG with Chains—**This chapter explores how to implement RAG using specialized chains that orchestrate retrieval and reasoning. You will learn to build question-answering, conversational, summarization, and cited-response chains, along with document-stuffing and tool-augmented RAG workflows. The chapter also introduces sourceaware chains, hybrid dense-sparse retrieval chains, metadata-filtered self-query chains, and re-ranking strategies. By mastering these chaining patterns, you can design modular, reliable, and intelligent RAG pipelines tailored to diverse application needs.

**Chapter 11: Agentic RAG with Dynamic Retrieval—**This chapter introduces agentic RAG, where autonomous agents dynamically control retrieval, reasoning, and response generation. The readers will explore self-querying agents, tool-augmented task agents, and context-aware conversational agents that refine queries in real time. The chapter covers dynamic re-ranking, adaptive summarization, chain-of-thought retrieval, hybrid dense–sparse strategies, and time-aware or streaming retrieval. By the end, the readers will understand how intelligent agents orchestrate flexible, optimized retrieval pipelines for complex, evolving user needs.

# Code Bundle and Coloured Images

## Please follow the link to download the

Code Bundle and the Coloured Images of the book:

## [https://rebrand.ly/970ecb](https://rebrand.ly/970ecb)

## The code bundle for the book is also hosted on GitHub at

[**https://github.com/bpbpublications/RAG-with-Python-Cookbook**](https://github.com/bpbpublications/RAG-with-Python-Cookbook). In case there’s an update to the code, it will be updated on the existing GitHub repository.

We have code bundles from our rich catalogue of books and videos available at [**https://github.com/bpbpublications**](https://github.com/bpbpublications). Check them out!

## Errata

We take immense pride in our work at BPB Publications and follow best practices to ensure the accuracy of our content to provide with an indulging reading experience to our subscribers. Our readers are our mirrors, and we use their inputs to reflect and improve upon human errors, if any, that may have occurred during the publishing processes involved. To let us maintain the quality and help us reach out to any readers who might be having difficulties due to any unforeseen errors, please write to us at : [**errata@bpbonline.com**](mailto:errata@bpbonline.com)

Your support, suggestions and feedbacks are highly appreciated by the BPB Publications’ Family.

At [**www.bpbonline.com**](https://www.bpbonline.com/), you can also read a collection of free technical articles, sign up for a range of free newsletters, and receive exclusive

discounts and offers on BPB books and eBooks. You can check our social media handles below:

![](images/page_14_image_1.jpg)

![](images/page_14_image_2.jpg)

![](images/page_14_image_3.jpg)

![](images/page_14_image_4.jpg)

Instagram Facebook Linkedin YouTube Get in touch with us at: [**business@bpbonline.com**](mailto:business@bpbonline.com) for more details.

## Piracy

If you come across any illegal copies of our works in any form on the internet, we would be grateful if you would provide us with the location address or website name. Please contact us at [**business@bpbonline.com**](mailto:business@bpbonline.com) with a link to the material.

## If you are interested in becoming an author

If there is a topic that you have expertise in, and you are interested in either writing or contributing to a book, please visit [**www.bpbonline.com**](https://www.bpbonline.com/). We have worked with thousands of developers and tech professionals, just like you, to help them share their insights with the global tech community. You can make a general application, apply for a specific hot topic that we are recruiting an author for, or submit your own idea.

## Reviews

Please leave a review. Once you have read and used this book, why not leave a review on the site that you purchased it from? Potential readers can then see and use your unbiased opinion to make purchase decisions. We at BPB can understand what you think about our products, and our authors can see your feedback on their book. Thank you!

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_15_image_2.jpg)

## Table of Contents

## 1. Foundation of Retrieval-augmented Generation

Introduction Structure Objectives Software requirements Load document

Recipe 1

Split document

Recipe 2 Recipe 3 Recipe 4 Recipe 5

Embeddings

Recipe 6 Recipe 7

Store

Recipe 8 Recipe 9

Retrieval

Recipe 10 Recipe 11 Recipe 12 Recipe 13

Generation

## Recipe 14

Conclusion

## 2. Document Loaders for RAG Pipelines

Introduction Structure Objectives Core components Supported document types Software requirements Document loading from common source types

Recipe 15

Recipe 16

Recipe 17

Recipe 18

Recipe 19

Recipe 20 Metadata extraction and management

Recipe 21 Preprocessing and text normalization Recipe 22

Recipe 23 Bulk loading with directory-based ingestion Recipe 24 Recipe 25 Custom document loader Recipe 26 Conclusion

## 3. Document Splitting Techniques

## Objectives Software requirements N-gram text splitter

## Recipe 27

Topic-based document splitting

Recipe 28

Regex-based splitting

Recipe 29

Splitting Markdown text

Recipe 30 Grouping and splitting documents by metadata Recipe 31 Time-based splitting

## Recipe 32

HTML tag-based splitting

Recipe 33

Table-based splitting

Recipe 34

Page-based splitting

## Recipe 35

Custom separator splitting

Recipe 36

Recipe 37

Recipe 38

Recipe 39

Recipe 40

Conclusion

## 4. Embedding Strategies for Vector Retrieval

## Introduction Structure Objectives Software requirements Convert text to embeddings

Recipe 41 Embed a list of documents into vectors Recipe 42 Embeddings using FAISS

Recipe 43 Embedding models for offline use

Recipe 44 Customize the embedding function in LangChain

Recipe 45 Batch embedding of large documents efficiently

Recipe 46 Embed only once and store persistently

Recipe 47 Embedding and metadata for better filtering Recipe 48 Embed only summaries

Recipe 49 Noise-resistant embeddings with pre-normalization Recipe 50 Embedding chunk graphs Recipe 51

## Conclusion

## 5. Vector Stores for Semantic Retrieval

## Objectives Software requirements FAISS vector store

## Recipe 52

Load and query a persistent vector store

Recipe 53 Hybrid search with metadata filtering Recipe 54 Batch embedding

## Recipe 55

ChromaDB as vector store

Recipe 56 Combine the vector store with document splitters

Recipe 57 Semantic search with auto-summarized chunks

Recipe 58 Async indexing for faster vector store creation

Recipe 59 Evaluate vector store retrieval performance

Recipe 60 Multi-vector retrieval using dense and sparse Recipe 61

## Conclusion

## 6. Efficient Retrieval from Vector Store

Introduction Structure Objectives

## Software requirements

Approximate nearest neighbor indexing

Recipe 62 Apply chunk size optimization Recipe 63 Cache frequent queries

Recipe 64 Re-ranking with cross-encoders

Recipe 65 Distributed indexing for scale

Recipe 66 Evaluate and tune retrieval parameters

Recipe 67 Dimensionality reduction for compact storage Recipe 68 Partitioning by topic

## Recipe 69

Adaptive chunking for different content types

Recipe 70 Cold vs. hot storage separation Recipe 71

## Conclusion

## 7. Response Generation with LLM in RAG Systems

## Introduction Structure Objectives Software requirements Direct answer response generation

Recipe 72

Structured response generation

## Chain-of-thought guided response generation

Recipe 74

Cited response generation

## Recipe 75

Hybrid response generation with multi-vector and multi-prompt

Recipe 76 Critical verification response generation

Recipe 77 Confidence scored response generation Recipe 78 Query decomposition response Recipe 79 Context-enriched response generation

Recipe 80 Progressive disclosure response generation Recipe 81

## Conclusion

## 8. Prompt Engineering for RAG Systems

## Introduction Structure Objectives Software requirements Context-grounded prompting

Recipe 82

Chain-of-thought prompting

## Recipe 83

Query reformulation prompting

Multi-prompt ensemble

Recipe 85 Confidence-aware prompting

Recipe 86 Cited response prompting

Recipe 87 Structured output prompting

Recipe 88 Summarization prompting

Recipe 89 Evidence highlighting prompting Recipe 90

## Conclusion

## 9. Effective Search for RAG Systems

## Introduction Structure Objectives Software requirements Dense retrieval

Recipe 91 BM25 keyword search Recipe 92 Hybrid search

## Recipe 93

Hybrid search with expansion

Recipe 94

Semantic filtering

Recipe 95

Hierarchical retrieval

## Chunking strategy

Recipe 97

Batch retrieval

Recipe 98

Metadata-aware retrieval

Recipe 99

Time-aware retrieval

Recipe 100

## Conclusion

## 10. Implementing RAG with Chains

## Introduction Structure Objectives Software requirements

Knowledge retrieval question and answer chain

Recipe 101

Conversational RAG chain

Recipe 102

Summarization chain

Recipe 103

Cited answer chain

## Recipe 104

Stuff documents chain

Recipe 105

Tool-augmented RAG chain

Recipe 106

Source aware chain

Hybrid chain with dense and sparse

Recipe 108 Metadata filtered self-query chain Recipe 109 Re-rank chain Recipe 110 Step back chain Recipe 111

## Conclusion

## 11. Agentic RAG with Dynamic Retrieval

## Introduction Structure Objectives Software requirements Self-querying agent

Recipe 112 Task oriented tool-augmented agent

Recipe 113 Context-aware conversational agent

Recipe 114 Dynamic re-ranking agent

Recipe 115 Adaptive summarization agent

Recipe 116 Chain-of-thought retrieval agent

Recipe 117 Hybrid retrieval agent Recipe 118

Time-aware retrieval agent Recipe 119

Streaming retrieval agent Recipe 120

Query expansion agent Recipe 121

Conclusion

**Index**

## CHAPTER 1

**Foundation of Retrieval-augmented Generation**

## Introduction

This chapter introduces the core principles of **retrieval-augmented generation** (**RAG**), which enhances **large language models** (**LLMs**) capability by providing them with access to external knowledge sources. The chapter covers the essential components of RAG, which are document loading, splitting, embedding, retrieval, and generation.

Through practical explanations and hands-on recipes, you will build a foundational understanding of how to implement a simple RAG pipeline using modern Python tools such as LangChain and vector stores like FAISS or Chroma. This chapter sets the foundation for a detailed explanation of RAG components and their complex implementation.

## Structure

## In this chapter, we will cover the following topics: Software requirements Load document Split document

Embeddings
Store
Retrieval
Generation

## Objectives

By the end of this chapter, the readers will have a solid understanding of the core concepts behind RAG and will be able to apply them in practice by writing programs that implement these ideas. The chapter begins by exploring the key components of RAG pipelines, including embedding models, vector stores, document chunking, query formulation, and contextual grounding in generation. Each component plays a vital role in ensuring that the pipeline effectively retrieves and utilizes relevant information.

Readers will also gain a deeper understanding of the central concept of RAG, how it bridges the gap between traditional language models and external knowledge sources by combining retrieval systems with generative AI. This fusion allows AI models to produce outputs that are both contextually relevant and knowledge rich.

The chapter will highlight the differences between retrieval and generation. It explains how the retrieval component identifies and fetches relevant contextual information from a document store or vector database, while the generative model leverages that information to produce accurate, informed responses.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

## Python: Python 3.13.3 version or higher

**LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run Python script, **.py** file mentioned in the recipes in your development environment.

## Figure 1.1 illustrates the RAG process load document:

![](images/page_29_image_4.jpg)

Figure 1.1: RAG process load document

## Load document

The first step in any RAG pipeline is to set up a knowledge source for the system. In this section, you will learn how to load external documents such as PDF, Word, and text files into a format suitable for retrieval and augmentation. You will be able to understand the following key concepts of RAG:

Different document loaders are available in frameworks like LangChain.
How to extract clean, structured content from unstructured files.
Use of common formats like PDF, DOCX, and TXT files.

**Recipe 1** This recipe explains how to load PDF, text, and DOCX using LangChain document loaders:

1. Load the PDF file and store it in the **all\_docs\_list**, where the **all\_docs\_list** is a list of **Document** objects. **PyPDFLoader** is used to load PDF files.

2. Extend **all\_docs\_list** with the loaded PDF documents. This will add the PDF content of the file as a **Document** object to the **all\_docs\_list** list. Load the TXT file and store it in the **all\_docs\_list** list. **TextLoader** is used to load text files. Extend **all\_docs\_list** with the loaded text documents. This will add the text content of the file as a **Document** object to the **all\_docs\_list** list.

3. Load the DOCX file and store it in the **all\_docs\_list** list. **UnstructuredWordDocumentLoader** is used to load DOCX files. Extend **all\_docs\_list** with the loaded DOCX documents. This will add the DOCX content of the file as a **Document** object to the **all\_docs\_list** list.

4. Print the total number of documents loaded and the content of the loaded documents.

5. Install required packages: **pip install langchain pypdf python-docx unstructured load\_document.py**

## Refer to the following code:

\# This code is part of the LangChain framework and is used to load # documents from various formats. # It demonstrates how to load PDF, TXT, and DOCX files into a # list of document objects. from langchain\_core.documents import Document

from langchain\_community.document\_loaders import PyPDFLoader, TextLoader, UnstructuredWordDocumentLoader # Initialize list to store all documents which will be loaded from # different formats all\_docs\_list = [] # 1. Load PDF file and store it in all\_docs\_list where all\_docs\_list # is a list of document objects # PyPDFLoader is used to load PDF files pdf\_loader = PyPDFLoader("RAG.pdf") # pdf\_doc is of type list of document where each document has # page\_content and metadata attributes # If the PDF has multiple pages, it will return a list of document # objects, where each document corresponds to a page in the PDF. pdf\_doc = pdf\_loader.load() # Extend the all\_docs\_list with the loaded PDF documents # This will add the PDF content of the file as a document object to # the all\_docs\_list all\_docs\_list.extend(pdf\_doc) # 2. Load TXT file and store it in all\_docs # TextLoader is used to load text files txt\_loader = TextLoader("RAG.txt") # TextLoader reads the text file and splits it into paragraphs # Each paragraph will be treated as a separate document object. # txt\_doc is of type list of document where each document has # page\_content and metadata attributes # If the text file has multiple paragraphs, it will return a list of # document objects, where each document corresponds to a paragraph # in the text file. txt\_doc = txt\_loader.load() # Extend all\_docs\_list with the loaded text documents # This will add the text content of the file as a document object

\# to all\_docs\_list all\_docs\_list.extend(txt\_doc) # 3. Load DOCX file and store it in all\_docs # UnstructuredWordDocumentLoader is used to load DOCX files # It is useful for loading word documents that may contain complex # formatting. docx\_loader = UnstructuredWordDocumentLoader("RAG.docx") # docx\_doc is of type list of document where each document has page # content and metadata attributes # If the DOCX file has multiple sections, it will return a list of # document objects docx\_doc = docx\_loader.load() # Extend the all\_docs\_list with the loaded DOCX documents # This will add the DOCX content of the file as a document object # to the all\_docs\_list all\_docs\_list.extend(docx\_doc) # Print the total number of documents loaded print(f"\nTotal documents loaded: {len(all\_docs\_list)}\n") # Print the content of the loaded three types of documents # This will print the first 275 characters of each document's # content for i, doc in enumerate(all\_docs\_list[:]):

print(f"--- Document {i+1} ---")

print(doc.page\_content[:275])

print("\n") Output: **Total documents loaded: 3 --- Document 1 --- Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large**

**language models (LLMs) with a retrieval system to enhance the factual accuracy,**

**contextual relevance, and quality of generated response against the query raised by user to a RAG sys**

**--- Document 2 --- Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system**

**--- Document 3 --- Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system**

## Split document

Once documents are loaded as explained in the previous section, the next critical step in the RAG pipeline is to split them into manageable chunks. To get the context-based, efficient output from LLMs, it is important to give them relevant, concise, and focused input. Splitting technique ensures that each piece of content stays within the context. Different splitting techniques are used in the following recipes to explain how splitting techniques can be used in the RAG pipeline.

**Recipe 2** This recipe explains the way to split documents into chunks using the **RecursiveCharactertextSplitter**: 1. Load the DOCX document. The loader reads the DOCX file and returns a list of **Document** objects. Each **Document** object contains the text content and metadata of a page or section.

2. Define in characters, the chunk size, chunk overlap, and separators to be used for splitting, and then split the document into smaller chunks.

3. Display the number of chunks created with its character count. For each chunk, show the first 300 characters.

4. Install required packages: **pip install langchain unstructured python-docx split\_document.py**

## Refer to the following code: # Load and split a DOCX document into smaller chunks # This example uses the UnstructuredWordDocumentLoader to load a

DOC # file and the RecursiveCharacterTextSplitter to split it into # manageable chunks from langchain\_community.document\_loaders import UnstructuredWordDocumentLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter # 1. Load the DOCX document docx\_loader = UnstructuredWordDocumentLoader("RAG.docx") # The loader reads the DOCX file and returns a list of document # objects. # Each document object contains the text content and metadata of a # page or section. documents = docx\_loader.load() # 2. Display basic stats about the loaded document splitter = RecursiveCharacterTextSplitter(chunk\_size = 300,# max characters (≈ 120150 tokens) per chunk chunk\_overlap = 50, # characters of overlap to preserve context separators = ["\n\n", "\n", ".", " ", ""], # split on these char)

## # 3. Split the document into smaller chunks chunks = splitter.split\_documents(documents) # 4. Display the number of chunks created and preview print(f"\nTotal chunks created: {len(chunks)}\n") for i, chunk in enumerate(chunks): #iterate through each chunk # Print the chunk number and its character count print(f"--- Chunk {i+1} ({len(chunk.page\_content)} chars) ---") print(chunk.page\_content.strip()[:300])# preview first 300 chars

print() Output: **Total chunks created: 4**

**--- Chunk 1 (276 chars) ---**

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**--- Chunk 2 (282 chars) ---**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**--- Chunk 3 (166 chars) ---**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data**

**Recipe 3** This recipe uses token-based splitting to optimize the LLM context:

1. Initialize the **TokenTextSplitter**. This will split the text into chunks based on token count.

2. Split the text into chunks. The **split\_text** method will return a list of text chunks.

3. Display the number of chunks created and preview the chunks. Print the total number of chunks and the content of each chunk.

4. Install required packages: **pip install langchain tiktoken token\_doc\_splitting.py**

## Refer to the following code:

\# This script demonstrates how to split a long text into smaller chunks # using TokenTextSplitter from Langchain from langchain\_text\_splitters import TokenTextSplitter # Example text to be split

## text = """

Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.

## """ # 1. Initialize the TokenTextSplitter # This will split the text into chunks based on token count splitter = TokenTextSplitter(chunk\_size=30, # max tokens per chunk

chunk\_overlap=10 # token overlap between chunks) # 2. Split the text into chunks # The split\_text method will return a list of text chunks chunks = splitter.split\_text(text) # 3. Display the number of chunks created and preview the chunks # This will print the total number of chunks and the content of each

## # chunk print(f"Total Chunks: {len(chunks)}\n") for i, chunk in enumerate(chunks): print(f"--- Chunk {i+1} ---") print(chunk)

## print() Output:

**Total Chunks: 3 --- Chunk 1 ---Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system --- Chunk 2 --- language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query --- Chunk 3 ---, and quality of generated response against the query raised by user to a RAG system.**

**Recipe 4** This recipe demonstrates how to split a document into smaller chunks using LangChain's text splitter:

1. Make a **.txt** file and put it in a local directory. Load the document using **TextLoader**. This will load the text file into a list of **Document** objects.

2. Initialize the text splitter. This will split the text into chunks based on specified parameters.

3. Split the documents into chunks. These chunks are smaller text segments for better processing and retrieval.

4. Install required packages: **pip install langchain text\_splitter.py**

## Refer to the following code:

\# It demonstrates how to split a document into smaller chunks using # LangChain's text splitter. from langchain\_text\_splitters import CharacterTextSplitter from langchain\_community.document\_loaders import TextLoader # 1. Load the document # Replace 'RAG.txt' with your actual text file path. # Ensure the file exists in the specified path. loader = TextLoader("RAG.txt") documents = loader.load() # 2. Initialize the text splitter # This will split the text into chunks based on specified parameters text\_splitter = CharacterTextSplitter(

separator="\n", # Splits at newline characters chunk\_size=300, # Max characters per chunk chunk\_overlap=50, # Overlap to preserve context length\_function=len # Optional, default is len()) # 3. Split the documents into chunks # This will create smaller text segments for better processing and # retrieval split\_docs = text\_splitter.split\_documents(documents) # 4. Output the results # This will print each chunk to the console. for i, doc in enumerate(split\_docs):

![](images/page_38_equation_4.jpg)

5. Output the results. This will print each chunk on the console. Output: **== Chunk 1 == Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. == Chunk 2 == Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources. == Chunk 3 == Traditional generative models laid the foundation for todayâ€™s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

**Recipe 5** This recipe demonstrates how to use **NLTKTextSplitter** from LangChain to split a text document based on natural language sentence boundaries using NLTK’s tokenizer:

1. Load the document. Ensure the file exists in the specified path.

2. Initialize the **NLTKTextSplitter**. This will split the text into chunks based on specified parameters.

3. Split the documents into chunks. This will create smaller text segments for better processing and retrieval.

4. Install required packages:

**pip install langchain nltk**

**nltktext\_splitter.py**

## Refer to the following code:

\# This code demonstrates how to split a text document into smaller # chunks using LangChain's NLTKTextSplitter. # It uses the NLTK library for tokenization and is suitable for # processing large text files

## import nltk from langchain\_text\_splitters import NLTKTextSplitter from langchain\_community.document\_loaders import TextLoader # Ensure you have the NLTK tokenizer downloaded nltk.download("punkt") # Step 1: Load the document

\# Replace 'RAG.txt' with your actual text file path. # Ensure the file exists in the specified path. loader = TextLoader("RAG.txt") # Replace with your actual text file documents = loader.load() # Step 2: Initialize the NLTKTextSplitter # This will split the text into chunks based on specified parameters text\_splitter = NLTKTextSplitter(

chunk\_size=300, # Max characters per chunk chunk\_overlap=50 # Overlap between chunks

## ) # Step 3: Split the documents into chunks # This will create smaller text segments for better processing and

\# retrieval. split\_docs = text\_splitter.split\_documents(documents) # Step 4: Output the results # This will print each chunk to the console. for i, chunk in enumerate(split\_docs):

![](images/page_41_equation_0.jpg)

5. Output the results. This will print each chunk on the console. Output: **=== Chunk 1 === Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. === Chunk 2 === Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources. === Chunk 3 === Traditional generative models laid the foundation for todayâ€™s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. === Chunk 4 === However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

## Embeddings

After splitting the document into chunks, the next step is to transform those chunks into numerical representations. The process of converting text into high-dimensional vectors that capture their semantic meaning is known as embeddings.

**Recipe 6** This recipe shows how to write code to generate embeddings for a list of text inputs using the **HuggingFaceEmbeddings** model from LangChain:

1. Load the embedding model.

2. Prepare your text input. You can replace these sample texts with your own texts or data if needed.

3. Generate embeddings. This will convert the list of texts into their corresponding vector embeddings.

4. Install required packages: **pip install langchain sentence-transformers create\_embeddings.py**

## Refer to the following code:

\# This code generates embeddings for a list of text inputs using the # HuggingFaceEmbeddings model from LangChain. from langchain\_huggingface import HuggingFaceEmbeddings # 1. Load the embedding model (any from sentence-transformers) # You can choose a different model if needed, but this one is efficient # for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="sentence-transformers/all-MiniLM-L6-v2") # 2. Your text input # Replace these with your own texts or data if needed. texts = ["Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system.",

"Traditional generative models rely solely on internal parameters f or producing responses.",

] # 3. Generate embeddings

\# This will convert the list of texts into their corresponding vector # embeddings.

embeddings = embedding\_model.embed\_documents(texts) # 4. Output the embeddings

\# Print the number of embeddings and their dimensions for verification.

print(f"Generated {len(embeddings)} embeddings.")

print(f"Each vector has {len(embeddings[0])} dimensions.\n") # Display the first 5 dimensions of each embedding

for i, vector in enumerate(embeddings):

print(f"--- Embedding {i+1} (first 5 dims) ---") print(vector[:5]) # Show only first 5 dimensions for brevity print()

5. Output the embeddings. Print the number of embeddings and their dimensions for verification.

6. Display the first 5 dimensions of each embedding. Output:

**Generated 3 embeddings.**

**Each vector has 384 dimensions. --- Embedding 1 (first 5 dims) --- [-0.08739510923624039, -0.012390639632940292, -0.05413474142551422]**

**--- Embedding 2 (first 5 dims) --- [-0.040841661393642426, 0.07830005139112473, -0.00704152463003993]**

**-0.03305370360612869, 0.02596159651875496,**

**-0.03903619945049286, 0.06659548729658127,** **--- Embedding 3 (first 5 dims) ---**

**[-0.11565263569355011,**

**-0.013607499189674854,**

**-0.03747229650616646,**

**0.03100057691335678,**

**0.022551823407411575]**

**Recipe 7** This recipe shows how to write code to create a FAISS index from text embeddings using LangChain's **HuggingFaceEmbeddings**. It allows for efficient similarity searches on the indexed texts:

1. Sample texts to embed. Load the embedding model. You can choose a different model if needed, but sentence-transformers are efficient for many tasks.

2. Create a FAISS index from the embeddings. This will convert the list of texts into their corresponding vector embeddings and create an index.

3. Perform a similarity search.

4. Install required packages: **pip install langchain sentence-transformers faiss-cpu index\_embeddings\_using\_faiss.py**

## Refer to the following code:

\# This code creates a FAISS index from text embeddings using LangChain's # HuggingFaceEmbeddings. # It allows for efficient similarity search on the indexed texts. # Ensure you have the required libraries installed: from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS # 1. Sample texts to embed texts = [

"Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy.", "Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-specific knowledge.",

"Traditional generative models are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability."

## ] # 2. Load the embedding model

\# You can choose a different model if needed, but this one is efficient # for many tasks. # This model is from the sentence-transformers library, which is # commonly used for generating text embeddings embedding\_model = HuggingFaceEmbeddings(model\_name="sentence-transformers/all-MiniLM-L6-v2") # 3. Create a FAISS index from the embeddings # This will convert the list of texts into their corresponding vector # embeddings and create an index. vector\_store = FAISS.from\_texts(texts, embedding=embedding\_model) # 4. Perform a similarity search query = "benefit of using RAG?" results = vector\_store.similarity\_search(query, k=3) # top 3 matches # 5. Output the results # Print the query and the top results from the FAISS index. print(f”\n Query: {query}\n”) for i, doc in enumerate(results):

print(f"Result {i+1}: {doc.page\_content}") 5. Output the results. Print the query and the top results from the FAISS index.

## Output:

**Query: benefit of using RAG?**

**Result 1: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy.**

**Result 2: RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Result 3: Traditional generative models are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

## Store

Once your document chunks have been embedded into vectors, the next step in the process is to store them as a vector store. This is a critical process for retrieval in RAG, where you organize and manage vectorized data for fast, similarity-based access.

The following recipes show how vector stores enable fast semantic search over embeddings.

**Recipe 8** This recipe shows how to write code to create a Chroma vector store from text embeddings using LangChain's **HuggingFaceEmbeddings**. It also allows for efficient similarity search on the indexed texts:

1. Sample texts to embed. Replace these with your own texts if needed.

2. Load the embedding model. You can choose a different model if needed, but this one is efficient for many tasks.

3. Create a Chroma vector store from the embeddings. This will convert the list of texts into their corresponding vector embeddings and create an index.

4. Persist the vector store. This saves the vector store to disk.

5. Perform a similarity search. This will find the top-k most similar texts to the query based on their embeddings.

6. Install required packages: **pip install langchain chromadb sentence-transformers chroma\_vector\_store.py** Refer to the following code:

\# This code creates a Chroma vector store from text embeddings using # LangChain's HuggingFaceEmbeddings. # It allows for efficient similarity search on the indexed texts. from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_chroma import Chroma # 1. Sample texts to embed # Replace these with your own texts if needed. texts = [

"Chroma is a popular vector database used to store embeddings (vectors).",

"We are using sentence transformers for generating

embeddings.", "RAG is a polpular framework to make Agentic AI

applications.", "LangChain is a framework for builing applications using LLM.",] # 2. Load the embedding model # You can choose a different model if needed, but this one is efficient # for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="sentence-transformers/all-MiniLM-L6-v2") # 3. Create a Chroma vector store from the embeddings # This will convert the list of texts into their corresponding vector # embeddings and create an index. vector\_store = Chroma.from\_texts(texts, embedding=embedding\_model, persist\_directory="chroma\_vector\_store")

\# 4. Persist the vector store vector\_store.add\_texts(texts) # 5. Perform a similarity search # This will find the top-k most similar texts to the query based on # their embeddings. query = "Which database is used to store embeddings?" results = vector\_store.similarity\_search(query, k=1) # 6. Output the results # Print the query and the top results from the Chroma vector store print(f”\n Query: {query}\n”) for i, doc in enumerate(results):

print(f"Result {i+1}: {doc.page\_content}") 7. Output the results. Print the query and the top results from the Chroma vector store.

## Output:

**Query: Which database is used to store embeddings?**

**Result 1: Chroma is a popular vector database used to store embeddings (vectors).**

**Recipe 9** This recipe shows how to create a FAISS vector store using LangChain and Hugging Face embeddings:

1. Load the document. Replace **'RAG.txt'** with your actual text file path.

2. Split the documents into smaller chunks. This is important for efficient processing and retrieval.

3. Create embeddings for the document chunks using Hugging Face embeddings for semantic understanding.

4. Create a FAISS vector store from the document chunks and embeddings. This allows for efficient similarity search.

5. Perform a similarity search. This will find the most relevant chunks based on a query.

6. Install required packages: **pip install langchain faiss-cpu store\_faiss\_langchain.py**

## Refer to the following code:

\# This code demonstrates how to create a FAISS vector store using # LangChain and HuggingFace embeddings. # It loads a text document, splits it into chunks, creates # embeddings, and stores them from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import CharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS # 1. Load the document # Replace 'RAG.txt' with your actual text file path. loader = TextLoader("RAG.txt") # Replace with your file documents = loader.load() # 2. Split the documents into smaller chunks # This is important for efficient processing and retrieval. splitter = CharacterTextSplitter(chunk\_size=300, chunk\_overlap=50) docs = splitter.split\_documents(documents) # 3. Create embeddings for the document chunks # Using HuggingFace embeddings for semantic understanding. embeddings = HuggingFaceEmbeddings() # 4. Create a FAISS vector store from the document chunks and # embeddings # This allows for efficient similarity search. faiss\_index = FAISS.from\_documents(docs, embeddings) # 5. Perform a similarity search # This will find the most relevant chunks based on a query. query = "What is RAG?"

## results = faiss\_index.similarity\_search(query, k=3) # 6. Output the results # This will print the top matching chunks to the console. print("\n Top Matches:") for i, doc in enumerate(results, 1): print(f"\nResult {i}:")

## print(doc.page\_content)

7. Output the results. This will print the top matching chunks to the console.

## Output:

## Top Matches: Result 1:

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large languagRetrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, ande models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**quality of generated response against the query raised by user to a RAG system.**

## Result 2:

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Result 3: Traditional generative models laid the foundation for today LLMs. They helped us understand how to model processes** **represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

## Retrieval

Retrieval is the process of fetching the most semantically relevant document chunks in response to a user query. This section focuses on how vector similarity search enables this, using embeddings stored in a vector database.

**Recipe 10** This recipe shows how to write code to retrieve text chunks from a Chroma vector store using LangChain's Hugging Face:

1. Load the embedding model.

2. Initialize the Chroma vector store. Ensure the persist directory matches where you saved your vector store.

3. Define your query. This is the question you want to answer using the retrieved context.

4. Perform a similarity search. This will find the most relevant text chunks for the given query.

5. Install required packages: **pip install langchain chromadb sentence-transformers retrieve\_from\_vector\_store.py** Refer to the following code: # Retrieve from Chroma Vector Store # This code retrieves text chunks from a Chroma vector store using # LangChain's HuggingFace from langchain.vectorstores import Chroma from langchain.embeddings import HuggingFaceEmbeddings # 1. Load the embedding model # You can choose a different model if needed, but this one is

## # efficient for many tasks.

embedding\_model = HuggingFaceEmbeddings(model\_name="sentenc e-transformers/all-MiniLM-L6-v2") # 2. Initialize the Chroma vector store # Ensure the persist\_directory matches where you saved your # vector store vector\_store = Chroma(

persist\_directory="chroma\_vector\_store",

embedding\_function=embedding\_model

## ) # 3. Define your query

\# This is the question you want to answer using the retrieved # context query = "What is RAG?" # 4. Perform a similarity search # This will find the most relevant text chunks for the given query. results = vector\_store.similarity\_search(query, k=1) # 5. Output the results # This will print the content of the retrieved documents. print(f"\nQuery: {query}\n") for i, doc in enumerate(results):

print(f"Result {i+1}: {doc.page\_content}\n") 6. Output the results. This will print the content of the retrieved documents.

## Output:

**Query: What is RAG?**

**Result 1: RAG is a popular framework to make Agentic AI applications.**

**Recipe 11**

This recipe demonstrates how to perform a similarity search with scores using LangChain and FAISS:

1. Load the document. Replace **'RAG.txt'** with your actual text file path. Ensure the file exists in the specified path.

2. Split the documents into smaller chunks. This is important for efficient processing and retrieval.

3. Create embeddings for the document chunks. Using Hugging Face embeddings for semantic understanding.

4. Create a FAISS vector store from the document chunks and embeddings. This allows for efficient similarity search.

5. Perform a similarity search with scores. This will find the most relevant chunks based on a query and return their similarity scores.

6. Install required packages: **pip install langchain faiss-cpu sentence-transformers retrieve\_similarity\_search\_with\_score.py**

## Refer to the following code:

\# This code demonstrates how to perform a similarity search with scores # using LangChain and FAISS. # It loads a text document, splits it into chunks, creates embeddings, # and performs a similarity from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import CharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS # 1. Load the document # Replace 'RAG.txt' with your actual text file path. # Ensure the file exists in the specified path. loader = TextLoader("RAG.txt") # Replace with your file path documents = loader.load() # 2. Split the documents into smaller chunks # This is important for efficient processing and retrieval. splitter = CharacterTextSplitter(chunk\_size=300, chunk\_overlap=50) docs = splitter.split\_documents(documents) # 3. Create embeddings for the document chunks

\# Using HuggingFace embeddings for semantic understanding. embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2" # Lightweight, good-quality model) # 4. Create a FAISS vector store from the document chunks and embeddings # This allows for efficient similarity search. faiss\_index = FAISS.from\_documents(docs, embedding\_model) # 5. Perform a similarity search with scores # This will find the most relevant chunks based on a query and return # their similarity scores. query = "What is RAG?" results\_with\_score = faiss\_index.similarity\_search\_with\_score(query, k=3) # 6. Output the results with scores # This will print the top matching chunks and their similarity scores to # the console.

## print("\nTop Matches with Similarity Scores:") for i, (doc, score) in enumerate(results\_with\_score, 1): print(f"\nResult {i}:") print(f"Score: {score:.4f}") print("Content:")

## print(doc.page\_content)

7. Output the results with scores. This will print the top matching chunks

## and their similarity scores to the console. Output:

**Top Matches with Similarity Scores:**

## Result 1: Score: 0.9408

**Content: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a** **retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Result 2:**

**Score: 1.3505**

**Content: Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources. Result 3: Score: 2.0506**

**Content: Traditional generative models laid the foundation for todayâ€™s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

**Recipe 12** This recipe shows how to write code to retrieve relevant text chunks from a Chroma vector store and uses them to answer a query using LLM. It combines retrieval and generation capabilities to provide context-aware answers: 1. Download llama3.2:3b from [**https://ollama.com/**](https://ollama.com/).a. Start llama3.2:3b model of Ollama. b. If you have installed Ollama for llama3.2:3b, go to the command prompt and run the command as mentioned: **ollama run llama3.2:3b**

2. Load the embedding model. You can choose a different model if needed, but this one is efficient for many tasks.

3. Load the persisted Chroma vector store. Ensure the directory matches where you saved your vector store.

4. Define your query. This is the question you want to answer using the retrieved context.

5. Retrieve relevant documents (top 3 chunks). This will find the most relevant text chunks for the given query.

6. Create a prompt template. This template will format the context and question for the LLM.

7. Load the LLM model. You can choose a different model if needed, but this one is efficient for many tasks.

8. Create the RAG chain. This chain combines the prompt and the LLM to generate answers based on the context.

9. Run the chain with the context and query. This will generate an answer based on the context retrieved.

10. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers basic\_rag\_single\_prompt.py**

## Refer to the following code:

\# Retrieve and Answer with RAG using LangChain and Ollama # This code retrieves relevant text chunks from a Chroma vector # store and uses them to answer a query using LLM. # It combines retrieval and generation capabilities to provide # context-aware answers. from langchain\_chroma import Chroma from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.prompts import PromptTemplate from langchain\_ollama import ChatOllama from langchain\_core.output\_parsers import StrOutputParser # 1. Load the embedding model

\# You can choose a different model if needed, but this one is # efficient for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="sentenc e-transformers/all-MiniLM-L6-v2") # 2. Load the persisted Chroma vector store # Ensure the directory matches where you saved your vector store vector\_store = Chroma(

persist\_directory="chroma\_vector\_store",

embedding\_function=embedding\_model

## ) # 3. Define your query

\# This is the question you want to answer using the retrieved # context query = "What is LangChain used for?" # 4. Retrieve relevant documents (top 3 chunks) # This will find the most relevant text chunks for the # given query. # Adjust 'k' to retrieve more or fewer documents as needed. retrieved\_docs = vector\_store.similarity\_search(query, k=3) context = "\n\n".join([doc.page\_content for doc in retrieved\_docs]) # 5. Create a prompt template # This template will format the context and question for the LLM. prompt = PromptTemplate(

input\_variables=["context", "question"],

template=""" You are an expert assistant. Use the context below to answer the question. Context: {context} Question: {question}

## Answer: """) # 6. Load the LLM model

\# You can choose a different model if needed, but this one is # efficient for many tasks. llm = ChatOllama(model="llama3.2:3b", temperature=0.3) # type: ignore # 7. Create Runnable pipeline parser = StrOutputParser() rag\_chain = prompt | llm | parser # 8. Invoke chain answer = rag\_chain.invoke({"context": context, "question": query}) # 9. Print the Query and the answer generated by the LLM based on # the retrieved context.

## print("Query:", query)

## print("Answer:", answer)

11. Print the query and the answer generated by the LLM based on the retrieved context.

## Output:

**Query: What is LangChain used for?**

**Answer: LangChain is a framework for building applications using Large Language Models (LLMs).**

**Recipe 13** This recipe demonstrates how to perform a similarity search with metadata filtering using LangChain and FAISS: It includes steps to load documents, split them while preserving metadata, create embeddings, and perform a filtered similarity search: 1. **Raw data for processing of the program:** This is a list of dictionaries simulating the content to be processed. Each dictionary contains a **'text'** key for the content and a **'metadata'** key for additional information. This simulates a scenario where you have multiple pieces of content with associated metadata.

2. **Split with metadata preserved:** This step splits the documents into smaller chunks while preserving their metadata. This is important for efficient processing and retrieval.

3. **Create embeddings using Hugging Face:** This step converts the text chunks into numerical vector representations using a pre-trained model.

4. **Store in FAISS with metadata:** This step creates a FAISS vector store from the document chunks and their embeddings.

5. **Filtered similarity search (filter by metadata):** This step performs a similarity search on the FAISS index, filtering results based on metadata.

6. **Install required packages: pip install langchain faiss-cpu sentence-transformers retrieve\_metadata\_filtering.py**

## Refer to the following code:

\# This code demonstrates how to perform a similarity search with # metadata filtering using LangChain and FAISS. # It includes steps to load documents, split them while preserving # metadata, create embeddings, and perform a filtered similarity search.

## from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import CharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document # 1. Raw data for processing of the program

\# This is a list of dictionaries simulating the content to be processed. # Each dictionary contains a 'text' key for the content and a 'metadata' # key for additional information. # This simulates a scenario where you have multiple pieces of content

\# with associated metadata. raw\_docs = [

{

"text": "In RAG LangChain supports various vector stores including FAISS and Chroma.",

"metadata": {"source": "content1", "category": "LangChain"}}, {

"text": "In RAG LangChain is used to build RAG applications.", "metadata": {"source": "content2", "category": "LangChain"}}, {

"text": "In RAG FAISS is a library for efficient similarity search.",

"metadata": {"source": "content3", "category": "FAISS"}},] documents = [Document(page\_content=doc["text"], metadata=doc["metadata"]) for doc in raw\_docs] # 2. Split with metadata preserved # This step splits the documents into smaller chunks while preserving # their metadata. # This is important for efficient processing and retrieval. splitter = CharacterTextSplitter(chunk\_size=100, chunk\_overlap=10) split\_docs = splitter.split\_documents(documents) # 3. Create embeddings using Hugging Face # This step converts the text chunks into numerical vector # representations using a pre-trained model.

![](images/page_60_equation_7.jpg)

## # 4. Store in FAISS with metadata

\# This step creates a FAISS vector store from the document chunks and # their embeddings. faiss\_index = FAISS.from\_documents(split\_docs, embeddings) # 5. Filtered similarity search (filter by metadata) # This step performs a similarity search on the FAISS index, filtering # results based on metadata. query = "What is RAG?" results = faiss\_index.similarity\_search(

query=query,

k=5, filter={"category": "LangChain"} # Filtering condition) # 6. Print the results # This will print the content of the retrieved documents along with # their metadata. # This is useful for understanding which documents were retrieved and # their associated metadata. print("\nFiltered Similarity Search Results:") for i, doc in enumerate(results, 1):

print(f"\nResult {i}:") print(f"Source: {doc.metadata.get('source')}") print(f"Category: {doc.metadata.get('category')}") print(f"Content: {doc.page\_content}") 7. **Print the results:** This will print the content of the retrieved documents along with their metadata. This is useful for understanding which documents were retrieved and their associated metadata. Output: **Filtered Similarity Search Results: Result 1: Source: content2**

**Category: LangChain Content: In RAG LangChain is used to build RAG applications. Result 2: Source: content1**

**Category: LangChain Content: In RAG LangChain supports various vector stores including FAISS and Chroma.**

## Generation

After retrieving relevant information, the final step in RAG is generation, where the language model uses the retrieved information to create a response. This is the place where everything comes together to produce output that is accurate, grounded, and context aware.

**Recipe 14** This recipe demonstrates a simple RAG pipeline using LangChain and Ollama. It retrieves relevant text chunks from a Chroma vector store and uses them to answer a query. The program is an example of creating a minimum RAG pipeline using LangChain in Python and performing the following activities:

## Loading a PDF file Splitting it into chunks Creating embeddings Storing in a vector DB (Chroma) Retrieving relevant chunks Generating answer using Ollama (llama3.2:3b) Follow this sequence of steps: 1. Start llama3.2:3b model in Ollama.

a. If you have installed Ollama for llama3.2:3b, go to the command prompt and run the command as mentioned:

**ollama run llama3.2:3b**

2. Load the PDF document. Ensure you have a PDF file named **RAG.pdf** in the current directory.

3. Split the document into manageable chunks. This helps in creating smaller text segments for better retrieval and processing.

4. Load the embedding model. You can choose a different model if needed, but this one is efficient for many tasks.

5. Create a Chroma vector store from the document chunks. This will convert the list of text chunks into their corresponding vector embeddings and create an index.

6. Define your query. This is the question you want to answer using the retrieved context.

7. Create a prompt template. This template will format the context and question for the LLM.

8. Load the LLM model.

9. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers pip install langchain langchain-community chromadb pypdf sentence-transformers simple\_langchain\_rag\_pipeline.py**

## Refer to the following code: # Basic RAG Pipeline with LangChain and Ollama # This code demonstrates a simple Retrieval Augmented Generation

\# (RAG) pipeline using LangChain and Ollama. # It retrieves relevant text chunks from a Chroma vector store # and uses them to answer a query from langchain\_community.document\_loaders import PyPDFLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_chroma import Chroma

## from langchain\_core.prompts import PromptTemplate from langchain\_ollama import ChatOllama # 1. Load the PDF document

\# Ensure you have a PDF file named "RAG.pdf" in the current # directory. loader = PyPDFLoader("RAG.pdf") pages = loader.load() # 2. Split the document into manageable chunks # This helps in creating smaller text segments for better # retrieval and processing.

![](images/page_64_equation_2.jpg)

## # 3. Load the embedding model # You can choose a different model if needed, but this one is

\# efficient for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="sentenc e-transformers/all-MiniLM-L6-v2") # 4. Create a Chroma vector store from the document chunks # This will convert the list of text chunks into their corresponding# vector embeddings and create an index vector\_store = Chroma.from\_documents(

documents=chunks,

embedding=embedding\_model,

persist\_directory="chroma\_vector\_store") # 5. Define your query # This is the question you want to answer using the # retrieved context query = "What is the document about?" docs = vector\_store.similarity\_search(query, k=3)

context = "\n\n".join([doc.page\_content for doc in docs]) # 6. Create a prompt template # This template will format the context and question for the LLM. prompt = PromptTemplate(

input\_variables=["context", "question"],

template=""" You are an AI assistant. Use the context below to answer the question accurately. Context: {context} Question: {question} Answer:

## """) # 7. Load the LLM model

llm = ChatOllama(model="llama3.2:3b", temperature=0.3) rag\_chain = prompt | llm answer = rag\_chain.invoke({"context": context, "question": query})

## # 8. Output the results # This will print the query and the answer generated by the # LLM based on the retrieved context print("Question:", query)

## print("Answer:", answer.content)

10. Output the results. This will print the query and the answer generated by the LLM based on the retrieved context.

## Output:

**Question: What is the document about?**

**Answer: The document appears to be about LangChain, a framework for building applications using Large Language Models (LLMs).**

## Conclusion

In this foundational chapter, we explored the essential building blocks of RAG, a powerful architecture that bridges the capabilities of LLMs with real-time, contextual information retrieval. We built an understanding of how RAG enhances standalone generative capability by injecting retrieved knowledge into the generation process, resulting in outputs that are both relevant and grounded.

We learned how documents are chunked, embedded into vectors, stored in vector databases, and retrieved based on user queries. We also highlighted the significance of embedding models, similarity search, and the role of metadata in contextual filtering.

With a clear understanding of RAG concepts, we are now ready to deep dive into the details of each component, starting with the document loader in the next chapter. The chapter will explain in detail the concept and techniques of document loader with recipes to provide hands-on experience.

## CHAPTER 2

# Document Loaders for RAG

## Introduction

## Pipelines

In an RAG pipeline, the journey of knowledge begins with documents. Raw data exists in many forms, such as PDF reports, research papers, spreadsheets, slide decks, websites, or even live APIs, and without a structured way to bring them in, retrieval becomes fragmented and unreliable. Document loaders provide the bridge between these diverse data sources and the uniform representation required for embeddings and semantic search. They not only extract and normalize text but also enrich it with metadata that supports filtering and context-aware retrieval. This chapter explores the role of document loaders in building effective RAG pipelines, highlighting common loader types, their strengths and limitations, and practical strategies for extending them to meet domain-specific needs.

## Structure

## In this chapter, we will cover the following topics: Core components Supported document types

Software requirements
Document loading from common source types
Metadata extraction and management
Preprocessing and text normalization
Bulk loading with directory-based ingestion
Custom document loader

## Objectives

By the end of this chapter, the readers will develop a foundational understanding of document loading in the context of RAG pipelines. They will understand the following concept and will learn to write a program for the same, as it helps to understand the role and importance of document loaders in the RAG architecture. The readers will also learn how to load and convert various document formats (PDF, DOCX, TXT, HTML, JSON, CSV, Excel, Markdown, Web URLs, etc.) into structured text. The chapter also explores how document loaders handle metadata extraction and how they support advanced filtering and retrieval; discovers how to implement and extend custom loaders for domain-specific or uncommon formats and understand best practices for preprocessing, including text cleaning, splitting, and normalization, before embedding. This helps the readers to gain hands-on experience through practical code recipes using LangChain and other tools to build a robust document ingestion layer.

## Core components

The following is an explanation of the core components of the document loader:

**Document**: A document is the fundamental data unit passed through a RAG pipeline. It encapsulates textual content and contextual information and prepares content for embedding, chunking, or retrieval.

**Metadata**: Metadata refers to contextual key-value data associated with a document. It enhances filtering and retrieval and enables traceability.

**Loader interface**: A document loader is a component that implements a standard interface for ingesting external data and converting it into **Document** objects. It reads file or web content, parses into text, and returns **List [Document]** with page content and metadata.

## Supported document types

The following are common document formats used in real-world RAG pipelines and supported by the document loader:

Plain text
Markdown
CSV and Excel
PDF documents
Word documents
HTML and web pages
Images and scanned files
JSON and structured logs

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM **Operation system**: Windows **Python**: Python 3.13.3 version or higher **LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available

in the Git repository of this book. To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment. Figure 2.1 illustrates the document loaders flow:

![](images/page_70_image_1.jpg)

Figure 2.1: Document loaders flow

## Document loading from common source types

Document loading for the following document types is covered in this chapter:

**Plain text**: It is a simple structure that requires minimal parsing and is ideal for logs, transcripts, or notes.

**Markdown files**: Markdown is semi-structured; it has headers and sections. It is popular for technical docs, knowledge bases, and wikis. **CSV and Excel**: Tabular documents require row-by-row or columnwise reading. It is useful for structured records like meeting notes, customer tickets, or financial data.

**PDF documents**: It is widely used but complex to parse due to the varied layout. It requires handling multi-column text, headers, footnotes, etc.

**Word documents (DOCX)**: Rich-text files with paragraphs, tables, and metadata. It is important for contracts, policies, and reports. **HTML and web pages**: Web-based documents contain rich content with a nested structure.

**JSON**: Used when data is stored as structured logs, configurations, or returned from external APIs. The following section explores the associated recipes with implementation.

**Recipe 15** This recipe explains how to load a Markdown file using LangChain's **UnstructuredMarkdownLoader**:

1. Specify the path to your Markdown file. Ensure the file exists in the specified location.

2. Load the Markdown file. The **UnstructuredMarkdownLoader** will parse the Markdown file and convert it into a list of documents.

3. Print the content of the loaded documents that corresponds to a section in the Markdown file.

4. Install required packages: **pip install langchain unstructured markdown load\_markdown\_file.py**

## Refer to the following code: # Load a Markdown file using LangChain's UnstructuredMarkdownLoader from langchain\_community.document\_loaders import UnstructuredMarkdownLoader # 1. Specify the path to your Markdown file # Replace 'sample\_markdown\_file.md' with the actual path to your # Markdown file, if required # Ensure the file exists in the specified location file\_path = "sample\_markdown\_file.md" # 2. Load the Markdown file

\# This will create a loader instance and load the content of the file # The UnstructuredMarkdownLoader will parse the Markdown file and # convert it into a list of documents loader = UnstructuredMarkdownLoader(file\_path) docs = loader.load() # 3. Print the content of the loaded documents # Each document corresponds to a section in the Markdown file for i, doc in enumerate(docs):

print(f”\n--- Document {i+1} ---\n”)

print(doc.page\_content) Input: **sample\_markdown\_file.md** is the input file which is to be used for the program, and the following is the file content: **# Getting Started with Retrieval-Augmented Generation (RAG) RAG combines \*\*retrieval\*\* and \*\*generation\*\* to produce answers grounded in external knowledge. ## Prerequisites Before you begin, make sure you have the following installed:**

**\* Python 3.10 or above \* \`langchain\` \* \`chromadb\` or \`faiss\` Install dependencies: \`\`\`bash pip install langchain chromadb faiss-cpu** Output: **--- Document 1 --- Getting Started with Retrieval-Augmented Generation (RAG) RAG combines retrieval and generation to produce answers grounded in external knowledge. Prerequisites Before you begin, make sure you have the following installed: Python 3.10 or above langchain chromadb or faiss Install dependencies: \`\`\`bash pip install langchain chromadb faiss-cpu**

**Recipe 16** This recipe explains how to write the program to load a CSV file using LangChain's **CSVLoader**:

1. Specify the path to your CSV file. Make sure to replace **sample\_csv\_file.csv** with the actual path to your CSV file.

2. Load the CSV file. This will create a loader instance and load the content of the file.

3. Load the documents from the CSV file. This will parse the CSV and create a list of documents.

4. Print the content of the loaded documents.

5. Install required packages: **pip install langchain pandas load\_csv\_file.py**

## Refer to the following code: # Load a CSV file using LangChain's CSVLoader from langchain.document\_loaders import CSVLoader # 1. Specify the path to your CSV file # Make sure to replace 'sample\_csv\_file.csv' with the actual path to

\# your CSV file file\_path = "sample\_csv\_file.csv" # 2. Load the CSV file # This will create a loader instance and load the content of the file loader = CSVLoader(file\_path) # 3. Load the documents from the CSV file # This will parse the CSV and create a list of documents

## documents = loader.load() # 4. Print the content of the loaded documents # Each document corresponds to a row in the CSV file for i, doc in enumerate(documents): print(f”\n--- Document {i+1} ---”)

## print(doc.page\_content)

## Input:

**sample\_csv\_file.csv** is the input file to be used for the program, and the following is the content of the file:

## 1. Name,Department,Role,Location,Joining Date

## 2. Anil Sharma,Engineering,Software Engineer,Bangalore,10/01/2 022

## 3. Raj Kumar,HR,HR Manager,Mumbai,15/03/2021

## 4. Neha Kohli,Marketing,Content Writer,Delhi,22/05/2023

## 5. Ashok Singh,Finance,Accountant,Pune,01/07/2020

Output: **--- Document 1 --- Name: Anil Sharma Department: Engineering Role: Software Engineer Location: Bangalore Joining Date: 10/01/2022 --- Document 2 --- Name: Raj Kumar Department: HR Role: HR Manager Location: Mumbai Joining Date: 15/03/2021 --- Document 3 --- Name: Neha Kohli Department: Marketing Role: Content Writer Location: Delhi Joining Date: 22/05/2023 --- Document 4 --- Name: Ashok Singh Department: Finance Role: Accountant Location: Pune Joining Date: 01/07/2020**

**Recipe 17** This recipe explains how to write the program to load an Excel file using LangChain's **UnstructuredExcelLoader**:

1. Specify the path to your Excel file.

2. Load the Excel file using **UnstructuredExcelLoader**. This will create a loader instance and load the content of the file.

3. Load the documents from the Excel file using the loader. This will parse the Excel file and create a list of documents.

4. Print the content of the loaded documents. Each document corresponds to a sheet in the Excel file.

5. Install required packages: **pip install langchain unstructured openpyxl msoffcrypto-tool load\_excel\_file.py** Refer to the following code: # Load\_excel\_file.py # Load an Excel file using LangChain's UnstructuredExcelLoader from langchain\_community.document\_loaders import UnstructuredExcelLoader # 1. Specify the path to your Excel file file\_path = "sample\_excel\_file.xlsx" # 2. Load the Excel file # This will create a loader instance and load the content of the file loader = UnstructuredExcelLoader(file\_path) # 3. Load the documents from the Excel file # This will parse the Excel and create a list of documents documents = loader.load() # 4. Print the content of the loaded documents # Each document corresponds to a sheet in the Excel file for i, doc in enumerate(documents): print(f”\n--- Document {i+1} ---”)

print(doc.page\_content)

## Input:

**sample\_excel\_file.xlsx** is the input file which is to be used for the program, and the following is the file content:

## 1. ID Name Department Age

## 2. 1 Jatin Kumar HR 34

## 3. 2 Abhishek Kumar IT 28

## 4. 3 Rajeev Kumar Finance 42

## Output:

**--- Document 1 --- ID Name Department Age 1 Jatin Kumar HR 34 2 Abhishek Kumar IT 28 3 Rajeev Kumar Finance 42**

**Recipe 18** This recipe explains how to write the program to load HTML files using LangChain's **BSHTMLLoader**:

1. Specify the path to your HTML file. You can replace **sample.html** with the actual path to your HTML file. Get a loader instance using **BSHTMLLoader**.

2. Load the HTML file using the loader. This will create a loader instance and load the content of the file.

3. Print the content of the loaded documents. Each document corresponds to a section in the HTML file.

4. Install required packages: **pip install langchain beautifulsoup4 html2text load\_html.py** Refer to the following code: # Load\_html.py # Load a web page using LangChain's BSHTMLLoader # This example assumes you have a local HTML file named 'sample.h tml' from langchain\_community.document\_loaders import BSHTMLLoader # 1. Specify the path to your HTML file # You can replace 'sample.html' with the actual path to your HTML fil e # Get loader instance using BSHTMLLoader loader = BSHTMLLoader("sample.html") # 2. Load the HTML file using the loader # This will create a loader instance and load the content of the file

## docs = loader.load() # 3. Print the content of the loaded documents # Each document corresponds to a section in the HTML file print(f"Loaded {len(docs)} HTML documents")

## print(docs[0].page\_content[:500])

## Input:

**sample.html** is the input file which is to be used for the program, and the following is the file content:

## 1. &lt;!DOCTYPE html&gt;

## 2. &lt;html lang="en"&gt;

## 3. &lt;head&gt;

## 4. &lt;meta charset="UTF-8"&gt;

## 5. &lt;meta name="viewport" content="width=device-width, initialscale=1.0"&gt;

## 6. &lt;title&gt;Sample HTML Page&lt;/title&gt;

## 7. &lt;style&gt;

## 8. body {

**9. font-family: Arial, sans-serif;**

**10. margin: 40px;**

**11. background-color: #f4f4f4;**

**12. }**

## 13. h1 {

**14. color: #333;**

**15. }**

## 16. p {

**17. color: #555;**

**18. }**

## 19. a {

**20. color: #0066cc;**

**21. text-decoration: none;**

**22. }**

## 23. a:hover {

**24. text-decoration: underline;**

**25. }**

## 26. &lt;/style&gt;

## 27. &lt;/head&gt;

## 28. &lt;body&gt;

## 29. &lt;h1&gt;Welcome to My Sample Page&lt;/h1&gt;

## 30. &lt;p&gt;This is a simple HTML page to demonstrate basic structure and

**tags.&lt;/p&gt;**

## 31. &lt;h2&gt;Sections&lt;/h2&gt;

## 32. &lt;ul&gt;

## 33. &lt;li&gt;&lt;a href="#about"&gt;About&lt;/a&gt;&lt;/li&gt;

## 34. &lt;li&gt;&lt;a href="#contact"&gt;Contact&lt;/a&gt;&lt;/li&gt;

## 35. &lt;/ul&gt;

## 36. &lt;h2 id="about"&gt;About&lt;/h2&gt;

**37. &lt;p&gt;This section provides some basic information about the site. &lt;/p&gt;**

## 38. &lt;h2 id="contact"&gt;Contact&lt;/h2&gt;

## 39. &lt;p&gt;You can reach me at &lt;a href="mailto:someone@example.co m"&gt;someone@example.com&lt;/a&gt;.&lt;/p&gt;

## 40. &lt;/body&gt;

## 41. &lt;/html&gt;

Output:

**Loaded 1 HTML documents**

**Sample HTML Page**

**Welcome to My Sample Page**

**This is a simple HTML page to demonstrate basic structure and tags.**

**Sections**

## About Contact About

**This section provides some basic information about the site. Contact You can reach me at someone@example.com.**

**Recipe 19** This recipe will load JSON documents, which can be structured or unstructured, and print their content and metadata:

1. Load JSON documents from a file, modify the file path and **jq\_schema** as needed.

2. Load the documents using the loader. This will return a list of **Document** objects.

3. Print the loaded documents. Each document will have page content and metadata attributes.

4. Install required packages: **pip install langchain jq load\_json.py**

## Refer to the following code:

\# This script will load JSON document, which can be structured or unstructured, # and print their content and metadata. from langchain\_community.document\_loaders import JSONLoader # 1. Load JSON documents from a file # Modify the file path and jq\_schema as needed loader = JSONLoader(

file\_path="sample.json",

jq\_schema=".", # "." means load the whole list of objects text\_content=False # We'll get structured documents instead of raw strings) # 2. Load the documents using the loader # This will return a list of Document objects docs = loader.load() # 3. Print the loaded documents # Each document will have a page content and metadata attributes for i, doc in enumerate(docs):

print(f"Document {i+1}:") print("Content:", doc.page\_content) print("Metadata:", doc.metadata) print("---") Input: **sample.json** is the input file that is to be used for the program, and the following is the file content:

**1. [**

**2. {**

**3. "id": 1,**

**4. "name": "Pankaj Kumar",**

**5. "email": "pankaj@example.com",**

## 6. "interests": ["reading", "hiking", "cooking"]

**7. },**

**8. {**

**9. "id": 2,**

**10. "name": "Pratap Singh",**

**11. "email": "pratap@example.com",**

## 12. "interests": ["gaming", "cycling"]

**13. },**

**14. {**

**15. "id": 3,**

**16. "name": "Neeraj Kumar",**

**17. "email": "neeraj@example.com",**

## 18. "interests": ["photography", "travel", "music"]

## 19. }

## 20. ]

## Output:

## Document 1:

**Content: [{"id": 1, "name": "Pankaj Kumar", "email": "pankaj@example.com", "interests": ["reading", "hiking", "cooking"]}, {"id": 2, "name": "Pratap Singh", "email": "pratap@example.com", "interests": ["gaming", "cycling"]}, {"id": 3, "name": "Neeraj Kumar", "email": "neeraj@example.com", "interests": ["photography", "travel", "music"]}]**

**Recipe 20** This recipe demonstrates how to load a web page using LangChain's **WebBaseLoader**. It fetches the content from a specified URL and prints the first 1000 characters:

1. Get loader instance using **WebBaseLoader**. Specify the URL of the web page you want to load.

2. Load the web page using the loader. This will create a loader instance and load the content of the web page.

3. Print the 1000 characters from the content. Each document corresponds to the content of the web page.

4. Install required packages: **pip install langchain beautifulsoup4 load\_web\_page.py**

## Refer to the following code:

\# This script demonstrates how to load a web page using LangChain's WebBaseLoader # It fetches the content from a specified URL and prints the first 1000 characters of from langchain\_community.document\_loaders import

## WebBaseLoader # 1. Get Loader instance using WebBaseLoader # Specify the URL of the web page you want to load loader = WebBaseLoader("https://example.com/") # 2. Load the web page using the loader # This will create a loader instance and load the content of the

\# web page docs = loader.load() # 3. Print the 1000 characters from the content # Each document corresponds to the content of the web page for i, doc in enumerate(docs):

print(f"--- Document {i+1} ---")

print(doc.page\_content[:1000]) # Print first 1000 characters print(“\nMetadata:”, doc.metadata) Input: [**https://example.com/**](https://example.com/)Output:**--- Document 1 --- Example Domain This domain is for use in illustrative examples in documents. You may use this domain in literature without prior coordination or asking for permission. More information...**

**Metadata: {'source': 'https://example.com/', 'title': 'Example Domain', 'language': 'No language found.'}**

## Metadata extraction and management

It is used for contextual retrieval, such as by author, title, file path, creation date, tags, domain, source URL, etc. Common use cases are effective filtering, source attribution, and content routing in multi-source systems. The following section discusses the recipes for the same with implementation in Python.

**Recipe 21** This recipe demonstrates how to add custom metadata to documents loaded from a text file using LangChain:

1. Load a text file using LangChain's **TextLoader**.

2. Load the documents from the text file using the loader. This will create a loader instance and load the content of the file.

3. Add custom metadata to each document. Custom metadata can be any key-value pair you want to associate with the document. In this example, this includes source, category, author, etc.

4. Print the content and metadata of the loaded documents. Each document will have the custom metadata added.

5. Install required packages: **pip install langchain custom\_metadata\_during\_loading.py** Refer to the following code: # Custom Metadata During Document Loading # This script demonstrates how to add custom metadata to documents # loaded from a text file using LangChain from langchain\_community.document\_loaders import TextLoader from langchain\_core.documents import Document # 1. Load a text file using LangChain's TextLoader loader = TextLoader("RAG.txt") # 2. Load the documents from the text file using the loader # This will create a loader instance and load the content of the file raw\_docs = loader.load() # 3. Add custom metadata to each document # Custom metadata can be any key-

## # value pair you want to associate with the document

\# In this example this includes source, category, author, etc.

## custom\_docs = [] for doc in raw\_docs: doc.metadata[“source”] = “local\_file” doc.metadata["category"] = "tutorial" doc.metadata["author"] = "Deepak" custom\_docs.append(doc) # 4. Print the content and metadata of the loaded documents # Each document will have the custom metadata added for i, doc in enumerate(custom\_docs): print(f”\n--- Document {i+1} ---”) print("Content:", doc.page\_content[:105])

## print(“Metadata:”, doc.metadata) Input:

**RAG.txt** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and** **scalability.**

Output:

**--- Document 1 --- Content: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language model Metadata: {'source': 'local\_file', 'category': 'tutorial', 'author': 'Deepak'}**

## Preprocessing and text normalization

Preprocessing and text normalization are the stages where raw document chunks are cleaned, standardized, and made ready for embedding. Even after loading and splitting, text can still contain inconsistencies, formatting issues, or irrelevant data that may impact retrieval quality. The following section discusses the recipes for the same.

**Recipe 22** This script demonstrates how to preprocess text documents while loading using LangChain:

1. Download NLTK stopwords if not already downloaded.

2. Load a text file using LangChain's **TextLoader**.

3. Load the documents from the text file using the loader. This will create a loader instance and load the content of the file.

4. Define stopwords, and this will be used to filter out common words that do not contribute to the meaning.

5. Define a preprocessing function, as this function will clean the text by lowercasing, removing stopwords, and normalizing.

6. Apply preprocessing to each document. This will create a new list of documents with cleaned content.

7. Print the content of the cleaned documents. Each document will have the preprocessed content.

8. Install required packages:

**pip install langchain nltk**

**preprocess\_during\_loading.py**

## Refer to the following code: # Preprocess During Document Loading # This script demonstrates how to preprocess text documents during loading # using LangChain

from langchain\_community.document\_loaders import TextLoader from langchain\_core.documents import Document

## import nltk from nltk.corpus import stopwords import re

\# 1. Download NLTK stopwords if not already downloaded nltk.download("stopwords") # 2. Load a text file using LangChain's TextLoader loader = TextLoader("RAG.txt") # 3. Load the documents from the text file using the loader # This will create a loader instance and load the content of the file docs = loader.load() # 4. Define stopwords # This will be used to filter out common words that do not contribute t o

## # the meaning stop\_words = set(stopwords.words("english")) # 5. Define a preprocessing function # This function will clean the text by lowercasing, removing stopword

s, # and normalizing def preprocess(text): # 1. Lowercase text = text.lower()

\# 2. Remove stopwords

words = text.split() filtered = [word for word in words if word not in stop\_words] text = ' '.join(filtered) # 3. Normalize whitespace

![](images/page_89_equation_2.jpg)

return text # 6. Apply preprocessing to each document # This will create a new list of documents with cleaned content processed\_docs = [] for doc in docs: cleaned = preprocess(doc.page\_content) processed\_doc = Document(

page\_content=cleaned, metadata=doc.metadata # Preserve metadata) processed\_docs.append(processed\_doc) # 7. Print the content of the cleaned documents # Each document will have the preprocessed content for doc in processed\_docs: print("\nCleaned Document:\n", doc.page\_content[:300]) Input: **RAG\_uncleaned.txt** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and** **quality of generated response against the query raised by user to a RAG system.**

## Output:

**Cleaned Document: retrieval augmented generation (rag) architecture combines ability large language models (llms) retrieval system enhance factual accuracy, contextual relevance, quality generated response query raised user rag system. traditional generative models rely solely internal parameters producing responses,**

**Recipe 23** This recipe demonstrates how to load a document using the unstructured loader from LangChain Community, which supports various file formats like PDF, DOCX, HTML, etc. It also shows how to output the semantically grouped chunks of the document:

1. Specify the path to your file. This can be a text file, PDF, DOCX, HTML, etc. Ensure the file exists in the specified path.

2. Load the document using **UnstructuredFileLoader**. This loader will automatically handle the file format and extract the content.

3. Output the loaded documents. Each document will have metadata and content, which can be used for further processing.

4. Install required packages: **pip install langchain langchain-community unstructured "unstructured[all-docs]" langchain\_unstructured loader\_with\_semantic\_grouping.py**

## Refer to the following code:

\# This script demonstrates how to load a document using LangChain's

## # UnstructuredLoader from langchain\_unstructured import UnstructuredLoader from langchain\_core.documents import Document

\# 1. Specify the path to your file. This can be a text file, PDF, DOCX, # HTML, etc. # Ensure the file exists in the specified path. file\_path = "Unstructured RAG.txt" # 2. Load the document using UnstructuredFileLoader # This loader will automatically handle the file format and extract the # content. loader = UnstructuredLoader(file\_path) docs = loader.load() # 3. Output the loaded documents # Each document will have metadata and content, which can be used f or # further processing. for i, doc in enumerate(docs):

print(f"\n Section {i+1}")

print("Metadata:", doc.metadata)

print("Content Preview:\n", doc.page\_content[:300], "\n---") Input: **Unstructured RAG.txt** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-specific knowledge. RAG mitigates this by augmenting** **the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative**

**models laid the foundation for today’s LLMs.**

**They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

```yaml
Output:
Section 1
Metadata: {'source': 'Unstructured RAG.txt', 'last_modified':
'2025-07-29T23:00:52', 'languages': ['eng'], 'filename':
'Unstructured RAG.txt', 'filetype': 'text/plain', 'category':
'NarrativeText', 'element_id':
'0c03d287784ecbed4faa5f6cd9d5c989'}
```

**Content Preview:**

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Section 2**

**Content Preview:**

**Traditional generative models rely solely on internal parameters** **for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**---**

**Section 3 Metadata: {'source': 'Unstructured RAG.txt', 'last\_modified': '2025-07-29T23:00:52', 'languages': ['eng'], 'filename': 'Unstructured RAG.txt', 'filetype': 'text/plain', 'category': 'NarrativeText', 'aadaa6675dbdc0f20bcc4c636c67f922'}**

'element\_id':

**Content Preview: Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherenc ---**

# Bulk loading with directory-based ingestion

Bulk loading is the process of reading and processing a large number of documents from a directory in one go. In a RAG pipeline, it is often more efficient to ingest documents in batches rather than individually, especially when dealing with knowledge bases, archives, or continuously updated content repositories.

The following section discusses the related recipes with the implementation.

**Recipe 24** This recipe demonstrates how to load documents in parallel using LangChain's document loaders. It supports loading PDF, TXT, and DOCX files concurrently to improve efficiency:

1. Get the appropriate loader based on the file extension in the function **get\_loader**. This function returns the correct loader for the given file type.

2. Load documents in parallel. This function uses **ThreadPoolExecutor** to load documents concurrently. In the directory, it will look for files with supported extensions and load them. In the directory, there are three files with supported extensions like PDF, TXT, and DOCX.

3. Get file paths from a directory. This function retrieves all supported file paths from a specified directory.

4. Print the number of loaded documents. This will output the total number of documents loaded from the specified directory.

5. Main execution block, this part of the code runs when the script is executed directly. It retrieves file paths from a specified directory and loads the documents in parallel.

6. Install required packages: **pip install langchain tqdm pypdf python-docx parallel\_document\_loading.py**

## Refer to the following code:

\# This code demonstrates how to load documents in parallel using # LangChain's document loaders # It supports loading PDF, TXT, and DOCX files concurrently to # improve efficiency.

## import os

from langchain.document\_loaders import TextLoader, PyPDFLoader, UnstructuredWordDocumentLoader from concurrent.futures import ThreadPoolExecutor, as\_completed

## from tqdm import tqdm # 1. Get the appropriate loader based on file extension # This function returns the correct loader for the given # file type.

## def get\_loader(file\_path): ext = os.path.splitext(file\_path)[1].lower() if ext == ".pdf": return PyPDFLoader(file\_path) elif ext == ".txt": return TextLoader(file\_path) elif ext in [".docx", ".doc"]: return UnstructuredWordDocumentLoader(file\_path) else: return None # 2. Load documents in parallel

\# This function uses ThreadPoolExecutor to load documents concurre ntly. # In the directory, it will look for files with supported extensions # and load them. # In the directory, there are 3 files with supported extensions # like PDF, TXT, and DOCX. def load\_documents\_parallel(file\_paths, max\_workers=4):

documents = [] with ThreadPoolExecutor(max\_workers=max\_workers) as executor: futures = {executor.submit(get\_loader(fp).load): fp for fp in file\_paths if get\_loader(fp)

} for future in tqdm(as\_completed(futures), total=len(futures), desc ="Loading"): try: result = future.result() documents.extend(result) except Exception as e:

print(f"Failed to load {futures[future]}: {e}")

return documents # 3. Get file paths from a directory # This function retrieves all supported file paths from a specified # directory. def get\_file\_paths(directory): supported\_exts = {".pdf", ".txt", ".docx"} return [os.path.join(directory, f) for f in os.listdir(directory) if os.path.splitext(f)[1].lower() in supported\_exts

] # Main execution block - # This part of the code runs when the script is executed directly. # It retrieves file paths from a specified directory and loads the # documents in parallel. # Change 'documents/' to the directory containing your files. if \_\_name\_\_ == "\_\_main\_\_": folder\_path = "documents/" # change this files = get\_file\_paths(folder\_path) all\_docs = load\_documents\_parallel(files) # 4. Print the number of loaded documents # This will output the total number of documents loaded from the # specified directory.

## print(f"\nLoaded {len(all\_docs)} documents.")

## Input:

It includes three files with extensions **.pdf**, **.txt**, and **.docx** in the documents folder path:

**RAG.pdf**, **RAG.txt**, **RAG.docx** content is as follows: **Retrieval Augmented Generation (RAG) is an architecture that** **combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate**

Output:

**Loaded 3 documents.**

**Recipe 25** This recipe demonstrates how to batch small text files into logical groups based on token count and then split those batches into smaller chunks for embedding:

1. Initialize the tokenizer. You can use any tokenizer compatible with your embedding model.

2. Load text documents from a folder. This function loads all text files from a specified folder and returns a list of **Document** objects.

3. Batch documents based on token count. This function groups documents into batches based on a maximum token count.

4. Split batches into smaller chunks. This function splits each batch into smaller chunks using **RecursiveCharacterTextSplitter**. It allows you to specify chunk size and overlap for better context retention.

5. The main method to execute the batching and splitting. This script will load small text files, batch them into logical groups based on token count, and then split those batches into smaller chunks ready for embedding.

6. Install required packages:

**pip install langchain tiktoken**

**batching\_before\_splitting.py**

## Refer to the following code:

\# This script demonstrates how to batch small text files into logical # groups # based on token count, and then split those batches into smaller # chunks for embedding. import os from langchain\_community.document\_loaders import TextLoader from langchain\_core.documents import Document from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS import tiktoken # 1. Initialize the tokenizer # You can use any tokenizer compatible with your embedding model tokenizer = tiktoken.get\_encoding("cl100k\_base") # or use tokenizer. encode(text) # 2. Load text documents from a folder # This function loads all text files from a specified folder and # returns a list of Document objects def load\_text\_documents(folder\_path):

documents = []

for file in os.listdir(folder\_path):

if file.endswith(".txt"):

loader = TextLoader(os.path.join(folder\_path, file)) documents.extend(loader.load())

return documents # 3. Batch documents based on token count # This function groups documents into batches based on a maximum t

## oken # count

def batch\_documents\_by\_tokens(documents, max\_tokens=200):

batches = []

current\_batch = ""

for doc in documents:

content = doc.page\_content.strip() if not content:

continue

if len(tokenizer.encode(current\_batch + content)) <= max\_tokens:

current\_batch += "\n" + content

else:

batches.append(Document(page\_content=current\_batch)) current\_batch = content

if current\_batch:

batches.append(Document(page\_content=current\_batch)) return batches # 4. Split batches into smaller chunks # This function splits each batch into smaller chunks using # RecursiveCharacterTextSplitter # It allows you to specify chunk size and overlap for better # context retention def split\_batches(batched\_docs, chunk\_size=200, chunk\_overlap=20):

![](images/page_99_equation_13.jpg)

## chunk\_overlap=chunk\_overlap) return splitter.split\_documents(batched\_docs) # 5. main method to execute the batching and splitting # This script will load small text files, batch them into logical # groups based on token count, # and then split those batches into smaller chunks ready for

## # embedding if \_\_name\_\_ == "\_\_main\_\_": folder = "text\_file\_batch/" # your folder of small files raw\_docs = load\_text\_documents(folder) print(f" 1) Loaded {len(raw\_docs)} small documents") batched\_docs = batch\_documents\_by\_tokens(raw\_docs, max\_token

s=300)

print(f" 2) Grouped into {len(batched\_docs)} logical batches") split\_docs = split\_batches(batched\_docs)

print(f" 3) Split into {len(split\_docs)} chunks ready for embedding")

## Input:

The following three files are **RAG1.txt**, **RAG2.txt** and **RAG3.txt** in

## text\_file\_batch folder are to be used in the program:

## RAG1.txt

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

## RAG2.txt

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

## RAG3.txt

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based** **transformer models, which offer greater accuracy, coherence, and scalability.**

Output:

**1) Loaded 3 small documents**

**2) Grouped into 1 logical batches**

**3) Split into 6 chunks ready for embedding**

## Custom document loader

Custom document loaders allow you to handle data sources that do not fit into standard formats like PDF, CSV, or DOCX. In the RAG pipeline, you might need to load information from APIs, databases, proprietary file formats, or unusual text structures. This is where you need to create your custom document loader.

The following recipe explains how to implement a custom document loader that adds custom metadata to the content.

**Recipe 26** This recipe defines a custom document loader for loading text files:

1. The main is executed when the script is run directly. It creates an instance of **CustomTextLoader** with a specified file path and metadata.

2. **CustomTextLoader** is a class that extends **BaseLoader** to load text files. It reads the content of a text file and returns it as a **Document** object.

3. Print the loaded documents. Each document will have its content and metadata printed on the console.

4. Install required packages: **pip install langchain custom\_document\_loader.py** Refer to the following code:

\# This script defines a custom document loader for loading text files # It uses LangChain's BaseLoader to create a custom loader that reads # text files from langchain\_core.documents import Document from langchain\_community.document\_loaders.base import BaseLoader import os # 2. CustomTextLoader is a class that extends BaseLoader to load text # files # It reads the content of a text file and returns it as a # document object class CustomTextLoader(BaseLoader):

def \_\_init\_\_(self, file\_path: str, metadata: dict = None): self.file\_path = file\_path self.metadata = metadata or {}

def load(self): with open(self.file\_path, "r", encoding="utf-8") as f: text = f.read()

![](images/page_102_equation_3.jpg)

## # 1. Main is executed when the script is run directly # It creates an instance of CustomTextLoader with a specified file # path and metadata if \_\_name\_\_ == "\_\_main\_\_": file\_path = "RAG.txt" custom\_metadata = {"source": file\_path, "category": "session\_notes", "author": "Deepak", "tags": ["custom", "demo", "loader"]

![](images/page_102_equation_5.jpg)

## \_metadata) docs = loader.load() # 3. Print the loaded documents

\# Each document will have its content and metadata printed to the

## # console for doc in docs: print("Text Content:\n", doc.page\_content)

## print(“\nMetadata:\n”, doc.metadata)

## Input:

**RAG.txt** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

## Output:

**Text Content: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual** **relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

**Metadata:**

**{'source': 'RAG.txt', 'category': 'session\_notes', 'author':**

**'Deepak', 'tags': ['custom', 'demo', 'loader']}**

## Conclusion

In this chapter, we explored the role of document loaders in the RAG pipeline. We learned what a document loader is and how it transforms raw, unstructured files into structured **document** objects. The chapter also explained the way to load documents from various formats and sources such as PDFs, CSVs, Markdown files, Excel sheets, JSON, and web pages. We learned the importance of metadata enrichment during loading for better filtering and retrieval. We now know the best practices for selecting the right loader based on data source, size, and structure, and a clear understanding of how to ingest different types of data into a RAG-ready format, ensuring your system starts with clean, organized, and searchable documents. However, loading is only the first step. Large documents are often too big for direct embedding and require splitting into smaller, context-preserving chunks to improve retrieval accuracy, reduce costs, and support better LLM responses.

In the next chapter, document splitting techniques, we will understand the practical strategies for breaking down the loaded documents, ranging from simple fixed-size chunks to semantic and topic-based splits, to prepare them for embedding and storage in vector databases.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_105_image_2.jpg)

## CHAPTER 3

**Document Splitting Techniques**

## Introduction

Before information can be effectively retrieved in a RAG system, large documents must be broken down into smaller, manageable units that can be indexed, embedded, and searched. This process, known as document splitting, is critical because language models and vector databases operate within context length and memory constraints. The way documents are split directly impacts retrieval quality; segments that are too small may lose important context, while segments that are too large may dilute relevance or exceed model limits. In this chapter, we explore various document splitting techniques from simple fixed-length and sliding window methods to more advanced approaches like semantic, structural, and hierarchical splitting. By understanding these strategies, we can design document chunks that balance coherence and granularity, laying a strong foundation for accurate and context-rich retrieval in RAG systems.

## Structure

## In this chapter, we will cover the following topics: Software requirements N-gram text splitter

Topic-based document splitting

Regex-based splitting

Splitting Markdown text
Grouping and splitting documents by metadata
Time-based splitting
HTML tag-based splitting
Table-based splitting
Page-based splitting
Custom separator splitting

## Objectives

By the end of this chapter, the readers will develop a clear understanding of how to effectively split documents for use in RAG systems, ensuring that retrieval and generation operate on well-structured, contextually meaningful units of text. By exploring different splitting strategies, ranging from fixedlength and overlapping chunks to semantic and structure-aware methods, the chapter aims to highlight how each approach influences retrieval accuracy, contextual preservation, and overall system performance. The goal is to help practitioners choose or design splitting techniques that balance efficiency with context retention, ultimately enabling RAG systems to retrieve more relevant evidence and generate responses that are both precise and well-grounded.

Text splitting strategies generally fall into two broad categories, structural and semantic.

Structural splitting methods (such as Markdown-based, regex-based, or page-based approaches) preserve the document’s original organization. They rely on visible cues like headers, sections, or page boundaries to divide text logically according to its format.

In contrast, semantic splitting methods (such as topic-based or embeddingdriven approaches) focus on meaning rather than structure. They reorganize or segment text based on conceptual similarity, topic coherence, or contextual shifts, rather than the document’s layout. Understanding this distinction helps the reader to choose the right approach, as the structural methods are ideal for well-formatted documents, while semantic methods are better suited for unstructured or concept-rich text where meaning matters more than format. This chapter has recipes to demonstrate the use of structural and semantic splitting methods.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM **Operation system**: Windows **Python**: Python 3.13.3 version or higher **LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

## Figure 3.1 illustrates the document splitting process:

![](images/page_109_image_0.jpg)

Figure 3.1: Document splitting process

## N-gram text splitter

This recipe uses the **NGramTextSplitter**, a custom class that inherits from LangChain’s **TextSplitter**. It splits text into overlapping chunks based on the concept of n-grams, demonstrating how you can implement custom splitting logic compatible with the LangChain framework. An n-gram is a contiguous sequence of n items (words, characters, or tokens) from a given example of text. For example, for n=3, the sentence will look like:

RAG with Python If we break it into grams of size 2, it will become as follows:

RAG with, with Python The use of **NGramTextSplitter** in RAG will help with the following in the RAG process: Generating overlapping text chunks based on n-gram size. Better semantic retention across chunks. The two preceding advantages of **NGramTextSplitter** improve retrieval granularity during the retrieval process.

The following are key parameters in the n-gram text splitter:

n: Size of the n-gram (e.g., 3 for trigrams).

**Separator**: Optional word separator (defaults to space).

**keep\_separator**: Whether to include the separator in output chunks.

**add\_start\_token**: Whether to add a start token (e.g., [START]) to each chunk. The following are some fundamental needs to split documents in RAG pipelines:

LLMs have token limits, and using more tokens unnecessarily will increase the cost of usage.

Chunking enables efficient storage, retrieval, and semantic matching. It also helps to manage the content effectively during the RAG process. Proper chunking improves retrieval quality. Let us look at some of the common challenges:

If the chunk is too small, it will lose the context.

Too big chunks will exceed token limits.

Wrong overlapping, sentence boundaries will lead in loosing semantic meaning of the word.

**Recipe 27** This recipe demonstrates how to use the **NGramTextSplitter** to split text into n-grams.

1. Prepare a sample input to be split into n-grams.

2. Initialize the n-gram splitter with desired parameters. In this example, n=8 means each chunk will have 8 words, and overlap=3.

3. Split the sample text into n-grams. The **create\_documents** method will return a list of **Document** objects. Each **Document** will contain a chunk of text as specified by the n-gram parameters.

4. Print the resulting n-gram chunks. Each chunk will be printed with its content.

5. Install required packages: **pip install langchain ngram\_splitter\_usage\_example.py**

## Refer to the following code: # ngram\_splitter\_usage\_example.py # It demonstrates how to use the NGramTextSplitter to split text into

\# n-grams. from ngram\_splitter import NGramTextSplitter # 1. Sample text to be split into n-grams

## sample\_text = (

"""Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to

## enhance

the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.""") # 2. Initialize the n-gram splitter with desired parameters

\# Here, n=8 means each chunk will have 8 words, and overlap=3 splitter = NGramTextSplitter(n=8, overlap=3) # 3. Split the sample text into n-grams # The create\_documents method will return a list of Document objects # Each Document will contain a chunk of text as specified by the ngram

## # parameters docs = splitter.create\_documents([sample\_text]) # 4. Print the resulting n-gram chunks # Each chunk will be printed with its content for i, doc in enumerate(docs, 1):

## print(f"\n--- Chunk {i} ---\n{doc.page\_content}") Refer to the following ngram\_splitter.py program, which is being

used by **ngram\_splitter\_usage\_example.py**: # ngram\_splitter.py # This module defines a custom text splitter that divides text into # n-grams with overlap. from typing import List from langchain.schema import Document from langchain.text\_splitter import TextSplitter # n-gram text splitter class class NGramTextSplitter(TextSplitter):

\# Initialize with n-gram size and overlap

def \_\_init\_\_(self, n: int = 10, overlap: int = 2):

super().\_\_init\_\_() self.n = n self.overlap = overlap

\# Split text into n-grams with specified overlap

def split\_text(self, text: str) -> List[str]:

words = text.split() chunks = []

step = self.n - self.overlap for i in range(0, len(words) - self.n + 1, step):

chunk = " ".join(words[i:i + self.n]) chunks.append(chunk)

return chunks

## # Create LangChain-style documents from the text def create\_documents(self, texts: List[str], metadata: List[dict] = N

one) -> List[Document]:

documents = [] metadata = metadata or [{} for \_ in texts] for text, meta in zip(texts, metadata): splits = self.split\_text(text) for chunk in splits: documents.append(Document(page\_content=chunk, metada

ta=meta))

return documents

Output: **--- Chunk 1 --- Retrieval Augmented Generation (RAG) is an architecture that --- Chunk 2 --- an architecture that combines the ability of large --- Chunk 3 --- ability of large language models (LLMs) with a --- Chunk 4 --- (LLMs) with a retrieval system to enhance the --- Chunk 5 --- to enhance the factual accuracy, contextual relevance, and**

**--- Chunk 6 --- contextual relevance, and quality of generated response against --- Chunk 7 --- generated response against the query raised by user**

## Topic-based document splitting

Topic-based splitting is an advanced document segmentation technique where document chunks are divided not by size or structure, but by semantic coherence, where each chunk represents a distinct concept, theme, or topic.

Rather than arbitrarily slicing a document at fixed lengths or structural breaks, this approach splits the document based on the topic of the content, which ensures that each chunk's context to a topic is not lost. Topic-based splitting is a semantically aware strategy that improves how documents are prepared for retrieval. It aligns closely with the strengths of modern LLMs and ensures that the knowledge fed into the system is relevant, coherent, and well-structured.

## Let us look at some applicable scenarios:

When the subject is more important than the order of content.

When you want retrieval accuracy based on a conceptual match.

When using dense vector embeddings that rely on content similarity. The following are some of the guidelines that can be used for effective topic-based splitting:

**Section headers (Markdown, DOCX, HTML)**: Using explicit titles as indicators of new topics.

**Keyword grouping**: Group paragraphs or sentences sharing common keywords/themes.

**Heading tags (&lt;h2&gt;, ##, etc.)**: Especially useful in HTML or Markdown documents.

**Annotation**: Labelling the document.

**Recipe 28** This recipe demonstrates how to split the content based on the topic of the content. This is useful when you want each chunk to represent a coherent section around a single idea.

This recipe uses a hard coded list of cluster centers and a fixed similarity threshold of 0.5 for simplicity and clarity. In real-world applications, you may want to replace this with a more dynamic and data-driven clustering method, such as K-means or agglomerative clustering, to achieve better adaptability and robustness. The details are as follows:

1. Initialize the **SentenceTransformer** model. This model will be used to encode sentences into embeddings.

2. Sample text to be split into topic-based chunks. This text contains multiple topics that we want to identify and split.

3. Split text into sentences. This is a simple split by new lines, but you can use more sophisticated methods if needed.

4. Encode sentences to get embeddings. Each sentence is converted into a vector representation. This allows us to measure similarity between sentences.

5. Calculate the cosine similarity matrix. This will give us a matrix where each cell (i, j) is the similarity between.

6. Cluster sentences based on similarity. Here, we will use simple

## heuristics to group sentences into 3 topics.

7. Define centers for each topic based on sentence indices.

8. We iterate over each center and assign sentences that are similar enough.

9. Create topic-based chunks. Each cluster represents a topic, and we join sentences in each cluster to form a chunk. Print the topic-based chunks.

10. Install required packages: **pip install langchain sentence-transformers topic\_based\_splitting.py** Refer to the following code: # topic\_based\_splitting.py

## # This script demonstrates how to split text into topic-

#based chunks using sentence embeddings and clustering. “””This recipe uses a hard coded list of cluster centers and a fixed similarity threshold of 0.5 for simplicity and clarity.

In real-world applications, you may want to replace this with a more dynamic and data-driven clustering method such as K-Means or Agglomerative Clustering to achieve better adaptability and robustness.””” from sentence\_transformers import SentenceTransformer, util import numpy as np import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Initialize the SentenceTransformer model # This model will be used to encode sentences into embeddings model = SentenceTransformer('all-MiniLM-L6-v2') # 2. Sample text to be split into topic-based chunks # This text contains multiple topics that we want to identify and split text = """ LangChain is a powerful framework for working with large language models.

It provides tools for loading documents, creating embeddings, and building retrieval pipelines.

You can integrate it with FAISS, Chroma, and other vector stores. Transformers are deep learning models that understand language cont ext. Popular models include BERT, GPT, and T5.

They are used for text generation, classification, and summarization. Python is a popular programming language.

It is used in machine learning, web development, and automation. Python supports libraries like Pandas, NumPy, and Scikit-learn.

""" # 3. Split text into sentences # This is a simple split by new lines, but you can use more # sophisticated methods if needed sentences = [s.strip() for s in text.strip().split("\n") if s.strip()] # 4. Encode sentences to get embeddings # Each sentence is converted into a vector representation # This allows us to measure similarity between sentences embeddings = model.encode(sentences) # 5. Calculate cosine similarity matrix # This will give us a matrix where each cell (i, j) is the # similarity between similarity\_matrix = util.cos\_sim(embeddings, embeddings).numpy() # 6. Cluster sentences based on similarity # Here we will use a simple heuristic to group sentences into 3 topics clusters = [[] for \_ in range(3)] assigned = set() # 7. Define centers for each topic based on sentence indices centers = [0, 3, 6] # sentence indices starting each topic block # 8. We iterate over each center and assign sentences that are # similar enough for i, center in enumerate(centers): for j in range(len(sentences)): if j not in assigned and similarity\_matrix[center][j] > 0.5: clusters[i].append(sentences[j]) assigned.add(j) # 9. Create topic-based chunks # Each cluster represents a topic, and we join sentences in each # cluster to form a chunk topic\_chunks = [" ".join(cluster) for cluster in clusters]

## # 10. Print the topic-based chunks for idx, chunk in enumerate(topic\_chunks, 1):

## print(f"--- Topic Chunk {idx} ---\n{chunk}\n") Output:

**--- Topic Chunk 1 --- LangChain is a powerful framework for working with large language models.**

**--- Topic Chunk 2 --- Transformers are deep learning models that understand language context.**

**--- Topic Chunk 3 --- Python is a popular programming language. Python supports libraries like Pandas, NumPy, and Scikit-learn.**

## Regex-based splitting

Regex-based splitting uses **regular expressions** (**regex**) to divide documents into chunks based on specific patterns in the text. Unlike sizebased or semantic splitting, this method splits the document based on identified recurring symbols or formats like dates, headers, bullet points, etc. It is particularly useful when dealing with structured or semi-structured documents where content boundaries follow recognizable patterns. Some of the examples where it can be used are legal documents, transcript splitting, meeting minutes, bullet point lists, reports with pagination, etc. Let us look at some of the advantages of regex-based splitting:

## Allow us to implement custom splitting. It is possible to handle non-standard formats. It is useful for logs, transcripts, lists, and forms.

Compatible with pre-processing pipelines for OCR or parsing tools. Process for using regex-based splitting is as follows:

1. **Define a regex pattern**: Choose a pattern that matches the splitting point. Examples include: **^[6-9]\d{9}\$**: For phone numbers **#\w+** : Hashtags **[a-zA-Z0-9.\_%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}**: Email address

2. **Search the text**: The system searches the document for all locations where the selected pattern appears.

3. **Split at matches**: The text is divided at defined regex matches and produces well-bounded chunks around the identified format.

**Recipe 29** Regex-based document splitting is helpful when your content has structured separators like headings, bullet points, or custom delimiters, and you want to split the content for these structured separators. This recipe demonstrates how to split text using regular expressions with Python’s built-in **re** library. It provides a flexible way to segment text based on custom patterns, without relying on LangChain’s **TextSplitter** classes:

1. Sample text to be split into sections based on headers. This text contains multiple sections that we want to identify and split.

2. Define a regex pattern to match headers. This pattern matches lines that start with **##** followed by the header text.

3. Create chunks by pairing headers with their content. This will create a list of chunks where each chunk contains a header and its corresponding content.

4. Print the resulting chunks. Each chunk is printed with a header indicating its index.

5. Install required packages: **pip install langchain regex\_based\_splitting.py** Refer to the following code: # regex\_based\_splitting.py # This script demonstrates how to split text into chunks based on

## # regex patterns. import re

\# 1. Sample text to be split into sections based on headers # This text contains multiple sections that we want to identify and

## # split text = """ ## What is RAG? RAG stands for Retrieval-Augmented Generation. It enhances language models by retrieving relevant information from external sources befor e generating responses. ## Components of RAG - Retriever: Finds relevant documents.

\- Generator: Uses the retrieved context to generate answers. - Vector Store: Stores document embeddings for efficient search.

## ## Benefits - Improved accuracy - Current information access - Cost-effective context handling """ # 2. Define a regex pattern to match headers # This pattern matches lines that start with '## ' followed by the

\# header text pattern = r"^##\s+(.\*)\$" sections = re.split(pattern, text, flags=re.MULTILINE) # 3. Create chunks by pairing headers with their content # This will create a list of chunks where each chunk contains a # header and its corresponding content chunks = [] for i in range(1, len(sections), 2): header = sections[i].strip()

![](images/page_120_equation_6.jpg)

chunks.append(f"{header}\n{content}") # 4. Print the resulting chunks # Each chunk is printed with a header indicating its index for i, chunk in enumerate(chunks, 1):

print(f"\n--- Chunk {i} ---\n{chunk}") Output:

## --- Chunk 1 ---

**What is RAG?**

**RAG stands for Retrieval-Augmented Generation. It enhances language models by retrieving relevant information from external sources before generating responses.**

## --- Chunk 2 ---

**Components of RAG**

**- Retriever: Finds relevant documents.**

**- Generator: Uses the retrieved context to generate answers. - Vector Store: Stores document embeddings for efficient search. --- Chunk 3 --- Benefits - Improved accuracy - Current information access - Cost-effective context handling**

## Splitting Markdown text

Markdown-based splitting is a document chunking technique that uses Markdown syntax, such as headings (#, ##, etc.), to divide content into meaningful sections. Since many technical documents, blogs, documentation, and knowledge base articles are written in Markdown, this technique preserves semantic boundaries and improves retrieval relevance in RAG systems.

**Recipe 30** This script demonstrates how to split Markdown text into chunks based on headers using regex. It is useful for processing structured text files:

1. Prepare a sample Markdown text with headers that we want to split into chunks.

2. Use regex to split the Markdown text into chunks based on headers. The pattern matches headers starting with **##** or **###**.

3. Post-process the chunks to clean up whitespace and ensure they are not empty.

4. Only print non-empty chunks. No package installation required. **markdown\_header\_splitting.py** Refer to the following code: # This script demonstrates how to split markdown text into chunks # based on headers using regex. # It is useful for processing structured text files. import re # 1. This is a sample markdown text with headers that we want to # split into chunks. markdown\_text = """ # RAG with Python This explains use of RAG ## What is RAG? RAG (Retrieval-Augmented Generation) enhances LLMs by injecting external inform ation into prompts. ## Components Components of RAG ### Retriever This fetches relevant documents from a knowledge base.

## ### Generator

The LLM uses retrieved docs to answer the query. ## Use Cases - Customer support bots - Legal document assistants - Research assistants

## """

\# 2. Use regex to split the markdown text into chunks based on header s. # The pattern matches headers starting with '##' or '###'. header\_pattern = r'(?=^#{2,3} .\*)'

![](images/page_123_equation_4.jpg)

## # 3. Post-

#process the chunks to clean up whitespace and ensure they are not e mpty for i, chunk in enumerate(chunks, 1):

cleaned = chunk.strip()

\# 4. Only print non-empty chunks

if cleaned:

print(f"\n--- Chunk {i} ---\n{cleaned}")

Output: **--- Chunk 1 --- # RAG with Python This explains use of RAG --- Chunk 2 --- ## What is RAG?**

**RAG (Retrieval-Augmented Generation) enhances LLMs by injecting external information into prompts. --- Chunk 3 ---**

**## Components Components of RAG**

## --- Chunk 4 --- ### Retriever

**This fetches relevant documents from a knowledge base. --- Chunk 5 --- ### Generator The LLM uses retrieved docs to answer the query. --- Chunk 6 --- ## Use Cases - Customer support bots - Legal document assistants - Research assistants**

# Grouping and splitting documents by metadata

Metadata-based document splitting is a technique where documents are divided into chunks based on the metadata fields assigned to them, such as source, author, date, topic, etc.

**Recipe 31** This script demonstrates how to split documents using metadata. This technique allows you to split documents based on their metadata (e.g., source, title, or other tags), which is useful when you want to chunk documents based on their characteristics defined as metadata:

1. Create a list of sample documents with different metadata.

2. Initialize the **RecursiveCharacterTextSplitter** with desired parameters. Here, **chunk\_size=60** means each chunk will have a maximum of 60 characters.

3. Split the documents into chunks. This will create smaller chunks while

## preserving the context.

4. Split each document into chunks and group by source. This will ensure that chunks from the same source are processed together.

5. Print the resulting chunks with their metadata. Each chunk will retain the source metadata for context.

6. Install required packages: **pip install langchain metadata\_based\_document\_splitting.py**

## Refer to the following code: # metadata\_based\_document\_splitting.py # This script demonstrates how to split documents based on their

\# metadata # using LangChain's RecursiveCharacterTextSplitter. from langchain\_core.documents import Document from langchain\_text\_splitters import RecursiveCharacterTextSplitter # 1. Create a list of sample documents with different metadata docs = [Document(page\_content="RAG combines retrieval with generation for bette r answers.", metadata={"source": "rag\_with\_python\_cookbook.txt"}), Document(page\_content="LangChain supports many loaders and chunking strategies.", metadata={"source": "langchain\_guide.md"}), Document(page\_content="You can use FAISS or Chroma for vector storage. ", metadata={"source": "vector\_stores.pdf"}

),] # 2. Initialize the RecursiveCharacterTextSplitter with desired # parameters # Here, chunk\_size=60 means each chunk will have a maximum of # 60 characters,

![](images/page_126_equation_1.jpg)

## # 3. Split the documents into chunks # This will create smaller chunks while preserving the context grouped\_by\_source = {} for doc in docs:

source = doc.metadata["source"]

grouped\_by\_source.setdefault(source, []).append(doc) # 4. Split each document into chunks and group by source # This will ensure that chunks from the same source are # processed together all\_chunks = [] for source, group in grouped\_by\_source.items():

for doc in group:

chunks = splitter.split\_documents([doc]) all\_chunks.extend(chunks) # 5. Print the resulting chunks with their metadata # Each chunk will retain the source metadata for context for i, chunk in enumerate(all\_chunks, 1):

print(f"\n--- Chunk {i} (Source: {chunk.metadata[‹source›]}) ---") print(chunk.page\_content) Output: **--- Chunk 1 (Source: rag\_with\_python\_cookbook.txt) --- RAG combines retrieval with generation for better answers.**

**--- Chunk 2 (Source: langchain\_guide.md) ---**

**LangChain supports many loaders and chunking strategies. --- Chunk 3 (Source: vector\_stores.pdf) --- You can use FAISS or Chroma for vector storage.**

## Time-based splitting

Time-based document splitting is a technique used to divide content into chunks based on timestamps, time intervals, or dates embedded within the document.

This is particularly useful when working with transcripts, meeting logs, chat histories, call center data, or event logs, where every piece of content is associated with time, and time-wise content plays a significant role.

**Recipe 32** This script demonstrates how to split documents based on time-based splitting. This technique splits content based on the timestamp of the content. It is often useful in applications like meeting transcripts, lecture recordings, or podcasts.

1. Prepare a sample transcript with time metadata (in seconds).

2. Define the chunk duration in seconds. Here, we create chunks of 2 minutes (120 seconds).

3. Iterate through the documents and group them into chunks based on the defined duration.

4. Print the resulting chunks with their start time metadata. Each chunk will retain the start time metadata for context.

5. Install required packages: **pip install langchain time\_based\_splitting.py** Refer to the following code: # time\_based\_splitting.py

\# This script demonstrates how to split documents based on time meta data

## from langchain.schema import Document from datetime import timedelta # 1. Sample transcript with time metadata (in seconds) docs = [

Document(page\_content="Intro to RAG and its use cases.", metada ta={"timestamp": 0}),

Document(page\_content="LangChain framework and components. ", metadata={"timestamp": 60}),

Document(page\_content="Loading and splitting documents.", meta data={"timestamp": 130}),

Document(page\_content="Creating embeddings using HuggingFac e.", metadata={"timestamp": 190}),

Document(page\_content="Indexing and retrieval techniques.", met adata={"timestamp": 250}),

Document(page\_content="Building a full RAG pipeline.", metadata ={"timestamp": 310}),

## ] # 2. Define the chunk duration in seconds # Here, we will create chunks of 2 minutes (120 seconds) chunk\_duration = 120 chunks = [] current\_chunk = [] current\_start\_time = 0

\# 3. Iterate through the documents and group them into chunks based on # the defined duration

## for doc in docs:

if doc.metadata["timestamp"] < current\_start\_time + chunk\_duratio n:

current\_chunk.append(doc)

else:

\# Create one chunk combined\_text = "\n".join([d.page\_content for d in current\_chun

k]) chunks.append(Document(page\_content=combined\_text, metada ta={"start\_time": str(timedelta(seconds=current\_start\_time))})) # Start a new chunk current\_start\_time += chunk\_duration current\_chunk = [doc] # Add the last chunk if any if current\_chunk: combined\_text = "\n".join([d.page\_content for d in current\_chunk]) chunks.append(Document(page\_content=combined\_text, metadata ={"start\_time": str(timedelta(seconds=current\_start\_time))})) # 4. Print the resulting chunks with their start time metadata # Each chunk will retain the start time metadata for context for i, chunk in enumerate(chunks, 1):

print(f"\n-- - Chunk {i} (Start Time: {chunk.metadata['start\_time']}) ---") print(chunk.page\_content) Output: **--- Chunk 1 (Start Time: 0:00:00) --- Intro to RAG and its use cases. LangChain framework and components. --- Chunk 2 (Start Time: 0:02:00) --- Loading and splitting documents.**

**Creating embeddings using HuggingFace. --- Chunk 3 (Start Time: 0:04:00) --- Indexing and retrieval techniques.**

**Building a full RAG pipeline.**

## HTML tag-based splitting

HTML tag-based splitting refers to breaking down HTML documents into chunks based on specific HTML elements, such as **&lt;p&gt;**, **&lt;h1&gt;**, **&lt;div&gt;**, **&lt;section&gt;**, or even custom tags.

**Recipe 33** This script demonstrates how to split HTML documents based on HTML tags like **&lt;div&gt;**, **&lt;p&gt;**, **&lt;h1&gt;**, etc. This helps to get a required list from an HTML document based on its structure tags:

1. Create a sample HTML document. This HTML contains various tags that we want to extract and split into chunks.

2. Parse the HTML and extract text from specific tags. Here, we will extract text from **&lt;h1&gt;** and **&lt;p&gt;** tags.

3. Split the extracted text into chunks using the **RecursiveCharacterTextSplitter** to split the documents into smaller chunks.

4. Print the resulting chunks. Each chunk will retain the text extracted from the HTML tags.

5. Install required packages: **pip install langchain beautifulsoup4 html\_tag\_based\_splitting.py**

## Refer to the following code: # html\_tag\_based\_splitting.py

\# This code demonstrates how to split HTML content into chunks usin g

## # LangChain's text splitter. # It extracts text from HTML tags and splits it into # manageable chunks. from langchain\_core.documents import Document from bs4 import BeautifulSoup

from langchain\_text\_splitters import RecursiveCharacterTextSplitter # 1. Sample HTML document # This HTML contains various tags that we want to extract and # split into chunks. html\_doc = """

## &lt;html&gt; &lt;body&gt;

&lt;h1&gt;RAG Pipeline&lt;/h1&gt;

&lt;p&gt;Load → Split → Embed → Retrieve → Generate&lt;/p&gt; &lt;p&gt;Used in chatbots, document search, and more.&lt;/p&gt; &lt;/body&gt;

## &lt;/html&gt; """ # 2. Parse the HTML and extract text from specific tags # Here, we will extract text from &lt;h1&gt; and &lt;p&gt; tags. soup = BeautifulSoup(html\_doc, "html.parser") paragraphs = soup.find\_all(["h1", "p"]) documents = [Document(page\_content=tag.get\_text()) for tag in parag

raphs] # 3. Split the extracted text into chunks # Using RecursiveCharacterTextSplitter to split the documents into # smaller chunks

![](images/page_131_equation_7.jpg)

## # 4. Print the resulting chunks

\# Each chunk will retain the text extracted from the HTML tags.

for i, chunk in enumerate(chunks):

print(f"Chunk {i+1}:\n{chunk.page\_content}\n")

Output:

**Chunk 1: RAG Pipeline Chunk 2: Load → Split → Embed → Retrieve → Generate Chunk 3:**

**Used in chatbots, document search, and more.**

## Table-based splitting

Table-based splitting refers to extracting and segmenting tabular data (from HTML, PDFs, Excel, or Markdown) as individual chunks for downstream tasks like embedding, retrieval in RAG pipelines.

**Recipe 34** This recipe explains how to implement table-based splitting:

1. Prepare sample tabular data. This data contains product information that we want to convert into documents.

2. Sample data is created as a Pandas DataFrame.

3. Convert each row of the DataFrame into a **Document**. Each document will contain the product name and description.

4. Print the resulting documents. Each document will represent a product with its description.

5. Install required packages: **pip install langchain pandas table\_based\_splitting.py** Refer to the following code: # table\_based\_splitting.py

\# This code demonstrates how to split documents based on tabular dat a import pandas as pd from langchain.schema import Document # 1. Sample tabular data # This data contains product information that we want to convert # into documents. # 2. Sample data is created as a pandas DataFrame. data = pd.DataFrame({

"Product": ["A", "B", "C"],

"Description": ["Book A", "Book B", "Book C"]}) # 3. Convert each row of the DataFrame into a Document # Each document will contain the product name and description. documents = [Document(page\_content=f" {row.Product}: {row.Description}") for row in data.itertuples()] # 3. Print the resulting documents # Each document will represent a product with its description. for i, doc in enumerate(documents):

print(f"Chunk {i+1}:\n{doc.page\_content}\n") Output: **Chunk 1: A: Book A Chunk 2: B: Book B Chunk 3: C: Book C**

## Page-based splitting

Page-based splitting is the technique of dividing a PDF into individual pages, where each page becomes a separate document chunk. This is especially useful for large, multi-topic PDFs such as reports, books, manuals, legal documents, meeting minutes, etc.

**Recipe 35** This recipe explains the implementation of page-based splitting:

1. Load the PDF file. Ensure the PDF file path is correct.

2. Print the number of pages loaded and a preview of each page's content. This will help verify that the PDF has been split correctly into individual pages.

3. Displaying the content of each page. Here we print the first 100 characters of each page to give a preview.

4. Install required packages: **pip install langchain pypdf splitting\_pdf\_into\_pages.py** Refer to the following code: # splitting\_pdf\_into\_pages.py # This code demonstrates how to split a PDF into individual pages usi ng # LangChain's PyPDFLoader. from langchain\_community.document\_loaders import PyPDFLoader # 1. Load the PDF file # Ensure the PDF file path is correct. loader = PyPDFLoader("RAG\_3pages.pdf") docs = loader.load() # 2. Print the number of pages loaded and a preview of each page's # content # This will help verify that the PDF has been split correctly into # individual pages. print(f"Total Pages: {len(docs)}")

## # 3. Display the content of each page # Here we print the first 100 characters of each page to give a preview

. for i, doc in enumerate(docs): print(f"\n--- Page {i+1} ---") print(doc.page\_content[:100]) # print first 100 characters Output:

## --- Page 1 ---

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large**

## language --- Page 2 ---

**Traditional generative models rely solely on internal parameters for producing responses,**

## which lim --- Page 3 ---

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how t**

## Custom separator splitting

Custom separator keyword splitting is a method that splits a document into chunks based on specific keywords, phrases, or symbols that mark a natural boundary. These keywords act like custom delimiters, such as Chapter, ## (Markdown headers), ### Section, ---END---, etc.

**Recipe 36** This recipe shows the implementation of custom separator splitting: 1. Define a custom text with specific keywords to split on. The text is

## structured such that it contains multiple chunks.

2. Split the text into chunks using the custom keywords and create **Document** objects for each chunk. The text is split at **START**, and then each chunk is processed to extract content up to the next **END** keyword.

3. Print the resulting **Document** objects. Each **Document** represents a chunk of text between the custom keywords.

4. Install required packages: **pip install langchain custom\_separator\_keywords\_splitter.py**

## Refer to the following code: # custom\_separator\_keywords\_splitter.py # This code splits a text into chunks based on custom keywords "STA

RT" #and "END". from langchain\_core.documents import Document # 1. Define a custom text with specific keywords to split on. # The text is structured such that it contains multiple chunks text = "START This is first chunk. END START This is a second chun k. END" # 2. Split the text into chunks using the custom keywords # and create Document objects for each chunk. # The text is split at "START" and then each chunk is processed # to extract content up to the next "END" keyword. chunks = text.split("START") documents = [] for chunk in chunks:

if "END" in chunk:

content = chunk.split("END")[0].strip() documents.append(Document(page\_content=content)) # 3. Print the resulting Document objects

\# Each Document represents a chunk of text between the custom key words. for i, doc in enumerate(documents, 1):

print(f"[Chunk {i}] {doc.page\_content}") Output: **[Chunk 1] This is first chunk.**

**[Chunk 2] This is a second chunk.**

**Recipe 37** This recipe explains how to split JSON file content:

1. Sample JSON file.

2. Split the JSON lines string into individual lines. Parse each line as a JSON object and create **Document** objects.

3. Print the resulting **Document** objects. Each **Document** represents a JSON object with its content and metadata.

4. Install required packages: **pip install langchain json\_line\_chunk.py** Refer to the following code: # json\_line\_chunk.py # It demonstrates how to split a JSON Lines formatted string into # Document objects. import json from langchain\_core.documents import Document # 1.Sample JSON file json\_lines = """ {"id": 1, "text": "First entry"} {"id": 2, "text": "Second entry"} """ # 2. Split the JSON Lines string into individual lines,

\# parse each line as a JSON object, and create Document objects. chunks = [] for line in json\_lines.strip().splitlines():

item = json.loads(line) chunks.append(Document(page\_content=item["text"], metadata= {"id": item["id"]})) # 3. Print the resulting Document objects # Each Document represents a JSON object with its content and meta data. for doc in chunks: print(f"[ID {doc.metadata['id']}] {doc.page\_content}") Output: **[ID 1] First entry [ID 2] Second entry**

**Recipe 38** This recipe explains the implementation of the technique to split a slide deck using a custom separator:

1. Define a sample text with slide separators. The text is structured such that it contains multiple slides separated by **---**.

2. Split the text into chunks using the custom separator **---**. Each chunk represents a slide in the presentation.

3. Print the resulting **Document** objects. Each **Document** represents a slide with its content and metadata indicating the slide number.

4. Install required packages: **pip install langchain slide\_deck\_splitting.py** Refer to the following code: # slide\_deck\_splitting.py from langchain\_core.documents import Document

## # 1. Define a sample text with slide separators # The text is structured such that it contains multiple slides # separated by "---" text = """Title Slide

--- Overview of Project --- Results and Discussion""" # 2. Split the text into chunks using the custom separator "---" # Each chunk represents a slide in the presentation. slides = text.split('---') chunks = [Document(page\_content=slide.strip(), metadata= {"slide": i + 1}) for i, slide in enumerate(slides)] # 3. Print the resulting Document objects # Each Document represents a slide with its content and metadata # indicating the slide number. for doc in chunks: print(f"[Slide {doc.metadata['slide']}] {doc.page\_content}") Output: **[Slide 1] Title Slide [Slide 2] Overview of Project [Slide 3] Results and Discussion**

**Recipe 39** This recipe shows how we can split transcripts based on the speaker of the conversation:

1. Defining a sample transcript with speaker identifiers. The transcript is structured such that each line starts with a speaker's name followed by a colon.

2. Split the transcript into chunks based on speaker identifiers. Each chunk represents a message from a specific speaker.

3. Print the resulting **Document** objects. Each **Document** represents a message from a speaker, with its content and metadata indicating the speaker's name.

4. Install required packages: **pip install langchain split\_based\_on\_speaker.py** Refer to the following code: # spilit\_based\_on\_speaker.py # This code demonstrates how to split a transcript based on speakers # and create Document objects for each speaker's message. from langchain.schema import Document # 1. Define a sample transcript with speaker identifiers # The transcript is structured such that each line starts with a # speaker's name followed by a colon transcript = """Alice: Let's begin the meeting. Bob: Sure, the agenda today is RAG implementation. Alice: Great, I have some updates.""" # 2. Split the transcript into chunks based on speaker identifiers # Each chunk represents a message from a specific speaker. chunks = [] for line in transcript.splitlines(): if ':' in line: speaker, message = line.split(':', 1) chunks.append(Document(page\_content=message.strip(), metada ta={"speaker": speaker.strip()}))

## # 3. Print the resulting Document objects # Each Document represents a message from a speaker with its # content and metadata indicating the speaker's name for doc in chunks:

print(f"[{doc.metadata['speaker']}] {doc.page\_content}") Output: **[Alice] Let's begin the meeting. [Bob] Sure, the agenda today is RAG implementation. [Alice] Great, I have some updates.**

**Recipe 40** This recipe explains how we can split a DOCX paragraph-wise:

1. Load the **.docx** file. Replace **RAG.docx** with the path to your **.docx** file.

2. Extract paragraphs from the document. Each paragraph is treated as a separate chunk.

3. Create **Document** objects for each paragraph. Each **Document** represents a paragraph with its content and metadata.

4. Print the resulting **Document** objects. Each **Document** represents a paragraph with its content and metadata indicating the source and paragraph number.

5. Install required packages: **pip install python-docx langchain docs\_paragraph\_splitting.py**

## Refer to the following code: # document\_paragraph\_splitting.py # This code demonstrates how to split a .docx file into individual

\# paragraphs # and create Document objects for each paragraph using the # langchain library. from docx import Document from langchain\_core.documents import Document as LangChainDocument # 1. Load the .docx file

## # Replace 'RAG.docx' with the path to your .docx file doc = Document("RAG.docx") # 2. Extract paragraphs from the document # Each paragraph is treated as a separate chunk paragraphs = [para.text.strip() for para in doc.paragraphs if para.text.st rip()] # 3. Create Document objects for each paragraph # Each Document represents a paragraph with its content and

\# metadata.

## split\_docs = [LangChainDocument(page\_content=para, metadata= {“source”: “RAG.docx”, “paragraph\_num”: idx + 1}) for idx, para in enumerate(paragraphs)] # 4. Print the resulting Document objects # Each Document represents a paragraph with its content and metadat a # indicating the source and paragraph number. for i, d in enumerate(split\_docs):

## print(f"\nParagraph {i+1}:\n{d.page\_content}")

## Output:

## Paragraph 1:

**Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

## Paragraph 2:

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide upto-date or domain-specific knowledge. RAG mitigates this by** **augmenting the generation process with real-time retrieval from external knowledge sources.**

**Paragraph 3: Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.**

## Conclusion

This chapter discussed document splitting techniques that serve as a foundational step in building effective RAG systems by ensuring that information is segmented into chunks that preserve context while remaining searchable. Proper splitting directly influences the quality of retrieval, reduces noise, and improves the precision of responses. However, splitting by itself is just one piece of the puzzle, and the real effectiveness comes when these chunks are converted into rich numerical representations that capture their underlying semantics.

This transition leads us into the next chapter, where we examine how embeddings translate split text into vectors, empowering precise semantic matching and scalable retrieval.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_143_image_6.jpg)

## CHAPTER 4

**Embedding Strategies for Vector Retrieval**

## Introduction

In RAG, the quality of your results depends on embeddings. These are the mathematical representations of your content, which capture meaning, context, and relationships in a high-dimensional vector space. Once transformed into embeddings, documents are no longer just strings of characters; they become points in a space where distance represents similarity.

Without embedding, a retrieval system is like a library without a catalog, which is rich in content but difficult to navigate efficiently. With good embedding, the system can generate a meaningful response based on a prompt.

In a RAG system, embeddings act as the connector between your knowledge base and language model. Raw text, no matter how well written, is meaningless to a retrieval system until it is encoded into numerical vectors that capture semantic meaning. These embeddings make it possible to store, compare, and retrieve information based on meaning rather than exact keyword matches.

The way you choose to generate, store, and query embeddings can significantly impact the accuracy, speed, and cost of your RAG pipeline. A poorly designed embedding strategy can result in slow queries, irrelevant results, or unnecessary computational overhead. On the other hand, a welloptimized strategy can deliver near instant, contextually accurate responses even when working with large amounts of data.

## Structure

## In this chapter, we will cover the following topics: Software requirements Convert text to embeddings Embed a list of documents into vectors Embeddings using FAISS Embedding models for offline use Customize the embedding function in LangChain Batch embedding of large documents efficiently Embed only once and store persistently Embedding and metadata for better filtering Embed only summaries Noise-resistant embeddings with pre-normalization Embedding chunk graphs

## Objectives

By the end of the chapter, the readers will gain a comprehensive understanding of how embeddings enable semantic search and retrieval in RAG systems, and the chapter aims to explain the principles behind embedding representations and discuss key factors such as dimensionality, training data, and domain adaptation. Readers will learn how to choose, generate, and fine-tune embeddings for their use cases, as well as evaluate embedding quality for retrieval performance, and they should be equipped to design embedding strategies that maximize retrieval accuracy, scalability, and robustness in real-world applications.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM **Operation system**: Windows **Python**: Python 3.13.3 version or higher **LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: Input files used in the program is available in Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

## Figure 4.1 illustrates embedding strategies:

![](images/page_147_image_0.jpg)

Figure 4.1: Embedding strategies

## Convert text to embeddings

Converting text to embedding is a process of transforming text into highdimensional vectors (lists of numbers) that a large language model can understand and work with.

## The following is the process:

1. The text from different sources is fed into a pretrained embedding

## model.

2. The model processes the text using neural networks.

3. The embedding model generates a vector (a list of numbers) that

captures the context, tone, and semantic meaning of the input. 4. These vectors are stored and used in retrieval, search, and classification.

**Recipe 41** This recipe demonstrates how to convert text into embeddings:

1. Initialize the embedding model. The model **all-MiniLM-L6-v2** is used, which is a lightweight model suitable for generating embeddings.

2. Define the text to be converted into embeddings. This text will be transformed into a vector representation.

3. Generate the embedding vector for the text. The **embed\_query** method converts the text into a numerical vector.

4. Print the resulting embedding vector. The embedding is a list of floating-point numbers representing the text in a high-dimensional space.

5. Install required packages: **pip install langchain sentence-transformers convert\_text\_to\_embeddings.py**

## Refer to the following code: # convert\_text\_to\_embeddings.py

\# This code demonstrates how to convert text into embeddings using t he # HuggingFaceEmbeddings class from LangChain. # It initializes the embedding model, provides a sample text, and # generates the corresponding embedding vector. from langchain\_huggingface import HuggingFaceEmbeddings import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Initialize the embedding model # The model 'all-MiniLM-L6- #v2' is a lightweight model suitable for generating embeddings.

embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

\# 2. Define the text to be converted into embeddings # This text will be transformed into a vector representation. text = "Retrieval-Augmented Generation is a powerful technique for combining retrieval with language models." # 3. Generate the embedding vector for the text # The embed\_query method converts the text into a numerical vector. embedding = embedding\_model.embed\_query(text) # 4. Print the resulting embedding vector # The embedding is a list of floating-#point numbers representing the text in a high-dimensional space. print(f"Embedding dimension: {len(embedding)}") print(f"First 10 values of the embedding:\n{embedding[:10]}") Output:

**Embedding dimension: 384**

**First 10 values of the embedding:**

**[-0.04551849886775017, -0.008631237782537937, -0.024926472455263138, 0.035609278827905655,** **-0.04808536171913147, 0.07327593117952347, 0.13953249156475067, -0.01994621567428112,**

**0.02263304404914379, -0.07439490407705307]**

## Embed a list of documents into vectors

This process involves converting a collection of text documents into numerical vector representations (embeddings) that capture their semantic meaning. Each document, regardless of its length or structure, is processed using an embedding model that maps it into a high-dimensional space.

**Recipe 42**

This recipe demonstrates how to embed a list of documents into vectors:

1. Load the pre-trained model and tokenizer. The model **sentencetransformers/all-MiniLM-L6-v2** is suitable for generating embeddings. You can replace it with any other model available in Hugging Face.

2. Define a list of documents to be embedded. Each document is a string that will be transformed into a vector representation.

3. Tokenize the documents. The tokenizer converts the list of documents into a format suitable for the model.

4. Embed the documents.

5. Generate embeddings for the list of documents. The **embed\_documents** function is called with the list of documents to get their embeddings.

6. Print the resulting embeddings. Each embedding is a vector representation of the corresponding document.

7. Install required packages: **pip install transformers torch embed\_list\_of\_documents.py**

## Refer to the following code: # embed\_list\_of\_documents.py

\# This code demonstrates how to embed a list of documents using the # HuggingFace Transformers library.

## from transformers import AutoTokenizer, AutoModel import torch import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## # 1. Load the pre-trained model and tokenizer # The model 'sentence-transformers/all-MiniLM-L6- #v2' is suitable for generating embeddings.

\# You can replace it with any other model available in HuggingFace. model\_name = "sentence-transformers/all-MiniLM-L6-v2" tokenizer = AutoTokenizer.from\_pretrained(model\_name) model = AutoModel.from\_pretrained(model\_name) # 2. Define a list of documents to be embedded # Each document is a string that will be transformed into a vector # representation.

## documents = [

"RAG is a powerful technique for combining retrieval with languag e models.",

"Document embeddings enable efficient semantic search.", "Transformers provide contextualized token representations."

## ] # 3. Tokenize the documents

\# The tokenizer converts the list of documents into a format # suitable for the model. def mean\_pooling(model\_output, attention\_mask):

token\_embeddings = model\_output.last\_hidden\_state input\_mask\_expanded = attention\_mask.unsqueeze(-1).expand(tok en\_embeddings.size())

return (token\_embeddings \* input\_mask\_expanded).sum(1) / input \_mask\_expanded.sum(1) # 4. Embed the documents def embed\_documents(docs):

encoded = tokenizer(docs, padding=True, truncation=True, return\_t ensors='pt')

with torch.no\_grad():

output = model(\*\*encoded)

return mean\_pooling(output, encoded['attention\_mask']) # 5. Generate embeddings for the list of documents # The embed\_documents function is called with the list of documents to # get their embeddings. embeddings = embed\_documents(documents) # 6. Print the resulting embeddings # Each embedding is a vector representation of the corresponding # document.

## for i, vec in enumerate(embeddings):

## print(f"Document {i+1} vector (first 5 dims): {vec[:5]}") Output:

**Document 1 vector (first 5 dims): tensor([-0.2326, 0.1575, 0.2014, -0.0072, -0.3706])**

**Document 2 vector (first 5 dims): tensor([-0.0191, 0.0753, 0.1106, 0.3735, 0.2065])**

**Document 3 vector (first 5 dims): tensor([-0.6854, 0.1885, 0.0701, -0.0921, 0.0231])**

## Embeddings using FAISS

**Facebook AI Similarity Search** (**FAISS**) is a high-performance library developed by Meta AI for efficient similarity search and clustering of dense vectors. In a RAG pipeline, FAISS plays a crucial role in storing and retrieving document embeddings for semantic search.

The workflow begins by generating embeddings, vector representations of text, using an embedding model such as OpenAI’s text-embedding models, Hugging Face Transformers, or **SentenceTransformers**. These embeddings are then stored in a FAISS index, which is optimized for fast nearestneighbour lookups in high-dimensional space.

When a user issues a query, the query text is embedded into a vector, and FAISS searches its index to find the most semantically similar document vectors.

By retrieving the most relevant documents based on meaning rather than keyword matches, FAISS enables highly accurate context retrieval for large knowledge bases.

**Recipe 43** This recipe demonstrates how to write a program for embedding using FAISS:

1. Load the pre-trained model. The model **all-MiniLM-L6-v2** is suitable for generating embeddings.

2. Define a list of documents to be embedded. Each document is a string that will be transformed into a vector representation.

3. Embed the documents. The **model.encode** method generates embeddings for the list of documents.

4. Create a FAISS index. The index will store the embeddings and allow for efficient similarity search.

5. Add embeddings to the FAISS index. The embeddings are added to the index for later retrieval.

6. Example query to search the FAISS index.

7. Search the index. The search method retrieves the k-nearest neighbors for the query vector.

8. Print the results. The results show the documents that are most similar to the query, along with their distances.

9. Install required packages: **pip install sentence-transformers faiss-cpu generate\_store\_embeddings\_using\_faiss.py**

## Refer to the following code: # generate\_store\_embeddings\_using\_faiss.py from sentence\_transformers import SentenceTransformer

import faiss import numpy as np import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load the pre-trained model

## # The model 'all-MiniLM-L6- v2' is suitable for generating embeddings. model = SentenceTransformer("all-MiniLM-L6-v2") # 2. Define a list of documents to be embedded # Each document is a string that will be transformed into a vector

\# representation.

## documents = ["RAG combines retrieval with generative models.", "FAISS enables fast similarity search.", "Embedding turns text into numeric vectors.", "Transformers are powerful for NLP tasks."] # 3. Embed the documents

\# The model.encode method generates embeddings for the list of # documents. embeddings = model.encode(documents, convert\_to\_numpy=True) # 4. Create a FAISS index # The index will store the embeddings and allow for efficient # similarity search. dimension = embeddings.shape[1] index = faiss.IndexFlatL2(dimension) # 5. Add embeddings to the FAISS index # The embeddings are added to the index for later retrieval. index.add(embeddings) # 6. Example query to search the FAISS index query = "How to search a vector embeddings?" query\_vector = model.encode([query]) k = 2 # top-k matches # 7. Search the index # The search method retrieves the k nearest neighbors for the query # vector.

## distances, indices = index.search(query\_vector, k) # 8. Print the results

\# The results show the documents that are most similar to the query # along with their distances. print(f"\nQuery: {query}") for i, idx in enumerate(indices[0]):

print(f"Match {i+1}: '{documents[idx]}' (distance: {distances[0] [i]:.4f})") Output:

**Query: How to search a vector embeddings?**

**Match 1: 'Embedding turns text into numeric vectors.' (distance: 1.0279) Match 2: 'FAISS enables fast similarity search.' (distance: 1.3194)**

## Embedding models for offline use

Embedding models for offline use allow RAG systems to generate vector representations of text without requiring continuous internet connectivity or reliance on cloud-based APIs. This approach is essential for scenarios involving sensitive data, restricted network environments, or cost optimization.

Offline embedding is typically achieved by downloading and running pre-trained models locally, using frameworks such as Hugging Face Transformers or **SentenceTransformers**. These models can process text directly on local hardware, ensuring data privacy and compliance with regulations. Once loaded, they can be used to embed documents, queries, or summaries into dense vectors for storage in a local vector database like FAISS or ChromaDB.

Running embeddings offline not only reduces latency but also gives developers full control over the model’s version, customization, and finetuning. This makes offline embedding a powerful choice for building self-contained, secure, and high-performance RAG pipelines

**Recipe 44** This recipe demonstrates how to write a program for using embedding models for offline use:

1. Load an offline, pre-trained **SentenceTransformer** model. This lightweight open-source model (**all-MiniLM-L6-v2**) runs locally, offering a good balance between speed and accuracy.

2. Load a pre-trained **SentenceTransformer** model. You can choose a model based on your requirements (speed, size, accuracy).

3. Prepare sample texts to generate embeddings.

4. Generate embeddings for sample texts. The **model.encode** method processes the texts and returns their embeddings.

5. Print the generated embeddings.

6. Install required packages: **pip install sentence-transformers embeddings\_offline\_using\_sentencetransformers.py**

## Refer to the following code: # embeddings\_offline\_using\_sentencetransformers.py # This script demonstrates how to use the SentenceTransformers

\# library to generate text embeddings offline. from sentence\_transformers import SentenceTransformer import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load an offline, pre-trained SentenceTransformer model # This lightweight open-source model ("all-MiniLM-L6-v2") runs locally, # offering a good balance between speed and accuracy model = SentenceTransformer("all-MiniLM-L6-v2") # 2. Sample texts to generate embeddings texts = [

"LangChain enables RAG pipelines.",

"Embedding converts text into vectors.",

"You can run models offline with SentenceTransformers."

## ] # 3. Generate embeddings for sample texts # The model.encode method processes the texts and returns their

\# embeddings embeddings = model.encode(texts) # 4. Print the generated embeddings for i, emb in enumerate(embeddings):

print(f"\nText {i+1}: {texts[i]}") print(f"Embedding shape: {emb.shape}") print(f"First 5 dimensions: {emb[:5]}")

## Output:

**Text 1: LangChain enables RAG pipelines. Embedding shape: (384,) First 5 dimensions: [-0.10397299 0.04662139 0.06613942 -0.043853 -0.11685354] Text 2: Embedding converts text into vectors. Embedding shape: (384,) First 5 dimensions: [ 0.01791174 -0.00639516 0.00353186 -0.00265993 0.06178101] Text 3: You can run models offline with SentenceTransformers. Embedding shape: (384,)**

**First 5 dimensions: [-0.03651717 -0.10334706 -0.05222886 0.02248381 0.01239715]**

## Customize the embedding function in LangChain

Customizing the embedding function in LangChain allows developers to customize how text is transformed into vector representations, enabling better alignment with domain-specific data, performance requirements, or infrastructure constraints. By default, LangChain integrates with popular embedding providers such as OpenAI, Hugging Face, and **SentenceTransformers**, but developers can override this with their own embedding logic.

This customization can involve switching to a preferred model, applying preprocessing steps like token normalization or stopword removal, batching large datasets for efficiency, or even incorporating multi-modal embeddings for handling both text and images. In practice, you define a custom class or function that implements LangChain’s embeddings interface, ensuring compatibility with vector stores such as FAISS or Chroma.

By customizing the embedding function, RAG pipelines gain flexibility in balancing accuracy, speed, privacy, and cost, making it possible to integrate proprietary models, optimize for specific languages, and adapt to diverse retrieval scenarios. This approach is especially valuable for specialized domains such as legal, medical, or financial applications where generic embeddings may fall short.

**Recipe 45** This recipe demonstrates how to write a program for customizing the embedding function in LangChain:

1. Create a custom embedding class that uses sentence transformers. This class implements the LangChain embeddings interface.

2. Define a list of documents to be embedded. Each document is a string that will be transformed into a vector representation.

3. Create an instance of the custom embedding function. This initializes the **SentenceTransformer** model for generating embeddings.

4. Create a FAISS vector store using a custom embedding function. The vector store will use the embeddings to allow for efficient similarity search.

5. Example query to search the vector store. This query will find documents similar to the input text based on their embeddings.

6. Print the results. The results show the documents that are most similar

to the query. 7. Install required packages: **pip install langchain sentence-transformers faisscpu custom\_embedding\_function\_using\_sentencetransformers.py**

## Refer to the following code:

\# custom\_embedding\_function\_using\_sentencetransformers.py # This code demonstrates how to create a custom embedding function using the Sentence Transformers library. from langchain.embeddings.base import Embeddings from typing import List from sentence\_transformers import SentenceTransformer from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Custom embedding class that uses Sentence Transformers # This class implements the LangChain Embeddings interface. class CustomSentenceTransformerEmbedding(Embeddings):

def \_\_init\_\_(self, model\_name: str = "all-MiniLM-L6-v2"): self.model = SentenceTransformer(model\_name)

def embed\_documents(self, texts: List[str]) -> List[List[float]]: return self.model.encode(texts).tolist()

def embed\_query(self, text: str) -> List[float]: return self.model.encode([text])[0].tolist()

\# 3. Define a list of documents to be embedded # Each document is a string that will be transformed into a vector # representation. docs = [

Document(page\_content="LangChain is powerful for building RA G."),

Document(page\_content="Embeddings turn text into vectors."),] # 4. Create an instance of the custom embedding function # This initializes the SentenceTransformer model for generating # embeddings. embedding\_fn = CustomSentenceTransformerEmbedding() # 5. Create a FAISS vector store using the custom embedding function # The vector store will use the embeddings to allow for efficient # similarity search. vector\_store = FAISS.from\_documents(docs, embedding=embedding \_fn) # 6. Example query to search the vector store # This query will find documents similar to the input text based on the ir # embeddings. query = "What is LangChain used for?" results = vector\_store.similarity\_search(query, k=1) # 7. Print the results # The results show the documents that are most similar to the query. for res in results:

print("Query:", query)

print("Match:", res.page\_content) Output: **Query: What is LangChain used for?**

**Match: LangChain is powerful for building RAG.**

## Batch embedding of large documents efficiently

Batch embedding large documents is a crucial step in building scalable and high-performance RAG systems. Instead of embedding each document individually, which can be time-consuming and resource-intensive, batch processing groups multiple text segments together for simultaneous transformation into vector representations.

This approach leverages the parallel processing capabilities of modern embedding models and significantly reduces processing time. Efficient batching also helps manage API rate limits, minimize network overhead, and reduce costs when working with paid embedding services. In practice, large documents are first split into smaller, semantically meaningful chunks to ensure embeddings capture relevant context. These chunks are then processed in batches, with results stored in vector databases like FAISS or Chroma for fast retrieval.

By embedding in batches, developers can handle massive data, ranging from gigabytes to terabytes, without overwhelming system resources, ensuring the RAG pipeline remains both responsive and cost-effective. This method is especially valuable when dealing with real-time ingestion pipelines, large-scale enterprise document repositories, or frequent content updates.

**Recipe 46** This recipe demonstrates how to write a program for batch embedding of large documents:

1. Define the embedding model. We are using **SentenceTransformer** for batch processing.

2. Create a large document. Simulating a large document by repeating a smaller text.

3. Split the large document into manageable chunks. **RecursiveCharacterTextSplitter** ensures that the document is broken into overlapping chunks small enough for the embedding model to handle efficiently.

4. Create the vector store with batched embeddings using FAISS for efficient similarity search.

5. Perform a similarity search. Searching for a specific query in the vector store.

6. Install required packages: **pip install langchain sentence-transformers faiss-cpu tqdm batch\_embedding\_large\_documents.py**

## Refer to the following code: # batch\_embedding\_large\_documents.py from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain.embeddings.base import Embeddings from langchain\_core.documents import Document from sentence\_transformers import SentenceTransformer from langchain\_community.vectorstores import FAISS from tqdm import tqdm import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Define the embedding model # Using SentenceTransformer for batch processing class BatchedSentenceTransformerEmbedding(Embeddings):

def \_\_init\_\_(self, model\_name: str = "all-MiniLM-L6- v2", batch\_size: int = 32):

self.model = SentenceTransformer(model\_name) self.batch\_size = batch\_size

def embed\_documents(self, texts):

embeddings = [] for i in tqdm(range(0, len(texts), self.batch\_size), desc="Embedd ing Batches"):

batch = texts[i: i + self.batch\_size] batch\_embeddings = self.model.encode(batch) embeddings.extend(batch\_embeddings)

return embeddings

def embed\_query(self, text):

return self.model.encode([text])[0] # 2. Create a large document # Simulating a large document by repeating a smaller text large\_text = "LangChain is powerful.\n" \* 50 # Simulate repetition # 3. Split the large document into manageable chunks # RecursiveCharacterTextSplitter ensures that the document is broken # into # overlapping chunks small enough for the embedding model to handle #efficiently. splitter = RecursiveCharacterTextSplitter(chunk\_size=200, chunk\_ove rlap=50) chunks = splitter.split\_text(large\_text) documents = [Document(page\_content=chunk) for chunk in chunks] # 4. Create the vector store with batched embeddings # Using FAISS for efficient similarity search embedding\_model = BatchedSentenceTransformerEmbedding() vectorstore = FAISS.from\_documents(documents, embedding=embed ding\_model) # 5. Perform a similarity search # Searching for a specific query in the vector store

![](images/page_163_equation_1.jpg)

## Output:

**Best Match: LangChain is powerful. LangChain is powerful. LangChain is powerful. LangChain is powerful. LangChain is powerful. LangChain is powerful. LangChain is powerful.**

**LangChain is powerful.**

## Embed only once and store persistently

One of the most efficient practices in building RAG pipelines is to embed documents only once and store those embeddings persistently. Embedding models can be computationally expensive, especially when working with large data, so repeatedly generating embeddings for the same data wastes both time and resources.

In this process, after a document is processed (split, normalized, and embedded into vectors), the resulting embeddings are stored in a persistent vector database such as FAISS or Chroma. These vector stores save both the numerical embedding and associated metadata, allowing future queries to be served instantly without re-computation.

This approach not only reduces latency but also minimizes costs when using paid embedding APIs. It ensures that updates to the vector store happen only when documents are added, removed, or modified, rather than on every search.

By embedding and persisting in the vectors, developers create a foundation for scalable and reliable semantic search, enabling RAG systems to handle large and evolving datasets without redundant processing.

**Recipe 47** This recipe demonstrates how to write a program to embed only once and store persistently. The program to store the embedding is as follows:

1. Create a large document and split it into chunks. This simulates a large document by repeating a phrase multiple times.

2. Split the large text into smaller chunks for embedding. This is necessary because large documents can be too big for embedding models.

3. Initialize the embedding model. This uses the **HuggingFaceEmbeddings** class to create embeddings for the text chunks.

4. Create a FAISS vector store from the embedded documents. The FAISS vector store enables fast similarity search across document embeddings.

5. Save the FAISS index to disk. This allows reusing the stored embeddings later without recomputation.

6. Create a FAISS vector store from the documents. The FAISS vector store will allow for efficient similarity searches on the embedded documents. Save the FAISS index to disk so that it can be reused later without needing to recompute the embeddings.

7. Install required packages: **pip install langchain faiss-cpu sentence-transformers embed\_and\_save.py**

## Refer to the following code: # embed\_and\_save.py

\# This script demonstrates how to create embeddings for a large document,

## from langchain.text\_splitter import RecursiveCharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document from langchain\_community. vectorstores import FAISS import os import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## # 1. Create a large document and split it into chunks # This simulates a large document by repeating a phrase

\# multiple times. large\_text = "Generative models laid the foundation for today’s LLMs.\n" \* 2 # 2. Split the large text into smaller chunks for embedding

\# This is necessary because large documents can be too big for # embedding models. splitter = RecursiveCharacterTextSplitter(chunk\_size=200, chunk\_ove rlap=50)

## chunks = splitter.split\_text(large\_text) documents = [Document(page\_content=chunk) for chunk in chunks] # 3. Initialize the embedding model # This uses the HuggingFaceEmbeddings class to create embeddings f

or # the text chunks. embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2") # 4. Create a FAISS vector store from the embedded documents # The FAISS vector store enables fast similarity search across document

## # embeddings vectorstore = FAISS.from\_documents(documents, embedding=embedding\_model) # 5. Save the FAISS index to disk # This allows reusing the stored embeddings later without recomputation. faiss\_index\_path = "embed\_faiss\_index"

vectorstore.save\_local(faiss\_index\_path)print("Embeddings created a nd saved to disk.")

## Output:

**Embeddings created and saved to disk.**

The following is the program to use stored embedding from previous program:

1. Initialize the embedding model. This uses the same embedding model as in the previous script to ensure compatibility.

2. Load the FAISS index from the saved path. This assumes the index was saved in the previous step.

3. Perform a similarity search. This query will find documents similar to the input text based on their embeddings. Refer to the following code: **load\_and\_search.py** # load\_and\_search.py # This script demonstrates how to load a saved FAISS index and # perform a similarity search. from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Initialize the embedding model # This uses the same embedding model as in the previous script # to ensure compatibility. embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2") # 2. Load the FAISS index from the saved path # This assumes the index was saved in the previous step. faiss\_index\_path = "embed\_faiss\_index" vectorstore = FAISS.load\_local(faiss\_index\_path, embedding\_model, allow\_dangerous\_deserialization=True) # 3. Perform a similarity search # This query will find documents similar to the input text # based on their embeddings. results = vectorstore.similarity\_search("What does Generative models do?", k=1) print("\nBest Match:", results[0].page\_content) Output: **Best Match: Generative models laid the foundation for today’s LLMs.**

**Generative models laid the foundation for today’s LLMs.**

# Embedding and metadata for better filtering

In a RAG pipeline, embeddings capture the semantic meaning of text, but they alone may not be enough to deliver precise results, especially when users need context-specific answers. By combining embeddings with metadata, we can enhance retrieval accuracy through semantic similarity and structured filtering.

Metadata refers to structured attributes associated with each document or chunk, such as author name, publication date, category, tags, or source type. While embeddings help find the related content, metadata enables us to filter results based on exact criteria.

Most vector stores, including FAISS or Chroma, support storing metadata alongside embeddings. This allows developers to execute hybrid queries that combine the strengths of semantic search with precise filtering. By emerging embedding-based similarity search with metadata constraints, RAG applications can deliver more relevant, domain-specific results, making the retrieval process both intelligent and context-aware.

**Recipe 48** This recipe demonstrates how to write a program to perform embedding and metadata for better filtering:

1. Create documents with metadata. These documents will be used to demonstrate metadata filtering in the FAISS vector store.

2. Initialize the embedding model. This uses the **HuggingFaceEmbeddings** class to create embeddings for the text chunks.

3. Create a FAISS vector store from the documents. FAISS vector store will allow for efficient similarity searches on the embedded documents.

4. Run a similarity search to retrieve the top-k most similar chunks for the query.

5. Query the vector store with metadata filtering. This query will find documents like the input text based on their embeddings and filter by metadata.

6. Print the results with metadata. This will display the content of the documents along with their metadata.

7. Install required packages: **pip install langchain faiss-cpu sentence-transformers embeddings\_with\_metadata\_filtering.py**

## Refer to the following code: # embeddings\_with\_metadata\_filtering.py # This script demonstrates how to create embeddings with metadata

\# filtering using FAISS. from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Create documents with metadata # These documents will be used to demonstrate metadata filtering # in the FAISS vector store. docs = [Document(page\_content="LangChain enables LLM applications.", metadata={"source": "docs/langchain.md", "topic": "LangChain"}), Document(page\_content="Hugging Face provides transformer models.", metadata={"source": "docs/huggingface.md", "topic": "Transformers"}), Document(page\_content="OpenAI offers GPT models for developers. ", metadata={"source": "docs/openai.md", "topic": "OpenAI"}),] # 2. Initialize the embedding model

\# This uses the HuggingFaceEmbeddings class to create embeddings f or # the text chunks. embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2") # 3. Create a FAISS vector store from the documents # The FAISS vector store will allow for efficient similarity # search on the embedded documents. vectorstore = FAISS.from\_documents(docs, embedding=embedding\_ model) # 4. Run a similarity search to retrieve the top-k most similar chunks # for the query. query = "How to use transformer models?" results = vectorstore.similarity\_search(query, k=2) # 5. Print the results with metadata # This will display the content of the documents along with # their metadata. print("\n=== Semantic Search with Metadata ===") for res in results: print(f"- Content: {res.page\_content}")

print(f" Metadata: {res.metadata}") Output:

**=== Semantic Search with Metadata === - Content: Hugging Face provides transformer models.**

**Metadata: {'source': 'docs/huggingface.md', 'topic': 'Transformers'} - Content: OpenAI offers GPT models for developers. Metadata: {'source': 'docs/openai.md', 'topic': 'OpenAI'}**

## Embed only summaries

In some RAG workflows, embedding entire documents can be inefficient, especially when the source text is lengthy, repetitive, or contains irrelevant sections. Instead, a more resource-efficient approach is to generate concise summaries of each document and embed only those summaries into the vector store.

This strategy reduces the storage footprint and speeds up retrieval, since the embedding represents only the most important information. Summaries can be generated using LLM-based summarization tools, extractive algorithms, or domain-specific heuristics. Once embedded, they still preserve the essential meaning of the original document, allowing the retrieval step to remain semantically accurate while avoiding noise from unimportant text. For example, instead of embedding an entire 50-page technical report, we might store a 500-word abstract that captures the core findings. At query time, the system retrieves the relevant summaries, which can then be expanded by referencing the original full text if needed.

Embedding only summaries is particularly useful when working with large corpora, resource-constrained environments, or datasets with high redundancy, making RAG pipelines faster, lighter, and more cost-effective without sacrificing relevance.

**Recipe 49** This recipe demonstrates how to write a program to embed only summaries:

1. Define several long-form documents that will be summarized. These serve as source texts for generating concise summaries, which will later be embedded into a FAISS vector store for semantic search.

2. Create documents with metadata. These documents will be used to demonstrate metadata filtering in the FAISS vector store.

3. Initialize the summarization pipeline. This uses a pre-trained model to generate summaries of the documents.

4. Generate summaries for the documents. This will create concise summaries for each document.

5. Create a FAISS vector store from the summaries. The FAISS vector store will allow for efficient similarity search on the embedded summaries.

6. Perform a semantic search on the vector store. This query will find documents similar to the input text based on their embeddings.

7. Print the results with summaries.

8. Install required packages: **pip install langchain faiss-cpu sentence-transformers transformers tqdm huggingface\_hub embed\_auto\_summaries.py** Refer to the following code: # embed\_auto\_summaries.py # This script demonstrates how to create embeddings with automatic # summaries using FAISS. from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document from langchain\_huggingface import HuggingFaceEmbeddings from transformers.pipelines import pipelinefrom sentence\_transformers import SentenceTransformer from typing import List import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Define several long-form documents that will be summarized. # These serve as source texts for generating concise summaries, # which will later be embedded into a FAISS vector store for semantic search. documents = [Document(page\_content=""" LangChain is an open-source framework that helps developers create applications powered by large language models (LLMs). It provides components and integrations to connect LLMs to external data, manage memory, and create agents.

## """), Document(page\_content="""

FAISS (Facebook AI Similarity Search) is a library that enables fast similarity search and clustering of dense vectors.

It's widely used in AI applications that need to search through vectorized text or image data efficiently.

## """), Document(page\_content="""

Transformers are a type of deep learning model that revolutionized N LP.

## Based on self-

attention, they allow for parallel processing and improved performanc e in text classification, translation, and more. """)

## ] # 2. Initialize the summarization pipeline # This uses a pre-#rained model to generate summaries of the documents.

summarizer = pipeline("summarization", model="sshleifer/distilbartcnn-12-6") # 3. Generate summaries for the documents # This will create concise summaries for each document. def generate\_summaries(docs: List[Document]) -> List[str]: summaries = [] for doc in docs: summary = summarizer(doc.page\_content, max\_length=50, min\_lengt h=20, do\_sample=False)[0]['summary\_text'] summaries.append(summary) return summaries summaries = generate\_summaries(documents)

## # 4. Create a FAISS vector store from the summaries # The FAISS vector store will allow for efficient similarity

\# search on the embedded summaries. embedding\_model = HuggingFaceEmbeddings(model\_name="all-

![](images/page_174_equation_2.jpg)

ding\_model, metadatas=[doc.metadata for doc in documents]) # 5. Perform semantic search on the vector store # This query will find documents similar to the input text # based on their embeddings.

## query = "What are transformers used for?" results = vectorstore.similarity\_search(query, k=1) # 6. Print the results with summaries

print("\nBest Match (from Summary):", results[0].page\_content) Output:

**Best Match (from Summary): Transformers are a type of deep learning model that revolutionized NLP . They allow for parallel processing and improved performance in text classification, translation, and more .**

## Noise-resistant embeddings with pre-normalization

In RAG systems, embeddings act as the bridge between a user query and relevant document chunks. However, real-world data is rarely clean; it will have typo errors, inconsistent casing, formatting artifacts, and sensor or OCR can also distort embedding quality, reducing retrieval accuracy. Pre-normalization is a technique that stabilizes embeddings before they enter similarity search or a downstream pipeline. Pre-normalization can be applied at various levels in RAG pipelines, as follows:

1. Implementation at the encoder output will ensure all embeddings have a uniform vector norm before being stored in a vector database.

2. On the query side, user queries' embeddings can be normalized before querying the RAG system.

3. It can be implemented at the model level to generate more stable embeddings.

**Recipe 50** This recipe demonstrates how to write a program to implement noiseresistant embeddings with pre-normalization:

1. Load a pre-trained **SentenceTransformer** model. This model is used to generate embeddings for sentences. The model is chosen for its balance between performance and speed.

2. Define a set of sentences with noise (punctuation, extra spaces, etc.). These sentences will be used to generate embeddings. The noise includes punctuation variations, extra spaces, and capitalization differences.

3. Define a normalization function; this function normalizes the embeddings to unit length.

4. Generate embeddings for the sentences, and the model encodes the sentences into dense vector representations.

5. Normalize the embeddings. This scales each embedding vector to unit length (L2 norm = 1), ensuring consistent magnitude and stable similarity comparisons.

6. Print the normalized embeddings.

7. Displaying the first 5 dimensions of each normalized embedding for brevity.

8. Install required packages: **pip install sentence-transformers numpy noiseresistantembeddings\_with\_prenormalization.py**

## Refer to the following code: # noiseresistantembeddings\_with\_prenormalization.py

## # This script demonstrates how to create noise-#resistant embeddings using pre-normalization.

from sentence\_transformers import SentenceTransformer import numpy as np import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load a pre-trained SentenceTransformer model # This model is used to generate embeddings for sentences. # The model is chosen for its balance between performance and speed. model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2") # 2. Define a set of sentences with noise (punctuation, extra #spaces, etc.) # These sentences will be used to generate embeddings. # The noise includes punctuation variations, extra spaces, and # capitalization differences.

## sentences = [

"Retrieval Augmented Generation (RAG) is an architecture!", "Retrieval Augmented Generation (RAG) is an architecture!!! ", # extra punctuation & spaces "RETRIEVAL AUGMENTED GENERATION (RAG) IS AN ARCHI TECTURE", # all caps

## ] # 3. Define a normalization function

\# This function normalizes the embeddings to unit length. def normalize(vecs: np.ndarray) -> np.ndarray: norms = np.linalg.norm(vecs, axis=1, keepdims=True) return vecs / norms # 4. Generate embeddings for the sentences

\# The model encodes the sentences into dense vector representations. embeddings = model.encode(sentences) # 5. Normalize the embeddings # Thisscales each embedding vector to unit length (L2 norm = 1), # ensuring consistent magnitude and stable similarity comparisons normalized\_embeddings = normalize(embeddings) # 6. Print the normalized embeddings # Displaying the first 5 dimensions of each normalized embedding for

## # brevity for i, vec in enumerate(normalized\_embeddings): print(f"Sentence {i+1} (norm={np.linalg.norm(vec):.2f}):") print(vec[:5], "...") # first 5 dims

## print() Output:

**Sentence 1 (norm=1.00): [-0.11171343 0.01787068 -0.02697249 0.0171152 -0.0706844 ] ... Sentence 2 (norm=1.00): [-0.11091074 0.01590041 -0.02369356 0.002776 -0.07597825] ... Sentence 3 (norm=1.00):**

**[-0.11298969 0.01687417 -0.04100865 0.02022843 -0.07349404] ...**

## Embedding chunk graphs

Embedding chunk graphs is an advanced technique for representing document segments (chunks) as interconnected nodes in a graph structure, then generating embeddings that capture not only each chunk’s local meaning but also its relationships to other chunks. This approach preserves both semantic similarity and document context flow, enabling retrieval systems to answer queries that require multi-hop reasoning or contextual

## linking.

This recipe embeds chunks independently using a **SentenceTransformer**, then constructs a graph by linking chunks whose embeddings exceed a cosine-similarity threshold. Nodes represent chunks, and edges indicate semantic similarity between their standalone embeddings. The graph is useful for exploration (finding related chunks, connectivity analysis, traversal), but the chunk embeddings themselves are not modified by graph structure in this recipe.

Not all queries need the most powerful (and costly) embedding model. This recipe demonstrates a two-stage retrieval approach: first, a lightweight local model (like **all-MiniLM-L6-v2**) quickly retrieves candidate documents; then, a higher-quality API-based model (such as OpenAI or Cohere embeddings) re-ranks the top candidates for improved accuracy and relevance.

**Recipe 51** This recipe demonstrates how to write a program to implement embedding chunk graphs:

1. Load text document.

2. Split text into chunks using **RecursiveCharacterTextSplitter** to create manageable text chunks.

3. Load a pre-trained **SentenceTransformer** model. This model is used to generate embeddings for the text chunks.

4. Create a graph of text chunks based on cosine similarity. Using **NetworkX** to create a graph where nodes are chunks and edges represent similarity.

5. Print the graph edges. Display the edges where the similarity is above the threshold.

6. Print the chunks. Display the text of each chunk for reference.

7. Install required packages: **pip install sentence-transformers networkx numpy embedding\_chunk\_graphs.py** Refer to the following code:

## # embedding\_chunk\_graphs.py

\# This script demonstrates how to create a graph of text chunks based # on their embeddings. from sentence\_transformers import SentenceTransformer from langchain\_text\_splitters import RecursiveCharacterTextSplitter import numpy as np import networkx as nx import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load text document

## text = """ RAG (Retrieval-

Augmented Generation) is a technique to improve LLM responses by retrieving relevant context from a knowledge base.

It involves steps like loading documents, splitting them into chunks, embedding, and storing in a vector database. Chunk embeddings help in semantic search.

You can also build a graph of chunks based on similarity, which can be used to find related topics and context paths.

## """ # 2. Split text into chunks

\# Using RecursiveCharacterTextSplitter to create manageable text chu nks.

![](images/page_179_equation_8.jpg)

## # 3. Load a pre-trained SentenceTransformer model

\# This model is used to generate embeddings for the text chunks. model = SentenceTransformer("all-MiniLM-L6-v2")

## embeddings = model.encode(chunks) # 4. Create a graph of text chunks based on cosine similarity # Using NetworkX to create a graph where nodes are chunks and edge

s # represent similarity. def cosine\_sim(vec1, vec2): return np.dot(vec1, vec2) / (np.linalg.norm(vec1) \* np.linalg.norm(ve c2)) threshold = 0.7 # similarity cutoff G = nx.Graph() for i, chunk in enumerate(chunks): G.add\_node(i, text=chunk) for i in range(len(chunks)): for j in range(i+1, len(chunks)): sim = cosine\_sim(embeddings[i], embeddings[j]) if sim >= threshold: G.add\_edge(i, j, weight=sim) # 5. Print the graph edges # Displaying edges with similarity above the threshold. print("Graph edges based on similarity >= 0.7:") for u, v, data in G.edges(data=True): print(f"Chunk {u} ↔ Chunk {v} | similarity: {data['weight']:.2f}") # 6. Print the chunks # Displaying the text of each chunk for reference. print("\nChunks:") for idx, c in enumerate(chunks): print(f"{idx}: {c}") Output: **Graph edges based on similarity >= 0.7: Chunks:**

**0: RAG (Retrieval-Augmented Generation) is a technique to improve LLM responses 1: by retrieving relevant context from a knowledge base. 2: It involves steps like loading documents, splitting them into chunks, 3: them into chunks, embedding, 4: and storing in a vector database. 5: Chunk embeddings help in semantic search. 6: You can also build a graph of chunks based on similarity, 7: which can be used to find related topics and context paths.** Choosing the right embedding strategy depends on your data type, domain, and constraints. The following table provides a quick way to decide what approach best fits your scenario:

| Situation | Recommended strategy | Why this works |
| --- | --- | --- |
| Data is general text (e.g., | Pre-trained general | Fast, cost-effective, and usually |
| FAQs, articles, product | embeddings | sufficient for generic use cases. |
| descriptions) |  |  |
| Data is highly specialized | Domain-specific or fine-tuned | Tight budget or have privacy |
| (e.g., legal, medical, financial) | embeddings | constraints. |
| Budget constraints or privacy | Offline/local models (e.g., all- | Avoids API costs and data- |
| constraints | MiniLM-L6-v2, bge-base) | sharing risks while offering reasonable performance. |
| Need maximum accuracy for | Hybrid or re-ranking pipelines | It combines the precision of dense |
| search or ranking | (e.g., dense + sparse retrieval, bge-reranker) | embeddings with the recall of keyword methods. |
| Multimodal data (text + | Multimodal embeddings (e.g., | Enables cross-domain search and |
| images/audio) | CLIP, BLIP, or OpenAI's multimodal models) | contextual understanding beyond text. |

## Conclusion

**Table 4.1**: Various approaches

In this chapter, we explored how embedding strategies form the backbone of semantic retrieval in RAG systems. By understanding the principles behind embeddings, their dimensionality, training considerations, and domain adaptation, we established how carefully chosen embeddings improve retrieval accuracy, scalability, and robustness.

With a strong foundation in embedding strategies, the next step is to examine how these embeddings are stored, managed, and efficiently queried. The following chapter, vector stores for semantic retrieval, will focus on the specialized databases and indexing techniques that make it possible to persist embeddings and enable fast, scalable semantic search in real-world RAG applications.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_182_image_11.jpg)

## Introduction

## CHAPTER 5

## Vector Stores for Semantic Retrieval

As the volume of digital information grows at an unprecedented pace, finding the right piece of knowledge quickly has become one of the greatest challenges in modern applications. Traditional keyword-based search engines rely on lexical matching, which often struggles when queries are phrased differently from the text they aim to retrieve.

This limitation is what gave rise to semantic retrieval, a paradigm where documents and queries are represented as vectors in a high-dimensional space, allowing similarity to be measured by meaning rather than exact words. At the core of this paradigm lie vector stores, specialized databases designed to store, index, and query embeddings efficiently.

Vector stores provide the essential infrastructure for RAG systems and other AI-powered applications. By embedding chunks of text (or even multimodal data like images and audio) into a vector space and indexing them, these stores enable fast and accurate retrieval that aligns with user intent.

## Structure

## In this chapter, we will cover the following topics: Software requirements FAISS vector store Load and query a persistent vector store Hybrid search with metadata filtering Batch embedding ChromaDB as a vector store Combine the vector store with document splitters Semantic search with auto-summarized chunks Async indexing for faster vector store creation Evaluate vector store retrieval performance Multi-vector retrieval using dense and sparse

## Objectives

By the end of this chapter, the readers will explore how vector stores serve as the backbone of semantic retrieval systems by efficiently storing, managing, and searching high-dimensional embeddings. The readers will build an understanding of the role vector databases play in enabling fast and accurate similarity searches, their integration with embedding models, and the trade-offs in scalability, indexing, and retrieval performance. Furthermore, they will gain clarity on how to select, implement, and optimize vector stores to power real-world semantic search and RAG applications.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

## Python: Python 3.13.3 version or higher

**LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

![](images/page_185_image_3.jpg)

<details>
<summary>image content</summary>

Figure 5.1 illustrates the vector stores:
</details>

Figure 5.1: Vector stores

## FAISS vector store

**Facebook AI Similarity Search** (**FAISS**) is one of the most widely used libraries for efficient similarity search and clustering of dense vectors. When working with RAG systems, FAISS serves as a powerful backend for storing and retrieving embeddings created from text documents. Unlike simple keyword search, FAISS allows queries to be matched based on semantic meaning, making it an essential component for building intelligent retrieval pipelines.

In this section, we explore how raw text documents can be transformed into embeddings and stored in a FAISS vector index. The workflow typically involves three steps:

1. **Document preparation**: Loading and preprocessing raw text into structured chunks suitable for embedding.

2. **Embedding generation**: Converting text chunks into high-dimensional vectors using a language model’s embedding function.

3. **Indexing in FAISS**: Storing the resulting vectors in a FAISS index that supports fast similarity search across large collections.

By leveraging FAISS, you can efficiently scale semantic search to millions of documents while maintaining high retrieval accuracy.

**Recipe 52** This recipe demonstrates how to create a FAISS vector store from text documents:

1. Prepare your text content. This content will be indexed in the FAISS vector store.

2. Convert texts to **Document** objects. This is necessary for LangChain to handle the text properly.

3. Load the **HuggingFaceEmbeddings** embedding model.

4. Create the FAISS vector store. This will index the documents using the specified embedding model.

5. Save the FAISS index to disk. This allows you to persist with the index and load it later without re-indexing.

6. Perform a similarity search. This will find the most relevant documents for a given query.

7. Install required packages: **pip install langchain faiss-cpu sentence-transformers faiss\_vector\_store\_from\_text.py**

## Refer to the following code: # faiss\_vector\_store\_from\_text.py # Step 1: import necessary libraries from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # Step 2: Prepare your text documents # These documents will be indexed in the FAISS vector store.

## texts = [

"Retrieval Augmented Generation enhances LLMs output by injecti ng external knowledge.",

"LangChain supports mult s including FAISS and Chroma.", "FAISS is a library for efficient similarity search.", "Embeddings transform text into numerical vector representations."

## ] # Step 3: Convert texts to Document objects

\# This is necessary for LangChain to handle the text properly. documents = [Document(page\_content=text) for text in texts] # Step 4: Load the embedding model # You can choose a different model if needed, but this one is # efficient for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="sentenc e-transformers/all-MiniLM-L6-v2") # Step 5: Create the FAISS vector store # This will index the documents using the specified embedding model. vectorstore = FAISS.from\_documents(documents, embedding\_model) # Step 6: Save the FAISS index to disk

\# This allows you to persist the index and load it later without # re-indexing.

## vectorstore.save\_local("chapter5\_faiss\_index") # Step 7: Perform a similarity search

\# This will find the most relevant documents for a given query. query = "What is LangChain?"

## results = vectorstore.similarity\_search(query, k=2) # Step 8: Output the results # This will print the content of the retrieved documents. for i, res in enumerate(results):

## print(f"Result {i+1}: {res.page\_content}")

8. Output the results. Print the content of the retrieved documents. Output: **Result 1: LangChain supports multiple vector stores including FAISS and Chroma. Result 2: FAISS is a library for efficient similarity search.**

# Load and query a persistent vector store

Once a vector store has been built and saved, the next crucial step is being able to reload it and query it efficiently. Persistent vector stores allow you to avoid re-embedding and re-indexing documents every time you run your application. Instead, you can directly load the stored FAISS, Chroma, or other supported vector indexes and immediately begin semantic retrieval. This process typically involves two main steps:

1. **Loading the store**: Re-initializing the vector database from disk or a remote location. During this step, both the vector index and associated metadata (such as document titles, sources, or IDs) are restored, ensuring that queries remain contextually meaningful.

2. **Querying the store**: Once loaded, the store can be queried using similarity search or hybrid retrieval methods. A query is embedded into

a vector, compared against the stored embeddings, and the closest matches are returned along with their metadata. This allows users to instantly retrieve relevant documents without rebuilding the index. Persistent vector stores are especially valuable in production settings where document collections are large and updates are infrequent.

**Recipe 53** This recipe demonstrates how to load and query a persistent vector store: 1. **Load a persistent vector store**: a. Load the **HuggingFaceEmbeddings** embedding model. b. Prepare your text documents. These documents will be indexed to the FAISS vector store. c. Create the FAISS vector store. This will index the documents using **HuggingFaceEmbeddings** embedding model. d. Save the FAISS index to disk. This allows you to persist with the index and load it later without re-indexing. e. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers load\_faiss\_vectorstore.py** Refer to the following code: # load\_faiss\_vectorstore.py from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document import os import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load the embedding model # You can choose a different model if needed, but this one is # efficient for many tasks. embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

## # 2. Prepare your text documents

\# These documents will be indexed in the FAISS vector store. documents = [

Document(page\_content="LangChain is a framework for building LLM-powered apps."),

Document(page\_content="FAISS is a vector database for fast simi larity search."),

Document(page\_content="Transformers from Hugging Face are w idely used in NLP."),] # 3. Create the FAISS vector store # This will index the documents using the specified embedding # model. vectorstore = FAISS.from\_documents(documents, embedding=embe dding\_model) # 4. Save the FAISS index to disk # This allows you to persist the index and load it later without # re-indexing. save\_dir = "chapter5\_faiss\_store" vectorstore.save\_local(folder\_path=save\_dir) print("Vector Store saved to:", save\_dir)

Output: **Vector Store saved to: chapter5\_faiss\_store** 2. **Query a persistent vector store:** a. Load the FAISS vector store. Ensure the FAISS index is already created and saved in the specified directory. b. Define your query. This is the question you want to answer using the retrieved context: **query\_faiss\_vectorstore.py** Refer to the following code: # query\_faiss\_vectorstore.py # This code snippet demonstrates how to query a FAISS vector store # using LangChain and Hugging Face embeddings.

from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load the FAISS vector store # Ensure the FAISS index is already created and saved in the # specified directory. embedding\_model = HuggingFaceEmbeddings(model\_name="all-

![](images/page_191_equation_1.jpg)

![](images/page_191_equation_2.jpg)

## # 2. Define your query

\# This is the question you want to answer using the retrieved # context. query = "What is LangChain?" results = vectorstore.similarity\_search(query, k=2) # 3. Output the results # This will print the content of the retrieved documents. print("\nTop Matches:") for i, doc in enumerate(results, start=1):

print(f"{i}. {doc.page\_content}") 3. Output the results. This will print the content of the retrieved documents. Output: **Top Matches:**

**1. LangChain is a framework for building LLM-powered apps.**

**2. Transformers from Hugging Face are widely used in NLP.**

## Hybrid search with metadata filtering

In many retrieval systems, returning semantically similar results is not enough; users often need to apply filters that restrict results based on specific document attributes. This is where metadata filtering becomes a powerful addition to vector search.

Metadata represents structured information about documents, such as:

**Source type:** E.g., website, research paper, customer email, or slack message.

**Author or creator:** E.g., employee name, department, or publication outlet.

**Date or time:** E.g., documents published after 2023, or only within the last month.

**Category or tags:** E.g., finance, legal, medical, or project-specific labels. By combining semantic similarity with metadata filters, retrieval becomes more precise and context aware. For example, a user searching the project roadmap could filter results to only include documents tagged with Q1 2025 or authored by the Product Team. This ensures that results are not only relevant in meaning but also aligned with the user’s contextual requirements.

**Recipe 54** This recipe demonstrates how to perform a hybrid search with metadata filtering:

1. Prepare your text documents. These documents will be indexed to the FAISS vector store. Each document can have metadata for filtering during search.

2. Load the **HuggingFaceEmbeddings** embedding model. You can choose a different model if needed, but this one is efficient for many tasks.

3. Create the FAISS vector store. This will index the documents using the specified embedding model.

4. Perform a hybrid search with metadata filtering. This will find the most relevant documents for a given query, considering both semantic similarity and metadata.

5. Install required packages: **pip install langchain faiss-cpu sentence-transformers hybrid\_search\_with\_metadata.py**

## Refer to the following code: # hybrid\_search\_with\_metadata.py from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS from langchain\_core.documents import Document from langchain\_core.documents import Document as LangchainDocument import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 2. Prepare your text documents # These documents will be indexed in the FAISS vector store. # Each document can have metadata for filtering during search.

## docs = [

LangchainDocument(page\_content="LangChain is a tool to build L LM applications.", metadata={"source": "intro", "topic": "LLM"}), LangchainDocument(page\_content="FAISS is used for vector simila rity search.", metadata={"source": "db", "topic": "Vector DB"}), LangchainDocument(page\_content="OpenAI provides GPT models.

## ",

metadata={"source": "api", "topic": "LLM"}), LangchainDocument(page\_content="FAISS and Chroma are vector databases.", metadata={"source": "db", "topic": "Vector DB"}),] # 2. Load the embedding model # You can choose a different model if needed, but this one is

## # efficient for many tasks.

embedding\_model = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2") # 4. Create the FAISS vector store # This will index the documents using the specified embedding model. vectorstore = FAISS.from\_documents(docs, embedding=embedding\_m odel) # 5. Perform a hybrid search with metadata filtering # This will find the most relevant documents for a given query, # considering both semantic similarity and metadata query = "Which tools help with semantic search?" results = vectorstore.similarity\_search(

query,

k=2, filter={"topic": "Vector DB"} # Hybrid filtering

## ) # 6. Output the results

\# This will print the content of the retrieved documents along with # their metadata. print("\n Hybrid Search Results (Semantic + Metadata):") for i, doc in enumerate(results, 1):

print(f"{i}. {doc.page\_content} | Metadata: {doc.metadata}") 6. Output the results. This will print the content of the retrieved documents along with their metadata.

## Output:

**Hybrid Search Results (Semantic + Metadata):**

**1. FAISS is used for vector similarity search. | Metadata: {'source': 'db', 'topic': 'Vector DB'}**

**2. FAISS and Chroma are vector databases. | Metadata: {'source': 'db', 'topic': 'Vector DB'}**

## Batch embedding

When working with small collections of documents, embedding and indexing them one by one may be sufficient. However, real-world applications often deal with massive documents with millions of articles, research papers, customer tickets, or enterprise documents that need to be processed efficiently. Embedding such large datasets requires a batching strategy to balance performance, memory usage, and reliability. Batch embedding involves splitting the corpus into manageable chunks, generating embeddings for each batch, and incrementally adding them to a vector store. This approach offers several benefits, which are as follows:

**Efficiency**: Processing documents in batches reduces repeated overhead and allows the use of optimized GPU/CPU resources.

**Scalability**: Large datasets can be handled without exhausting memory or hitting API rate limits.

**Fault tolerance**: If a batch fails, only a small portion of the dataset needs to be retried, rather than restarting the entire pipeline.

**Parallelization**: Batches can be distributed across multiple workers or machines for faster throughput.

## The workflow typically looks like the following:

1. **Preprocessing:** Split the raw corpus into text chunks and attach metadata.

2. **Batching**: Group chunks into batches (e.g., 100–1,000 at a time).

3. **Embedding**: Generate embeddings for each batch using a language model.

4. **Insertion**: Store the resulting vectors into the vector store incrementally. Batch embedding is essential in enterprise-grade RAG pipelines, where efficiency and scale matter as much as retrieval accuracy. By adopting this approach, you ensure that your system can handle large, evolving knowledge bases without compromising performance.

**Recipe 55** This recipe demonstrates how to batch-embed a large corpus into a vector store:

1. Define a custom embedding class for batching.

2. Prepare your large corpus of text documents.

3. Split **Documents** into **Chunks**. This step is crucial for large documents to ensure efficient embedding and indexing.

4. Save the vector store to disk. This allows for later retrieval without needing to re-embed the documents.

5. Load the vector store and perform a similarity search. This demonstrates how to retrieve documents similar to a query.

6. Install required packages: **pip install langchain faiss-cpu sentence-transformers tqdm batch\_embedding\_large\_content.py**

## Refer to the following code:

from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain.embeddings.base import Embeddings from langchain\_core.documents import Document from langchain\_community.vectorstores import FAISS from sentence\_transformers import SentenceTransformer from tqdm import tqdm import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## # 1. Define a custom embedding class for batching

class BatchedSentenceTransformerEmbedding(Embeddings):

def \_\_init\_\_(self, model\_name: str = "all-MiniLM-L6- v2", batch\_size: int = 64):

self.model = SentenceTransformer(model\_name) self.batch\_size = batch\_size

def embed\_documents(self, texts):

embeddings = [] for i in tqdm(range(0, len(texts), self.batch\_size), desc="Embeddi

## ng Batches"):

batch = texts[i:i + self.batch\_size] batch\_embeddings = self.model.encode(batch, show\_progress\_

bar=False)

embeddings.extend(batch\_embeddings)

return embeddings

def embed\_query(self, text):

return self.model.encode([text])[0]

## # 2. Prepare your large corpus of text documents # This is a simulated large dataset for demonstration purposes.

corpus = ["LangChain enables LLM applications.", "FAISS performs f

## ast

vector searches."] \* 10 # Simulated large dataset

documents = [Document(page\_content=doc) for doc in corpus]

\# 3. Split Documents into Chunks # This step is crucial for large documents to ensure efficient # embedding and indexing.

![](images/page_197_equation_13.jpg)

## for doc in documents: chunks = splitter.split\_text(doc.page\_content) chunked\_docs.extend([Document(page\_content=chunk) for chunk i

## n chunks])

## # 4. Create the FAISS vector store with batched embeddings

\# This will index the documents using the custom embedding model.

embedding\_model = BatchedSentenceTransformerEmbedding() vectorstore = FAISS.from\_documents(chunked\_docs, embedding=emb

## edding\_model)

## # 5. Save the vector store to disk # This allows for later retrieval without needing to # re-embed the documents

## vectorstore.save\_local("faiss\_large\_content\_index")

## # 6. Load the vector store and perform a similarity search # This demonstrates how to retrieve documents similar to a query.

vectorstore = FAISS.load\_local("faiss\_large\_content\_index", embeddi ng\_model,allow\_dangerous\_deserialization=True) results = vectorstore.similarity\_search("What does FAISS do?", k=2)

\# print the search results

for r in results:

print(r.page\_content)

7. Print the search results. Output: **FAISS performs fast vector searches. FAISS performs fast vector searches.**

## ChromaDB as vector store

ChromaDB is an open-source vector database designed specifically for machine learning and RAG workflows. Unlike general-purpose databases, ChromaDB is optimized for storing, querying, and managing embeddings, making it a natural choice for building intelligent applications that rely on semantic search.

What sets ChromaDB apart is its developer-friendly design and built-in persistence. It supports both in-memory mode for fast experimentation and persistent storage for production use, ensuring that vector indexes can be reused across sessions without re-embedding. ChromaDB also integrates seamlessly with popular machine learning frameworks and LLM

## ecosystems, making it highly accessible for developers. Its key features include:

**Ease of use**: A simple API for creating, updating, and querying collections of embeddings.

**Metadata support**: Store additional structured data (e.g., source, author, tags, timestamps) alongside embeddings for powerful filtering.

**Hybrid search capabilities**: Combine dense embeddings with metadata constraints for more precise retrieval.

**Persistence**: Save and reload collections for long-term use in production pipelines.

**Scalability**: Efficient indexing and querying that can handle large corpora. In a typical workflow, documents are split into chunks, converted into embeddings, and stored in a Chroma collection along with their metadata. Queries are then embedded and compared against stored vectors, returning the most semantically relevant results. Metadata filters can further refine results to ensure contextually accurate answers.

**Recipe 56** This recipe demonstrates how to use ChromaDB as a vector store:

1. Load a pre-trained **SentenceTransformer** model. This model is used to generate embeddings for the text documents.

2. Initialize ChromaDB as a vector store. This will create a local ChromaDB instance to store and retrieve embeddings.

3. Create some example documents, which will be added to the vector store.

4. Add documents to the vector store. This will generate embeddings for the documents and store them in ChromaDB.

5. Perform a similarity search. This will search for documents similar to the query based on their embeddings.

6. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers chromadb\_as\_vector\_store.py**

## Refer to the following code: # chromadb\_as\_vector\_store.py

\# This script demonstrates how to use ChromaDB as a vector store # for text embeddings.

## from langchain\_chroma import Chroma from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load a pre-trained SentenceTransformer model # This model is used to generate embeddings for the text documents. embeddings = SentenceTransformerEmbeddings(model\_name="all-MiniLM-L6-v2") # 2. Initialize ChromaDB as a vector store # This will create a local ChromaDB instance to store and retrieve # embeddings. persist\_directory = "./chroma\_db\_offline" vectorstore = Chroma(

collection\_name="offline\_collection", embedding\_function=embeddings, persist\_directory=persist\_directory

## ) # 3. Create some example documents # These documents will be added to the vector store. docs = [Document(page\_content="ChromaDB is an open-source vector database for AI applications.", metadata={"source": "wiki"}), Document(page\_content="LangChain helps developers build contex t-aware applications with LLMs.", metadata={"source": "wiki"}), Document(page\_content="Python is a popular programming langua

ge for AI and data science.", metadata={"source": "wiki"})] # 4. Add documents to the vector store

\# This will generate embeddings for the documents and store them # in ChromaDB. vectorstore.add\_documents(docs) print("Documents added and saved (offline).") # 5. Perform a similarity search # This will search for documents similar to the query based on # their embeddings. query = "Tell me about ChromaDB" results = vectorstore.similarity\_search(query, k=2) # 6. Print the search results # Displaying the results of the similarity search. print("\nSearch Results:") for i, doc in enumerate(results, start=1):

print(f"{i}. {doc.page\_content} (source: {doc.metadata['source']})") 7. Print the search results. Displaying the results of the similarity search.

Output: **Documents added and saved (offline). Search Results:**

## 1. ChromaDB is an open-source vector database for AI applications. (source: wiki)

## 2. ChromaDB is an open-source vector database for AI applications. (source: wiki)

# Combine the vector store with document splitters

A vector store is only as effective as the documents it contains. If documents are too large, embeddings may fail to capture fine-grained meaning; if they are too small, retrieval may lose coherence and context. This is where document splitters come in as tools that break down large text sources into manageable chunks before embedding and indexing them into a vector store. Document splitters ensure that each chunk balances semantic richness with retrieval precision. For example, splitting a lengthy research paper into 500–1,000 token segments allows each part to be embedded independently, enabling the retriever to surface exactly the section relevant to a query rather than returning the entire document.

When combined with a vector store, document splitters provide several advantages:

**Improved recall**: Queries can match against smaller, semantically dense chunks rather than competing with irrelevant sections of long documents.

**Context preservation**: Overlap between chunks ensures that continuity is maintained for long passages.

**Scalability**: Large corpora can be embedded incrementally, with each chunk stored efficiently in the vector index.

**Granular metadata**: Each chunk can carry its own metadata (e.g., section title, page number), making filtered searches more powerful. The typical workflow looks like the following:

1. **Load documents**: Import raw text, PDFs, or structured files.

2. **Split into chunks**: Use character-based, token-based, or semantic

## splitters for splitting. 3. Embed chunks: Convert each chunk into embeddings.

4. **Store in vector database**: Insert embeddings with metadata into the chosen vector store. This combination forms the foundation of robust RAG pipelines, ensuring that search results are both semantically accurate and contextually relevant. Instead of overwhelming the retriever with entire documents, splitting provides a fine-grained index that aligns better with natural language queries.

**Recipe 57** This recipe demonstrates how to combine vector store with document splitters:

1. Choose your file (PDF or TXT).

2. Load the document. Depending on the file type, we use different

## loaders.

3. Split the document into chunks. This will create smaller chunks of text for better processing and storage.

4. Load **SentenceTransformer** embeddings. This model is used to generate embeddings for the text chunks.

5. Initialize ChromaDB as a vector store. This will create a local ChromaDB instance to store and retrieve embeddings.

6. Add documents to the vector store. This will store the embeddings in ChromaDB.

7. Perform a similarity search. This will search for documents similar to the query based on their embeddings.

8. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers pypdf document\_split\_vector\_store.py**

## Refer to the following code: # document\_split\_vector\_store.py # This script demonstrates how to split a document into chunks and

\# store them in ChromaDB as a vector store. import os from langchain\_community.document\_loaders import PyPDFLoader, TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.vectorstores import Chroma from langchain\_huggingface import HuggingFaceEmbeddings import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Choose your file (PDF or TXT) file\_path = "RAG.pdf" # change to your file # 2. Load the document

\# Depending on the file type, we use different loaders.

## if file\_path.lower().endswith(".pdf"): loader = PyPDFLoader(file\_path) elif file\_path.lower().endswith(".txt"): loader = TextLoader(file\_path) else:

raise ValueError("Unsupported file type. Use PDF or TXT.") documents = loader.load() print(f"Loaded {len(documents)} pages from {file\_path}") # 3. Split the document into chunks # This will create smaller chunks of text for better processing # and storage.

## text\_splitter = RecursiveCharacterTextSplitter(chunk\_size=500, # characters per chunk chunk\_overlap=50 # overlap between chunks) docs = text\_splitter.split\_documents(documents) print(f"Split into {len(docs)} chunks.") # 4. Load SentenceTransformer embeddings

\# This model is used to generate embeddings for the text chunks. embeddings = SentenceTransformerEmbeddings(model\_name="all-MiniLM-L6-v2") # 5. Initialize ChromaDB as a vector store # This will create a local ChromaDB instance to store and retrieve # embeddings. persist\_directory = "./chapter5\_chroma\_db\_docs" vectorstore = Chroma.from\_documents(

documents=docs,

embedding=embeddings,

persist\_directory=persist\_directory) # 6. Add documents to the vector store

## # This will store the embeddings in ChromaDB. print("Documents stored in ChromaDB.") # 7. Perform a similarity search # This will search for documents similar to the query based on # their embeddings. query = "Explain RAG" results = vectorstore.similarity\_search(query, k=1) # 8. Display the search results print("\nSearch Results:") for i, doc in enumerate(results, start=1): print(f"{i}. {doc.page\_content.strip() [:200]}...") # Print first 200 characters of each result") 9. Display the search results. Output:

**Documents stored in ChromaDB.**

**Search Results:**

## 1. Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large

**language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and q...**

# Semantic search with auto-summarized chunks

One of the challenges in RAG pipelines is balancing granularity and context during retrieval. Splitting documents into small chunks improves recall, but smaller chunks may lose essential context, making responses fragmented or less meaningful. An effective solution is to pair chunks with their autogenerated summaries, enabling more accurate and context-rich semantic search. In this approach, each document chunk undergoes two parallel processes:

**Embedding the chunk**: The raw text is converted into embeddings and stored in the vector database.

**Generating a summary**: A concise summary is created for the chunk, capturing its key ideas in a compressed form. Both the original chunk and its summary can be embedded, stored, and linked through metadata. At query time, the retriever searches across not only the chunk embeddings but also the summary embeddings, increasing the chance of finding relevant context even if the user’s query vocabulary differs from the original text.

**Recipe 58** This recipe demonstrates how to write a program for semantic search with auto-summarized chunks:

1. Choose your file (PDF or TXT).

2. Load the document. Depending on the file type, we use different loaders.

3. Split the document into chunks. This will create smaller chunks of text for better processing and storage.

4. Initialize the summarization pipeline. This will summarize each chunk of text.

5. Create a list to hold summarized documents. Each summarized chunk

## will be stored as a Document object.

6. Summarize each chunk and create **Document** objects.

7. Load **SentenceTransformer** embeddings. This model is used to generate embeddings for the summarized chunks.

8. Initialize ChromaDB as a vector store. This will create a local ChromaDB instance to store and retrieve embeddings.

9. Add summarized documents to the vector store. This will store the

## embeddings in ChromaDB.

10. Query the vector store.

11. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers pypdf transformers semantic\_search\_auto\_summarized\_chunks.py** Refer to the following code:

## import os

from langchain\_community.document\_loaders import PyPDFLoader, TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.vectorstores import Chroma from langchain\_community.embeddings import SentenceTransformerEmbeddings from langchain\_core.documents import Document from langchain\_huggingface import HuggingFaceEmbeddings from transformers import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## # 1. Choose your file (PDF or TXT)

file\_path = "RAG.pdf" # Change to your file

\# 2. Load the document

if file\_path.lower().endswith(".pdf"):

loader = PyPDFLoader(file\_path) elif file\_path.lower().endswith(".txt"):

loader = TextLoader(file\_path)

## else:

raise ValueError("Unsupported file type. Use PDF or TXT.") documents = loader.load() print(f"Loaded {len(documents)} pages from {file\_path}")

\# 3. Split the document into chunks

text\_splitter = RecursiveCharacterTextSplitter(

chunk\_size=500,

chunk\_overlap=50) chunks = text\_splitter.split\_documents(documents) print(f"Split into {len(chunks)} chunks.")

## # 4. Initialize the summarization pipeline

summarizer = pipeline("summarization", model="facebook/bart-large-

## cnn")

## # 5. Create a list to hold summarized documents

summarized\_docs = []

## # 6. Summarize each chunk and create Document objects

for chunk in chunks:

try:

summary\_text = summarizer(chunk.page\_content, max\_length=4 0, min\_length=10, do\_sample=False)[0]['summary\_text']

except Exception: summary\_text = "Summary not available" summarized\_docs.append(Document(page\_content=chunk.page\_content, metadata={"summary": summary\_text, "source": chunk.metadata.get("source", "unknown")})

) print("Summaries added to chunks.") # 7. Load SentenceTransformer embeddings embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") # 8. Initialize ChromaDB as a vector store persist\_directory = "./chroma\_db\_summarized" vectorstore = Chroma.from\_documents(

documents=summarized\_docs, embedding=embeddings, persist\_directory=persist\_directory

## )

## # 9. Add summarized documents to the vector store

print("Stored summarized chunks in ChromaDB.")

\# 10. Query the vector store

## query = "Explain RAG" results = vectorstore.similarity\_search(query, k=3)

\# 11. Display search results

print("\nSearch Results:") for i, doc in enumerate(results, start=1):

print(f"{i}. SUMMARY: {doc.metadata.get('summary')}") print(f" CONTENT: {doc.page\_content.strip()[:200]}...\n") 12. Display search results.

## Input:

**RAG.pdf** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate**

## Output:

**Stored summarized chunks in ChromaDB.**

**Search Results:**

## 1. SUMMARY: Retrieval Augmented Generation (RAG) is an

**architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual**

**CONTENT: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large**

**language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and q...**

## 2. SUMMARY: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models

**(LLMs) with a retrieval system to enhance the factual accuracy, contextual**

**CONTENT: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large**

**language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and q...**

## 3. SUMMARY: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models

**(LLMs) with a retrieval system to enhance the factual accuracy, contextual**

**CONTENT: Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large**

**language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and q...**

## Async indexing for faster vector store creation

Building a vector store from a large collection of documents can be computationally expensive and time-consuming, especially when embedding is generated through models. Sequential pipelines, loading a document, generating embeddings, and inserting them into the vector store one at a time, quickly become a bottleneck. To overcome this challenge, we can adopt asynchronous (async) indexing, a technique that parallelizes tasks to accelerate vector store creation.

Async indexing leverages concurrency to handle multiple embedding requests simultaneously. Instead of waiting for each document to be processed before moving on to the next, the system batches or pipelines tasks such that I/O operations (like API calls) and CPU-bound preprocessing (like splitting and cleaning documents) overlap in execution. This can dramatically reduce the total indexing time, especially for large corpora. Key benefits of async indexing include:

**Speed**: Multiple embeddings can be generated in parallel, reducing bottlenecks.

**Efficiency**: CPU and network resources are better utilized by overlapping tasks.

**Scalability**: Large datasets can be processed faster without linearly increasing indexing time.

**Fault tolerance**: Failed tasks can be retried independently without halting the entire pipeline.

## The workflow typically looks like the following:

1. **Load documents**: Gather raw text files, PDFs, or web pages.

2. **Split into chunks**: Apply document splitters to prepare text segments.

3. **Async embedding requests**: Send concurrent embedding requests to the model or API.

4. **Store results**: Insert vectors and metadata into the vector store incrementally.

**Recipe 59** This recipe demonstrates how to write a program for async indexing for faster vector store creation: 1. Define constants for the script. These constants include directories for input files, the vector store, and the embedding model.

2. Function to chunk text into smaller pieces. This function takes a string and splits it into chunks of a specified size with some overlap.

3. Write an asynchronous file reading function. This function reads a file asynchronously using an event loop and returns its content as a string.

4. Process the file asynchronously. This function reads a file and chunks its content.

5. Write a main function to gather all files and process them asynchronously. It collects all text files, processes them, and stores the resulting chunks in a vector store.

6. Print the number of files found and start processing them asynchronously.

7. Flatten the list of lists into a single list of chunks. This combines all the chunks from each file into one list.

8. Print the total number of chunks created.

9. Create a vector store using Chroma and the Hugging Face embeddings. This initializes the vector store with the processed text chunks.

10. Print a success message indicating the vector store has been created.

11. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers async\_indexing\_for\_speed.py**

## Refer to the following code: # async\_indexing\_for\_speed.py import os import glob import asyncio from typing import List from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_chroma import Chroma import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

\# 1. Define constants for the script INPUT\_DIR = "documents" # Folder containing text files PERSIST\_DIR = "chapter5\_chroma\_store" # Chroma DB folder EMBED\_MODEL = "all-MiniLM-L6-v2" # Fast embedding model CHUNK\_SIZE = 500 CHUNK\_OVERLAP = 50 # 2. Function to chunk text into smaller pieces def chunk\_text(text: str, size: int, overlap: int) -> List[str]: """Split text into chunks.""" chunks = [] start = 0 while start < len(text): end = min(len(text), start + size) chunks.append(text[start:end]) start += size - overlap return chunks # 3. Asynchronous file reading function async def read\_file(path: str) -> str: """Read file asynchronously.""" loop = asyncio.get\_event\_loop() return await loop.run\_in\_executor(None, lambda: open(path, "r", enco ding="utf-8").read()) # 4. Asynchronous processing of files async def process\_file(path: str) -> List[str]: """Read and chunk file.""" text = await read\_file(path) return chunk\_text(text, CHUNK\_SIZE, CHUNK\_OVERLAP) # 5. Main function to gather all files and process them asynchronously async def main(): files = glob.glob(os.path.join(INPUT\_DIR, "\*.txt")) if not files:

print("No supported files found.")

## return

\# 6. Print the number of files found and start processing them # asynchronously print(f"Found {len(files)} files. Processing asynchronously...") results = await asyncio.gather(\*(process\_file(f) for f in files)) # 7. Flatten the list of lists into a single list of chunks all\_chunks = [chunk for chunks in results for chunk in chunks] # 8. Print the total number of chunks created print(f"Total chunks: {len(all\_chunks)}") # 9. Create a vector store using Chroma and the HuggingFace embeddi ngs

![](images/page_214_equation_3.jpg)

## embeddings) db.add\_texts(all\_chunks)

\# 10. Print a success message indicating the vector store has been # created

![](images/page_214_equation_6.jpg)

## asyncio.run(main())

12. Print the number of files found and start processing them asynchronously.

13. Print the total number of chunks created.

14. Print a success message indicating the vector store has been created. Output: **Found 1 files. Processing asynchronously... Total chunks: 2 Vector store created successfully.**

## Evaluate vector store retrieval performance

Building a vector store is only the first step; ensuring that it retrieves accurate, relevant, and efficient results is equally critical. Without systematic evaluation, it is difficult to know whether your retrieval pipeline is serving high-quality context for downstream tasks like question answering or summarization.

Evaluating vector store retrieval performance involves both quantitative metrics and qualitative inspection. The goal is to measure how well the retriever surfaces documents that match a user’s intent, and how efficiently it does so at scale.

**Recipe 60** This recipe demonstrates how to evaluate vector store retrieval performance:

1. **Define constants**: This program uses a persistent directory created in the last recipe.

2. **Define evaluation data**: This is a list of queries and expected answers to evaluate the vector store's retrieval performance.

3. **Load the vector store**: This initializes the Chroma vector store with the specified directory and embedding model.

4. **Evaluate the vector store's retrieval performance**: This iterates through the evaluation data, performs similarity searches, and checks if the expected answer is present in the retrieved results.

5. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers evaluate\_vector\_store\_retrieval\_performance.py**

## Refer to the following code: # evaluate\_vector\_store\_retrieval\_performance.py import time from langchain\_community.vectorstores import Chroma from langchain\_community.embeddings import HuggingFaceEmbeddings

## # 1. define constants # This is a persistent directory created in last recipe PERSIST\_DIR = "chapter5\_chroma\_store" EMBED\_MODEL = "all-MiniLM-L6-v2" K = 3 # 2. Define evaluation data

\# This is a list of queries and expected answers to evaluate the # vector store's retrieval performance EVAL\_DATA = [{"query": "What is RAG?", "answer": "RAG"}, {"query": "What is the purpose of vector stores?", "answer": "vector stores"},

## ] # 3. Load the vector store

\# This initializes the Chroma vector store with the specified # directory and embedding model

## embeddings =

HuggingFaceEmbeddings(model\_name=EMBED\_MODEL) db = Chroma(persist\_directory=PERSIST\_DIR, embedding\_function=embeddings) # 4. Evaluate the vector store's retrieval performance # This iterates through the evaluation data, performs # similarity searches, and checks if the expected answer # is present in the retrieved results

## correct = 0 latencies = [] for example in EVAL\_DATA: query, expected = example["query"], example["answer"] start = time.time()

results = db.similarity\_search(query, k=K) latency = time.time() - start

## latencies.append(latency)

retrieved\_texts = " ".join([doc.page\_content for doc in results]) if expected.lower() in retrieved\_texts.lower():

## correct += 1 print(f"\nQuery: {query}") print(f"Expected answer keyword: {expected}") print(f"Top-{K} Retrieved: {[doc.page\_content[:50]+'...' for doc in

results]}") print(f"Correct? {' ' if expected.lower() in retrieved\_texts.lower() else ' '}") print(f"Latency: {latency:.3f}s") # 5. Print evaluation summary # This calculates and prints the accuracy of the retrieval # performance and the average latency accuracy = correct / len(EVAL\_DATA) avg\_latency = sum(latencies) / len(latencies)

![](images/page_217_equation_4.jpg)

6. Print evaluation summary. This calculates and prints the accuracy of the retrieval performance and the average latency.

## Output:

**Query: What is RAG? Expected answer keyword: RAG Top-3 Retrieved: ['Retrieval Augmented Generation (RAG) is an archite...', 'Retrieval Augmented Generation (RAG) is an archite...', 'Retrieval Augmented Generation (RAG) is an archite...'] Correct? Latency: 0.137s**

**Query: What is the purpose of vector stores?**

**Expected answer keyword: vector stores**

**Top-3 Retrieved: [' mitigates this by augmenting the generation proce...', ' mitigates this by augmenting the generation proce...', ' mitigates this by augmenting the generation proce...']**

**Correct?**

**Latency: 0.017s**

**==== Evaluation Summary ====**

**Accuracy@3: 0.50**

**Average Latency: 0.077s**

# Multi-vector retrieval using dense and sparse

No single retrieval strategy is perfect. Dense retrieval, powered by embeddings, excels at capturing semantic meaning, allowing queries to match documents even if the wording differs. Sparse retrieval, on the other hand, uses traditional keyword-based techniques that ensure exact term matches but struggle with paraphrasing or synonyms.

To overcome the limitations of using either approach in isolation, modern retrieval systems adopt multi-vector retrieval, which combines dense (semantic) vectors and sparse (lexical) vectors into a hybrid pipeline. This dual strategy provides the best of both worlds:

**Dense retrieval (embeddings)**: Captures contextual meaning, paraphrases, and concept similarity.

**Sparse retrieval (keywords)**: Preserves precision for exact matches, rare terms, and domain-specific jargon.

**Recipe 61** This recipe demonstrates how to write a program for multi-vector retrieval using dense and sparse: 1. Define documents for retrieval. This is a text that will be used for both dense and sparse retrieval.

2. Create a dense retriever using Hugging Face embeddings.

3. Create a sparse retriever using BM25.

4. Create an ensemble retriever combining both dense and sparse retrievers.

5. Test the ensemble retriever with a query.

6. Install required packages: **pip install langchain langchain-community chromadb sentencetransformers rank-bm25 multivector\_retrieval\_dense\_sparse.py**

## Refer to the following code: # multivector\_retrieval\_dense\_sparse.py from langchain\_community.retrievers import BM25Retriever from langchain\_chroma import Chroma from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.runnables import RunnableParallel from operator import itemgetter import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # ----------------------------- # 1. Define documents # ----------------------------- docs = [

"Artificial intelligence is the simulation of human intelligence by

machines.", "Deep learning is a subset of machine learning using neural

networks.", "Machine learning enables computers to learn from data without

explicit programming.", "Reinforcement learning is based on rewards and punishments.",]

## # ----------------------------- # 2. Dense Retriever (Chroma + HF Embeddings)

![](images/page_220_equation_1.jpg)

docs,

embedding=embeddings,

persist\_directory="./chroma\_multi"

![](images/page_220_equation_5.jpg)

## # 3. Sparse Retriever (BM25) # ----------------------------- sparse\_retriever = BM25Retriever.from\_texts(docs) sparse\_retriever.k = 2 # ----------------------------- # 4. Ensemble Retriever using LCEL # ----------------------------- parallel\_retriever = RunnableParallel(

![](images/page_220_equation_7.jpg)

![](images/page_220_equation_8.jpg)

) def combine\_results(results, weights=(0.5, 0.5)): dense\_docs = results["dense"] sparse\_docs = results["sparse"] # Add weighted scores in metadata for d in dense\_docs: d.metadata["score"] = weights[0] for s in sparse\_docs: s.metadata["score"] = weights[1]

merged = dense\_docs + sparse\_docs

\# Deduplicate using document content

unique = {}

for doc in merged:

key = doc.page\_content.strip() if key not in unique:

unique[key] = doc

else:

\# Keep document with higher score if doc.metadata["score"] > unique[key].metadata["score"]:

unique[key] = doc

\# Convert back to list and sort by score

return sorted(unique.values(), key=lambda x: x.metadata["score"], reverse=True) # ----------------------------- # 5. Query # ----------------------------- query = "What are neural networks?" results = parallel\_retriever.invoke({"query": query}) final\_docs = combine\_results(results) # ----------------------------- # 6. Print Results # ----------------------------- print(f”Query: {query}\n”) for i, doc in enumerate(final\_docs, start=1):

print(f"Result {i}: {doc.page\_content}") 7. Print the results of the query.

## Output:

**Query: What are neural networks?**

**Result 1: Deep learning is a subset of machine learning using** **neural networks. Result 2: Reinforcement learning is based on rewards and punishments.**

## Conclusion

In this chapter, we explored how vector stores form the foundation of semantic retrieval. By transforming documents into embeddings and storing them in specialized databases, we enable systems to retrieve information based on meaning rather than keywords. We examined different strategies, such as persistence, metadata filtering, hybrid search, batch indexing, and multi-vector retrieval, that allow vector stores to evolve from simple repositories into powerful, production-grade knowledge systems. The key takeaway is that vector stores are not just storage layers; they are intelligent retrieval engines that bridge raw document collections with user intent. With the right combination of chunking, embeddings, filtering, and evaluation, vector stores can deliver results that are both accurate and context-aware, serving as the backbone of any RAG pipeline. However, building a vector store is only half the journey. As data sets grow larger and queries become more complex, retrieval must remain fast, scalable, and efficient.

The next chapter, efficient retrieval from vector store, will focus on the techniques that optimize performance, covering strategies such as indexing structures, caching, and query optimization. By mastering both semantic accuracy and retrieval efficiency, you will be able to design RAG systems that are not only intelligent but also capable of handling real-world demands at scale.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_223_image_0.jpg)

## CHAPTER 6

# Efficient Retrieval from Vector Store

## Introduction

As datasets grow in both size and complexity, the effectiveness of a RAG system depends not only on the quality of embeddings and vector stores but also on the efficiency of retrieval. A wellstructured vector database can hold millions of high-dimensional vectors, but retrieving relevant results within milliseconds requires specialized retrieval techniques. Efficient retrieval ensures that query performance remains fast, accurate, and scalable even if the volume of stored data increases.

This chapter explores practical methods for achieving efficient retrieval in vector stores. We will examine how indexing strategies, dimensionality reduction, **approximate nearest neighbor** (**ANN**) algorithms, and hybrid approaches can dramatically improve query speed without significantly sacrificing accuracy. Additionally, we will cover caching, memory optimization, and cold–hot storage strategies that balance performance with cost efficiency.

**Structure**

In this chapter, we will cover the following topics:

Software requirements
Approximate nearest neighbor indexing
Apply chunk size optimization
Cache frequent queries
Re-ranking with cross-encoders
Distributed indexing for scale
Evaluate and tune retrieval parameters
Dimensionality reduction for compact storage
Partitioning by topic
Adaptive chunking for different content types
Cold vs. hot storage separation

**Objectives** By the end of this chapter, the readers will be able to explain strategies and techniques for achieving fast, scalable, and accurate retrieval from vector stores, as it focuses on optimizing similarity search through indexing methods, approximate nearest neighbor algorithms, and hybrid approaches that combine dense and sparse signals. Readers will learn how to balance retrieval speed, precision, and resource efficiency, equipping them with practical knowledge to design and implement high-performance retrieval pipelines for real-world semantic search and RAG applications.

**Software requirements**

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

**Python**: Python 3.13.3 version or higher

**LangChain**: 1.0.5

**LLM model**: Ollama’s llama3.2:3b

**Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

Figure 6.1 illustrates the retrieval system:

![](images/page_226_image_0.jpg)

Figure 6.1: Retrieval

**Approximate nearest neighbor indexing**

Finding the exact nearest neighbors can be computationally expensive; ANN uses specialized data structures and algorithms to quickly approximate the closest matches. Popular ANN techniques include **hierarchical navigable small world** (**HNSW**) graphs, FAISS indexes, and Annoy trees.

**Recipe 62** This recipe demonstrates how to implement ANN indexing:

1. Generate random vectors for the database and queries. This simulates a scenario where we have a database of vectors, and we want to query them.

2. Create a FAISS index using a flat index for simplicity, which is suitable for small datasets.

3. Add vectors to the index. This step indexes the vectors in the database.

4. Perform a search.

5. Install required packages: **pip install faiss-cpu ann\_indexing\_withfaiss.py** Refer to the following code: # ann\_indexing\_withfaiss.py import numpy as np import faiss # pip install faiss-cpu # 1. Generate random vectors for database and queries # This simulates a scenario where we have a database of vectors

\# and we want to query them d = 64

\# dimension of vectors

nb = 1000

\# database size

nq = 5

\# number of queries

np.random.seed(42) xb = np.random.random((nb, d)).astype('float32') xq = np.random.random((nq, d)).astype('float32') # 2. Create a FAISS index # Using a flat index for simplicity, which is suitable for # small datasets index = faiss.IndexFlatL2(d) print("Is trained:", index.is\_trained) # 3. Add vectors to the index # This step indexes the vectors in the database index.add(xb) print("Total vectors indexed:", index.ntotal) # 4. Perform a search k = 5

\# number of nearest neighbors distances, indices = index.search(xq, k) # 5. Print the results # This will show the indices of the nearest neighbors and their # distances for each query vector print("Query Results (indices):") print(indices) print("Query Results (distances):")

print(distances) 6. Print the results. This will show the indices of the nearest neighbors and their distances for each query vector. Output: **Is trained: True Total vectors indexed: 1000 Query Results (indices): [[502 606 234 85 162] [650 699 444 636 408] [432 629 451 148 601] [515 38 733 629 612] [303 919 33 769 307]] Query Results (distances):**

**[[6.099058 6.650052 6.803897 6.9097624 6.9527254] [6.225289 6.4456444 6.5882893 6.5965033 6.91004 ] [6.649529 7.715449 7.8666945 7.918375 7.98004 ] [6.9578114 6.9743586 7.126389 7.2978797 7.492543 ] [5.6874714 6.157484 6.350458 6.787052 6.847723 ]]**

**Apply chunk size optimization**

In RAG, large documents are split into smaller pieces (chunks) before being embedded and stored in a vector database. Chunk size optimization is the process of choosing the right length for these chunks. If the chunk is too small, retrieval may return fragments with little context, and if the chunk is too large, embeddings become less precise, retrieval slows down, and irrelevant information may be included in the retrieval. Optimal chunk size balances context completeness with retrieval accuracy, often ranging between 300–800 tokens depending on the use case and the model’s context window. Techniques like sliding windows or semantic splitting further refine chunking by preserving meaning across boundaries.

**Recipe 63** This recipe demonstrates how to implement chunk size optimization:

1. Load your text document. Ensure you have a text file named **RAG.txt** in the same directory.

2. Initialize the embedding model using a **HuggingFace** model for embeddings.

3. Test different chunk sizes. This will help us find the optimal chunk size for our use case.

4. Loop through different chunk sizes to see their impact on retrieval. a. Split the documents into chunks using **RecursiveCharacterTextSplitter** to handle different chunk sizes. b. Create a FAISS vector store with the chunks. This will index the chunks for similarity search. c. Perform a similarity search. This will retrieve the top-k chunks similar to a given query.

5. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers chunk\_size\_optimization.py** Refer to the following code: # chunk\_size\_optimization.py from langchain.text\_splitter import RecursiveCharacterTextSplitter from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load your text document # Ensure you have a text file named "RAG.txt" in the same directory loader = TextLoader("RAG.txt") documents = loader.load() # 2. Initialize the embedding model # Using a HuggingFace model for embeddings

![](images/page_229_equation_1.jpg)

\# 3. Test different chunk sizes # This will help us find the optimal chunk size for our use case chunk\_sizes = [200, 500, 1000] # 4. Loop through different chunk sizes to see their impact on # retrieval for size in chunk\_sizes:

print(f"\n Testing with chunk size = {size}")

\# 4a. Split the documents into chunks # Using RecursiveCharacterTextSplitter to handle different chunk # sizes

splitter = RecursiveCharacterTextSplitter(

chunk\_size=size, chunk\_overlap=50 # keep some overlap for context) chunks = splitter.split\_documents(documents) print(f"Total Chunks Created: {len(chunks)}") # 4b. Create a FAISS vector store with the chunks # This will index the chunks for similarity search vectorstore = FAISS.from\_documents(chunks, embedding\_model)

\# 4c. Perform a similarity search # This will retrieve the top-k chunks similar to a given query query = "What is RAG?" results = vectorstore.similarity\_search(query, k=3)

print("Top Results:") # 5. Print the top results for the query for i, r in enumerate(results, 1):

print(f"{i}. {r.page\_content[:150]}...")

6. Print the top results for the query. Input:

**RAG.txt** is the input file which is to be used for the program, and the following is the file content: **Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.**

**Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-specific knowledge. RAG mitigates this by augmenting the generation process with real-time retrieval from external knowledge sources.**

**Traditional generative models laid the foundation for today’s LLMs. They helped us understand how to model processes represent knowledge, user input and generate data. However, they are now mostly replaced or augmented by deep learning-based transformer models, which offer greater accuracy, coherence, and scalability.** Output: **Testing with chunk size = 200 Total Chunks Created: 6 Top Results:**

## 1. Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance t...

## 2. the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system....

## 3. Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-s...

**Testing with chunk size = 500**

**Total Chunks Created: 3**

**Top Results:**

## 1. Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance t...

## 2. Traditional generative models rely solely on internal parameters for producing responses, which limits their ability to provide up-to-date or domain-s...

## 3. Traditional generative models laid the foundation for todayâ€™s LLMs. They helped us understand how to model processes represent knowledge, user input...

**Testing with chunk size = 1000**

**Total Chunks Created: 1**

**Top Results:**

## 1. Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance t...

**Cache frequent queries**

Many retrieval requests in RAG systems are repetitive, such as common customer questions or recurring knowledge lookups. To avoid redundant computation, the system can cache frequent queries along with their corresponding embeddings and retrieval results. By serving answers directly from the cache:

Latency is reduced, as no fresh embedding or vector search is needed.

Compute costs drop, since expensive retrieval operations are skipped.

User experience improves, with near-instant responses for repeated queries. The cache can be periodically refreshed or invalidated to ensure results remain up to date with the latest knowledge base.

**Recipe 64** This recipe demonstrates how to perform caching of frequent queries:

1. Load your text document. Ensure you have a text file named **chapter6\_sample\_doc.txt** in the same directory.

2. Initialize the embedding model using a **HuggingFace** model for embeddings.

3. Split the documents into chunks using **RecursiveCharacterTextSplitter** to handle different chunk sizes.

4. Create a FAISS vector store with the chunks. This will index the chunks for similarity search.

5. Implement caching for frequent queries. Using a simple dictionary to cache results.

6. Function to perform a search with caching.

7. Check if the query is in cache.

8. If not in cache, perform the search. This will retrieve the top-k chunks similar to the given query.

9. Store the results in the cache.

10. Test the caching mechanism with some queries. You can replace these queries with any relevant to your document.

11. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers cache\_frequent\_queries.py** Refer to the following code: # cache\_frequent\_queries.py from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader

import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load your text document # Ensure you have a text file named "chapter6\_sample\_doc.txt" in the # same directory loader = TextLoader("chapter6\_sample\_doc.txt") documents = loader.load() # 2. Initialize the embedding model # Using a HuggingFace model for embeddings

![](images/page_232_equation_1.jpg)

\# 3. Split the documents into chunks # Using RecursiveCharacterTextSplitter to handle different chunk sizes splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_overlap=50) chunks = splitter.split\_documents(documents) # 4. Create a FAISS vector store with the chunks # This will index the chunks for similarity search vectorstore = FAISS.from\_documents(chunks, embedding\_model) # 5. Implement caching for frequent queries # Using a simple dictionary to cache results query\_cache = {} # dictionary to store {query: results} # 6. Function to perform search with caching def search\_with\_cache(query, k=3):

\# 6a. Check if the query is in cache

if query in query\_cache:

print(f"Cache Hit: Returning cached results for '{query}'") return query\_cache[query]

\# 6b. If not in cache, perform the search

\# This will retrieve the top-k chunks similar to the given query

![](images/page_232_equation_8.jpg)

\# 6c. Store the results in the cache

query\_cache[query] = results

return results # 7. Test the caching mechanism with some queries # You can replace these queries with any relevant to your document queries = ["What is machine learning?",

"What is AI?",

"What is machine learning?", # repeated

"Applications of machine learning",

"What is AI?"

\# repeated

] # 8. Loop through the queries and print the results for q in queries:

results = search\_with\_cache(q) print(f"Top Result: {results[0].page\_content[:100]}...\n") 12. Loop through the queries and print the results.

Input: **chapter6\_sample\_doc.txt** is the input file which is to be used for the program, and the following is the file content: **Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include learning, reasoning, and self-correction. Applications of AI include expert systems, speech recognition, and computer vision. Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow computers to learn from and make predictions based on data. ML algorithms improve automatically through experience. It is widely used in spam detection, recommendation engines,**

**and predictive analytics. Deep Learning is a specialized branch of machine learning that uses neural networks with many layers (deep architectures). It is especially powerful for tasks like image recognition, natural language processing, and speech recognition. Natural Language Processing (NLP) is the ability of a machine to understand, interpret, and generate human language. Common applications include chatbots, machine translation, and**

**sentiment analysis. Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finance: Fraud detection, risk assessment, and automated trading. - Retail: Personalized recommendations, inventory management, and customer support chatbots.**

**- Autonomous Vehicles: Self-driving cars rely on AI for navigation, object detection, and decision-making.**

Output: **Cache Miss: Running similarity search for 'What is machine learning?' Top Result: Machine Learning (ML) is a subset of AI that focuses on the development o algorithms that algorithms that**

**allow co... Cache Miss: Running similarity search for 'What is AI?'**

**Top Result: Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especia...**

**Cache Hit: Returning cached results for 'What is machine learning?'**

**Top Result: Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow co...**

**Cache Miss: Running similarity search for 'Applications of machine learning' Top Result: Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, d...**

**Cache Hit: Returning cached results for 'What is AI?'**

**Top Result: Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especia...**

**Re-ranking with cross-encoders**

Initial retrieval from a vector store often brings back a mix of highly relevant and loosely related chunks. To improve precision, a cross-encoder can be used for re-ranking. Unlike bi-encoders that generate embeddings independently, cross-encoders take the query and candidate passage together as input and directly compute a relevance score. Since they model the full interaction between query and text, cross-encoders achieve higher accuracy in ranking results. However, they are computationally heavier, so they are typically applied only to the top-k retrieved candidates rather than the full corpus. This extra step ensures that the LLM receives the most contextually aligned information, reducing noise and improving the overall quality of responses in an RAG pipeline.

**Recipe 65** This recipe demonstrates how to implement re-ranking with cross-encoders:

1. Load your text document. Ensure you have a text file named **chapter6\_sample\_doc.txt** in the same directory.

2. Initialize the embedding model using a **HuggingFace** model for embeddings.

3. Split the documents into chunks using **RecursiveCharacterTextSplitter** to handle different chunk sizes.

4. Create a FAISS vector store with the chunks. This will index the chunks for similarity search.

5. Perform a similarity search, as this will retrieve the top-k chunks similar to a given query.

6. Re-rank using the cross-encoder, and initialize the cross-encoder model.

7. Prepare pairs for the cross-encoder, and create pairs of (query, document) for re-ranking.

8. Get scores from the cross-encoder, as this will score each document based on its relevance to the query.

9. Combine results with scores, and zip the initial results with their corresponding scores.

10. Re-rank the results based on scores, and sort the results by score in descending order.

11. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers reranking\_with\_crossencoders.py** Refer to the following code: # reranking\_with\_crossencoders.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.document\_loaders import TextLoader from sentence\_transformers import CrossEncoder import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load your text document # Ensure you have a text file named "chapter6\_sample\_doc.txt" in # the same directory loader = TextLoader("chapter6\_sample\_doc.txt") documents = loader.load() # 2. Initialize the embedding model # Using a HuggingFace model for embeddings

![](images/page_235_equation_11.jpg)

\# 3. Split the documents into chunks # Using RecursiveCharacterTextSplitter to handle different # chunk sizes splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_overlap=50) chunks = splitter.split\_documents(documents)

\# 4. Create a FAISS vector store with the chunks # This will index the chunks for similarity search vectorstore = FAISS.from\_documents(chunks, embedding\_model) # 5. Perform a similarity search # This will retrieve the top-k chunks similar to a given query query = "What are the applications of machine learning?" initial\_results = vectorstore.similarity\_search(query, k=5) # 6. Print initial results # These are the results before re-ranking print("\nInitial FAISS Results:") for r in initial\_results:

print("-", r.page\_content[:100], "...") # 7. Re-Rank using Cross-Encoder # Initialize the Cross-Encoder model cross\_encoder = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2") # 8. Prepare pairs for Cross-Encoder # Create pairs of (query, document) for re-ranking pairs = [(query, r.page\_content) for r in initial\_results] # 9. Get scores from Cross-Encoder # This will score each document based on its relevance to the query scores = cross\_encoder.predict(pairs) # 10. Combine results with scores # Zip the initial results with their corresponding scores scored\_results = list(zip(initial\_results, scores))

\# 11. Re-Rank the results based on scores # Sort the results by score in descending order reranked = sorted(scored\_results, key=lambda x: x[1], reverse=True) # 12. Print the re-ranked results # Display the top results after re-ranking print("\nRe-Ranked Results (Cross-Encoder):") for doc, score in reranked:

print(f"Score: {score:.4f} | {doc.page\_content[:100]}...")

12. Print initial results. These are the results before re-ranking.

13. Print the re-ranked results. Display the top results after re-ranking. Input: **chapter6\_sample\_doc.txt** is the input file which is to be used for the program, and the following is the file content: **Artificial Intelligence (AI) is the simulation of human intelligence processes by** **machines, especially computer systems. These processes include learning, reasoning, and self-correction.**

**Applications of AI include expert systems, speech recognition, and computer vision. Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow computers to learn from and make predictions based on data. ML algorithms improve automatically through experience. It is widely used in spam detection, recommendation engines, and predictive analytics.**

**Deep Learning is a specialized branch of machine learning that uses neural networks with many layers (deep architectures). It is especially powerful for tasks like image recognition, natural language processing, and speech recognition.**

**Natural Language Processing (NLP) is the ability of a machine to understand, interpret, and generate human language. Common applications include chatbots, machine translation, and sentiment analysis. Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finance: Fraud detection, risk assessment, and automated trading. - Retail: Personalized recommendations, inventory management, and customer support chatbots.**

**- Autonomous Vehicles: Self-driving cars rely on AI for navigation, object detection, and decision-making.** Output: **Initial FAISS Results: - Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, d ... - Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow co ... - Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especia ...**

**- Deep Learning is a specialized branch of machine learning that uses neural networks with many layer ...**

**Re-Ranked Results (Cross-Encoder):**

**Score: 9.0629 | Applications of Machine Learning and AI are diverse:**

**- Healthcare: AI helps in disease detection, d...**

**Score: 7.0553 | Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow co...**

**Score: 6.0113 | Deep Learning is a specialized branch of machine learning that uses neural networks with many layer...**

**Score: 1.7071 | Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especia...**

**Distributed indexing for scale**

As data grows to millions or billions of vectors, a single machine may not be able to handle storage or retrieval efficiently. Distributed indexing addresses this by sharding the vector index across multiple nodes or servers. Each node stores and searches a portion of the data, and the results are combined to form the final retrieval output.

This approach enables horizontal scaling, fault tolerance, and faster query handling in large-scale RAG systems.

**Recipe 66** This recipe demonstrates how to implement distributed indexing for scale:

1. Initialize the embedding model using **HuggingFaceEmbeddings** to convert text into vector embeddings.

2. Split documents into chunks using **RecursiveCharacterTextSplitter** to handle different chunk sizes.

3. Create a FAISS vector store for each document. Each worker/node will build its own FAISS index.

4. Merge the vector stores into a distributed index. This simulates a distributed indexing scenario.

5. Perform a similarity search on the distributed index. This will retrieve the top-k chunks similar to a given query.

6. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers** **distributed\_indexing.py** Refer to the following code: # distributed\_indexing.py import os from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain.text\_splitter import RecursiveCharacterTextSplitter from langchain\_community.document\_loaders import TextLoader import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Initialize the embedding model # Using HuggingFaceEmbeddings to convert text into vector embeddings

![](images/page_239_equation_1.jpg)

\# 2. Split documents into chunks # Using RecursiveCharacterTextSplitter to handle different chunk sizes data\_files = ["chapter6\_data\_part1.txt", "chapter6\_data\_part2.txt", "chapter6\_data\_part3.txt"] vectorstores = [] # 3. Create a FAISS vector store for each document # Each worker/node will build its own FAISS index for file in data\_files:

loader = TextLoader(file) # Load each document

docs = loader.load()

![](images/page_239_equation_5.jpg)

chunks = splitter.split\_documents(docs) # Split the documents into chunks # Create a FAISS vector store with the chunks # This will index the chunks for similarity search vs = FAISS.from\_documents(chunks, embedding\_model) vectorstores.append(vs) # 4. Merge the vector stores into a distributed index # This simulates a distributed indexing scenario main\_index = vectorstores[0] for vs in vectorstores[1:]:

main\_index.merge\_from(vs) # 5. Perform a similarity search on the distributed index # This will retrieve the top-k chunks similar to a given query query = "Explain the applications of Artificial Intelligence." results = main\_index.similarity\_search(query, k=3)

\# 6. Print the results from the distributed index # Display the top results from the distributed index print("\nTop Results from Distributed Index:") for r in results:

print("-", r.page\_content[:100], "...") 7. Print the results from the distributed index. Display the top results from the distributed index.

Input: These are the following three input files with there contents which are to be used for the program: **chapter6\_data\_part1.txt Artificial Intelligence (AI) is the ability of machines to simulate human intelligence. It includes processes such as learning, reasoning, and problem-solving. The primary goal of AI is to create systems that can perform tasks that normally require human intelligence, such as visual perception, speech recognition, decision-making, and language translation. chapter6\_data\_part2.txt Machine Learning (ML) is a subset of Artificial Intelligence that enables systems to automatically learn and improve from experience without being explicitly programmed. It relies on algorithms and statistical models to analyze data and make predictions. Deep Learning is a specialized branch of ML that uses artificial neural networks with multiple layers. Deep Learning excels in image recognition, speech processing, and natural language understanding. chapter6\_data\_part3.txt AI and Machine Learning have transformed multiple industries. In healthcare, AI assists in disease diagnosis and personalized treatment. In finance, AI is used for fraud detection, automated trading, and credit scoring. In retail, AI powers recommendation engines and chatbots for customer support. Autonomous vehicles rely on AI for navigation, object detection, and decision-making. Natural Language Processing (NLP) enables applications like machine translation and sentiment analysis.** Output: **Top Results from Distributed Index: - Artificial Intelligence (AI) is the ability of machines to simulate human intelligence. It includes ... - AI and Machine Learning have transformed multiple industries.**

**In healthcare, AI assists in disease ... - Machine Learning (ML) is a subset of Artificial Intelligence that enables systems to automatically ...**

**Evaluate and tune retrieval parameters**

Efficient retrieval depends not only on the index but also on the parameters controlling it. Factors such as the number of retrieved results (top-k), similarity threshold, distance metric, and reranking strategies can significantly influence both accuracy and speed.

**Recipe 67** This recipe demonstrates how to write a program to evaluate and tune retrieval parameters:

1. Load the document.

2. Initialize the embedding model.

3. Build the vector store with the specified chunk size and overlap. This function will be used to create a vector store for evaluation.

4. Define evaluation queries. These queries will be used to evaluate the retrieval performance.

5. Evaluate the vector store. This function will run the evaluation using the vector store and the predefined queries.

6. Tune parameters and evaluate. Iterate over different chunk sizes, overlaps, and **top\_k** values to find the best configuration.

7. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers evaluate\_tune\_retrieval.py** Refer to the following code: # evaluate\_tune\_retrieval.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.document\_loaders import TextLoader import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load the document loader = TextLoader("chapter6\_sample\_doc.txt") docs = loader.load() # 2. Initialize the embedding model

![](images/page_241_equation_11.jpg)

\# 3. Build the vector store with specified chunk size and overlap # This function will be used to create the vector store for

\# evaluation def build\_vectorstore(chunk\_size=300, overlap=50):

![](images/page_242_equation_1.jpg)

p)

chunks = splitter.split\_documents(docs)

return FAISS.from\_documents(chunks, embedding\_model) # 4. Define evaluation queries # These queries will be used to evaluate the retrieval performance eval\_queries = {

"What is Artificial Intelligence?": "AI is the ability of machines

to simulate human intelligence.", "Explain Deep Learning.": "Deep Learning uses neural networks with

multiple layers.", "Applications of AI in healthcare.": "AI assists in disease

diagnosis and personalized treatment."} # 5. Evaluate the vector store def evaluate(vectorstore, top\_k=3):

correct = 0

total = len(eval\_queries)

for query, expected in eval\_queries.items():

results = vectorstore.similarity\_search(query, k=top\_k) retrieved\_texts = " ".join([r.page\_content for r in results]) if expected.lower().split()[0] in retrieved\_texts.lower(): # simple keyword match

correct += 1

return correct / total # accuracy score # 6. Tune parameters and evaluate chunk\_sizes = [200, 300, 500] overlaps = [20, 50, 100] top\_ks = [2, 3, 5] best\_score = 0 best\_params = None for cs in chunk\_sizes:

for ov in overlaps:

![](images/page_242_equation_16.jpg)

![](images/page_242_equation_17.jpg)

if score > best\_score:

best\_score = score best\_params = (cs, ov, k) # 7. Output the best parameters found

print("\nBest Parameters Found:") print(f"Chunk Size={best\_params[0]}, Overlap={best\_params[1]}, top\_k= {best\_params[2]} with Accuracy={best\_score:.2f}") 8. Output the best parameters found.

Input: **chapter6\_sample\_doc.txt** is the input file which is to be used for the program, and the following is the file content: **Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include learning, reasoning, and self-correction. Applications of AI include expert systems, speech recognition, and computer vision. Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow computers to learn from and make predictions based on data. ML algorithms improve automatically through experience. It is widely used in spam detection, recommendation engines,**

**and predictive analytics. Deep Learning is a specialized branch of machine learning that uses neural networks with many layers (deep architectures). It is especially powerful for tasks like image recognition, natural language processing, and speech recognition. Natural Language Processing (NLP) is the ability of a machine to understand, interpret, and generate human language. Common applications include chatbots, machine translation, and**

**sentiment analysis. Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finance: Fraud detection, risk assessment, and automated trading. - Retail: Personalized recommendations, inventory management, and customer support chatbots. - Autonomous Vehicles: Self-driving cars rely on AI for navigation, object detection, and decision-making.**

Output: **Documents stored in ChromaDB. Chunk=200, Overlap=20, top\_k=2 → Accuracy=1.00**

![](images/page_244_equation_0.jpg)

![](images/page_244_equation_1.jpg)

![](images/page_244_equation_2.jpg)

![](images/page_244_equation_3.jpg)

![](images/page_244_equation_4.jpg)

![](images/page_244_equation_5.jpg)

![](images/page_244_equation_6.jpg)

![](images/page_244_equation_7.jpg)

![](images/page_244_equation_8.jpg)

![](images/page_244_equation_9.jpg)

![](images/page_244_equation_10.jpg)

![](images/page_244_equation_11.jpg)

![](images/page_244_equation_12.jpg)

![](images/page_244_equation_13.jpg)

![](images/page_244_equation_14.jpg)

![](images/page_244_equation_15.jpg)

![](images/page_244_equation_16.jpg)

![](images/page_244_equation_17.jpg)

![](images/page_244_equation_18.jpg)

![](images/page_244_equation_19.jpg)

![](images/page_244_equation_20.jpg)

![](images/page_244_equation_21.jpg)

**Chunk=500, Overlap=50, top\_k=5 → Accuracy=1.00 Chunk=500, Overlap=100, top\_k=2 → Accuracy=1.00**

![](images/page_244_equation_23.jpg)

![](images/page_244_equation_24.jpg)

**Best Parameters Found:**

**Chunk Size=200, Overlap=20, top\_k=2 with Accuracy=1.00**

**Dimensionality reduction for compact storage**

High-dimensional embeddings (e.g., 768–1536 dimensions) can be costly to store and slow to search at scale. Dimensionality reduction techniques compress these vectors into a lowerdimensional space while preserving most of their semantic meaning.

This reduces memory utilization, speeds up retrieval, and lowers infrastructure costs. For very large-scale RAG deployments, dimensionality reduction becomes a key optimization to keep storage compact and queries efficient.

**Recipe 68** This recipe demonstrates how to write a program for dimensionality reduction for compact storage:

1. Load your text document, and ensure you have a text file named **chapter6\_sample\_doc.txt** in the same directory.

2. Split the documents into chunks using **CharacterTextSplitter** to handle different chunk sizes.

3. Initialize the embedding model using a **HuggingFace** model for embeddings.

4. Reduce dimensionality using **singular value decomposition** (**SVD**). Set the target dimension, ensuring it does not exceed the number of samples or features.

5. Create a FAISS index with the reduced embeddings. FAISS requires float32 type for indexing.

6. Perform a similarity search. This will retrieve the top-k chunks similar to a given query.

7. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers scikit-learn embedding\_dimensionality\_reduction.py** Refer to the following code: # embedding\_dimensionality\_reduction.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_text\_splitters import CharacterTextSplitter from langchain\_community.document\_loaders import TextLoader from sklearn.decomposition import TruncatedSVD import numpy as np import faiss import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load your text document loader = TextLoader("chapter6\_sample\_doc.txt") docs = loader.load() # 2. Split the documents into chunks splitter = CharacterTextSplitter(chunk\_size=200, chunk\_overlap=50) chunks = splitter.split\_documents(docs) # 3. Initialize the embedding modelembeddings = HuggingFaceEmbeddings # (model\_name="all-MiniLM-L6-v2") original\_embeddings = embeddings.embed\_documents([c.page\_content for c in chunks]) print(f"Original dim: {len(original\_embeddings[0])}, Chunks: {len(original\_embeddings)}")

\# 4. Reduce dimensionality using SVD target\_dim = 128 max\_possible\_dim = min(len(original\_embeddings), len(original\_embeddings[0])) # cannot exceed samples/features safe\_dim = min(target\_dim, max\_possible\_dim) svd = TruncatedSVD(n\_components=safe\_dim, random\_state=42) reduced\_embeddings = svd.fit\_transform(original\_embeddings) actual\_dim = reduced\_embeddings.shape[1] print(f"Reduced dim: {actual\_dim}") # 5. Create a FAISS index with the reduced embeddings index = faiss.IndexFlatL2(actual\_dim) # match the actual reduced dimension index.add(np.array(reduced\_embeddings).astype("float32")) print(f"FAISS Index contains {index.ntotal} vectors.") # 6. Perform a similarity search query = "Applications of AI in healthcare" query\_emb = embeddings.embed\_query(query) query\_emb\_reduced = svd.transform([query\_emb]) D, I = index.search(np.array(query\_emb\_reduced).astype("float32"), k=2) # 7. Print the results print("\nQuery:", query) print("Retrieved Chunks:") for idx in I[0]:

print("-", chunks[idx].page\_content[:150], "...") 8. Print the results.

Input: **chapter6\_sample\_doc.txt** is the input file which is to be used for the program, and the following is the file content: **Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include learning, reasoning, and self-correction. Applications of AI include expert systems, speech recognition, and computer vision. Machine Learning (ML) is a subset of AI that focuses on the development of algorithms that allow computers to learn from and make predictions based on data. ML algorithms improve automatically through experience. It is widely used in spam detection, recommendation engines,**

**and predictive analytics. Deep Learning is a specialized branch of machine learning that uses neural networks with many layers (deep architectures). It is especially powerful for tasks like image recognition,**

**natural language processing, and speech recognition.**

**Natural Language Processing (NLP) is the ability of a machine to understand, interpret, and generate human language. Common applications include chatbots, machine translation, and sentiment analysis. Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finance: Fraud detection, risk assessment, and automated trading. - Retail: Personalized recommendations, inventory management, and customer support chatbots.**

**- Autonomous Vehicles: Self-driving cars rely on AI for navigation, object detection, and decision-making.** Output: **Original dim: 384, Chunks: 5 Reduced dim: 5 FAISS Index contains 5 vectors. Query: Applications of AI in healthcare Retrieved Chunks: - Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finan ... - Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include lear ...**

**Partitioning by topic** When a knowledge base spans diverse domains, storing all embeddings in a single index can reduce retrieval precision. Partitioning by topic organizes documents into separate indexes or logical partitions based on subject matter (e.g., finance, healthcare, legal). Queries are first routed to the most relevant partition before a similarity search is performed. This reduces noise, improves accuracy, and speeds up retrieval by narrowing the search space. Topic-aware partitioning is especially useful in large, heterogeneous RAG systems where domainspecific context is critical.

**Recipe 69** This recipe demonstrates how to write a program to implement partitioning by topic:

1. Load your text document. Ensure you have a text file named **chapter6\_sample\_doc.txt** in the same directory.

2. Split the documents into chunks using **CharacterTextSplitter** to handle different chunk sizes.

3. Initialize the embedding model using a **HuggingFace** model for embeddings.

4. Cluster embeddings using K-means. Choose the number of topics based on your data; this can be tuned.

5. Partition chunks by topic, and create a dictionary to hold chunks for each topic.

6. Create FAISS indices for each topic partition. This allows efficient searching within each topic.

7. Perform a similarity search for a query. This will retrieve the top-k chunks similar to a given query.

8. Determine the topic of the query using K-means.

9. Search within the topic partition. Retrieve the FAISS index and corresponding chunk indices for the identified topic.

10. Install required packages: **pip install langchain langchain-community sentence-transformers faiss-cpu scikit-learn partitioning\_by\_topic.py** Refer to the following code: # partitioning\_by\_topic.py from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import CharacterTextSplitter from langchain\_huggingface import HuggingFaceEmbeddings from sklearn.cluster import KMeans import faiss import numpy as np import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load your text document loader = TextLoader("chapter6\_sample\_doc.txt") docs = loader.load() # 2. Split the documents into chunks splitter = CharacterTextSplitter(chunk\_size=200, chunk\_overlap=50) chunks = splitter.split\_documents(docs) # 3. Initialize the embedding model embeddings = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2") chunk\_texts = [c.page\_content for c in chunks] chunk\_embeddings = embeddings.embed\_documents(chunk\_texts) print(f"Created {len(chunks)} chunks with {len(chunk\_embeddings[0])}-dim embeddings") # 4. Cluster embeddings using KMeans

num\_topics = 3 # tune this based on data size kmeans = KMeans(n\_clusters=num\_topics, random\_state=42, n\_init=10)labels = kmeans.fit \_predict(chunk\_embeddings) # 5. Partition chunks by topic partitions = {i: [] for i in range(num\_topics)} for idx, label in enumerate(labels): partitions[label].append(idx) print("\nPartition sizes:") for topic, idxs in partitions.items(): print(f"Topic {topic}: {len(idxs)} chunks") # 6. Create FAISS indices for each topic partition topic\_indices = {} for topic, idxs in partitions.items(): topic\_embs = np.array([chunk\_embeddings[i] for i in idxs]).astype("float32") index = faiss.IndexFlatL2(topic\_embs.shape[1]) index.add(topic\_embs) topic\_indices[topic] = (index, idxs) # 7. Perform a similarity search for a query query = "How is AI used in healthcare?" query\_emb = embeddings.embed\_query(query) # 8. Determine the topic of the query using KMeans centroids = kmeans.cluster\_centers\_ topic\_id = np.argmin(np.linalg.norm(centroids - query\_emb, axis=1)) print(f"\nQuery routed to Topic {topic\_id}") # 9. Search within the topic partition index, idxs = topic\_indices[topic\_id] D, I = index.search(np.array([query\_emb]).astype("float32"), k=2) # 10. Print the results print("\nQuery:", query) print("Retrieved Chunks:") for rank, idx in enumerate(I[0]): chunk\_id = idxs[idx]

print(f"- {chunk\_texts[chunk\_id][:150]}...") 11. Print the results.

Output: **Created 5 chunks with 384-dim embeddings Partition sizes: Topic 0: 3 chunks Topic 1: 1 chunks**

**Topic 2: 1 chunks Query routed to Topic 0 Query: How is AI used in healthcare? Retrieved Chunks: - Artificial Intelligence (AI) is the simulation of human intelligence processes by machines, especially computer systems. These processes include lear... - Applications of Machine Learning and AI are diverse: - Healthcare: AI helps in disease detection, drug discovery, and personalized medicine. - Finan...**

**Adaptive chunking for different content types**

Not all content can be split effectively with a fixed chunk size. Adaptive chunking tailors the splitting strategy to the structure and nature of the source material. For example, code can be chunked by functions or classes, and tables or transcripts may require structural or semantic grouping. By aligning chunking with content type, retrieval quality improves since each chunk preserves meaningful context. This ensures the LLM receives coherent information rather than fragmented or noisy inputs.

**Recipe 70** This recipe demonstrates how to implement adaptive chunking for different content types:

1. Load sample document.

2. Define smart chunking logic based on content type. This function will adaptively chunk text based on its structure.

3. Apply smart chunking to all documents. This will create adaptive chunks based on content type.

4. Install required packages: **pip install langchain langchain-community adaptive\_chunking\_for\_different\_content\_type.py** Refer to the following code: # adaptive\_chunking\_for\_different\_content\_type.py from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.document\_loaders import TextLoader # 1. Load sample document loader = TextLoader("chapter6\_adaptive\_chunking\_sample\_doc.txt") docs = loader.load() # 2. Define smart chunking logic based on content type

\# This function will adaptively chunk text based on its structure def smart\_chunking(doc\_content: str): chunks = [] blocks = doc\_content.split("\n\n") # split by paragraphs / code blocks for block in blocks: block = block.strip() if not block: continue if block.startswith("def ") or block.startswith("class "): # Code → keep whole block intact chunks.append(block) elif "-" in block: # Bullets → keep together unless too long if len(block) > 400: splitter = RecursiveCharacterTextSplitter(chunk\_size=400, chunk\_overlap=50) chunks.extend(splitter.split\_text(block)) else: chunks.append(block) else: # Narrative text → allow larger chunks if len(block) > 500: splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_overlap=50) chunks.extend(splitter.split\_text(block)) else: chunks.append(block) return chunks # 3. Apply smart chunking to all documents # This will create adaptive chunks based on content type all\_chunks = [] for doc in docs: chunks = smart\_chunking(doc.page\_content) all\_chunks.extend(chunks) # 4. Output the results print(f"Total chunks created: {len(all\_chunks)}\n") for i, chunk in enumerate(all\_chunks, start=1):

print(f"Chunk {i}:\n{chunk}\n{'-'\*50}") 5. Output the results.

Input: **chapter6\_adaptive\_chunking\_sample\_doc.txt** is the input file which is to be used for the

## program, and the following is the file content:

**Artificial Intelligence is transforming industries at an unprecedented pace. In healthcare, AI assists in diagnosis, predictive analytics, and personalized medicine. In finance, it powers fraud detection, risk management, and automated trading systems.**

**In education, AI enables personalized learning experiences and adaptive testing. Key applications of AI: - AI in Healthcare: diagnosis support, drug discovery, patient monitoring - AI in Finance: fraud detection, robo-advisors, risk modeling - AI in Education: adaptive learning, plagiarism detection, grading automation def add\_numbers(a, b):**

**return a + b class Student:**

**def \_\_init\_\_(self, name, grade): self.name = name self.grade = grade**

**def promote(self): self.grade += 1 return f"{self.name} promoted to grade {self.grade}"**

**Artificial Intelligence will continue to reshape industries by making processes more efficient,**

**reducing costs, and creating new opportunities. Ethical challenges, however, remain important to address.** Output: **Total chunks created: 6 Chunk 1: Artificial Intelligence is transforming industries at an unprecedented pace. In healthcare, AI assists in diagnosis, predictive analytics, and personalized medicine. In finance, it powers fraud detection, risk management, and automated trading systems.**

**In education, AI enables personalized learning experiences and adaptive testing. -------------------------------------------------- Chunk 2: Key applications of AI: - AI in Healthcare: diagnosis support, drug discovery, patient monitoring - AI in Finance: fraud detection, robo-advisors, risk modeling**

**- AI in Education: adaptive learning, plagiarism detection, grading automation -------------------------------------------------- Chunk 3: def add\_numbers(a, b):**

**return a + b**

**-------------------------------------------------- Chunk 4: class Student:**

**def \_\_init\_\_(self, name, grade):**

**self.name = name self.grade = grade**

**-------------------------------------------------- Chunk 5: def promote(self):**

**self.grade += 1 return f"{self.name} promoted to grade {self.grade}" -------------------------------------------------- Chunk 6: Artificial Intelligence will continue to reshape industries by making processes more efficient, reducing costs, and creating new opportunities. Ethical challenges, however, remain important to address. --------------------------------------------------**

**Cold vs. hot storage separation**

In large-scale RAG systems, not all data is accessed with the same frequency. Hot storage keeps frequently used embeddings in fast, memory-optimized indexes for low-latency retrieval, while cold storage holds less frequently accessed data in slower, cheaper storage formats (e.g., diskbased or archival).

This separation balances performance and cost. Hot storage ensures quick responses for common queries, while cold storage keeps the full knowledge base accessible without overloading highperformance resources. Queries can be routed dynamically depending on data usage patterns.

**Recipe 71** This recipe demonstrates how to implement cold vs. hot storage separation: 1. Set up the embedding model.

2. **Sample documents**: These documents should have a **last\_accessed** field indicating when they were last used.

3. **Separate hot and cold documents**: Hot documents are those accessed within the last 6 months.

4. **Store hot docs in FAISS**: Convert hot documents to text format for FAISS.

5. **Store cold docs in JSON**: Convert cold documents to a simple JSON format.

6. **Retrieval function**: This function retrieves documents from both hot and cold storage based on a query.

7. **Example query**: This will retrieve relevant documents from both hot and cold storage.

8. Install required packages: **pip install langchain langchain-community faiss-cpu sentence-transformers pythondateutil cold\_hot\_storage\_separation.py** Refer to the following code: # cold\_hot\_storage\_separation.py # This script demonstrates how to separate hot and cold storage for # documents import os import json import numpy as np from datetime import datetime import dateutil.parser from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.vectorstores import FAISS # 1. Set up embedding model

![](images/page_254_equation_7.jpg)

\# 2. Sample documents documents = [{"content": "Artificial Intelligence is transforming healthcare.", "last\_accessed": "2025-08-01"},{"content": "Machine Learning models need lots of labeled data.", "last\_accessed": "2024-03-15"},{"content": "FAISS enables fast similarity search on large datasets.", "last\_accessed": "2025-08-10"}, {"content": "Old research papers are often useful for background reading.", "last\_accessed": "2022-11-20"},] # 3. Separate hot and cold documents def is\_hot(doc): """Hot if accessed within last 6 months""" now = datetime.now() last\_accessed = dateutil.parser.parse(doc["last\_accessed"])

delta = (now - last\_accessed).days return delta <= 180 # within 6 months hot\_docs = [doc for doc in documents if is\_hot(doc)] cold\_docs = [doc for doc in documents if not is\_hot(doc)] # 4. Store HOT docs in FAISS hot\_texts = [d["content"] for d in hot\_docs] if hot\_texts: hot\_store = FAISS.from\_texts(hot\_texts, embedding\_model) else: hot\_store = None # 5. Store COLD docs in JSON with open("cold\_storage.json", "w", encoding="utf-8") as f: json.dump(cold\_docs, f, indent=2) print("Hot storage (FAISS):", hot\_texts) print("Cold storage (JSON):", [d["content"] for d in cold\_docs]) # 6. Retrieval function def retrieve(query, top\_k=2): results = {"hot": [], "cold": []} # Search in HOT store

![](images/page_255_equation_1.jpg)

results["hot"] = [r.page\_content for r in hot\_results] # Load cold store with open("cold\_storage.json", "r", encoding="utf-8") as f: cold\_data = json.load(f) if cold\_data: cold\_texts = [d["content"] for d in cold\_data] cold\_embeds = embedding\_model.embed\_documents(cold\_texts) query\_vec = embedding\_model.embed\_query(query) similarities = np.dot(cold\_embeds, query\_vec) / (np.linalg.norm(cold\_embeds, axis=1) \* np.linalg.norm(query\_vec)) top\_cold\_idx = np.argsort(similarities)[::-1][:top\_k] results["cold"] = [cold\_texts[i] for i in top\_cold\_idx] return results # 7. Example query results = retrieve("AI in healthcare") # 8. Display results print("\nQuery Results:")

print("HOT store:", results["hot"])

print("COLD store:", results["cold"])

9. Display results. Output: **Hot storage (FAISS): ['Artificial Intelligence is transforming healthcare.', 'FAISS enables fast similarity search on large datasets.'] Cold storage (JSON): ['Machine Learning models need lots of labeled data.', 'Old research papers are often useful for background reading.'] Query Results: HOT store: ['Artificial Intelligence is transforming healthcare.', 'FAISS enables fast similarity search on large datasets.'] COLD store: ['Machine Learning models need lots of labeled data.', 'Old research papers are often useful for background reading.']**

**Conclusion** Efficient retrieval from vector stores is the backbone of a high-performance RAG system. By combining strategies such as query caching, dimensionality reduction, hybrid retrieval, and optimized indexing, we ensure that relevant knowledge can be surfaced quickly and accurately, even at scale. The techniques covered in this chapter highlight that retrieval is not only about storing embeddings but also about designing retrieval pipelines that balance speed, accuracy, and cost. However, retrieval alone does not complete the goal. The ultimate goal of the RAG system is to provide coherent, contextually grounded, and human-like responses. Once the right information has been fetched from the vector store, the next critical step is to pass this context to a **large language model** (**LLM**) in a structured way that maximizes relevance and minimizes hallucinations to get relevant output. In the next chapter, we will explore how the retrieved chunks are transformed into meaningful outputs. We will discuss prompt engineering, context formatting, reranking, and controlled generation strategies that help the LLM not only know where to look but also how to respond. Together, efficient retrieval and effective response generation form the important pillars of a robust RAG pipeline.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_256_image_5.jpg)

## CHAPTER 7

**Response Generation with LLM in RAG Systems**

## Introduction

In a RAG system, the true value of retrieval comes to life during the response generation stage, where LLM converts retrieved knowledge into meaningful answers. This stage is critical because it creates the user’s perception of the system. Regardless of how effective retrieval may be, the final response must still be clear, accurate, and trustworthy. Effective response generation extends beyond simple fluency; it requires the deliberate integration of context, the application of reasoning, and the careful structuring of presentation to ensure clarity and reliability. Safe response generation requires a dedicated layer in the architecture, separate from retrieval, ranking, and fact-checking, to enforce privacy, security, and brand consistency.

## Structure

## In this chapter, we will cover the following topics: Software requirements Direct answer response generation

## Structured response generation Chain-of-thought guided response generation Cited response generation Hybrid response generation with multi-vector and multi-prompt Critical verification response generation Confidence scored response generation Query decomposition response Context-enriched response generation Progressive disclosure response generation

## Objectives

By the end of this chapter, the readers will learn to examine how LLMs generate coherent, contextually relevant, and factually grounded responses within RAG systems, and the chapter emphasizes the role of prompt engineering, grounding retrieved knowledge, handling ambiguity, and mitigating hallucinations. By the end of the chapter, readers will understand the techniques and best practices for aligning LLM outputs with retrieved evidence, ensuring reliable and user-centric response generation in practical applications.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System:** System with a minimum of 16.0 GB RAM **Python:** Python 3.13.3 version or higher **LangChain**: 1.0.5 To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

![](images/page_259_image_1.jpg)

<details>
<summary>image content</summary>

Figure 7.1 illustrates the response generation:
</details>

Figure 7.1: Response generation

## Direct answer response generation

In this method, the language model takes the retrieved documents along with the user’s query and produces a concise answer directly. Unlike multi-step or structured approaches, it does not add additional reasoning layers or formatting. Its goal is to provide a clear, immediate response. This method is effective for straightforward fact-based questions, such as definitions, dates, or names, where the retrieved evidence is sufficient and requires minimal interpretation. However, it may not handle complex or multi-part queries well, as it lacks deeper reasoning or decomposition. It is not recommended if the documents are long, and this method might not be suitable for a production system.

**Recipe 72** This recipe demonstrates how to implement direct answer response generation:

1. Load the document, make sure you have a file named **RAG.txt** in the same directory.

2. Split documents; you can customize chunk size and chunk overlap.

3. Create a vector store using a local embedding model.

4. Initialize LLM using a local **text2text** model.

5. Create a **RetrievalQA** chain using the stuff chain type for direct answer generation. Stuff method works well when documents are short; otherwise, there is a risk of overflowing the model’s token limit.

6. Create a query to get an answer.

7. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers transformers direct\_answer\_generation.py** Refer to the following code: # direct\_answer\_generation.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_huggingface import HuggingFacePipeline from transformers import pipeline # 1. Load the document # make sure you have a file named 'RAG.txt' in the same directory

loader = TextLoader("RAG.txt") # put your docs here docs = loader.load() # 2. Split documents # you can customize chunk\_size and chunk\_overlap splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_ove rlap=50) documents = splitter.split\_documents(docs) # 3. Create vector store # using a local embedding model embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(documents, embeddings) # 4. Initialize LLM # using a local text2text model generator = pipeline(

"text2text-generation", model="google/flan-t5-base", # runs fully local tokenizer="google/flan-t5-base", max\_length=256) # Wrap the pipeline in a LangChain LLM llm = HuggingFacePipeline(pipeline=generator) from langchain.chains import RetrievalQA # 5. Create RetrievalQA chain # using "stuff" chain type for direct answer generation qa = RetrievalQA.from\_chain\_type(llm=llm, retriever=vectorstore.as\_retriever(), chain\_type="stuff" # directly stuffs docs into prompt for answer) # 6. Create a query to get an answer

## query = "What is Retrieval-Augmented Generation?" answer = qa.run(query) # 7. Print the answer print("Question:", query)

## print("Answer:", answer) 8. Print the answer. Output:

**Question: What is Retrieval-Augmented Generation?**

**Answer: an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system**

## Structured response generation

Structured response generation in RAG systems focuses on delivering answers in a well-organized format rather than free text. Instead of a single narrative, the model outputs information in predefined structures such as bullet points, numbered lists, tables, or even JSON objects. This improves consistency, makes responses easier to scan, and allows integration with external systems.

While prompting can encourage the model to produce structured formats such as JSON, it does not guarantee syntactically valid output. Without mechanisms like JSON mode, function calling, or parser-level validation, models may generate JSON-like text that fails to parse in downstream systems. For production use, rely on enforced structured output interfaces rather than prompt-only approaches.

**Recipe 73** This recipe demonstrates how to implement the generation of a structured response in the RAG system: 1. Load the documents, make sure you have a text file named **chapter7\_RAG.txt** in the same directory. You can replace this with your own documents.

2. Split the documents into chunks. You can adjust chunk size and chunk overlap as needed.

3. Create embeddings and a vector store using a smaller model for embeddings.

4. Initialize the LLM.

5. Define a function to get a structured response. A good RAG system must use chat history during response generation so the LLM can understand follow-up questions.

6. Define your query for the program.

7. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers transformers structured\_response\_generation.py** Refer to the following code: from typing import Dict, Any from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_huggingface import HuggingFacePipeline from transformers import pipeline from langchain\_core.prompts import PromptTemplate import warnings, json warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # ------------------------------- # 1. Load documents # ------------------------------- loader = TextLoader("chapter7\_RAG.txt")

docs = loader.load()

## # 2. Split documents

![](images/page_264_equation_3.jpg)

## chunk\_overlap=50) documents = splitter.split\_documents(docs) # ------------------------------- # 3. Vector store # -------------------------------

embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(documents, embeddings) # ------------------------------- # 4. LLM # ------------------------------- generator = pipeline(

"text2text-generation",

model="google/flan-t5-base",

tokenizer="google/flan-t5-base",

max\_length=256,

device=-1 # CPU

![](images/page_264_equation_11.jpg)

## # 5. Prompt template # ------------------------------- prompt = PromptTemplate.from\_template("Use the context below to answer the question.\n\n" “Context:\n{context}\n\n” "Question: {question}\n\nAnswer:"

```python
)
# -------------------------------
# 6. RAG function
# -------------------------------
def structured_answer(query: str) -> Dict[str, Any]:
 # Retrieve top 3 relevant documents
 docs = vectorstore.similarity_search(query, k=3)
 # Combine content for context
 context = "\n\n".join([d.page_content for d in docs])
 # Format prompt
 prompt_text = prompt.format(context=context, question=query)
 # Generate answer
 answer_text = llm.invoke(prompt_text)
 # Gather sources
 sources = list({doc.metadata.get("source", "unknown") for doc in
docs})
 # Estimate confidence
 confidence = round(min(1.0, len(answer_text) / 300), 2)
 return {
 "question": query,
 "answer": answer_text,
 "sources": sources,
 "confidence": confidence
 }
# -------------------------------
# 7. Run query
# -------------------------------
query = "What is Retrieval-Augmented Generation?"
response = structured_answer(query)
# -------------------------------
# 8. Print structured response
```

\# ------------------------------- print(json.dumps(response, indent=2))

8. Print the structured response as JSON. Output: **json** {**"question": "What is Retrieval-Augmented Generation?", "answer": "an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.", "sources": ["chapter7\_RAG.txt"], "confidence": 0.79**}

# Chain-of-thought guided response generation

Chain-of-thought guided response generation introduces reasoning into the RAG workflow. Instead of jumping directly from retrieval to answer, the model outlines a series of intermediate steps that show how the retrieved evidence leads to the conclusion. This makes the response more transparent and interpretable, giving users insight into why a particular answer was produced. This approach is most effective for tasks that involve reasoning, synthesis, or problem-solving.

**Recipe 74** This recipe demonstrates how to perform chain-of-thought guided response generation:

1. Load the document for processing.

2. Split the documents into chunks of 500 characters with 50 character overlap.

3. Create embeddings and vector store from documents using **HuggingFaceEmbeddings** and FAISS.

4. Generate candidate answers using the local model with pure sampling.

5. Define a function to compute cosine similarity between two vectors a and b.

6. Define function **chain\_of\_thought\_response(query: str)** that takes a query string as input and returns a structured response with the best answer, score, candidates considered, list of candidates with their scores, and sources of retrieved documents.

7. Prepare a query that will use a chain of thought prompting to generate an answer.

8. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers transformers numpy chain\_of\_thought\_guided\_response.py**

## Refer to the following code: # chain\_of\_thought\_guided\_response.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from transformers.pipelines import pipeline import numpy as np # 1. Load the document

loader = TextLoader("chapter7\_RAG.txt") # replace with your docs docs = loader.load() # 2. Split the documents into chunks of 500 characters with 50 charact er

## # overlap

splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_ove rlap=50) documents = splitter.split\_documents(docs) # 3. Create embeddings and vector store from documents using # HuggingFaceEmbeddings and FAISS embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(documents, embeddings) # 4. Generate candidate answers using local model with pure samplin g generator = pipeline(

"text2text-generation", model="google/flan-t5-base", tokenizer="google/flan-t5-base", max\_length=256, do\_sample=True, top\_k=50, top\_p=0.95, num\_return\_sequences=5, num\_beams=1

## )

\# 5. Define function to compute cosine similarity between two vectors a # and b def cosine\_similarity(a, b):

return np.dot(a, b) / (np.linalg.norm(a) \* np.linalg.norm(b)) # 6. Define function chain\_of\_thought\_response def chain\_of\_thought\_response(query: str):

\# retrieve context

![](images/page_268_equation_7.jpg)

retrieved\_docs = retriever.get\_relevant\_documents(query) context = "\n".join([doc.page\_content for doc in retrieved\_docs]) # reasoning prompt prompt = f"""Question: {query} Relevant Context: {context} Think step by step and provide a clear, factual answer. """

\# generate 5 candidate answers candidates = generator(prompt) # embed query+context for scoring reference\_text = query + " " + context reference\_vec = embeddings.embed\_query(reference\_text) # score each candidate with cosine similarity scored = [] for cand in candidates:

cand\_text = cand["generated\_text"]

cand\_vec = embeddings.embed\_query(cand\_text) score = cosine\_similarity(reference\_vec, cand\_vec) scored.append((cand\_text, score)) # pick the best candidate best\_answer, best\_score = max(scored, key=lambda x: x[1]) # return structured result return {

"question": query,

"answer": best\_answer,

"score": round(float(best\_score), 3),

"candidates\_considered": len(candidates),

"candidates": [

{"text": text, "score": round(float(score), 3)}

for text, score in scored

], "sources": list({doc.metadata.get("source", "unknown") for doc in retrieved\_docs})

} # 7. Query which will use chain of thought prompting to generate an # answer query = "Explain Retrieval-Augmented Generation in simple terms."

## response = chain\_of\_thought\_response(query) import json # 8. print the structured response in JSON format

## print(json.dumps(response, indent=2)) 9. Print the structured response in JSON format. Output:

## json {

**"question": "Explain Retrieval-Augmented Generation in simple terms.",**

**"answer": "Retrieval Augmented Generation combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. So the answer is RAG.", "score": 0.906, "candidates\_considered": 5, "candidates": [**{

**"text": "Retrieval Augmented Generation combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of** **generated response against the query raised by user to a RAG system. So the answer is RAG.",**

**"score": 0.906**

**},**

{

**"text": "LLMs have been used by RAG systems to improve the factual accuracy, contextual relevance, and quality of a response against a query. RAG is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. So the answer is RAG.",**

**"score": 0.811**

**},**

{

**"text": "RAG is an architecture that combines the ability of large language models with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. So the final answer is RAG.",**

**"score": 0.776**

**},**

{**"text": "Retrieval Augmented Generation is architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system. So the answer is Retrieval Augmented Generation.", "score": 0.865},**

{

**"text": "RAG is an architecture that combines the ability of large language models (LLMs) with a retrieval system. So the final answer is RAG.",**

**"score": 0.773**

}

**],**

**"sources": [**

**"chapter7\_RAG.txt"**

]

}

## Cited response generation

Cited response generation enhances RAG outputs by attaching references to the retrieved sources that support the answer. Instead of only presenting the final response, the system explicitly shows which document, passage, or URL the information came from. This increases trust, verifiability, and transparency, especially in domains where accuracy is critical, such as healthcare, legal, or academia. By grounding answers in identifiable sources, cited responses help users evaluate credibility and reduce the risk of misinformation.

**Recipe 75** This recipe demonstrates how to implement cited response generation:

1. Load the document for processing.

2. Split the documents into chunks of 500 characters with 50 character overlap.

3. Create embeddings and vector store from documents using **HuggingFaceEmbeddings** and FAISS.

4. Create a text generation pipeline using a local model.

5. Define a function **cited\_response(query: str)** that takes a query string as input and returns a structured response with the answer and sources of retrieved documents.

6. Query that will use cited response generation to generate an answer.

7. Generate the response using the **cited\_response** function.

8. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers transformers cited\_response\_generation.py** Refer to the following code: # cited\_response\_generation.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from transformers.pipelines import pipeline import json # 1. Load the document loader = TextLoader("chapter7\_RAG.txt") # replace with your docs docs = loader.load() # 2. Split the documents into chunks of 500 characters with 50 charact er # overlap splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chunk\_ove rlap=50) documents = splitter.split\_documents(docs) # 3. Create embeddings and vector store from documents using # HuggingFaceEmbeddings and FAISS embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(documents, embeddings)

\# 4. Create a text generation pipeline using a local model generator = pipeline(

"text2text-generation", model="google/flan-t5-base", tokenizer="google/flan-t5-base", max\_length=256) # 5. Define function cited\_response def cited\_response(query: str):

\# retrieve top documents retriever = vectorstore.as\_retriever(search\_kwargs={"k": 4}) retrieved\_docs = retriever.get\_relevant\_documents(query) # build context with numbered references numbered\_context = "" for i, doc in enumerate(retrieved\_docs, 1):

source = doc.metadata.get("source", f"doc{i}") numbered\_context += f"[{i}] ({source}): {doc.page\_content}\n" prompt = f"""Question: {query} Use the following references to answer, and cite them like [1], [2]. References:

{numbered\_context}

Answer with citations:

![](images/page_274_equation_6.jpg)

""" # generate answer # return structured result return {"question": query, "answer": answer, "sources": [

{"id": i+1, "source": doc.metadata.get("source", "unknown"), "content": doc.page\_content[:200] + "..."}

]

for i, doc in enumerate(retrieved\_docs)

} # 6. Query which will use cited response generation to generate an # answer query = "What is Retrieval-Augmented Generation?"

## # 7. Generate the response using cited\_response function response = cited\_response(query) # 8. Print the structured response in JSON format

## print(json.dumps(response, indent=2)) 9. Print the structured response in JSON format. Output:

## json {

**"question": "What is Retrieval-Augmented Generation?", "answer": "architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system", "sources": [**{

**"id": 1,**

**"source": "chapter7\_RAG.txt",**

**"content": "Retrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and qua..."**

}

]

}

# Hybrid response generation with multi-vector and

## multi-prompt

Hybrid response generation combines multiple retrieval and prompting strategies to produce richer, more reliable outputs. In this approach, the system retrieves information from several vector representations and then generates multiple candidate responses through different prompts. The final output is either selected or synthesized from these candidates, ensuring broader coverage and higher accuracy.

This method is particularly powerful when queries are complex, ambiguous, or span multiple knowledge dimensions. By leveraging diverse retrieval signals and prompt formulations, it reduces the risk of missing relevant information and balances precision with comprehensiveness. However, it requires more computational resources and careful orchestration to avoid redundancy.

Before generating the final answer, a cross-encoder is often used to re-score and re-order candidates. This step is standard in high-quality RAG systems because it leads to more accurate results.

**Recipe 76** This recipe demonstrates how to implement response generation in RAG using multi-vector and multi-prompt:

1. Load the document for processing.

2. Split the documents into chunks of 400 characters with 50 character overlap.

3. Create embeddings and vector store from documents using **HuggingFaceEmbeddings** and FAISS.

4. Create a sparse retriever using BM25.

5. Generate a pipeline using a local model. This model will be used for

## generating responses based on the retrieved context.

6. Create a **hybrid\_retriever** method that combines dense and sparse retrieval.

7. Create a **hybrid\_response** function to generate a response using multiple prompts.

8. Create a query and generate the hybrid response using the **hybrid\_response** function.

9. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers rank-bm25 transformers hybrid\_response\_generation.py**

## Refer to the following code: # hybrid\_response\_generation.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from langchain\_community.retrievers import BM25Retriever from transformers.pipelines import pipeline import json

\# 1. Load the document loader = TextLoader("chapter7\_RAG.txt") # replace with your docs docs = loader.load() # 2. Split the documents into chunks of 400 characters with 50 charact er # overlap splitter = RecursiveCharacterTextSplitter(chunk\_size=400, chunk\_ove rlap=50) documents = splitter.split\_documents(docs) # 3. Create embeddings and vector store from documents using # HuggingFaceEmbeddings and FAISS

dense\_embeddings = HuggingFaceEmbeddings(model\_name="senten ce-transformers/all-MiniLM-L6-v2") dense\_store = FAISS.from\_documents(documents, dense\_embedding s) # 4. Create sparse retriever using BM25 sparse\_retriever = BM25Retriever.from\_documents(documents) # 5. Generate pipeline using a local model generator = pipeline(

"text2text-generation",

model="google/flan-t5-base",

tokenizer="google/flan-t5-base",

max\_length=256) # 6. Create a hybrid retriever method that combines dense and sparse # retrieval def hybrid\_retrieve(query: str, k=3):

![](images/page_278_equation_5.jpg)

\# merge unique docs by content

seen, merged = set(), []

for doc in dense\_docs + sparse\_docs:

if doc.page\_content not in seen:

seen.add(doc.page\_content) merged.append(doc)

return merged[:k] # 7. Create hybrid response function to generate response using multi ple # prompts def hybrid\_response(query: str):

![](images/page_278_equation_12.jpg)

context = "\n".join([doc.page\_content for doc in retrieved\_docs]) prompts = [

f"Question: {query}\nContext:\n{context}\n\nAnswer briefly an

d clearly:", f"Question: {query}\nContext:\n{context}\n\nGive a detailed ex planation with reasoning:", f"Question: {query}\nContext:\n{context}\n\nExplain in simple t erms, as if teaching a beginner:"] responses = [] for p in prompts: out = generator(p)[0]["generated\_text"] responses.append(out) # merge responses final\_answer = "\n\n---\n\n".join(responses) return {"question": query, "final\_answer": final\_answer, "retrieved\_sources": [doc.metadata.get("source", "unknown") for doc in retrieved\_docs], "num\_prompts": len(prompts), "num\_sources": len(retrieved\_docs)} # 8. Create a query and generate the hybrid response using hybrid\_ # response function query = "Explain Retrieval-Augmented Generation (RAG)." response = hybrid\_response(query) # 9. Print the structured response in JSON format print(json.dumps(response, indent=2)) 10. Print the structured response in JSON format. Output:

**Json**

{

**"question": "Explain Retrieval-Augmented Generation**

**(RAG).",**

**"final\_answer": "RAG is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.\n\n---\n\nRetrieval Augmented Generation (RAG) is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.\n\n---\n\nRAG is an architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system.", "retrieved\_sources": [**

**"chapter7\_RAG.txt"],**

**"num\_prompts": 3, "num\_sources": 1**}

# Critical verification response generation

Critical verification response generation introduces an additional validation step into the RAG workflow. After the model produces an answer, it cross-checks the response against the retrieved evidence to ensure factual alignment and consistency. This process reduces the likelihood of hallucinations or unsupported claims by filtering or revising outputs that cannot be verified. This approach is especially useful in domains such as medicine, law, or finance, where factual accuracy is essential. While it increases reliability and user trust, it also adds latency and computational overhead, since answers must be evaluated before delivery.

**Recipe 77** This recipe demonstrates how to write a program that performs critical verification before response generation:

1. Load the document for processing.

2. Split the documents into chunks of 500 characters with 50-character overlap.

3. Create embeddings and vector store from documents using **HuggingFaceEmbeddings** and **FAISS**.

4. Create a query for processing and perform critical verification.

5. Install required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers transformers torch critical\_verification\_response.py**

## Refer to the following code: # critical\_verification\_response.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from transformers.pipelines import pipeline import numpy as np import json

\# 1. Load the documents loader = TextLoader("chapter7\_RAG.txt") # replace with your docs docs = loader.load()

\# 2. Split the document into chuncks with chunk size as 500 and overl

![](images/page_282_equation_1.jpg)

## rlap=50) documents = splitter.split\_documents(docs) # 3. Create embeddings and vector store from documents using

\# HuggingFaceEmbeddings and FAISS. embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(documents, embeddings) nli\_model = pipeline("text-classification", model="facebook/bartlarge-mnli") # Claim Verification Function def verify\_claim(claim, retrieved\_docs):

scores = []

for doc in retrieved\_docs:

text = doc.page\_content[:500] # check snippet result = nli\_model(f"{claim} &lt;/s&gt; {text}", truncation=True)[0] scores.append(result)

best = max(scores, key=lambda x: x["score"]) return best["label"], float(f"{best['score']:.2f}") def critical\_verification\_response(query: str, answer: str):

\# retrieve evidence retriever = vectorstore.as\_retriever(search\_kwargs={"k": 4}) retrieved\_docs = retriever.get\_relevant\_documents(query) claims = [c.strip() for c in answer.split(".") if c.strip()] results = [] for claim in claims: label, score = verify\_claim(claim, retrieved\_docs) results.append({

"claim": claim, "verdict": label, "confidence": score

})

support\_ratio = sum(1 for r in results if r["verdict"] == "ENTAILM ENT") / len(results)

contradiction\_ratio = sum(1 for r in results if r["verdict"] == "CON TRADICTION") / len(results)

return {

"question": query, "answer": answer, "verification": results, "support\_ratio": float(f"{support\_ratio:.2f}"), "contradiction\_ratio": float(f"{contradiction\_ratio:.2f}")} # 4. Create query query = "What is Retrieval-Augmented Generation?" answer = "Retrieval-Augmented Generation is a method that combines document retrieval with text generation. It improves factual accuracy." # 5. Perform critical verification response = critical\_verification\_response(query, answer) # 6. Print the response after performing critical verification print(json.dumps(response, indent=2)) 6. Print the response after performing critical verification.

Output: **json** {**"question": "What is Retrieval-Augmented Generation?",**

**"answer": "Retrieval-Augmented Generation is a method that combines document retrieval with text generation. It improves factual accuracy.", "verification": [**{

**"claim": "Retrieval-Augmented Generation is a method that combines document retrieval with text generation",**

**"verdict": "neutral",**

**"confidence": 0.48**

**},**

{

**"claim": "It improves factual accuracy",**

**"verdict": "neutral",**

**"confidence": 0.85**

}

**],**

**"support\_ratio": 0.0,**

**"contradiction\_ratio": 0.0**

}

## Confidence scored response generation

Confidence-scored response generation enhances RAG outputs by assigning a confidence level to each answer. Instead of only presenting the response, the system communicates how certain it is about the result, typically based on retrieval relevance, model certainty, or ensemble agreement. This added layer of transparency helps users gauge the reliability of the answer and decide whether further verification is needed.

Confidence scoring is particularly useful in decision-support systems, research, and enterprise applications where trust and interpretability matter. However, over-reliance on confidence scores can be misleading if the scoring mechanism itself is not robust.

**Recipe 78** This recipe demonstrates how to write a program for confidence-scored response generation:

1. Load the raw text file as a LangChain document. Replace **chapter7\_RAG.txt** with your file path.

2. Split the document into smaller overlapping chunks for better retrieval. Each chunk will have up to 300 characters, with a 50-character overlap.

3. Initialize sentence-transformer embeddings model.

4. Build a FAISS vector store from the document chunks and their embeddings.

5. Initialize a text generation pipeline using Flan-T5.

6. Define confidence scoring function.

7. Query the vector store with confidence.

8. Use the FAISS retriever to fetch top-k relevant chunks (k=2 here).

9. Combine the text content of retrieved documents into a single context string.

10. Extract the raw FAISS scores (distances) from the results.

11. Convert similarity scores to a normalized confidence score (0–1).

12. Construct the input prompt with context and user query.

13. Generate a response using the Flan-T5 model.

14. Install required packages: **pip install langchain-community faiss-cpu sentence-transformers transformers numpy confidence\_scored\_response.py** Refer to the following code: # confidence\_scored\_response.py from langchain\_community.vectorstores import FAISS

from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from transformers.pipelines import pipeline import numpy as np

## # 1. Load and split the document

loader = TextLoader("chapter7\_RAG.txt") # Replace with your docu ment docs = loader.load() text\_splitter = RecursiveCharacterTextSplitter(chunk\_size=300, chun k\_overlap=50) splits = text\_splitter.split\_documents(docs) # 2. Create embeddings and FAISS vectorstore embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = FAISS.from\_documents(splits, embeddings) generator = pipeline("text2text-generation", model="google/flan-t5- base")

## # 3. Define confidence scoring function

def get\_confidence(scores):

"""Normalize similarity scores to a 0–1 confidence scale."""

## if not scores:

return 0.0

## # FAISS similarity is cosine distance → lower = closer # Convert to similarity by inverting

sims = [1 - s for s in scores]

sims = np.clip(sims, 0, 1) # ensure valid range

return float(np.mean(sims))

## # 4. Query with confidence scoring

query = "Explain what Retrieval-Augmented Generation (RAG) is." retriever = vectorstore.as\_retriever(search\_kwargs={"k": 2})

docs\_with\_scores = vectorstore.similarity\_search\_with\_score(query, k =2)

## # 5. Extract context and scores

context = "\n".join([doc.page\_content for doc, \_ in docs\_with\_scores]) scores = [score for \_, score in docs\_with\_scores] confidence = get\_confidence(scores)

\# 6. Generate response using context and query

prompt = f"Context:\n{context}\n\nQuestion: {query}" response = generator(prompt,num\_return\_sequences=1)

\# 7. Output response and confidence score

## print("\n--- RESPONSE ---") print(response[0]['generated\_text']) print("\n--- CONFIDENCE SCORE ---")

## print(f"{confidence:.2f}") 15. Print final answer and confidence score. Output:

**--- RESPONSE --- architecture that combines the ability of large language models (LLMs) with a retrieval system to enhance the factual accuracy, contextual relevance, and quality of generated response against the query raised by user to a RAG system --- CONFIDENCE SCORE --- 0.68**

## Query decomposition response

Query decomposition response is a strategy in RAG that breaks down a complex or multifaceted user query into smaller, more manageable subqueries. Each sub-query is independently retrieved against the knowledge base to gather focused and relevant information, which is then synthesized into a coherent final response. This method helps the system handle layered questions, ambiguous requests, or tasks requiring step-by-step reasoning. By decomposing the query, RAG systems reduce the risk of missing important details, improve retrieval accuracy, and enable more structured and context-rich answers. This approach is particularly effective for domains like research, troubleshooting, and multi-hop question answering, where users often expect detailed and logically connected outputs.

**Recipe 79** This recipe demonstrates how to write a program for query decomposition response:

1. Create an in-memory knowledge base of documents. In a real system, this would be replaced with a proper document store or vector database like FAISS.

2. Breaks each raw document into individual sentences for more fine-

## grained retrieval.

3. Create a utility function for normalization and similarity.

4. Breaks down a complex query into simpler sub-queries using heuristics (splitting on connectors).

5. Perform retrieval for a given subquery and find the most relevant snippets.

6. Answer generation for subquery. Uses retrieved snippets to construct a concise answer and collects evidence (citations).

7. Compose the final structured response. Combines all sub-answers, keeps ordering, and attaches evidence.

8. Run the demo: a. Create a complex query that requires decomposition. b. Break it into sub-queries. c. Generate answers for each subquery. d. Compose and print the final structured response.

9. Install required packages: **No dependencies**

**query\_decomposition\_response.py**

## Refer to the following code: # query\_decomposition\_response.py from collections import defaultdict import re import textwrap # 1. Simple in-memory knowledge base of documents DOCS = {"doc1": """ Retrieval-

Augmented Generation (RAG) combines a retriever with a generator. The retriever pulls relevant passages from a knowledge base. The generator uses those passages to produce grounded answers and r educe hallucinations.

## """, "doc2": """

Query decomposition breaks a complex question into simpler subquestions. It improves coverage, lets you retrieve per subquestion, and merge answers.

It is useful when a question asks for multiple facts or steps.

## """, "doc3": """

A simple retriever can score passages by token overlap (e.g., Jaccard similarity).

More advanced retrievers use TF-IDF, BM25, or dense embeddings. """, "doc4": """ To merge answers, order subanswers logically and keep citations if available.

When unsure, say so and surface the evidence used to answer. """,

## } # Splitting a sentences def split\_sentences(text: str): # Simple sentence splitter; good enough for the demo parts = re.split(r'(?<=[.!?])\s+', text.strip()) return [s.strip() for s in parts if s.strip()] KB = [] for doc\_id, raw in DOCS.items(): for sent in split\_sentences(raw): KB.append({"doc": doc\_id, "text": sent}) # Normalize text for token overlap def normalize(text: str): return re.sub(r"[^a-z0-9\s]", " ", text.lower()).split() # Simple Jaccard similarity for token overlap def jaccard(a\_tokens, b\_tokens): a, b = set(a\_tokens), set(b\_tokens) if not a and not b: return 0.0 return len(a & b) / len(a | b) # Decompose query into sub-queries def decompose\_query(query: str): """ Super-simple heuristic decomposition: Split on connectors (and/also/then/;/.), question marks Keep non-empty, trimmed parts """

\# Preserve question words by splitting on connectors but not removin g # words

chunks = re.split(r'\b(?:and then|and|also|then)\b|[?;]|(? <=\.)', query, flags=re.I) subs = [c.strip(" .") for c in chunks if c and c.strip(" .")] # If nothing sensible found, fall back to the whole query return subs or [query.strip()] # Retrieval method based on token overlap def retrieve\_snippets(subquery: str, k: int = 3): q\_tokens = normalize(subquery) scored = [] for item in KB: s\_tokens = normalize(item["text"]) score = jaccard(q\_tokens, s\_tokens)

## if score > 0: scored.append((score, item)) scored.sort(key=lambda x: x[0], reverse=True) return [it for \_, it in scored[:k]] # Answer a subquery using retrieved snippets def answer\_subquery(subquery: str): hits = retrieve\_snippets(subquery, k=3) if not hits: return {"subquery": subquery,

"answer": "No direct match found in the knowledge base.", "evidence": [],} # Stitch the top snippets as a concise answer unique = [] seen = set() for h in hits: if h["text"] not in seen: unique.append(h)

## seen.add(h["text"])

evidence = [f'{h["text"]} (from {h["doc"]})' for h in unique] answer\_text = " ".join(h["text"] for h in unique) return {"subquery": subquery, "answer": answer\_text, "evidence": evi dence} # Compose final structured response def compose\_response(query: str, subanswers): lines = [f"Original query: {query}", "", "Subquery:"] for i, a in enumerate(subanswers, 1): lines.append(f"{i}. {a['subquery']}") lines.append("") lines.append("Subquery Answers:")

![](images/page_292_equation_2.jpg)

## lines.append(f"{i}) {wrapped}") lines.append("") lines.append("Evidence used:") for i, a in enumerate(subanswers, 1): for ev in a["evidence"]: lines.append(f"- [{i}] {ev}") return "\n".join(lines) # Demo run if \_\_name\_\_ == "\_\_main\_\_": # 1. Create a complex query that needs decomposition complex\_query = (

"What is RAG and why is query decomposition helpful, " "also mention a simple retrieval method and how to merge the answer s?") # 2. Decompose the query into sub-queries subqs = decompose\_query(complex\_query)

## # 3. Answer each subquery subanswers = [answer\_subquery(sq) for sq in subqs] # 4. Compose and print the final structured response

## print(compose\_response(complex\_query, subanswers))

## Output:

**Original query: What is RAG and why is query decomposition helpful, also mention a simple retrieval method and how to merge the answers? Decomposed steps:**

## 1. What is RAG

**2. why is query decomposition helpful,**

## 3. mention a simple retrieval method

## 4. how to merge the answers Answers:

**1) Retrieval-Augmented Generation (RAG) combines a retriever with a generator. It is useful when a question asks for multiple facts or steps. 2) Query decomposition breaks a complex question into simpler sub-questions. It is useful when a question asks for multiple facts or steps. 3) Retrieval-Augmented Generation (RAG) combines a retriever with a generator. A simple retriever can score passages by token overlap (e.g., Jaccard similarity). The retriever pulls relevant passages from a knowledge base. 4) To merge answers, order sub-answers logically and keep citations if available. The generator uses those passages to produce grounded answers and reduce hallucinations.**

**When unsure, say so and surface the evidence used to answer. Evidence used:**

**- [1] Retrieval-Augmented Generation (RAG) combines a retriever with a generator. (from doc1)**

**- [1] It is useful when a question asks for multiple facts or steps. (from doc2)**

**- [2] Query decomposition breaks a complex question into simpler sub-questions. (from doc2)**

**- [2] It is useful when a question asks for multiple facts or steps. (from doc2)**

**- [3] Retrieval-Augmented Generation (RAG) combines a retriever with a generator. (from doc1)**

**- [3] A simple retriever can score passages by token overlap (e.g., Jaccard similarity). (from doc3)**

**- [3] The retriever pulls relevant passages from a knowledge base. (from doc1)**

**- [4] To merge answers, order sub-answers logically and keep citations if available. (from doc4)**

**- [4] The generator uses those passages to produce grounded answers and reduce hallucinations. (from doc1) - [4] When unsure, say so and surface the evidence used to answer. (from doc4)**

## Context-enriched response generation

Context-enriched response generation is a technique in RAG where the model goes beyond simply retrieving and answering a query by embedding additional contextual signals into the response. These signals can include metadata such as document source, author, timestamp, or domain-specific annotations, as well as structured information like tables, bullet points, or highlights that clarify relevance. By enriching the response with contextual cues, the system not only improves factual grounding but also enhances transparency, allowing users to understand why a particular answer was generated and where it originated. This approach increases trust, reduces ambiguity, and makes responses more actionable, especially in knowledgeintensive domains such as healthcare, finance, and legal research, where both accuracy and provenance of information are critical.

**Recipe 80** This recipe demonstrates how to implement context-enriched response generation:

1. Break the document into sentence chunks.

2. Load a lightweight embedding model.

3. Encode all sentences into vector embeddings.

4. Build a FAISS index to enable fast nearest-neighbor search.

5. Run the demo: a. Use example document. b. Initialize the responder with the sample text.

6. Install required packages: **pip install sentence-transformers faiss-cpu numpy context\_enriched\_response\_generation.py** Refer to the following code: # context\_enriched\_response\_generation.py from sentence\_transformers import SentenceTransformer import faiss import numpy as np class ContextEnrichedResponder: def \_\_init\_\_(self, text: str): # Split into chunks (sentences for simplicity) self.sentences = [s.strip() for s in text.split(".") if s.strip()] # Embedding model (local, no API key needed) self.model = SentenceTransformer("all-MiniLM-L6-v2")

## # Encode sentences into embeddings self.embeddings = self.model.encode(self.sentences) # Build FAISS index for similarity search d = self.embeddings.shape[1] self.index = faiss.IndexFlatL2(d) self.index.add(np.array(self.embeddings).astype("float32")) def retrieve(self, query: str, k: int = 2): """Find top-k most relevant sentences""" q\_emb = self.model.encode([query]) D, I = self.index.search(np.array(q\_emb).astype("float32"), k) return [self.sentences[i] for i in I[0]] def respond(self, query: str, k: int = 2) -> str: # Retrieve relevant context retrieved = self.retrieve(query, k=k) enriched\_answer = " ".join(retrieved) if retrieved else "No relevant inf

o found." return enriched\_answer if \_\_name\_\_ == "\_\_main\_\_": # Example document sample\_text = """ Retrieval-Augmented Generation (RAG) is an AI technique that combines information retrieval with text generation. It improves factual accurac y by grounding answers in external knowledge sources. RAG reduces hallucinations, which are false or madeup outputs generated by AI models.

This makes it especially useful for applications like chatbots, search assistants, and knowledge-intensive question answering. """ bot = ContextEnrichedResponder(sample\_text)

## # Example query print("Q: What is RAG?")

## print("A:", bot.respond("What is RAG?", k=2)) 7. Print example query and its response. Output:

**Q: What is RAG?**

**A: RAG reduces**

**hallucinations, which are false or made-up outputs generated by AI models Retrieval-Augmented Generation (RAG) is an AI technique that combines**

**information retrieval with text generation**

# Progressive disclosure response generation

Progressive disclosure response generation is a method in RAG where answers are revealed in a step-by-step manner rather than all at once. Instead of overwhelming the user with a long or complex response, the system gradually discloses information, starting with a concise summary or direct answer, followed by deeper layers of detail upon request or as the interaction continues. This approach not only improves readability but also supports different user preferences, like those who want quick answers can stop early, while those seeking comprehensive insights can continue exploring. By structuring responses progressively, RAG systems enhance engagement, encourage interactive exploration, and ensure that users receive information at the right level of depth without cognitive overload. Proper production systems must use LangChain’s **CallbackHandler** to stream live tokens from the model.

**Recipe 81** This recipe demonstrates how to implement progressive disclosure response generation: 1. Sample document text. This text can be replaced with any relevant

## document.

2. Define the method to retrieve context from the document.

3. Define the method to get the model response with context.

4. Progressively disclose the response.

5. Create an example query for the program.

6. Run the progressive disclosure for each query and print the response.

7. Install required packages: **pip install transformers torch progressive\_disclosure\_response.py**

## Refer to the following code: # progressive\_discosure\_response.py from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

import re

## import time

\# 1. Load model and tokenizer (local, no API key needed) model\_name = "google/flan-t5-large" tokenizer = AutoTokenizer.from\_pretrained(model\_name) model = AutoModelForSeq2SeqLM.from\_pretrained(model\_name) # 2. Sample document text document\_text = """

## Retrieval-

Augmented Generation (RAG) is an AI technique that combines infor mation retrieval with natural language generation to improve the accuracy of answers. In R AG, when a question is asked, the system first searches for relevant documents or data sources, then uses a language model to generate a response based on the retrieved information. This metho d

## reduces hallucinations

by grounding the model's output in real data. RAG is widely used in chatbots, customer support, and knowledge management systems to provide factual and contextaware responses. """ # 3. Define the method to retrieve context from the document def retrieve\_context(document: str, query: str, window: int = 200) - > str: query\_words = query.lower().split() doc\_lower = document.lower() for word in query\_words: idx = doc\_lower.find(word) if idx != -1: start = max(idx - window, 0) end = min(idx + window, len(document)) return document[start:end] return document[:400] # 4. Define the method to get model response with context def get\_model\_response\_with\_context(query: str, context: str) -> str: prompt = f"Answer the question using the following context:\n{conte xt}\n\nQuestion: {query}" inputs = tokenizer(prompt, return\_tensors="pt") outputs = model.generate(\*\*inputs, max\_new\_tokens=600, do\_sample=True, top\_p=0.95,

![](images/page_299_equation_2.jpg)

## rip() if not response:

response = "Sorry, I could not generate a response based on the document."

## return response # 5. Method to progressively disclose response def progressive\_disclosure\_auto(response: str, chunk\_size: int = 2, del

ay: float = 2):

## """

Automatically reveals response in chunks with a time delay. """ sentences = re.split(r'(?<=[.!?]) +', response) total = len(sentences) start = 0 while start < total: end = min(start + chunk\_size, total) chunk = " ".join(sentences[start:end]) print("\n" + chunk + "\n") start = end time.sleep(delay) # pause before next chunk # 6. Example queries queries = ["Explain RAG in AI", "How does RAG reduce hallucinations?"

## ]

\# 7. Run the progressive disclosure for each query and print the # response for query in queries: print(f"\n Query: {query}\n") context = retrieve\_context(document\_text, query) full\_response = get\_model\_response\_with\_context(query, context)

![](images/page_301_equation_0.jpg)

Output:

**Query: Explain RAG in AI**

**Bot is revealing response automatically:**

**Retrieval-Augmented Generation is an AI technique that combines information retrieval with natural language generation -- End of response ---**

**Query: How does RAG reduce hallucinations?**

**Bot is revealing response automatically:**

**natural language generation**

**--- End of response ---**

## Conclusion

Response generation with LLMs in RAG systems is not just about producing fluent answers, but about ensuring they are accurate, contextaware, and trustworthy. Techniques such as confidence scoring, query decomposition, context enrichment, and progressive disclosure help bridge the gap between raw retrieval and meaningful user-facing responses, making RAG systems more reliable and user-friendly. However, the quality of these responses is heavily influenced by how effectively the model is guided through its inputs.

Agentic RAG uses the LLM to control retrieval. After generating a preliminary answer, the model evaluates whether retrieved documents provide sufficient, relevant evidence. If not, it rewrites the query or issues targeted sub-queries and re-runs retrieval (optionally with different retrievers, filters, or time windows). Repeat until stopping criteria (confidence threshold, max iterations, token/budget limits) are met. This pattern reduces hallucinations and is recommended for production RAG when queries are ambiguous or when documents vary in quality. This naturally leads to the next chapter, where we will explore how carefully crafted prompts can shape model behaviour, optimize the use of retrieved knowledge, and ultimately elevate the performance of RAG pipelines.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_302_image_2.jpg)

## CHAPTER 8

# Prompt Engineering for RAG

## Introduction

## Systems

Prompt engineering is at the heart of effective RAG systems, shaping how large language models interpret user queries, interact with retrieved content, and produce grounded responses. While retrieval provides access to relevant documents and generation produces the final output, prompts act as the bridge that aligns the two. Well-designed prompts can reduce hallucinations, enforce factual consistency, improve reasoning, and guide the model toward more transparent and trustworthy answers. From simple grounding instructions to advanced strategies like chain-of-thought, cited response, or structured output prompting, the design of prompts directly influences the quality and reliability of RAG workflows. This chapter introduces the key principles and techniques of prompt engineering, laying the foundation for building RAG systems that are not only accurate but also interpretable, robust, and aligned with real-world needs.

## Structure

## In this chapter, we will cover the following topics:

Software requirements
Context-grounded prompting
Chain-of-thought prompting
Query reformulation prompting
Multi-prompt ensemble
Confidence-aware prompting
Cited response prompting
Structured output prompting
Summarization prompting
Evidence highlighting prompting

## Objectives

By the end of the chapter, the readers will explore how prompt engineering enhances the effectiveness of RAG systems by guiding LLMs to generate accurate, relevant, and context-aware responses. It covers techniques for structuring prompts, incorporating retrieved evidence, handling multi-turn interactions, and reducing hallucinations. By the end of the chapter, readers will gain practical skills in designing prompts that optimize the synergy between retrieval and generation, enabling more reliable and user-aligned RAG applications.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

**Python**: Python 3.13.3 version or higher

**LangChain**: 1.0.5

**LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

## Figure 8.1 illustrates prompt engineering:

![](images/page_306_image_0.jpg)

Figure 8.1: Prompt engineering

## Context-grounded prompting

Context-grounded prompting is a technique in RAG where the model is explicitly instructed to generate answers only from the retrieved documents rather than relying on its internal memory. By anchoring responses in provided evidence, this approach reduces hallucinations and ensures factual consistency. The prompt itself acts as a guardrail, reminding the model to quote, paraphrase, or summarize strictly from context while avoiding speculation. In practice, context-grounded prompting enhances reliability, especially in knowledge-intensive domains such as legal, financial, or scientific applications, where traceability to source material is essential.

**Recipe 82** This recipe demonstrates how to implement context-grounded prompting:

1. Split context text into sentences for finer retrieval granularity.

2. Load small embedding model **sentence-transformers**/**all-MiniLM-L6-v2** suitable for CPU.

3. Pre-compute context embeddings. This speeds up retrieval during queries using **convert\_to\_tensor = True** for efficient similarity search.

4. Load a lightweight LLM for text generation using a small model suitable for CPU.

5. Embed the query for similarity search.

6. Retrieve top-k relevant context sentences using semantic search to find

## the most relevant context.

7. Combine retrieved sentences into a single context string.

8. Create a strong prompt with retrieved context, emphasizing clarity and completeness in the response.

9. Generate the answer using the LLM and limit the length of the response for conciseness.

10. Print the results for clarity. Print the query, retrieved context, and final

## answer.

11. Install required packages: **pip install sentence-transformers transformers torch context\_grounded\_prompting.py** Refer to the following code:

\# context\_grounded\_prompting.py

## # Example of # context-

\# grounded prompting using lightweight models suitable for CPU from sentence\_transformers import SentenceTransformer, util from transformers.pipelines import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # Initialize models and context using a small embedding model for # efficiency

## # Pre-

#computing embeddings for context to speed up retrieval and # splitting context into manageable chunks (sentences) class ContextGroundedResponder:

def \_\_init\_\_(self, context\_text: str):

\# 1. Split context text into sentences for finer retrieval granularity

self.context\_sentences = [s.strip() for s in context\_text.split(".") i f s.strip()]

\# 2. Load small embedding model sentence-transformers/ # all-MiniLM-L6-v2 suitable for CPU

self.model = SentenceTransformer("all-MiniLM-L6-v2")

\# 3. Pre-#compute context embeddings.This speeds up retrieval during #queries using convert\_to\_tensor = True for efficient #similarity search self.context\_embeddings = self.model.encode(self.context\_sente nces, convert\_to\_tensor=True)

\# 4. Load a lightweight LLM for text generation using a small # model suitable for CPU

self.llm = pipeline("text2text-generation", model="google/flant5-base", device=-1) # Method to answer queries using retrieved context to ground the # response and stronger prompt to ensure complete sentences # Limiting response length for conciseness

def answer(self, query: str, top\_k: int = 2, max\_length: int = 150):

\# 5. Embed the query for similarity search query\_embedding = self.model.encode(query, convert\_to\_tensor =True)

\# 6. Retrieve

\# topk relevant context sentences using semantic search to find the most # relevant context hits = util.semantic\_search(query\_embedding, self.context\_embe ddings, top\_k=top\_k)[0] # 7. Combine retrieved sentences into a single context string retrieved\_context = " ".join([self.context\_sentences[hit['corpus\_i

d']] for hit in hits]) # 8. Create a strong prompt with retrieved context # Emphasizing clarity and completeness in the response prompt = f"""You are a helpful assistant. Use the following context to answer the question in one or two compl ete sentences.

Do not just repeat words — provide a clear explanation. Context: {retrieved\_context} Question: {query} Answer:"""

\# 9. Generate the answer using the LLM # Limiting the length of the response for conciseness

llm\_output = self.llm(prompt, max\_length=max\_length, num\_ret urn\_sequences=1)

answer\_text = llm\_output[0]["generated\_text"] # 10. Print the results for clarity # Print the query, retrieved context, and final answer print("Query:", query) print("Retrieved Context:", retrieved\_context) print("Answer:", answer\_text, "\n") return answer\_text # Example usage if \_\_name\_\_ == "\_\_main\_\_":

document\_text = """

Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation. It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory. """ bot = ContextGroundedResponder(document\_text) query = "How does RAG reduce hallucinations?" bot.answer(query)

## Output:

**Query: How does RAG reduce hallucinations?**

**Retrieved Context: It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation Answer: Retrieval-Augmented Generation (RAG) is a technique** **that improves AI responses by combining document retrieval with language generation. It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory.**

## Chain-of-thought prompting

Chain-of-thought prompting is a strategy that guides the model to reason step by step before producing a final answer. In the context of RAG, this means encouraging the model first to analyze retrieved documents, break down the evidence, and then synthesize an answer grounded in those sources. Instead of directly outputting a response, the model is prompted to reveal its intermediate reasoning process, such as identifying relevant passages, comparing details, or highlighting conflicts in the evidence. This structured reasoning improves factual accuracy, transparency, and interpretability, while reducing the chance of hallucinations. For complex, multi-step queries, chain-of-thought prompting allows RAG systems to emulate analytical thinking, ensuring that conclusions are not only correct but also explainable and tied back to the retrieved context.

**Recipe 83** This chapter demonstrates how to implement chain-of-thought prompting in the RAG system:

1. Split context into sentences for finer retrieval granularity.

2. Load a small embedding model for CPU.

3. Pre-compute context embeddings. This speeds up retrieval during queries using **convert\_to\_tensor** for efficient similarity search.

4. Embed the question for similarity search.

5. Retrieve relevant context sentences.

6. Create a ranked context string.

7. Create a chain-of-thought style prompt. Encouraging step-by-step reasoning before the final answer.

8. Generate the answer using the LLM and limit the length of the

response for conciseness.

9. Ensure the final answer is clearly marked

10. Install required packages: **pip install sentence-transformers transformers torch accelerate chain\_of\_thought\_style\_prompting.py** Refer to the following code: # chain\_of\_thought\_style\_prompting.py # Example of chain-of-#thought style prompting using lightweight models suitable for CPU from sentence\_transformers import SentenceTransformer, util from transformers.pipelines import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") class ChainOfThoughtResponder: def \_\_init\_\_(self, context\_text: str): # 1. Split context into sentences for finer retrieval #granularity self.context\_sentences = [s.strip() for s in context\_text.split(".") i f s.strip()]

## # 2. Load small embedding model for CPU self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

\# 3. Pre-#compute context embeddings. This speeds up retrieval during queries # Using convert\_to\_tensor for efficient similarity search self.context\_embeddings = self.embedder.encode(self.context\_se ntences, convert\_to\_tensor=True) # 4. Load a lightweight LLM for text generation # Using a small model suitable for CPU self.llm = pipeline("text2text-generation", model="google/flan-

t5-base", device=-1)

def answer(self, question: str, top\_k: int = 2, max\_length: int = 200)

: # 5. Embed the question for similarity search query\_embedding = self.embedder.encode(question, convert\_to\_t

ensor=True) # 6. Retrieve top-k relevant context sentences hits = util.semantic\_search(query\_embedding, self.context\_embe ddings, top\_k=top\_k)[0] retrieved = [self.context\_sentences[hit['corpus\_id']] for hit in hits

] # 7. Create ranked context string ranked\_context = "\n".join([f" Top {i+1}: {sent}" for i, sent in e

numerate(retrieved)]) # 8. Create a chain-of-thought style prompt # Encouraging step-by-step reasoning before the final answer prompt = f"""You are a reasoning assistant. Use the context below to answer the question. Context: {ranked\_context} Question: {question} Think step by step: - Write 2–3 bullet points of reasoning based on the context. - Then write the final answer clearly after 'Final Answer:'. Format: - Reasoning bullets --- Final Answer: &lt;short answer&gt; """ # 9. Generate the answer using the LLM # Limiting the length of the response for conciseness

llm\_output = self.llm(prompt, num\_return\_sequences=1) answer\_text = llm\_output[0]["generated\_text"] # 10. Ensure the final answer is clearly marked if "Final Answer:" not in answer\_text:

answer\_text += f"\nFinal Answer: {retrieved[0]}" # 11. Print the results for clarity # Print the question, ranked context, and final answer print("Question:", question) print("Retrieved Context (ranked):") print(ranked\_context) print("\nModel output:\n") print(answer\_text) return answer\_text # Example usage if \_\_name\_\_ == "\_\_main\_\_":

document\_text = """ Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining

document retrieval with language generation. It reduces

hallucinations by grounding answers in retrieved documents instead of relying only on the model's

memory. """ bot = ChainOfThoughtResponder(document\_text) bot.answer("How does RAG reduce hallucinations?")

11. Print the results for clarity. Print the question, ranked context, and final answer. Output: **Question: How does RAG reduce hallucinations? Retrieved Context (ranked):**

**Top 1: It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory**

**Top 2: Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation**

**Model output: Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation Final Answer: It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory**

## Query reformulation prompting

Query reformulation prompting is a technique in RAG that improves retrieval quality by rewriting or expanding the user’s query into forms that are better aligned with the language and structure of the knowledge base. Since user queries are often ambiguous, incomplete, or phrased differently from how information is stored in documents, reformulation helps bridge this gap. By prompting the model to generate alternative phrasings, synonyms, or decomposed sub-queries, the system can retrieve a broader and more relevant set of documents. This reduces the risk of missing critical evidence and increases the likelihood of grounding answers in the most useful context.

**Recipe 84** This recipe demonstrates how to perform query reformulation prompting:

1. Split context into sentences for finer retrieval granularity.

2. Pre-compute context embeddings with the embedding model (**all-MiniLM-L6-v2**, CPU only). This speeds up retrieval during queries using **convert\_to\_tensor** for efficient similarity search.

3. Load a lightweight LLM for text generation using a small model suitable for CPU.

4. Reformulate the query for clarity and specificity.

5. Embed the reformulated query for similarity search.

6. Retrieve top-k relevant context sentences using semantic search.

7. Create a prompt that encourages step-by-step reasoning and a final, concise answer.

8. Generate the answer using the LLM and limit the length of the response for conciseness.

9. Print the results for clarity. Print the original query, reformulated query, retrieved context, and final answer.

10. Install required packages: **pip install sentence-transformers transformers torch query\_reformulation\_prompting.py**

## Refer to the following code: # query\_reformulation\_prompting.py # Example of query reformulation prompting using lightweight model

s # suitable for CPU from sentence\_transformers import SentenceTransformer, util from transformers.pipelines import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") class QueryReformulationResponder: def \_\_init\_\_(self, context\_text: str): # 1. Split context into sentences for finer retrieval #granularity self.context\_sentences = [s.strip() for s in context\_text.split(".") i f s.strip()]

## # 2. Pre-

#compute context embeddings with Embedding model (all-#MiniLM-L6-#v2, CPU only)

## # This speeds up retrieval during queries using #convert\_to\_tensor for efficient similarity search self.embedding\_model = SentenceTransformer("all-MiniLM-L6-

v2") self.context\_embeddings = self.embedding\_model.encode(self.co ntext\_sentences, convert\_to\_tensor=True) # 3. Load a lightweight LLM for text generation using a small

## #model suitable for CPU self.generator = pipeline("text2textgeneration", model="google/flan-t5-base", device=-1) def reformulate\_query(self, query: str) -> str: # Simple reformulation (could be more complex) return query.replace("RAG", "Retrieval-Augmented Generation (RAG)") def answer(self, query: str, top\_k: int = 2): # 4. Reformulate the query for clarity and specificity reformulated\_query = self.reformulate\_query(query) # 5. Embed the reformulated query for similarity search query\_embedding = self.embedding\_model.encode(reformulated \_query, convert\_to\_tensor=True) # 6. Retrieve top-#k relevant context sentences using semantic search hits = util.semantic\_search(query\_embedding, self.context\_embe ddings, top\_k=top\_k)[0]

retrieved\_contexts = [self.context\_sentences[hit['corpus\_id']] for

## hit in hits] # 7. Create a prompt that encourages step-by-#step reasoning and a final concise answer

prompt = (

f"Question: {reformulated\_query}\n" f"Context:\n- {retrieved\_contexts[0]}\n- {retrieved\_contexts[1

]}\n\n"

"Answer step by step using the context, " "then give a concise conclusion prefixed with 'Final

Answer:'.") # 8. Generate the answer using the LLM # Limiting the length of the response for conciseness model\_output = self.generator(prompt,

clean\_up\_tokenization\_spaces=True)[0]["generated\_text"] # 9. Print the results for clarity # Print the original query, reformulated query, retrieved

#context, and final answer return f"Original Query: {query}\n Reformulated Query:

{reformulated\_query}\n" \

f" Retrieved Context (ranked):\n Top 1: {retrieved\_contexts[0]}\n Top 2: {retrieved\_contexts[1]}\n\n" \ f"Model output:\n\n{model\_output}"

\# Example usage if \_\_name\_\_ == "\_\_main\_\_":

document\_text = """

Retrieval-Augmented Generation (RAG) is a technique that improves AI respon ses by combining document retrieval with language generation. It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory.

## """ # Create the responder with the provided context bot = QueryReformulationResponder(document\_text) # Ask a question that benefits from query reformulation query = "Why does RAG help AI give better answers?"

## print(bot.answer(query)) Output:

**Original Query: Why does RAG help AI give better answers? Reformulated Query: Why does Retrieval-Augmented Generation (RAG) help AI give better answers?**

**Retrieved Context (ranked):**

**Top 1: Retrieval-Augmented Generation (RAG) is a technique**

**that improves AI responses by combining document retrieval with language generation Top 2: It reduces hallucinations by grounding answers in**

**retrieved documents instead of relying only on the model's memory**

**Model output: It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory**

## Multi-prompt ensemble

Multi-prompt ensemble is a prompting strategy in RAG where multiple variations of a prompt are used in parallel, and their outputs are combined to produce a more accurate, robust, and balanced response. Instead of relying on a single prompt formulation, which may bias the model toward a narrow interpretation, an ensemble leverages diversity in phrasing, reasoning style, or summarization approach. For example, one prompt may emphasize extractive answers, another may encourage reasoning chains, while a third focuses on query-specific summarization. The resulting outputs can then be aggregated through ranking, majority voting, or confidence scoring to produce the final grounded answer. This approach mitigates the weaknesses of individual prompts, improves coverage of relevant information, and significantly reduces hallucination risks.

**Recipe 85** It demonstrates how to implement a multi-prompt ensemble:

1. Prepare context sentences.

2. Context embeddings using **SentenceTransformer** using a smaller model, **all-MiniLM-L6-v2**, for efficiency.

3. Pipeline for text generation using a small model **text2text-generation**.

4. Retrieve relevant contexts for the query.

5. Combine multiple contexts into a single string.

6. Generate outputs using multiple prompts.

7. Ensemble the outputs into a final answer.

8. Return the final answer along with retrieved contexts and individual prompt outputs.

9. Print the ensemble answer

10. Install required packages: **pip install sentence-transformers transformers torch multi\_prompt\_ensemble.py** Refer to the following code: # multi\_prompt\_ensemble.py # Demonstrates multi-#prompting and ensemble techniques using a small LLM and sentence

#embeddings. from sentence\_transformers import SentenceTransformer, util from transformers.pipelines import pipeline import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") class MultiPromptEnsembleResponder:

def \_\_init\_\_(self, context\_text: str):

\# 1. Prepare context sentences self.context\_sentences = [s.strip() for s in context\_text.split(".") i

f s.strip()]

\# 2. Context embeddings using SentenceTransformer # using a smaller model all-MiniLM-L6-v2 for efficiency self.embedding\_model = SentenceTransformer("all-MiniLM-L6- v2") self.context\_embeddings = self.embedding\_model.encode(self.co ntext\_sentences, convert\_to\_tensor=True) # 3. Pipeline for text generation using a small model #text2text-generation self.generator = pipeline("text2textgeneration", model="google/flan-t5-base", device=-1) def retrieve\_context(self, query: str, top\_k: int = 2): # Semantic search to find top\_k relevant contexts query\_embedding = self.embedding\_model.encode(query, conve

rt\_to\_tensor=True) hits = util.semantic\_search(query\_embedding, self.context\_embe ddings, top\_k=top\_k)[0] return [self.context\_sentences[hit['corpus\_id']] for hit in hits] def generate\_with\_prompts(self, query: str, contexts: list): # Multiple prompting strategies prompts = [f"Answer the question directly.\nQuestion: {query}\nContext:

{contexts}",

f"Explain step by step before giving the final answer.\nQuestio n: {query}\nContext: {contexts}",

f"Give a concise oneline answer.\nQuestion: {query}\nContext: {contexts}"] outputs = [] for i, prompt in enumerate(prompts, 1): result = self.generator(prompt, clean\_up\_tokenization\_spaces=True)[0]["generated\_text"] outputs.append(f"Prompt {i} output: {result}") return outputs def ensemble\_answer(self, query: str, top\_k: int = 2): # 4. Retrieve relevant contexts for the query retrieved\_contexts = self.retrieve\_context(query, top\_k) # 5. Combine multiple contexts into a single string contexts\_text = " ".join(retrieved\_contexts) # 6. Generate outputs using multiple prompts prompt\_outputs = self.generate\_with\_prompts(query, contexts\_te xt) # 7. Ensemble the outputs into a final answer final\_prompt = (f"Here are multiple answers to the same question:\n\n" f" {prompt\_outputs[0]}\n\n{prompt\_outputs[1]}\n\n{prompt\_outputs[2]}\n\n"

f"Now combine them into a single best answer.\nFinal Answer

:") final\_answer = self.generator(final\_prompt,

clean\_up\_tokenization\_spaces=True)[0]["generated\_text"] # 8. Return the final answer along with retrieved contexts and

#individual prompt outputs return f"Query: {query}\nRetrieved Contexts:\n- {retrieved\_cont

exts[0]}\n- {retrieved\_contexts[1]}\n\n" \

f" Multi-Prompt Outputs:\n" + "\n".join(prompt\_outputs) + f"\n\n Ensemble Fi nal Answer:\n{final\_answer}" # Example usage if \_\_name\_\_ == "\_\_main\_\_": document\_text = """

Retrieval-Augmented Generation (RAG) is a technique that improves AI respon ses by combining document retrieval with language generation. It reduces hallucinations by grounding answers in retrieved documents

## instead of relying only on the model's memory. """ bot = MultiPromptEnsembleResponder(document\_text) query = "How does RAG reduce hallucinations?" # 9. Print the ensemble answer

## print(bot.ensemble\_answer(query)) Output:

**Query: How does RAG reduce hallucinations?**

**Retrieved Contexts: - It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory - Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation Multi-Prompt Outputs: Prompt 1 output: grounding answers in retrieved documents Prompt 2 output: Grounding answers in retrieved documents instead of relying only on the model's memory. RAG is a** **technique that improves AI responses by combining document retrieval with language generation. The final answer: grounding answers in retrieved documents instead of relying only on the model's memory.**

**Prompt 3 output: grounding answers in retrieved documents Ensemble Final Answer:**

**grounding answers in retrieved documents**

## Confidence-aware prompting

Confidence-aware prompting is a technique in RAG that instructs the model not only to generate an answer grounded in retrieved documents but also to express its level of certainty in response. Instead of always producing a definitive statement, the model is prompted to reflect on the strength of the available evidence, flag gaps, or explicitly say when the answer cannot be found. This reduces overconfidence and helps users better judge the reliability of outputs. Confidence-aware prompting often pairs factual answers with markers such as high confidence, medium confidence, or low confidence, sometimes linked to citations or supporting text. In real-world RAG applications, this strategy is vital for decision-making contexts like medicine, law, or finance, where acknowledging uncertainty can be as important as providing an answer itself.

**Recipe 86** This recipe demonstrates how to implement confidence-aware prompting:

1. Prepare context sentences.

2. Context embeddings using **SentenceTransformer** using a smaller model, **all-MiniLM-L6-v2**, for efficiency.

3. Pipeline for text generation using a small model **text2text-generation**.

4. Retrieve relevant contexts for the query.

5. Combine multiple contexts into a single string.

6. Create a prompt with the query and retrieved context.

7. Generate model output using **max\_length=200** and **clean\_up\_tokenization\_spaces=True** for better output.

8. Estimate retrieval confidence based on similarity scores.

9. Return the answer along with confidence and retrieved contexts.

10. Print the answer with confidence score.

11. Install required packages: **pip install sentence-transformers transformers torch confidence\_aware\_prompting.py**

## Refer to the following code: # confidence\_aware\_prompting.py # Demonstrates confidence-

\# aware prompting using a small LLM and sentence embeddings. from sentence\_transformers import SentenceTransformer, util from transformers.pipelines import pipeline class ConfidenceAwareResponder:

def \_\_init\_\_(self, context\_text: str):

\# 1. Prepare context sentences self.context\_sentences = [s.strip() for s in context\_text.split(".") i

f s.strip()]

\# 2. Context embeddings using SentenceTransformer # using a smaller model all-MiniLM-L6-v2 for efficiency self.embedding\_model = SentenceTransformer("all-MiniLM-L6- v2") self.context\_embeddings = self.embedding\_model.encode(self.co ntext\_sentences, convert\_to\_tensor=True) # 3. Pipeline for text generation using a small model #text2text-generation self.generator = pipeline("text2textgeneration", model="google/flan-t5-base", device=-1) def retrieve\_context(self, query: str, top\_k: int = 2):

```python
query_embedding = self.embedding_model.encode(query, conve
rt_to_tensor=True)
 hits = util.semantic_search(query_embedding, self.context_embe
ddings, top_k=top_k)[0]
 return [(self.context_sentences[hit['corpus_id']], float(hit['score'])
) for hit in hits]
 def answer(self, query: str, top_k: int = 2):
 # 4. Retrieve relevant contexts for the query
 retrieved = self.retrieve_context(query, top_k)
 # 5. Combine multiple contexts into a single string
 context_text = " ".join([ctx for ctx, _ in retrieved])
 # 6. Create a prompt with the query and retrieved context
 prompt = (
 f"Question: {query}\n"
 f"Context: {context_text}\n\n"
 f"Answer clearly and concisely."
 )
 # 7. Generate model output
 # Using max_length=200 and clean_up_tokenization_spaces=
#True for better output
 model_output = self.generator(prompt, clean_up_tokenization_s
paces=True)[0]["generated_text"]
 # 8. Estimate retrieval confidence based on similarity
#scores
 avg_score = sum(score for _, score in retrieved) / len(retrieved)
 if avg_score > 0.7:
 confidence = "High"
 elif avg_score > 0.5:
 confidence = "Medium"
 else:
```

confidence = "Low"

\# 9. Return the answer along with confidence and #retrieved contexts

return f"""

Query: {query}

Retrieved Contexts: """ + "\n".join([f"- {ctx} (score={score:.3f})" for ctx, score in retrieved]) + f""" Model output: {model\_output} Confidence: {confidence} (avg similarity={avg\_score:.3f}) """ # Example usage if \_\_name\_\_ == "\_\_main\_\_": document\_text = """

Retrieval-Augmented Generation (RAG) is a technique that improves AI respon ses by combining document retrieval with language generation.

It reduces hallucinations by grounding answers in retrieved documents

instead of relying only on the model's memory.

""" bot = ConfidenceAwareResponder(document\_text) query = "How does RAG reduce hallucinations?" # 10. Print the answer with confidence score print(bot.answer(query)) Output: **Query: How does RAG reduce hallucinations? Retrieved Contexts:**

**- It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory (score=0.391)**

**- Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation (score=0.169) Model output:**

**grounding answers in retrieved documents**

**Confidence: Low (avg similarity=0.280)**

## Cited response prompting

Cited response prompting is a RAG technique that ensures every generated answer is explicitly linked back to the retrieved sources. Instead of presenting information as free-floating text, the model is guided to include short quotes, reference markers, or inline citations that point directly to the supporting evidence. This approach strengthens factual grounding, reduces hallucinations, and provides users with a transparent trail to verify the answer against the original documents. In knowledge-intensive fields such as academia, law, healthcare, and policy, cited response prompting is particularly valuable because it combines accuracy with accountability. By embedding references in the output, RAG systems not only deliver correct information but also build user trust by showing exactly where that information came from.

**Recipe 87** This recipe demonstrates how to write a program for cited response prompting:

1. Prepare a document text. Here, we use a small example for a demo.

2. Assign unique IDs to each document for citation.

3. Build an FAISS index for document retrieval using sentence embeddings.

4. Initialize FAISS index and add document embeddings.

5. Generate an answer with citations.

6. Create a prompt with context and query.

7. Print the answer with citations

8. Install required packages: **pip install sentence-transformers cited\_response\_prompting.py** Refer to the following code: # cited\_response\_prompting.py # Demonstrates cited response prompting using a small LLM and sent ence #embeddings with FAISS. from sentence\_transformers import SentenceTransformer import faiss import numpy as np # 1. Prepare a document text, here we use a small example for demo documents = ["RAG reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory.", "It improves AI responses by combining document retrieval with language generation."] # 2. Assign unique IDs to each document for citation doc\_ids = [f"[{i+1}]" for i in range(len(documents))] # 3. Build FAISS index for document retrieval using sentence embedd ings model = SentenceTransformer("all-MiniLM-L6-v2") doc\_embeddings = model.encode(documents) # 4. Initialize FAISS index and add document embeddings index = faiss.IndexFlatL2(doc\_embeddings.shape[1]) index.add(np.array(doc\_embeddings))

\# Function to retrieve top\_k documents for a query def retrieve(query, top\_k=2):

query\_emb = model.encode([query])

distances, indices = index.search(np.array(query\_emb), top\_k) retrieved = [(doc\_ids[i], documents[i]) for i in indices[0]] return retrieved # Function to build context string with citations def build\_context(retrieved):

context = ""

for doc\_id, doc\_text in retrieved:

context += f”{doc\_id} {doc\_text}\n”

return context ## 5. Generate answer with citations def generate\_answer(query): retrieved = retrieve(query) context = build\_context(retrieved)

## # 6. Create a prompt with context and query prompt = f""" Context: {context} Question: {query}

Answer clearly, and cite sources using their IDs like [1], [2]. """

answer = "RAG reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory [1].

Additionally, it improves AI responses by combining document retrie val with language generation [2]."

## return answer # Example usage query = "How does RAG reduce hallucinations?" # 7. Print the answer with citations

## print(generate\_answer(query)) Output:

**RAG reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory [1].**

**Additionally, it improves AI responses by combining document retrieval with language generation [2].**

## Structured output prompting

Structured output prompting is a technique in RAG where the model is guided to generate responses in a predefined, machine-readable format such as JSON, tables, or bullet-point schemas. Instead of producing free-form text, the model is explicitly instructed to organize information into slots, fields, or categories, making the output easier to parse, integrate, and use in downstream systems. This approach is especially useful when building applications that require consistency, such as summarizing documents into key-value fields, extracting entities from legal texts, or formatting insights for dashboards. By constraining the model to adhere to a structure, developers reduce ambiguity, improve automation, and ensure that RAG outputs are not just accurate but also immediately actionable. Structured output prompting is thus a cornerstone for bridging natural language generation with real-world data workflows.

**Recipe 88** This recipe demonstrates how to write a program for structured output prompting:

1. Load model and tokenizer using a small model **flan-t5-base** for demonstration.

2. Question and retrieved contexts.

3. Combine context into a single string.

4. Create a prompt enforcing JSON output.

5. Generate the response.

6. Parse the JSON response. Attempt to parse the response; if it fails, return raw text.

7. Print structured JSON output.

8. Install required packages: **pip install torch transformers structured\_output\_prompting.py**

## Refer to the following code: # structure\_output\_prompting.py

\# Demonstrates structured output prompting using a small LLM and # strict JSON format.

## Import json

from transformers import AutoTokenizer, AutoModelForSeq2SeqLM # 1. Load model and tokenizer using a small model flan-t5- #base for demonstration

## model\_name = “google/flan-t5-base” tokenizer = AutoTokenizer.from\_pretrained(model\_name) model = AutoModelForSeq2SeqLM.from\_pretrained(model\_name, de vice\_map=”cpu”) # 2. Question and retrieved contexts query = “How does RAG reduce hallucinations?” contexts = [

“It reduces hallucinations by grounding answers in retrieved documen ts

## instead of relying only on the model’s memory.”, “Retrieval-

Augmented Generation (RAG) is a technique that improves AI respon ses by

combining document retrieval with language generation.”] # 3. Combine contexts into a single string context\_text = “\n”.join(contexts) # 4. Create a prompt enforcing JSON output

## prompt = f””” You are a helpful assistant.

Answer the question strictly in the following JSON format: {{“query”: “…”, “retrieved\_context”: [“…”, “…”], “answer”: “…”}} Question: {query} Context: {context\_text}

## Answer: “”” # 5. Generate the response

inputs = tokenizer(prompt, return\_tensors=”pt”, truncation=True) outputs = model.generate(\*\*inputs, max\_new\_tokens=200)

![](images/page_333_equation_5.jpg)

## # 6. Parse the JSON response # Attempt to parse the response; if it fails, return raw text

try: parsed = json.loads(raw\_answer) except json.JSONDecodeError: parsed = {“query”: query, “retrieved\_context”: contexts,

“answer”: raw\_answer} # 7. Print structured JSON output

print(json.dumps(parsed, indent=2)) Output:

**Json**

{**"query": "How does RAG reduce hallucinations?", "retrieved\_context": ["It reduces hallucinations by grounding answers in retrieved documents instead of relying only on the model's memory.", "Retrieval-Augmented Generation (RAG) is a technique that improves AI responses by combining document retrieval with language generation."**

**], "answer": "grounding answers in retrieved documents"**}

## Summarization prompting

Summarization prompting is a technique in RAG where the model is instructed to condense retrieved documents into concise, focused summaries before producing a final answer. Instead of overwhelming the user with large passages of raw text, this approach guides the system to extract and compress only the most relevant information. Summarization can take different forms: abstractive (rephrasing in the model’s own words), extractive (selecting key sentences), or query-focused (tailored summaries aligned with the user’s question). By reducing noise and highlighting essential details, summarization prompting not only improves efficiency but also enhances accuracy. This makes it particularly valuable in domains where documents are long, complex, or numerous, such as legal case law, research papers, or financial reports.

**Recipe 89** This recipe demonstrates how to implement summarization prompting:

1. Load the document to be summarized.

2. Split into chunks to manage context length.

3. Merge chunks to give the model enough context.

4. Initialize a summarization pipeline using a dedicated summarization model.

5. User query to control summarization focus.

6. Combine query and text with a clear prompt for summarization.

7. Generate the summary with adjusted parameters for multi-sentence output.

8. Print the query and final summary results.

9. Install required packages: **pip install transformers torch langchain\_community faiss-cpu summarization\_prompting.py** Refer to the following code: # summarization\_prompting.py from transformers import pipeline from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter # 1. Load the document to be summarized loader = TextLoader("chapter8\_RAG.txt") # Replace with your docu ment docs = loader.load() # 2. Split into chunks to manage context length text\_splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chun k\_overlap=100) splits = text\_splitter.split\_documents(docs) # 3. Merge chunks to give the model enough context

full\_text = " ".join([chunk.page\_content for chunk in splits]) # 4. Initialize a summarization pipeline using a dedicated summarizati on model summarizer = pipeline("summarization", model="facebook/bart-largecnn") # 5. User query to control summarization focus query = "Summarize this text focusing on how RAG reduces hallucinations." # 6. Combine query and text in a clear prompt for summarization prompt\_text = f"{query}\n\n{full\_text}" # 7. Generate the summary with adjusted parameters for multi-sentence output summary = summarizer(

## prompt\_text,

max\_length=84, # Adjust max length for multi-sentence summaries min\_length=80, # Ensure at least a few sentences do\_sample=False) final\_summary = summary[0]["summary\_text"] # 8. Print the query and final summary results print("\n--- USER QUERY ---") print(query) print("\n--- DOCUMENT SUMMARY ---") print(final\_summary)

## Output:

**--- USER QUERY --- Summarize this text focusing on how RAG reduces hallucinations. --- DOCUMENT SUMMARY --- Retrieval-Augmented Generation (RAG) is a method that** **combines retrieval and generation. It reduces hallucinations by grounding answers in evidence. It is especially useful in chatbots, search assistants, and education. RAG can be used to build chatbots and search assistants for example. For more information, visit the RAG website or read the book RAG: A Guide to Augmented Reality.**

## Evidence highlighting prompting

Evidence highlighting prompting is a RAG strategy that guides the model to explicitly mark or emphasize the portions of retrieved documents that support its answer. Instead of blending evidence invisibly into the response, the model is instructed to underline, bold, or annotate key phrases that directly justify its reasoning. This technique improves transparency and interpretability, allowing users to quickly see not only what the answer is but also why it is supported. In practice, evidence highlighting prompting is especially valuable in domains such as research, law, and compliance, where decision-making requires a clear trail of justification. It transforms RAG outputs from simple answers into auditable, explainable responses that are easier for humans to validate.

**Recipe 90** This recipe demonstrates how to implement evidence highlighting prompting:

1. Load the document to be analyzed for evidence highlighting.

2. Split into chunks using a character-based splitter with chunk size and overlap.

3. Merge chunks to give the model enough context for filtering.

4. Clean text to fix common encoding issues.

5. Split text into sentences for finer filtering.

6. Define keywords for filtering relevant evidence.

7. Filter sentences containing all keywords and any keywords.

8. Initialize a summarization pipeline using a dedicated summarization

## model.

9. Summarize the filtered evidence to create concise highlights.

10. Further filter summary sentences to ensure relevance.

11. Print the user query and highlighted evidence.

12. Install required packages: **pip install transformers torch langchain\_community evidence\_highlighting\_prompting.py**

## Refer to the following code: # evidence\_highlighting\_prompting.py # Demonstrates evidence highlighting in a document using a small LL

M # and keyword filtering. from langchain\_community.document\_loaders import TextLoader from langchain\_text\_splitters import RecursiveCharacterTextSplitter from transformers.pipelines import pipeline import re import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load the document to be analyzed for evidence highlighting loader = TextLoader("chapter8\_RAG.txt") # Replace with your docu ment docs = loader.load() # 2. Split into chunks using characterbased splitter with chunk size and overlap text\_splitter = RecursiveCharacterTextSplitter(chunk\_size=500, chun k\_overlap=100) splits = text\_splitter.split\_documents(docs) # 3. Merge chunks to give the model enough context for filtering full\_text = " ".join([chunk.page\_content for chunk in splits]) # 4. Clean text to fix common encoding issues

clean\_text = full\_text.replace("â€TM", "'").replace("â€“", "-") # 5. Split text into sentences for finer filtering sentences = re.split(r'(?<=[.!?])\s+', clean\_text) # 6. Define keywords for filtering relevant evidence keywords\_all = ['RAG', 'hallucinations'] # Must include keywords\_any = ['reduces', 'grounding', 'factual accuracy'] # Optional

## but helpful

\# 7. Filter sentences containing 'all' keywords and 'any' keywords filtered\_evidence = [

## ]

s for s in sentences if all(k.lower() in s.lower() for k in keywords\_all) or any(k.lower() in s.lower() for k in keywords\_any)

\# 8. Initialize a summarization pipeline using a dedicated summarizati on model summarizer = pipeline("summarization", model="facebook/bart-largecnn") # 9. Summarize the filtered evidence to create concise highlights if filtered\_evidence:

evidence\_text = " ".join(filtered\_evidence)

summary = summarizer(

evidence\_text, max\_length=11, min\_length=5, do\_sample=False

) summary\_text = summary[0]['summary\_text'] else: summary\_text = "No relevant evidence found."

\# 10. Further filter summary sentences to ensure relevance final\_sentences = [

![](images/page_340_equation_1.jpg)

if any(k.lower() in s.lower() for k in keywords\_all + keywords\_any

![](images/page_340_equation_3.jpg)

## # 11. Print the user query and highlighted evidence query = "Highlight sentences in the text that provide evidence on how

RAG reduces hallucinations." print("\n--- USER QUERY ---") print(query) print("\n--- HIGHLIGHTED EVIDENCE ---")

print(bullet\_points) Output: **--- USER QUERY --- Highlight sentences in the text that provide evidence on how RAG reduces hallucinations. --- HIGHLIGHTED EVIDENCE --- - This reduces hallucinations by grounding answers in evidence. - This reduces hallucination by grounding questions in evidence, rather than relying on a single source of information. - It can also reduce hallucinations by making it easier for people to remember what they have been told.**

## Conclusion

Prompt engineering plays a foundational role in enhancing RAG by shaping how models interact with retrieved documents, reason over evidence, and present responses. From context-grounded prompting that enforces factual alignment, to chain-of-thought prompting that encourages structured reasoning, to cited and evidence-highlighted prompting that improves transparency and trust, each strategy provides a unique mechanism for reducing hallucinations and increasing reliability. Together, these methods demonstrate that the quality of a RAG system is not determined by retrieval or generation alone, but by the careful design of prompts that bridge the two.

As we move to the next chapter, the focus shifts from how the model processes retrieved content to how that content is gathered in the first place. A well-designed search strategy is essential, since even the most sophisticated prompting cannot compensate for poor or irrelevant retrieval.

## CHAPTER 9

**Effective Search for RAG Systems**

## Introduction

Retrieval is the backbone of any RAG system, as it determines which pieces of information the model can use to ground its responses. Without effective search, even the most advanced language model risks producing incomplete, irrelevant, or hallucinated answers. This chapter explores the strategies and techniques that make retrieval both accurate and efficient, ensuring that the right evidence is surfaced for the generative model. We will cover traditional methods like BM25 keyword search, modern approaches such as dense and hybrid retrieval, and specialized techniques including chunking, hierarchical retrieval, semantic filtering, metadataaware retrieval, and time-aware retrieval. Together, these methods form the foundation of evidence selection in RAG, bridging the gap between unstructured data sources and reliable, contextually grounded generation.

## Structure

## In this chapter, we will cover the following topics: Software requirements Dense retrieval BM25 keyword search

Hybrid search
Hybrid search with expansion
Semantic filtering
Hierarchical retrieval
Chunking strategy
Batch retrieval
Metadata-aware retrieval
Time-aware retrieval

## Objectives

By the end of this chapter, the readers will have a comprehensive understanding of the retrieval techniques that power RAG systems, highlighting how effective search directly influences the accuracy, reliability, and contextual grounding of generated responses. By examining both traditional methods like BM25 keyword search and advanced approaches such as dense, hybrid, hierarchical, and time-aware retrieval. The chapter aims to demonstrate the strengths and limitations of each technique, and also emphasizes practical enhancements like chunking, semantic filtering, and metadata-aware retrieval, showing how they improve precision, recall, and efficiency. The goal is to equip practitioners with the knowledge to design and implement retrieval strategies best suited to their data and application needs, laying the groundwork for integrating these methods into full RAG pipelines.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

## Python: Python 3.13.3 version or higher

**LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

## Refer to the following figure to learn more:

![](images/page_345_image_0.jpg)

Figure 9.1: Search

## Dense retrieval

Dense retrieval is a neural retrieval method that represents both queries and documents as dense vectors in a shared embedding space, typically learned using transformer-based models. Instead of depending on exact keyword matches, it leverages semantic similarity; documents are retrieved based on how close their embeddings are to the query embedding, often measured using cosine similarity. This enables the system to capture meaning beyond surface level word overlap, making it robust to synonyms, paraphrasing, and context shifts. For RAG systems, dense retrieval provides more accurate and contextually relevant evidence, significantly reducing the risk of irrelevant matches and strengthening the grounding of the generated response.

**Recipe 91** This recipe demonstrates how to implement dense retrieval:

1. Use a short example document. You can replace this with your own documents.

2. Use a pre-trained sentence-transformer model to get dense embeddings.

3. Normalize embeddings to use cosine similarity.

4. Build a FAISS index for fast similarity search using IndexFlatIP for cosine similarity (with normalized vectors).

5. Use a sample query to test the search function.

6. Search for the top-k most similar documents to the query string.

7. Perform the search in the FAISS index.

8. Return the top-k results with their scores and texts.

9. Print the search results.

10. Install required packages: **pip install sentence-transformers faiss-cpu dense\_retrieval.py** Refer to the following code: # dense\_retrieval.py # Example of dense retrieval using FAISS and Sentence-Transformers from typing import List, Tuple import faiss import numpy as np from sentence\_transformers import SentenceTransformer import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

```python
# 1. These are short example documents
# You can replace this with your own documents
DOCS = [
 "RAG combines retrieval with generation to ground answers in
evidence.",
 "Dense retrieval uses vector embeddings instead of keyword
matching.",
 "FAISS is a fast vector similarity library from Facebook/Meta.",
 "BM25 is a sparse retrieval method based on term frequency
statistics.",
 "Sentence-
Transformers provides easy embedding models for sentences.",
 "Vector databases store embeddings to enable semantic search.",
]
# 2. Use a pre-trained Sentence-
# Transformer model to get dense embeddings
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)
# 3. Normalize embeddings to use cosine similarity
embeddings = model.encode(DOCS, convert_to_numpy=True, norma
lize_embeddings=True)
dim = embeddings.shape[1]
# 4. Build a FAISS index for fast similarity search
# Using IndexFlatIP for cosine similarity (with normalized
vectors)
index = faiss.IndexFlatIP(dim)
index.add(embeddings)
def search(query: str, k: int = 3) -> List[Tuple[float, str]]:
 # 6. Search for the top-
 # k most similar documents to the query string
 q_emb = model.encode([query], convert_to_numpy=True, normaliz
```

## e\_embeddings=True) # 7. Perform the search in the FAISS index scores, idxs = index.search(q\_emb, k) # scores are cosine similariti

es

\# 8. Return the top-k results with their scores and texts

![](images/page_348_equation_3.jpg)

\# 5.Example query to test the search function query = "How does RAG reduce hallucinations?" results = search(query, k=3) # 9. Print the search results

print(f”Query: {query}\n”)

for rank, (score, text) in enumerate(results, start=1):

![](images/page_348_equation_7.jpg)

## Output:

**Query: How does RAG reduce hallucinations?**

## 1. score=0.3682 | RAG combines retrieval with generation to ground answers in evidence.

## 2. score=0.0452 | BM25 is a sparse retrieval method based on term frequency statistics.

## 3. score=-0.0133 | Dense retrieval uses vector embeddings instead of keyword matching.

## BM25 keyword search

BM25 is a classic sparse retrieval method that ranks documents by matching query keywords with terms in the document collection using a probabilistic scoring function. It improves upon earlier bag-of-words approaches by incorporating two key factors: term frequency saturation, which prevents overly high scores for words repeated many times in the same document, and inverse document frequency, which gives more weight to rare and discriminative terms. Additionally, BM25 normalizes document length so that longer documents are not unfairly advantaged. In RAG systems, BM25 is often used as a baseline or complementary retriever because it is simple, efficient, and interpretable, though it is limited to surface-level keyword overlap and does not capture deeper semantic meaning like dense retrieval.

**Recipe 92** This recipe demonstrates how to implement BM25 keyword search in the RAG system. Here are the steps:

1. For demonstration, we use a small set of example documents.

2. Preprocess documents using simple tokenization and lowercasing.

3. Initialize BM25 with the tokenized documents.

4. Sample query to test the search function.

5. Preprocess the query using the same tokenization method as documents.

6. Get BM25 scores and rank documents based on these scores.

7. Return the top-k results with their scores and original text.

8. Display results with rank, score, and text.

9. Install required packages **pip install rank-bm25 bm25\_search.py** Refer to the following code: # bm25\_search.py from rank\_bm25 import BM25Okapi # 1. For demonstration, we use a small set of example documents DOCS = ["RAG combines retrieval with generation to ground answers in evidence.", "Dense retrieval uses vector embeddings instead of keyword matching.", "FAISS is a fast vector similarity library from Facebook/Meta.",

"BM25 is a sparse retrieval method based on term frequency statistics.",

"Sentence-Transformers provides easy embedding models for sentences.", "Vector databases store embeddings to enable semantic search.",] # 2. Preprocess documents using simple tokenization and lowercasing tokenized\_docs = [doc.lower().split() for doc in DOCS] # 3. Initialize BM25 with the tokenized documents bm25 = BM25Okapi(tokenized\_docs) def search(query: str, k: int = 3): # 5. Preprocess the query using the same tokenization method as

\# documents tokenized\_query = query.lower().split() # 6. Get BM25 scores and rank documents based on these scores scores = bm25.get\_scores(tokenized\_query) ranked = sorted(list(enumerate(scores)), key=lambda x: x[1],

reverse=True) # 7. Return the top-k results with their scores and original text return [(score, DOCS[idx]) for idx, score in ranked[:k]] if \_\_name\_\_ == "\_\_main\_\_": # 4. Sample query to test the search function query = "How does RAG reduce hallucinations?"

![](images/page_350_equation_4.jpg)

## # 8. Display results with rank, score, and text for rank, (score, text) in enumerate(results, start=1):

![](images/page_350_equation_6.jpg)

Output: **Query: How does RAG reduce hallucinations?**

## 1. score=1.2374 | RAG combines retrieval with generation to ground answers in evidence.

## 2. score=0.0000 | Dense retrieval uses vector embeddings instead of keyword matching.

## 3. score=0.0000 | FAISS is a fast vector similarity library from Facebook/Meta.

## Hybrid search

Hybrid search combines the strengths of both sparse retrieval methods, like BM25, and dense retrieval methods based on neural embeddings to provide more robust and comprehensive results. While BM25 excels at precise keyword matching and efficiently handles rare or domain-specific terms, dense retrieval captures semantic meaning and retrieves contextually relevant documents even when exact words do not match. By merging or reranking results from both approaches, hybrid search balances precision and recall, ensuring that important keyword-based matches are not missed while also leveraging the semantic richness of dense vectors. In RAG systems, this hybrid strategy often leads to more reliable evidence retrieval, improving the grounding and quality of generated responses.

**Recipe 93**

## This recipe demonstrates how to implement hybrid search:

1. Create a small document corpus. In practice, use a larger document or a

## vector database. For demonstration, we use a small set of example

documents.

2. Tokenize documents for the BM25 index using simple tokenization and lowercasing.

3. Create an FAISS index for dense retrieval using sentence-transformers embeddings.

4. Example query to test the search functions using BM25, dense, and hybrid methods.

5. Perform a BM25 search and print results with scores.

6. Perform dense search and print results with scores.

7. Perform a hybrid search and print results with scores.

8. Install required packages: **pip install rank-bm25 sentence-transformers faiss-cpu hybrid\_search.py** Refer to the following code: # hybrid\_search.py # Hybrid search combining BM25 and Dense Retrieval using FAISS a nd # Sentence-Transformers from rank\_bm25 import BM25Okapi from sentence\_transformers import SentenceTransformer import faiss import numpy as np import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Create a small document corpus # In practice, use a larger document or a vector database # For demonstration, we use a small set of example documents DOCS = ["RAG combines retrieval with generation to ground answers in evidence.", "Dense retrieval uses vector embeddings instead of keyword matching.", "FAISS is a fast vector similarity library from Facebook/Meta.", "BM25 is a sparse retrieval method based on term frequency statistics.", "Sentence-Transformers provides easy embedding models for sentences.", "Vector databases store embeddings to enable semantic search.",

## ]

\# 2. Tokenize documents for BM25 index using simple tokenization a nd

## # lowercasing tokenized\_docs = [doc.lower().split() for doc in DOCS] bm25 = BM25Okapi(tokenized\_docs) # 3. Create FAISS index for dense retrieval using # Sentence-Transformers embeddings MODEL\_NAME = "sentence-transformers/all-MiniLM-L6-v2" model = SentenceTransformer(MODEL\_NAME) embeddings = model.encode(DOCS, convert\_to\_numpy=True, norma lize\_embeddings=True) dim = embeddings.shape[1] index = faiss.IndexFlatIP(dim) index.add(embeddings) def bm25\_search(query: str, k: int = 3): tokens = query.lower().split() scores = bm25.get\_scores(tokens) ranked = sorted(list(enumerate(scores)), key=lambda x: x[1],

reverse=True) return [(float(score), DOCS[idx]) for idx, score in ranked[:k]] def dense\_search(query: str, k: int = 3): q\_emb = model.encode([query], convert\_to\_numpy=True, normaliz e\_embeddings=True) scores, idxs = index.search(q\_emb, k) return [(float(scores[0][i]), DOCS[int(idxs[0][i])]) for i in range(k)] def hybrid\_search(query: str, k: int = 3, alpha: float = 0.5): """alpha=0 → BM25 only, alpha=1 → Dense only""" tokens = query.lower().split() bm25\_scores = np.array(bm25.get\_scores(tokens)) q\_emb = model.encode([query], convert\_to\_numpy=True, normaliz

e\_embeddings=True)

dense\_scores, \_ = index.search(q\_emb, len(DOCS)) dense\_scores = dense\_scores[0] # Normalize def normalize(x): return (x - x.min()) / (x.max() - x.min() + 1e-8) bm25\_norm = normalize(bm25\_scores) dense\_norm = normalize(dense\_scores) # Hybrid scoring hybrid\_scores = alpha \* dense\_norm + (1 - alpha) \* bm25\_norm ranked = np.argsort(-hybrid\_scores) return [(float(hybrid\_scores[i]), DOCS[i]) for i in ranked[:k]] # Run Demo if \_\_name\_\_ == "\_\_main\_\_":

\# 4. Example query to test the search functions using BM25, Dense,

\# and Hybrid methods

query = "How does RAG reduce hallucinations?" print(f"\nQuery: {query}\n") print(" BM25 Results:") # 5. Perform BM25 search and Print results with scores for score, text in bm25\_search(query):

![](images/page_354_equation_5.jpg)

\# 6. Perform Dense search and Print results with scores # for score, text in dense\_search(query):

![](images/page_354_equation_7.jpg)

## print("\n Hybrid Results (alpha=0.5):") # 7. Perform Hybrid search and Print results with scores # for score, text in hybrid\_search(query, alpha=0.5):

![](images/page_354_equation_9.jpg)

## Output:

**BM25 Results:**

**score=1.2374 | RAG combines retrieval with generation to ground answers in evidence. score=0.0000 | Dense retrieval uses vector embeddings instead of keyword matching.**

**score=0.0000 | FAISS is a fast vector similarity library from Facebook/Meta.**

**Dense Results:**

**score=0.3682 | RAG combines retrieval with generation to ground answers in evidence. score=0.0452 | BM25 is a sparse retrieval method based on term frequency statistics. score=-0.0133 | Dense retrieval uses vector embeddings instead of keyword matching. Hybrid Results (alpha=0.5):**

**score=1.0000 | RAG combines retrieval with generation to ground answers in evidence. score=0.1570 | Dense retrieval uses vector embeddings instead of keyword matching.**

**score=0.0949 | FAISS is a fast vector similarity library from Facebook/Meta.**

## Hybrid search with expansion

Hybrid search with expansion extends the idea of combining sparse and dense retrieval by enriching the query before retrieval to capture a wider range of relevant evidence. In this approach, the original query is reformulated or expanded with synonyms, paraphrases, or related terms, either manually curated or automatically generated using language models. The expanded queries are then used in both BM25 (for precise keyword matching) and dense retrieval (for semantic similarity), and their results are merged or reranked to maximize coverage. This method reduces the risk of missing relevant documents due to vocabulary mismatch, while still preserving semantic depth and keyword precision. For RAG systems, hybrid search with expansion enhances recall and ensures the model is grounded in a richer and more diverse set of evidence, ultimately improving answer quality.

**Recipe 94** This recipe demonstrates how to implement hybrid search with expansion:

1. Use sample documents; in practice, use a larger corpus or a vector DB.

2. List of candidate expansion terms for query expansion (determined beforehand).

3. Load sentence transformer model for embeddings and similarity search.

4. Build a BM25 index for sparse retrieval.

5. Build FAISS index for dense retrieval.

6. Example query to test the system with expansion terms added in the

## query string for better results.

7. Expand query with top 3 expansion terms.

8. Perform a BM25 search using the expanded query terms.

9. Perform dense search using the expanded query terms.

10. Perform a hybrid search function combining BM25 and dense scores

## using the expanded query terms.

11. Install required packages: **pip install rank-bm25 sentence-transformers faiss-cpu hybrid\_search\_with\_expansion.py** Refer to the following code: # hybrid\_search\_with\_expansion.py from rank\_bm25 import BM25Okapi from sentence\_transformers import SentenceTransformer, util import faiss

```python
import numpy as np
import warnings
warnings.filterwarnings("ignore", category=FutureWarning,
module="torch")
# 1. Sample documents, in practice, use a larger corpus or a vector DB
DOCS = [
 "RAG combines retrieval with generation to ground answers in
evidence.",
 "Dense retrieval uses vector embeddings instead of keyword
matching.",
 "FAISS is a fast vector similarity library from Facebook/Meta.",
 "BM25 is a sparse retrieval method based on term frequency
statistics.",
 "Sentence-
Transformers provides easy embedding models for sentences.",
 "Vector databases store embeddings to enable semantic search.",
]
# 2. Candidate expansion terms for query expansion (determined
# beforehand)
EXPANSION_CANDIDATES = ["retrieval","search","semantic searc
h","dense
retrieval","vector database","BM25","information retrieval","keyword
search","ranking","query understanding","knowledge base","embeddi
ngs",
"document matching","relevance","natural language processing",]
# 3. Load Sentence Transformer model for embeddings and similarity
# search
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"
model = SentenceTransformer(MODEL_NAME)
# 4. Build BM25 index for sparse retrieval
tokenized_docs = [doc.lower().split() for doc in DOCS]
```

## bm25 = BM25Okapi(tokenized\_docs) # 5. Build FAISS index for dense retrieval embeddings = model.encode(DOCS, convert\_to\_numpy=True, norma lize\_embeddings=True) dim = embeddings.shape[1] index = faiss.IndexFlatIP(dim) index.add(embeddings) # --- Query Expansion --- def expand\_query(query: str, top\_k: int = 3): query\_emb = model.encode(query, convert\_to\_tensor=True, normal ize\_embeddings=True)

cand\_embs = model.encode(EXPANSION\_CANDIDATES, conver t\_to\_tensor=True, normalize\_embeddings=True) scores = util.cos\_sim(query\_emb, cand\_embs)[0]

![](images/page_358_equation_2.jpg)

## def build\_expanded\_query(query: str, expansions): return query + " " + " ".join(expansions) # 8. bm25 search function using the expanded query terms def bm25\_search(query: str, k: int = 3): tokens = query.lower().split() scores = bm25.get\_scores(tokens)

![](images/page_358_equation_4.jpg)

## reverse=True)

return [(float(score), DOCS[idx]) for idx, score in ranked[:k]] # 9. dense search function using the expanded query terms def dense\_search(query: str, k: int = 3):

q\_emb = model.encode([query], convert\_to\_numpy=True, normaliz e\_embeddings=True)

scores, idxs = index.search(q\_emb, k)

return [(float(scores[0][i]), DOCS[int(idxs[0][i])]) for i in range(k)] # 10. hybrid search function combining BM25 and dense scores using the # expanded query terms

def hybrid\_search(query: str, k: int = 3, alpha: float = 0.5): tokens = query.lower().split() bm25\_scores = np.array(bm25.get\_scores(tokens)) q\_emb = model.encode([query], convert\_to\_numpy=True, normaliz

e\_embeddings=True) dense\_scores, \_ = index.search(q\_emb, len(DOCS)) dense\_scores = dense\_scores[0] # Normalize def normalize(x): return (x - x.min()) / (x.max() - x.min() + 1e-8) bm25\_norm = normalize(bm25\_scores) dense\_norm = normalize(dense\_scores) # Weighted sum hybrid\_scores = alpha \* dense\_norm + (1 - alpha) \* bm25\_norm ranked = np.argsort(-hybrid\_scores) return [(float(hybrid\_scores[i]), DOCS[i]) for i in ranked[:k]] # --- Run Demo --- if \_\_name\_\_ == "\_\_main\_\_": # 6. Example query to test the system with expansion terms # added in the query string for better results query = "How does RAG reduce hallucinations?" # 7. Expand query with top 3 expansion terms expansions = expand\_query(query, top\_k=3) expanded\_query = build\_expanded\_query(query, expansions) # Display results print(f"\nOriginal Query: {query}") print(f"Expanded Terms: {', '.join(expansions)}") print(f"Expanded Query String: {expanded\_query}\n") print(" BM25 Results:")

## for score, text in bm25\_search(expanded\_query):

![](images/page_360_equation_1.jpg)

## for score, text in dense\_search(expanded\_query):

![](images/page_360_equation_3.jpg)

print("\n Hybrid Results (alpha=0.5):")

for score, text in hybrid\_search(expanded\_query, alpha=0.5):

![](images/page_360_equation_6.jpg)

## Output:

**Expanded Terms: document matching, query understanding, retrieval**

**Expanded Query String: How does RAG reduce hallucinations? document matching query understanding retrieval BM25 Results:**

**score=1.2374 | RAG combines retrieval with generation to ground answers in evidence.**

**score=0.0000 | Dense retrieval uses vector embeddings instead of keyword matching.**

**score=0.0000 | FAISS is a fast vector similarity library from Facebook/Meta.**

**Dense Results: score=0.5879 | RAG combines retrieval with generation to ground answers in evidence. score=0.4707 | Dense retrieval uses vector embeddings instead of keyword matching. score=0.3435 | BM25 is a sparse retrieval method based on term frequency statistics. Hybrid Results (alpha=0.5): score=1.0000 | RAG combines retrieval with generation to ground answers in evidence.**

**score=0.3642 | Dense retrieval uses vector embeddings instead of keyword matching.**

**score=0.2169 | FAISS is a fast vector similarity library from Facebook/Meta.**

## Semantic filtering

Semantic filtering is a post-retrieval refinement technique that improves the quality of retrieved documents by applying an additional semantic similarity check between the query and candidate results. After the initial retrieval, whether through BM25, dense retrieval, or hybrid methods, the retrieved documents are re-evaluated using embedding-based similarity scoring to filter out those that are topically related but not truly relevant. This step helps eliminate noisy or tangential matches that could otherwise mislead the generative model. In RAG systems, semantic filtering acts as a quality control layer, ensuring that only the most contextually aligned evidence is passed to the generator, thereby reducing hallucinations and enhancing the factual grounding of responses.

**Recipe 95** This recipe demonstrates how to implement semantic filtering:

1. Create sample documents to filter based on semantic similarity.

2. Load pre-trained **SentenceTransformer** model.

3. Compute using cosine similarity and filter documents. Keep only those above a certain threshold, for example, 0.5 for moderate similarity.

4. Display filtered results only above the threshold of 0.5.

5. Install required packages: **pip install sentence-transformers semantic\_filtering.py** Refer to the following code: # semantic\_filtering.py from sentence\_transformers import SentenceTransformer, util

## import torch from torch.nn.functional import normalize # 1. Create sample documents to filter based on semantic similarity

DOCS = ["RAG reduces hallucinations by grounding answers in retrieved

evidence.", "Dense retrieval uses vector embeddings instead of keyword

matching.", "FAISS is a fast vector similarity library from Meta.", "BM25 is a sparse retrieval method based on term frequency statistics.", "Sentence-Transformers provides easy embedding models for sentences.", "Vector databases store embeddings to enable semantic search.", "Cooking recipes often require precise measurements and timing.", "Traveling to new countries helps you learn about culture and history."

## ] # 2. Load pre-trained SentenceTransformer model MODEL\_NAME = "sentence-transformers/all-mpnet-base-v2" model = SentenceTransformer(MODEL\_NAME) # 3. Compute using cosine similarity and filter documents # Keep only those above a certain threshold # (e.g., 0.5 for moderate similarity) def semantic\_filter(query: str, docs, threshold: float = 0.5):

""" Compute cosine similarity between query and docs, normalize embeddings to avoid negative/weird values, and filter by threshold. """ # Encode and normalize

![](images/page_363_equation_0.jpg)

query\_emb = normalize(query\_emb, p=2, dim=0) doc\_embs = model.encode(docs, convert\_to\_tensor=True) doc\_embs = normalize(doc\_embs, p=2, dim=1) # Cosine similarity similarities = util.cos\_sim(query\_emb, doc\_embs)[0] print("\n--- All Docs with Scores ---") for i, score in enumerate(similarities):

print(f"{score:.4f} | {docs[i]}") # Keep only docs above threshold filtered = [(docs[i], float(similarities[i])) for i in

range(len(docs)) if similarities[i] >= threshold] filtered.sort(key=lambda x: x[1], reverse=True) return filtered

if \_\_name\_\_ == "\_\_main\_\_": query = "How does RAG reduce hallucinations?" results = semantic\_filter(query, DOCS, threshold=0.5)

\# 4. Display filtered results only above threshold 0.5 print(f"\nQuery: {query}\n") print("Filtered Results (similarity > 0.5):") for text, score in results:

![](images/page_363_equation_6.jpg)

## Output:

**--- All Docs with Scores ---**

## 0.6190 | RAG reduces hallucinations by grounding answers in retrieved

**evidence. -0.0185 | Dense retrieval uses vector embeddings instead of keyword matching.**

**0.0139 | FAISS is a fast vector similarity library from Meta. -0.0189 | BM25 is a sparse retrieval method based on term frequency statistics.**

**-0.0296 | Sentence-Transformers provides easy embedding models for sentences.**

**-0.0428 | Vector databases store embeddings to enable semantic search.**

**-0.0015 | Cooking recipes often require precise measurements and timing.**

## 0.0383 | Traveling to new countries helps you learn about culture and

**history. Query: How does RAG reduce hallucinations? Filtered Results (similarity > 0.5): similarity=0.6190 | RAG reduces hallucinations by grounding answers in retrieved evidence.**

## Hierarchical retrieval

Hierarchical retrieval is a multi-stage retrieval strategy that organizes and searches information at different levels of granularity, such as documents, sections, and passages. Instead of directly retrieving small chunks from the entire corpus, the system first identifies the most relevant higher-level units (for example, documents or chapters) and then narrows down to finergrained segments within them. This layered approach reduces noise, improves efficiency, and ensures that the retrieved evidence remains contextually coherent. In RAG systems, hierarchical retrieval is particularly useful for large or structured datasets, such as books, research papers, or technical manuals, where grounding requires not just isolated sentences but contextually rich segments that align with the query.

**Recipe 96** This recipe demonstrates how to write a program for hierarchical retrieval:

1. Use a sample corpus for demonstration purposes.

2. Initialize BM25 with the corpus documents tokenized into words.

3. Initialize cross-encoder for fine reranking.

4. Retrieve top-5 documents using BM25.

5. Perform fine reranking to refine the coarse results using a cross-encoder.

6. Print coarse retrieval results.

7. Print fine re-ranked results.

8. Install required packages: **pip install sentence-transformers rank-bm25 hierarchical\_retrieval.py** Refer to the following code: # hierarchical\_retrieval.py # Example of hierarchical retrieval using BM25 and Cross-# Encoder reranking from sentence\_transformers import SentenceTransformer, CrossEncod er, util from rank\_bm25 import BM25Okapi

## import torch import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Sample corpus for demonstration purposes

## CORPUS = [

"RAG reduces hallucinations by grounding answers in retrieved

evidence.", "Dense retrieval uses vector embeddings instead of keyword

matching.", "BM25 is a sparse retrieval method based on term frequency

statistics.",

"FAISS is a fast vector similarity library from Meta.", "Vector databases store embeddings to enable semantic search.", "Cooking recipes often require precise measurements and timing.", "Traveling to new countries helps you learn about culture and history."] # 2. Initialize BM25 with the corpus documents tokenized into words tokenized\_corpus = [doc.lower().split() for doc in CORPUS] bm25 = BM25Okapi(tokenized\_corpus) # 4. Coarse retrieval function to get top-k documents using bm25 def coarse\_retrieve(query, top\_k=5):

tokenized\_query = query.lower().split() doc\_scores = bm25.get\_scores(tokenized\_query) top\_indices = doc\_scores.argsort()[-top\_k:][::-1] return [CORPUS[i] for i in top\_indices] # 3. Initialize Cross-Encoder for fine reranking cross\_encoder\_model = "cross-encoder/ms-marco-MiniLM-L-6-v2" cross\_encoder = CrossEncoder(cross\_encoder\_model) # 5. Fine reranking to refine the coarse results using Cross-Encoder def fine\_rerank(query, candidates):

pairs = [(query, doc) for doc in candidates] scores = cross\_encoder.predict(pairs) reranked = sorted(zip(candidates, scores), key=lambda x: x[1],

reverse=True) return reranked

if \_\_name\_\_ == "\_\_main\_\_": # Example query query = "How does RAG reduce hallucinations?" coarse\_results = coarse\_retrieve(query, top\_k=5)

\# 6. Print coarse retrieval results.

print(f"Coarse Retrieval ({len(coarse\_results)} results):") for doc in coarse\_results:

print(f" {doc}")

fine\_results = fine\_rerank(query, coarse\_results)

\# 7. Print fine reranked results.

print(f"\nFine Reranked Results:")

for doc, score in fine\_results:

![](images/page_367_equation_7.jpg)

## Output:

**Coarse Retrieval (5 results): RAG reduces hallucinations by grounding answers in retrieved evidence. Cooking recipes often require precise measurements and timing. Traveling to new countries helps you learn about culture and history. Vector databases store embeddings to enable semantic search. FAISS is a fast vector similarity library from Meta. Fine Reranked Results:**

**score=8.4985 | RAG reduces hallucinations by grounding answers in retrieved evidence. score=-11.3435 | Traveling to new countries helps you learn about culture and history.**

**score=-11.3601 | Cooking recipes often require precise measurements and timing.**

**score=-11.3980 | FAISS is a fast vector similarity library from Meta.**

**score=-11.4207 | Vector databases store embeddings to enable semantic search.**

## Chunking strategy

Chunking strategy refers to the process of splitting long documents into smaller, manageable text segments that can be effectively indexed and retrieved in a RAG system. Since language models and vector databases work best with inputs of limited length, chunking ensures that each segment is concise enough to fit within embedding and context size constraints while still carrying meaningful context. Common approaches include fixed-length chunking, sliding windows with overlaps to preserve continuity, or semantic chunking based on natural text boundaries like paragraphs, headings, or discourse units. A well-designed chunking strategy strikes a balance between granularity and coherence: chunks that are too small may lose context, while chunks that are too large may dilute relevance. In RAG systems, effective chunking is foundational for accurate retrieval, as it directly impacts the quality of evidence fed to the generator.

**Recipe 97** This recipe demonstrates how to write a program for a chunking strategy:

1. Sample documents for demonstration purposes. These can be longer

## documents.

2. Chunk all documents and create a flat list of chunks.

## 3. Initialize SentenceTransformer model for embeddings.

4. Perform a semantic search to find top-k relevant chunks.

5. Initialize cross-encoder for reranking.

6. Re-rank the top-k chunks using the cross-encoder.

7. Display top chunks from semantic search with scores.

8. Display reranked results with scores.

9. Install the required packages: **pip install nltk sentence-transformers chunk\_search\_rerank.py** Refer to the following code:

\# chunk\_search\_rerank.py

## import nltk from nltk.tokenize import sent\_tokenize from sentence\_transformers import SentenceTransformer, util

import torch nltk.download('punkt') # 1. Sample documents for demonstration purposes # These can be longer documents that will be chunked into smaller pie ces DOCUMENTS = ["""

Retrieval-Augmented Generation (RAG) is a method that combines retrieval and generation.

It reduces hallucinations by grounding answers in retrieved documents.

Dense retrieval uses vector embeddings for semantic similarity.

BM25 is a sparse retrieval method based on keyword frequency.

Vector databases store embeddings for fast similarity search. """,

""" Cooking recipes require precise measurements and timing. Ingredients must be prepared in advance.

Following instructions carefully ensures good results. """

## ]

\# Chunking Strategy: Split documents into overlapping chunks of wor ds def chunk\_document(doc, chunk\_size=30, overlap=5):

""" Split a document into word-based chunks with overlap.

"""

words = doc.split()

chunks = []

start = 0

while start < len(words):

![](images/page_370_equation_5.jpg)

chunks.append(' '.join(words[start:end])) start += chunk\_size - overlap

return chunks # 2. Chunk all documents and create a flat list of chunks all\_chunks = [] for doc in DOCUMENTS: all\_chunks.extend(chunk\_document(doc, chunk\_size=30, overlap= 5)) # 3. Initialize SentenceTransformer model for embeddings MODEL\_NAME = "sentence-transformers/all-mpnet-base-v2" model = SentenceTransformer(MODEL\_NAME) chunk\_embeddings = model.encode(all\_chunks, convert\_to\_tensor=T rue, normalize\_embeddings=True) # 4. Perform semantic search to find top-k relevant chunks def semantic\_search(query, top\_k=3): query\_emb = model.encode(query, convert\_to\_tensor=True, normal ize\_embeddings=True) cos\_scores = util.cos\_sim(query\_emb, chunk\_embeddings)[0]

![](images/page_370_equation_8.jpg)

)

return [(all\_chunks[idx], float(score)) for score, idx in zip(top\_resul ts.values, top\_results.indices)] # 5. Initialize Cross-Encoder for reranking from sentence\_transformers import CrossEncoder cross\_encoder\_model = "cross-encoder/ms-marco-MiniLM-L-6-v2"

cross\_encoder = CrossEncoder(cross\_encoder\_model) # 6. Re-rank the top-k chunks using Cross-Encoder def rerank(query, candidates):

pairs = [(query, cand) for cand in candidates] scores = cross\_encoder.predict(pairs) reranked = sorted(zip(candidates, scores), key=lambda x: x[1],

reverse=True) return reranked

if \_\_name\_\_ == "\_\_main\_\_": # Example Query query = "How does RAG reduce hallucinations?" search\_results = semantic\_search(query, top\_k=5) # 7. Display top chunks from semantic search with scores print("Top Chunks from Semantic Search:") for chunk, score in search\_results:

![](images/page_371_equation_4.jpg)

chunks\_only = [chunk for chunk, \_ in search\_results] reranked\_results = rerank(query, chunks\_only) # 8. Display reranked results with scores print("\nReranked Results:") for chunk, score in reranked\_results:

![](images/page_371_equation_6.jpg)

## Output:

**Top Chunks from Semantic Search: score=0.2636 | Retrieval-Augmented Generation (RAG) is a method that combines retrieval and generation. It reduces hallucinations by grounding answers in retrieved documents. Dense retrieval uses vector embeddings for semantic similarity. BM25 is score=0.0191 | Cooking recipes require precise measurements and timing. Ingredients must be prepared in advance. Following** **instructions carefully ensures good results.**

**score=0.0029 | for semantic similarity. BM25 is a sparse retrieval method based on keyword frequency. Vector databases store embeddings for fast similarity search.**

**Reranked Results: score=7.6566 | Retrieval-Augmented Generation (RAG) is a method that combines retrieval and generation. It reduces hallucinations by grounding answers in retrieved documents.**

**Dense retrieval uses vector embeddings for semantic similarity. BM25 is**

**score=-11.3524 | Cooking recipes require precise measurements and timing. Ingredients must be prepared in advance. Following instructions carefully ensures good results.**

**score=-11.3673 | for semantic similarity. BM25 is a sparse retrieval method based on keyword frequency. Vector databases store embeddings for fast similarity search.**

## Batch retrieval

Batch retrieval is a retrieval approach where multiple queries are processed together in a single operation, rather than one at a time. This technique is particularly useful in RAG systems when handling multi-turn conversations, complex questions that can be decomposed into sub-queries, or large-scale inference tasks across many inputs. By grouping queries into batches, the system can leverage parallelism in vector databases and embedding models, improving efficiency and reducing computational overhead. Additionally, batch retrieval enables the comparison and fusion of results across related queries, which can help capture diverse perspectives or complementary evidence. For RAG systems, this approach not only accelerates retrieval but also enhances robustness by ensuring broader coverage of relevant information.

**Recipe 98**

This recipe demonstrates how to implement batch retrieval:

1. Sample documents for demonstration purposes. These can be longer documents that will be chunked into smaller pieces.

2. Sample batch of queries. These can be multiple queries to retrieve documents at once.

3. Initialize **SentenceTransformer** model for embeddings.

4. Precompute document embeddings for efficiency.

5. Retrieve top-k relevant documents for each query in a batch.

6. Display results for each query with scores.

7. Install the required packages: **pip install sentence-transformers torch batch\_retrieval.py** Refer to the following code: # batch\_retrieval.py # Example of batch retrieval using SentenceTransformer embeddings and # cosine similarity from sentence\_transformers import SentenceTransformer, util import torch # 1. Sample documents for demonstration purposes # These can be longer documents that will be chunked into smaller pie ces DOCUMENTS = ["RAG reduces hallucinations by grounding answers in retrieved evidence.", "Dense retrieval uses vector embeddings instead of keyword matching.", "BM25 is a sparse retrieval method based on term frequency statistics.", "FAISS is a fast vector similarity library from Meta.", "Vector databases store embeddings to enable semantic search.",

"Cooking recipes require precise measurements and timing.", "Traveling to new countries helps you learn about culture and history."

## ] # 2. Sample batch of queries

\# These can be multiple queries to retrieve documents at once QUERIES = [

## ]

"How does RAG reduce hallucinations?", "Best methods for dense retrieval?", "How to cook precise recipes?"

\# 3. Initialize SentenceTransformer model for embeddings MODEL\_NAME = "sentence-transformers/all-mpnet-base-v2" model = SentenceTransformer(MODEL\_NAME) # 4. Precompute document embeddings for efficiency doc\_embeddings = model.encode(DOCUMENTS, convert\_to\_tensor =True, normalize\_embeddings=True) # 5. Retrieve top-k relevant documents for each query in batch def batch\_retrieve(queries, top\_k=3):

""" Retrieve top\_k relevant documents for each query in batch. """ query\_embeddings = model.encode(queries, convert\_to\_tensor=Tru e, normalize\_embeddings=True)

\# Compute cosine similarity in batch

cos\_scores = util.cos\_sim(query\_embeddings, doc\_embeddings) # shape: [num\_queries, num\_docs]

results = []

for i, query in enumerate(queries):

![](images/page_375_equation_0.jpg)

retrieved = [(DOCUMENTS[idx], float(score)) for score, idx in zip(top\_results.values, top\_results.indices)]

results.append((query, retrieved))

return results if \_\_name\_\_ == "\_\_main\_\_": batch\_results = batch\_retrieve(QUERIES, top\_k=3) # 6. Display results for each query with scores for query, retrieved\_docs in batch\_results:

print(f"\nQuery: {query}") print("Top Documents:") for doc, score in retrieved\_docs:

## Output:

![](images/page_375_equation_6.jpg)

**Query: How does RAG reduce hallucinations? Top Documents: similarity=0.6190 | RAG reduces hallucinations by grounding answers in retrieved evidence. similarity=0.0383 | Traveling to new countries helps you learn about culture and history. similarity=0.0139 | FAISS is a fast vector similarity library from Meta. Query: Best methods for dense retrieval? Top Documents: similarity=0.5661 | Dense retrieval uses vector embeddings instead of keyword matching. similarity=0.5094 | BM25 is a sparse retrieval method based on term frequency statistics. similarity=0.3360 | Vector databases store embeddings to enable** **semantic search.**

**Query: How to cook precise recipes?**

**Top Documents: similarity=0.6743 | Cooking recipes require precise measurements and timing. similarity=0.1190 | FAISS is a fast vector similarity library from Meta. similarity=0.1149 | RAG reduces hallucinations by grounding answers in retrieved evidence.**

## Metadata-aware retrieval

Metadata-aware retrieval enhances the retrieval process by leveraging structured information such as author, date, source type, domain, or tags alongside the text content itself. Instead of relying solely on keyword or semantic similarity, this approach uses metadata filters or weighting schemes to guide the search toward documents that are not only relevant in meaning but also contextually appropriate. By combining semantic retrieval with metadata constraints, RAG systems gain finer control over evidence selection, reducing noise and improving trustworthiness. This makes metadata-aware retrieval especially valuable in domain-specific applications where precision, provenance, and contextual alignment are critical.

**Recipe 99** This recipe demonstrates how to implement metadata aware retrieval:

1. Sample documents with metadata (tags) for demonstration purposes.

2. Load pre-trained sentence transformer model.

3. Pre-compute document embeddings and store with metadata for retrieval.

4. Metadata-aware retrieval to filter by metadata and retrieve top-k relevant documents, example metadata filters used: **{"category":**

**"AI", "author": "Alice"}**. It returns documents matching metadata and most similar to the query based on cosine similarity. If no documents match metadata, it returns an empty list, and if **metadata\_filters** is none, it retrieves from all documents.

5. Print results with similarity scores formatted to 4 decimal places.

6. Install the required packages: **pip install sentence-transformers torch metadata\_aware\_retrieval.py**

## Refer to the following code: # metadata\_aware\_retrieval.py # Example of metadataaware dense retrieval using Sentence Transformers from sentence\_transformers import SentenceTransformer, util

import torch # 1. Sample documents with metadata (tags) for demonstration purpos es

## DOCUMENTS = [

{"text": "RAG reduces hallucinations by grounding answers in retrieved evidence.",

## "category": "AI", "author": "Alice", "year": 2023}, {"text": "Dense retrieval uses vector embeddings instead of keywor d matching.", "category": "AI", "author": "Bob", "year": 2022},

{"text": "Cooking recipes require precise measurements and timing. ",

"category": "Cooking", "author": "Carol", "year": 2021}, {"text": "Vector databases store embeddings to enable semantic search.",

## "category": "AI", "author": "Alice", "year": 2022}, {"text": "Traveling to new countries helps you learn about culture

and history.",

"category": "Travel", "author": "Dave", "year": 2023}] # 2. Load pre-trained Sentence Transformer model MODEL\_NAME = "sentence-transformers/all-mpnet-base-v2" model = SentenceTransformer(MODEL\_NAME) # 3. Pre-compute document embeddings and store with metadata for retrieval doc\_texts = [doc["text"] for doc in DOCUMENTS] doc\_embeddings = model.encode(doc\_texts, convert\_to\_tensor=True, normalize\_embeddings=True) # 4. Metadata-aware retrieval to filter by metadata and retrieve # top-k relevant documents # Example metadata filters used: {"category": "AI", "author":” "Alice"} # It returns documents matching metadata and most similar to # query based on cosine similarity # If no documents match metadata, returns empty list # If metadata\_filters is None, retrieves from all documents def metadata\_aware\_retrieve(query, metadata\_filters=None, top\_k=3):

""" Retrieve top-k documents relevant to query and metadata filters. metadata\_filters: dict, e.g., {"category": "AI", "author": "Alice"} """ # Filter documents by metadata if metadata\_filters: filtered\_docs = [] filtered\_embeddings = [] for doc, emb in zip(DOCUMENTS, doc\_embeddings): match = all(doc.get(key) == value for key, value in metadata\_f

ilters.items())

if match:

filtered\_docs.append(doc["text"]) filtered\_embeddings.append(emb)

if not filtered\_docs:

return [] # No document matches metadata

embeddings\_tensor = torch.stack(filtered\_embeddings) else:

filtered\_docs = doc\_texts

embeddings\_tensor = doc\_embeddings # Encode query query\_emb = model.encode(query, convert\_to\_tensor=True, normal

ize\_embeddings=True) # Compute cosine similarity cos\_scores = util.cos\_sim(query\_emb, embeddings\_tensor)[0] # Get top-k results top\_results = torch.topk(cos\_scores, k=min(top\_k, len(filtered\_docs

))) return [(filtered\_docs[idx], float(score)) for score, idx in zip(top\_re sults.values, top\_results.indices)] if \_\_name\_\_ == "\_\_main\_\_": query = "How does RAG reduce hallucinations?" filters = {"category": "AI", "author": "Alice"} results = metadata\_aware\_retrieve(query, metadata\_filters=filters, t op\_k=3) # 5. Print results with similarity scores formatted to 4 decimal places print(f"Query: {query}") print(f"Metadata Filters: {filters}") print("Top Documents:") for doc, score in results:

![](images/page_379_equation_9.jpg)

Output:

**Query: How does RAG reduce hallucinations?**

**Metadata Filters: {'category': 'AI', 'author': 'Alice'}**

**Top Documents: similarity=0.6190 | RAG reduces hallucinations by grounding answers in retrieved evidence. similarity=-0.0428 | Vector databases store embeddings to enable semantic search.**

## Time-aware retrieval

Time-aware retrieval is a specialized retrieval strategy that incorporates temporal information, such as publication dates, event timelines, or query time sensitivity, into the evidence selection process. Instead of treating all documents equally, it prioritizes results based on their temporal relevance, ensuring that responses are grounded in information that is not only correct but also timely. For example, when answering queries about current events, recent research, or evolving regulations, time-aware retrieval can favour newer documents while still allowing access to older materials for historical context. In RAG systems, this approach helps prevent outdated or obsolete evidence from misleading the generator, thereby improving accuracy, freshness, and trust in dynamic domains where information rapidly changes.

**Recipe 100** This recipe demonstrates how to implement time-aware retrieval:

1. Sample documents with timestamps (YYYY-MM-DD) for demonstration purposes.

2. Load pre-trained sentence transformer model.

3. Pre-compute embeddings for documents.

4. Time-aware retrieval where the query is done with optional time range filtering with **start\_date** and **end\_date**. Query is the input query string and **top\_k**, which specifies how many top documents to return. Returns a list of (**document\_text**, **similarity\_score**) tuples. If no documents

## match the time filter, it returns an empty list.

5. Print query results, time range, and top documents with similarity scores.

6. Install the required packages: **pip install sentence-transformers torch time\_aware\_retrieval.py** Refer to the following code: # time\_aware\_retrieval.py # Example of time-#aware document retrieval using embeddings and timestamps from sentence\_transformers import SentenceTransformer, util import torch from datetime import datetime # 1. Sample documents with timestamps # (YYYY-MM-DD) for demonstration purposes DOCUMENTS = [{"text": "RAG reduces hallucinations by grounding answers in retrieved evidence.", "timestamp": "2023-05-10"}, {"text": "Dense retrieval uses vector embeddings instead of keywor d matching.", "timestamp": "2022-08-15"}, {"text": "Cooking recipes require precise measurements and timing. ", "timestamp": "2021-12-01"}, {"text": "Vector databases store embeddings to enable semantic search.", "timestamp": "2022-11-20"}, {"text": "Traveling to new countries helps you learn about culture and history.",

"timestamp": "2023-01-05"}] # 2. Load pre-trained sentence transformer model MODEL\_NAME = "sentence-transformers/all-mpnet-base-v2" model = SentenceTransformer(MODEL\_NAME) # 3. Pre-compute embeddings for documents doc\_texts = [doc["text"] for doc in DOCUMENTS] doc\_embeddings = model.encode(doc\_texts, convert\_to\_tensor=True, normalize\_embeddings=True) # 4. Time-aware retrieval function # Query with optional time range filtering with start\_date and end\_dat e, # query is the input query string and top\_k which specifies how many # top documents to return # Returns list of (document\_text, similarity\_score) tuples # If no documents match the time filter, returns an empty list def time\_aware\_retrieve(query, start\_date=None, end\_date=None, top \_k=3):

""" Retrieve top-k documents relevant to query and within the time range. start\_date, end\_date: string in 'YYYY-MM-DD' format """ # Filter documents by timestamp filtered\_docs = [] filtered\_embeddings = [] for doc, emb in zip(DOCUMENTS, doc\_embeddings): doc\_date = datetime.strptime(doc["timestamp"], "%Y-%m-%d") if start\_date: start\_dt = datetime.strptime(start\_date, "%Y-%m-%d") if doc\_date < start\_dt:

continue

if end\_date:

end\_dt = datetime.strptime(end\_date, "%Y-%m-%d") if doc\_date > end\_dt:

continue

filtered\_docs.append(doc["text"])

filtered\_embeddings.append(emb)

## if not filtered\_docs: return [] # No document matches the time filter

embeddings\_tensor = torch.stack(filtered\_embeddings) # Encode query query\_emb = model.encode(query, convert\_to\_tensor=True, normal

ize\_embeddings=True) # Compute cosine similarity cos\_scores = util.cos\_sim(query\_emb, embeddings\_tensor)[0] # Get top-k results top\_results = torch.topk(cos\_scores, k=min(top\_k, len(filtered\_docs

))) return [(filtered\_docs[idx], float(score)) for score, idx in zip(top\_re sults.values, top\_results.indices)] if \_\_name\_\_ == "\_\_main\_\_":

\# Example Query query = "How does RAG reduce hallucinations?" results = time\_aware\_retrieve(query, start\_date="2023-01-01", end\_date="2023-12-31", top\_k=3) # 5. Print query results, time range, and top documents with # similarity scores print(f"Query: {query}") print("Time Range: 2023-01-01 to 2023-12-31")

print("Top Documents:") for doc, score in results:

![](images/page_384_equation_1.jpg)

Output: **Query: How does RAG reduce hallucinations? Time Range: 2023-01-01 to 2023-12-31**

**Top Documents: similarity=0.6190 | RAG reduces hallucinations by grounding answers in retrieved evidence. similarity=0.0383 | Traveling to new countries helps you learn about culture and history.**

## Conclusion

Effective search lies at the heart of RAG, as the quality of retrieved evidence directly determines the accuracy, coherence, and trustworthiness of the generated response. In this chapter, we explored a spectrum of retrieval strategies ranging from classic methods like BM25 keyword search to advanced techniques such as dense retrieval, hybrid search, and hierarchical retrieval. We also examined practical enhancements like query expansion, semantic filtering, chunking, batch retrieval, and metadata or time-aware approaches, each addressing specific challenges of recall, precision, efficiency, and contextual alignment. Together, these methods form a toolkit that can be tailored to the unique needs of a RAG system, ensuring that the generative model is consistently grounded in relevant, high-quality evidence.

Having built a strong foundation in search, we are now ready to see how these retrieval methods integrate into real-world RAG workflows. The next chapter will demonstrate how to connect retrievers with language models using orchestration frameworks. We will learn how search pipelines are constructed, combined, and optimized to support end-to-end RAG applications.

## CHAPTER 10

**Implementing RAG with Chains**

## Introduction

The true power of RAG emerges when we go beyond simple retrieval and response pipelines and begin orchestrating multiple steps through chains. Chains provide a structured way to connect retrieval, reasoning, and generation, enabling more controlled, explainable, and task-specific workflows. By implementing RAG with chains, we can blend modular components such as query reformulation, retrieval strategies, tool use, summarization, and answer verification into a cohesive system. This chapter introduces the core concepts of chains, explains why they are essential for building reliable RAG applications, and demonstrates how to design, implement, and evaluate different chain-based recipes that improve both accuracy and usability.

## Structure

## In this chapter, we will be covering the following concepts: Software requirements Knowledge retrieval question and answer chain Conversational RAG chain

Summarization chain
Cited answer chain
Stuff documents chain
Tool-augmented RAG chain
Source aware chain
Hybrid chain with dense and sparse
Metadata filtered self-query chain
Re-rank chain
Step back chain

## Objectives

By the end of this chapter, the readers will develop the knowledge and practical skills needed to design and implement RAG workflows using chains. By the end of the chapter, readers will understand how chains enable modular composition of retrieval, reasoning, and response steps, allowing greater flexibility and control in RAG systems. The chapter focuses on building and experimenting with various chain-based recipes, such as cited answer chains, self-query chains, hybrid retrieval chains, and summarization chains that enhance factual accuracy, contextual awareness, and user trust. Ultimately, the goal is to help readers move from basic retrieval pipelines to structured, production-ready RAG applications that leverage the full potential of chaining mechanisms.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

**Python**: Python 3.13.3 version or higher

**LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: Input files used in the program is available in Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

Refer to the following figure, which illustrates the chains in RAG:

![](images/page_388_image_0.jpg)

Figure 10.1: Chains in RAG

## Knowledge retrieval question and answer chain

The knowledge retrieval question and answer chain is a core component of RAG pipelines that combine document retrieval with question answering. It works by first fetching the most relevant documents or text chunks from a vector store based on a user query and then passing this context to a language model to generate accurate, context-aware answers. By grounding responses in retrieved documents, the retrieval question and answer chain reduces hallucinations and ensures that answers are supported by real evidence. This approach makes it ideal for knowledge-intensive applications where accuracy, traceability, and relevance are critical.

**Recipe 101** This recipe demonstrates how to implement a knowledge retrieval question and answer chain:

1. Prepare sample documents to populate the vector store.

2. Create a vector store and retriever with FAISS and Hugging Face embeddings.

3. Load local **HuggingFace** model (e.g., Flan-T5) and create LLM wrapper.

4. Run the query and print the result.

5. Install required packages: **pip install langchain langchain-community langchain-huggingface faiss-cpu sentence-transformers transformers retrievalQA\_chain.py** Refer to the following code: # retrievalQA\_chain\_fixed.py from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFacePipeline from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document from transformers import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Sample documents to populate the vector store docs = [Document(page\_content="RAG reduces hallucinations by

## grounding answers in retrieved evidence."), Document(page\_content="Dense retrieval uses vector embeddings instead of keyword matching."),

] # 2. Create vector store and retriever with FAISS and HuggingFace # embeddings embedding\_model = HuggingFaceEmbeddings(model\_name="sentence-transformers/allmpnet-base-v2") db = FAISS.from\_documents(docs, embedding\_model) retriever = db.as\_retriever(search\_kwargs={"k": 2}) # 3. Load local HuggingFace model (e.g., Flan-T5) and create LLM wrapper hf\_pipeline = pipeline("text2text-generation", model="google/flan-t5- base", max\_new\_tokens=200) llm = HuggingFacePipeline(pipeline=hf\_pipeline) # 4. Define a simple prompt formatter def format\_prompt(context: str, question: str) -> str:

return f""" Use the following context to answer the question.

If you don't know the answer, just say "I don't know". Context: {context} Question: {question} Answer: """ # 5. Run a query query = "How does RAG reduce hallucinations?" # Retrieve top documents retrieved\_docs = retriever.\_get\_relevant\_documents(query, run\_manager=None) # type: ignore # Concatenate context

context\_text = "\n".join([doc.page\_content for doc in retrieved\_docs])

## # Prepare prompt input\_prompt = format\_prompt(context\_text, query) # Generate answer using HuggingFacePipeline # In LangChain 1.0.5, use .generate() answer\_obj = llm.generate([input\_prompt]) answer\_text = answer\_obj.generations[0][0].text # Print results print(f"Query: {query}")

## print(f"Answer: {answer\_text}") Output:

**Query: How does RAG reduce hallucinations?**

**Answer: grounding answers in retrieved evidence**

## Conversational RAG chain

The conversational RAG chain extends basic retrieval-based question answering by adding memory and context management for multi-turn interactions. Instead of treating each query in isolation, it tracks the flow of dialogue, remembers previous questions and answers, and retrieves documents that remain relevant across turns. By combining retrieval with conversational memory, this chain enables natural, context-aware dialogues where the model can refine, clarify, or expand answers based on prior exchanges. It is especially useful in applications like chatbots, virtual assistants, and customer support systems that require coherent and continuous conversations.

**Recipe 102** This recipe demonstrates how to implement a conversational RAG chain:

1. Prepare sample documents to populate the vector store.

2. Create vector store and retriever with FAISS and Hugging Face

## embeddings.

3. Load local **HuggingFace** model (e.g., Flan-T5) and create LLM wrapper.

4. Create **ConversationalRetrievalChain** with components. **ConversationalRetrievalChain** manages chat history internally hence no custom prompt needed.

5. Maintain chat history and run multiple queries.

6. Run the first query through the chain and print the answer.

7. Run the follow-up query through the chain and print the answer.

8. Install the required packages: **pip install langchain langchain-community langchain-huggingface faiss-cpu sentence-transformers transformers conversational\_rag\_chain.py**

## Refer to the following code: # conversational\_rag\_chain.py

\# Example of a conversational RAG chain using LangChain with a lo cal # HuggingFace model and FAISS vector store. from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_classic.chains import ConversationalRetrievalChain from langchain\_huggingface import HuggingFacePipeline from langchain\_core.documents import Document from transformers.pipelines import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Sample documents to populate the vector store docs = [

Document(page\_content="RAG reduces hallucinations by groundin g

## answers in retrieved evidence."),

Document(page\_content="Dense retrieval uses vector embeddings instead of keyword matching."),

Document(page\_content="BM25 is a sparse retrieval method based on term frequency statistics."),

Document(page\_content="Vector databases store embeddings to en able semantic search."),] # 2. Create vector store and retriever with FAISS and # HuggingFace embeddings embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-mpnet-base-v2") db = FAISS.from\_documents(docs, embeddings) retriever = db.as\_retriever(search\_kwargs={"k": 2}) # 3. Load local HuggingFace model # (e.g., Flan-T5) and create LLM wrapper hf\_pipeline = pipeline("text2text-generation", model="google/flan-t5- base", max\_new\_tokens=200) llm = HuggingFacePipeline(pipeline=hf\_pipeline) # 4. Create ConversationalRetrievalChain with components # ConversationalRetrievalChain manages chat history internally hence

## # no custom prompt needed

qa\_chain = ConversationalRetrievalChain.from\_llm(llm, retriever=ret riever) # 5. Maintain chat history and run multiple queries chat\_history = [] # First query query1 = "How does RAG reduce hallucinations?" # 6. Run the first query through the chain and print the answer

result1 = qa\_chain.invoke({"question": query1, "chat\_history": chat\_h istory})

## print(f"Q1: {query1}") print("A1:", result1["answer"]) chat\_history.append((query1, result1["answer"])) # Follow-up query (depends on context) query2 = "And what method does it use for retrieval?"

\# 7. Run the follow-up query through the chain and print the answer result2 = qa\_chain.invoke({"question": query2, "chat\_history": chat\_h istory})

## print(f"\nQ2: {query2}")

## print("A2:", result2["answer"]) Output:

**Q1: How does RAG reduce hallucinations?**

**A1: grounding answers in retrieved evidence Q2: And what method does it use for retrieval?**

**A2: BM25 is a sparse retrieval method based on term frequency statistics. Dense retrieval uses vector embeddings instead of keyword matching.**

## Summarization chain

The summarization chain is designed to condense long documents or large sets of retrieved content into concise, coherent summaries. Instead of answering a specific query, it focuses on capturing the main ideas, key details, and overall structure of the input text. This makes it especially valuable when working with lengthy reports, research papers, or multi-document collections where quick understanding is needed. By leveraging retrieval and summarization together, this chain enables users to access the essence of complex information without being overwhelmed by volume.

**Recipe 103** This recipe demonstrates how to implement the summarization chain:

1. Choose a factual summarization model. **facebook/bart-large-cnn** is known for concise, accurate summaries

2. Load tokenizer and model. Explicitly set **model\_max\_length** to prevent truncation warnings.

3. Select device (GPU if available, else CPU).

4. Create the summarization pipeline. **pipeline** handles tokenization, model inference, and decoding.

5. Input text to summarize.

6. Clean and normalize the input text. Removes unnecessary newlines or spaces for better summarization.

7. Dynamically calculate summary length limits. Ensures output is proportional to input size for consistent results.

8. Generate summary. Uses deterministic decoding (beam search) to ensure factual output.

9. Display results.

10. Install the required packages: **pip install langchain transformers sentence-transformers summarization\_chain.py** Refer to the following code: # Import required libraries from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline import torch # 1. Choose a factual summarization model # 'facebook/bart-large-cnn' is known for concise, accurate summaries model\_name = "facebook/bart-large-cnn" # 2. Load tokenizer and model # Explicitly set 'model\_max\_length' to prevent truncation warnings tokenizer = AutoTokenizer.from\_pretrained(

model\_name, model\_max\_length=1024, # Maximum token length the model can handle truncation=True

## )

model = AutoModelForSeq2SeqLM.from\_pretrained(model\_name) # 3. Select device (GPU if available, else CPU) device = 0 if torch.cuda.is\_available() else -1 print(f"Device set to: {'GPU' if device == 0 else 'CPU'}") # 4. Create the summarization pipeline # 'pipeline' handles tokenization, model inference, and decoding summarizer = pipeline(

"summarization", model=model, tokenizer=tokenizer, device=device, truncation=True

## ) # 5. Input text to summarize

text = """Retrieval-Augmented Generation (RAG) is a technique that reduces hallucinations in large language models by grounding answers in external evidence. Instead of generating responses purely from parameters, RAG retrieves relevant context from a knowledge base and conditions the generation on it. This improves factual accuracy and reduces the chances of fabricated information.""" # 6. Clean and normalize the input text # Removes unnecessary newlines or spaces for better summarization text = " ".join(line.strip() for line in text.splitlines() if line.strip()) # 7. Dynamically calculate summary length limits

\# Ensures output is proportional to input size for consistent results input\_length = len(text.split()) max\_len = min(100, max(30, int(input\_length \* 0.6))) # upper limit for summary tokens min\_len = int(max\_len \* 0.4)

\# lower limit for

summary tokens print(f"Dynamic length settings: min={min\_len}, max={max\_len}") # 8. Generate summary # Uses deterministic decoding (beam search) to ensure factual output summary = summarizer(text, max\_length=max\_len, min\_length=min\_len,

truncation=True, do\_sample=False, # Disable random sampling for consistent output num\_beams=4, # Explore multiple candidate summaries length\_penalty=1.8 # Encourage shorter, more concise summaries)[0]['summary\_text'] # 9. Display results

![](images/page_397_equation_4.jpg)

## print(summary)

## Output:

**Device set to: CPU Device set to use cpu Dynamic length settings: min=12, max=30 === Original Text === Retrieval-Augmented Generation (RAG) is a technique that** **reduces hallucinations in large language models by grounding answers in external evidence. Instead of generating responses purely from parameters, RAG retrieves relevant context from a knowledge base and conditions the generation on it. This improves factual accuracy and reduces the chances of fabricated information.**

**=== Faithful Summary ===**

**Retrieval-Augmented Generation (RAG) is a technique that reduces hallucinations in large language models by grounding answers in external evidence.**

## Cited answer chain

The cited answer chain enhances the reliability of RAG systems by not only generating answers from retrieved documents but also explicitly citing the sources that support each response. This approach increases transparency, allows users to verify the origin of information, and builds trust in the system’s outputs. By grounding answers in clearly referenced evidence, the chain reduces the risk of hallucinations and is especially useful in domains where credibility and traceability are critical, such as research, compliance, and knowledge management.

**Recipe 104** This recipe demonstrates how to implement the cited answer chain in an RAG system:

1. Prepare sample documents with sources with a mix of relevant and

## irrelevant content.

2. Embedding and retrieval setup using FAISS for simplicity.

3. Load a text generation model for answering with citations.

4. Retrieve top-k documents above the similarity threshold for a query.

5. Construct context with sources for generation.

6. Prompt the model to answer with citations.

7. Generate the answer with citations.

8. Display the answer with citations.

9. Install the required packages: **pip install sentence-transformers faiss-cpu transformers torch cited\_answer\_chain.py** Refer to the following code: # cited\_answer\_chain.py from sentence\_transformers import SentenceTransformer from transformers import pipeline import faiss # 1. Sample documents with sources with mix of relevant and # irrelevant content docs = [{"content": "Intermittent fasting improves insulin sensitivity.", "source": "Source 1"}, {"content": "It may help with weight loss by reducing calorie intake.", "source": "Source 2"}, {"content": "It supports autophagy, the body’s cell repair process. ", "source": "Source 3"}, # Irrelevant documents {"content": "Paris is the capital of France.", "source": "Irrelevant 1"}, {"content": "Python is a programming language for AI and data science.", "source": "Irrelevant 2"},] # 2. Embedding and retrieval setup using FAISS for simplicity embedder = SentenceTransformer("all-MiniLM-L6-v2") embs = embedder.encode([d["content"] for d in docs]) index = faiss.IndexFlatL2(embs.shape[1]) index.add(embs) # 4. Retrieve top-# documents above similarity threshold for a query

## def retrieve(query, k=5, threshold=0.5): q\_emb = embedder.encode([query]) distances, idxs = index.search(q\_emb, k)

results = []

for dist, idx in zip(distances[0], idxs[0]):

sim = 1 / (1 + dist) # crude similarity from L2 if sim >= threshold:

results.append(docs[idx])

return results # 3. Load a text generation model for answering with citations gen = pipeline("text2text-generation", model="google/flan-t5-base") def cited\_answer(query, k=5, threshold=0.5): retrieved = retrieve(query, k, threshold) if not retrieved:

return "No relevant information found.", []

## # 5. Construct context with sources for generation context = "\n".join([f" {d['content']} ({d['source']})" for d in retrieved])

\# 6. Prompt the model to answer with citations

prompt = f""" Answer the question using ALL the relevant context facts below. List each fact as a separate bullet point and always include its source in parentheses.

Do not skip or merge facts. Ignore irrelevant content. Question: {query} Context: {context}

Answer:"""

## # 7. Generate the answer with citations out = gen(prompt, max\_new\_tokens=200)[0]["generated\_text"]

if "(" not in out or len(out.splitlines()) < len(retrieved):

out = "\n".join([f"- {d['content']} ({d['source']})" for d in retrieve

d])

## return out if \_\_name\_\_ == "\_\_main\_\_":

query = "What are the benefits of intermittent fasting?" k = 5 # number of docs to retrieve

## answer = cited\_answer(query, k)

## # 8. Display the answer with citations

![](images/page_401_equation_9.jpg)

Output: **=== Cited Answer Chain Output === - Intermittent fasting improves insulin sensitivity. (Source 1) - It may help with weight loss by reducing calorie intake. (Source 2)**

## Stuff documents chain

The stuff documents chain is the simplest approach for combining retrieval with a language model. In this method, all the retrieved documents or text chunks are stuffed directly into the model’s prompt along with the user’s query. While it is easy to implement and effective for small amounts of text, it quickly becomes limited when dealing with large documents or many chunks, as it can exceed the model’s context window. Despite this constraint, the stuff documents chain is a useful starting point for understanding how RAG works and is often applied in cases where the volume of retrieved information is relatively small.

**Recipe 105** This recipe demonstrates how to implement the stuff documents chain:

1. Prepare sample documents with metadata for filtering.

2. Create embeddings and vector store.

3. Create an LLM pipeline for text generation.

4. Wrap the pipeline in a LangChain LLM.

5. Create a retriever from the vector store.

6. Example queries with metadata filtering.

7. Execute queries and print results with metadata filtering.

8. Install the required packages: **pip install langchain langchain-community chromadb sentencetransformers transformers torch stuff\_documents\_chain.py** Refer to the following code: from langchain\_community.vectorstores import Chroma from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_huggingface import HuggingFacePipeline from langchain\_core.documents import Document from transformers import pipeline import warnings import transformers warnings.filterwarnings("ignore", category=FutureWarning, module="torch") transformers.logging.set\_verbosity\_error() # 1. Sample documents with metadata for filtering

docs = [

Document(

page\_content="Intermittent fasting improves insulin sensitivity.", metadata={"author": "Alice", "category": "health", "year": 2022}), Document(

page\_content="The 2008 financial crisis impacted global markets.",

metadata={"author": "Bob", "category": "finance", "year": 2008}), Document(

page\_content="The French Revolution began in 1789.", metadata={"author": "Charles", "category": "history", "year": 1789}

),] # 2. Embed both content and metadata def combine\_metadata(doc: Document):

meta\_text = " ".join(f"{k}: {v}" for k, v in doc.metadata.items()) return Document(page\_content=f”{meta\_text}. {doc.page\_content}”, metadata=doc.metadata) docs\_with\_meta = [combine\_metadata(doc) for doc in docs] # 3. Create embeddings and vector store embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2") vectorstore = Chroma.from\_documents(docs\_with\_meta, embeddings) # 4. Create LLM pipeline for text generation generator = pipeline(

"text2text-generation",

model="google/flan-t5-base",

device=-1, # CPU

max\_length=256) # 5. Wrap the pipeline in a LangChain LLM llm = HuggingFacePipeline(pipeline=generator) # 6. Create a retriever from the vector store retriever = vectorstore.as\_retriever(search\_kwargs={"k": 1}) # 7. Helper to generate LLM input and get response def run\_llm(context: str, question: str) -> str:

""" Build input prompt from context and question, then invoke the LLM """ input\_text = f"Context:\n{context}\nQuestion:

{question}\nAnswer:" return llm.invoke(input\_text) # fixed: use invoke instead of run # 8. RAG query function def rag\_query(query: str):

""" Retrieve documents, combine context, and run LLM """

retrieved\_docs = retriever.\_get\_relevant\_documents(run\_manager=None, query=query) # type: ignore # \_get\_relevant\_documents needs run\_manager context\_text = "\n".join([doc.page\_content for doc in retrieved\_docs]) answer = run\_llm(context\_text, query) return answer, retrieved\_docs # 9. Example queries queries = ["What did Alice write about health?",

"Tell me about financial events after 2005",

"History events before 1900"] # 10. Execute queries for q in queries:

ans, docs\_used = rag\_query(q) print(f"\nQuery: {q}") print("Answer:", ans) print("Documents used:") for d in docs\_used:

print(f"- {d.page\_content}")

## Output:

**Query: What did Alice write about health?**

**Answer: Intermittent fasting improves insulin sensitivity Documents used: - author: Alice category: health year: 2022. Intermittent fasting improves insulin sensitivity.**

**Query: Tell me about financial events after 2005 Answer: The 2008 financial crisis impacted global markets. Documents used: - author: Bob category: finance year: 2008. The 2008 financial crisis impacted global markets. Query: History events before 1900 Answer: The French Revolution began in 1789. Documents used:**

**- author: Charles category: history year: 1789. The French Revolution began in 1789.**

## Tool-augmented RAG chain

The tool-augmented RAG chain extends the basic retrieval process by enabling the language model to call external tools in addition to retrieved documents. These tools can include APIs, calculators, search engines, or domain-specific services that provide fresh, factual, or computationally intensive information. By combining document retrieval with tool usage, the chain allows the model to generate more accurate, up-to-date, and actionable responses. This makes it particularly powerful for applications that require live data access, complex reasoning, or integration with external systems beyond static knowledge sources.

**Recipe 106** This recipe demonstrates how to write a program for the tool-augmented RAG chain:

1. Initialize the local LLM using Hugging Face's Transformers pipeline.

2. Prepare sample documents for the RAG tool. In a real-world scenario, these would be replaced with a larger and more relevant dataset.

3. Initialize embeddings and create the vector store for the RAG tool.

4. Example query of the tool-augmented RAG chain.

5. Execute the tool-augmented RAG chain with example queries and print the results.

6. Install the required packages: **pip install langchain torch transformers sentence-transformers faiss-cpu numexpr tool\_augmented\_rag\_chain.py**

## Refer to the following code: # tool\_augmented\_rag\_chain.py # This code demonstrates a tool-augmented retrieval-# augmented generation (RAG) chain import re from langchain\_huggingface import HuggingFacePipeline

```python
from transformers import pipeline
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.schema import Document
# 1. Initialize the local LLM using HuggingFace's transformers pipeli
ne
local_pipe = pipeline("text2text-generation", model="google/flan-t5-
base")
llm = HuggingFacePipeline(pipeline=local_pipe)
# Define the calculator tool
def calculator_tool(query: str) -> str:
 expr_match = re.findall(r"[0-9\.\+\-\*\/\(\)]+", query)
 if not expr_match:
 return "No math expression found."
 expr = "".join(expr_match)
 allowed_names = {"abs": abs, "round": round, "pow": pow, "min":
min, "max": max}
 try:
 return str(eval(expr, {"__builtins__": {}}, allowed_names))
 except Exception as e:
 return f"Error: {e}"
# 2. Sample documents for RAG Tool
# In a real-world scenario, these would be replaced with a larger and
# more relevant dataset.
docs = [
 Document(page_content="Alice wrote about intermittent fasting an
d health."),
 Document(page_content="The 2008 financial crisis impacted globa
l markets."),
 Document(page_content="The French Revolution began in 1789.")
]
```

\# 3. Initialize embeddings and create the vector store for RAG Tool embeddings = HuggingFaceEmbeddings(model\_name="sentence-

![](images/page_408_equation_1.jpg)

\# RAG Tool function to retrieve relevant documents and # generate a response def rag\_tool(query: str) -> str:

\# return only the most relevant document

results = vectorstore.similarity\_search(query, k=1)

if not results:

return "No relevant documents found."

return results[0].page\_content # Combined tool agent function def tool\_agent(query: str) -> str:

if any(op in query for op in ["+", "-", "\*", "/", "\*\*", "(", ")"]): return calculator\_tool(query)

else: return rag\_tool(query) # 4. Example query of the tool-augmented RAG chain queries = ["What is 25 \* 12?",

"Calculate 100 / 4 + 7", "Tell me about financial events after 2005", "History events before 1900"] # 5. Execute the tool-# augmented RAG chain with example queries and print the results for q in queries: print("\nQuery:", q) answer = tool\_agent(q)

print("Answer:", answer)

Output:

**Query: What is 25 \* 12?**

**Answer: 300**

**Query: Calculate 100 / 4 + 7**

**Answer: 32.0 Query: Tell me about financial events after 2005 Answer: The 2008 financial crisis impacted global markets. Query: History events before 1900 Answer: The French Revolution began in 1789.**

## Source aware chain

The source aware chain is designed to provide not only answers but also a clear record of which documents or passages were used to generate them. Unlike standard retrieval pipelines that return only the final response, this chain maintains a mapping between the output and its supporting sources. This ensures transparency, enables auditing, and helps users validate the reliability of the system. Source tracking is especially valuable in domains such as legal research, healthcare, and enterprise knowledge management, where verifying the origin of information is just as important as the answer itself.

**Recipe 107** This recipe demonstrates how to write a program for the source-aware chain:

1. Create a local LLM pipeline using transformers.

2. Create a sample document with metadata for source tracking.

3. Set up embeddings and vector store using a smaller model for embeddings to keep it lightweight.

4. Prepare example queries. Each query will return an answer along with

## the sources of the documents used.

5. Execute queries and print results with sources.

6. Install the required packages: **pip install langchain sentence-transformers faiss-cpu transformers torch source\_tracked\_chain.py** Refer to the following code: # source\_aware\_chain.py from langchain\_core.prompts import PromptTemplate from langchain\_core.documents import Document from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_huggingface import HuggingFacePipeline from transformers import pipeline # -------------------------------------- # 1. Initialize LLM # -------------------------------------- generator = pipeline("text2text-generation", model="google/flan-t5-large", max\_length=256, do\_sample=False

![](images/page_410_equation_3.jpg)

## # 2. Embeddings # -------------------------------------- embeddings = HuggingFaceEmbeddings(model\_name="sentence-transformers/all-MiniLM-L6-v2"

)

## # -------------------------------------- # 3. Documents WITH SOURCES # -------------------------------------- docs = [Document(

page\_content="Intermittent fasting improves metabolic health.", metadata={"source": "doc1"}

),

Document(

page\_content="The 2008 financial crisis impacted global markets.",

metadata={"source": "doc2"}

),

Document(

page\_content="The French Revolution began in 1789 and reshaped Europe.",

metadata={"source": "doc3"}

),] # -------------------------------------- # 4. Vectorstore + Retriever # -------------------------------------- vectorstore = FAISS.from\_documents(docs, embeddings)

![](images/page_411_equation_11.jpg)

\# 5. Prompt Template (Source-Aware Answering) # -------------------------------------- answer\_prompt = PromptTemplate(

input\_variables=["context", "question"],

template=(

"You are a helpful assistant. Answer ONLY using the

## context.\n\n" “Context:\n{context}\n\n” "Question: {question}\n\n" "Answer:"))

\# -------------------------------------- # 6. The Source-Aware Chain Function # -------------------------------------- def source\_aware\_chain(question: str):

\# Step 1: Retrieve documents retrieved\_docs = retriever.invoke(question) # Step 2: Combine context text context\_text = "\n".join([doc.page\_content for doc in retrieved\_docs])

\# Step 3: Generate answer via LCEL answer = (answer\_prompt | llm).invoke({"context": context\_text, "question": question

}).strip() # Step 4: Extract sources sources = [doc.metadata.get("source", "unknown") for doc in retrieved\_docs] return {

"query": question, "answer": answer, "sources": sources

} # -------------------------------------- # 7. Test Queries (like your example) # --------------------------------------

## queries = [

"What did Alice write about health?",

"Tell me about financial events after 2005",

"History events before 1900"

## ] # -------------------------------------- # 8. Run the chain and print output # -------------------------------------- for q in queries: result = source\_aware\_chain(q) print("\nQuery:", result["query"]) print("Answer: Content:", result["answer"])

## print("Sources:", result["sources"]) Output:

**Query: What did Alice write about health?**

**Answer: Content: Intermittent fasting and health Sources: ['doc1'] Query: Tell me about financial events after 2005 Answer: Content: The 2008 financial crisis impacted global markets Sources: ['doc2'] Query: History events before 1900 Answer: Content: The French Revolution began in 1789. Sources: ['doc3']**

## Hybrid chain with dense and sparse

The hybrid chain with dense and sparse combines the strengths of both embedding-based retrieval (dense) and keyword-based retrieval (sparse).

Dense retrieval captures semantic meaning and retrieves results based on similarity in vector space, while sparse retrieval excels at exact keyword matching and handling rare terms. By integrating these two approaches, the hybrid chain improves both recall and precision, ensuring that relevant documents are not missed due to vocabulary mismatches while still maintaining semantic relevance. This makes it especially effective in realworld RAG applications where queries may range from natural language to technical, domain-specific keywords.

**Recipe 108** This recipe demonstrates how to implement a hybrid chain with dense and sparse:

1. Example documents with topics for dense and sparse retrieval.

2. Keywords for topics in dense retrieval simulation.

3. Set up dense, sparse, and hybrid retrievers.

4. Prepare example queries.

5. Simple QA chain that formats answers with sources from retriever results.

6. Execute queries and print results with sources.

7. Install the required packages: **pip install langchain faiss-cpu torch hybrid\_dense\_sparse\_chain.py** Refer to the following code: # hybrid\_dense\_sparse\_chain.py from typing import List # 1. Example documents with topics for dense and sparse retrieval documents = [{"id": "doc1", "topic": "health", "text": "Alice wrote about intermittent fasting and health."}, {"id": "doc2", "topic": "finance", "text": "The 2008 financial crisis impacted global markets."}, {"id": "doc3", "topic": "history", "text": "The French Revolution began in 1789."},] # 2. Keywords for topics in dense retrieval simulation topic\_keywords = {

"health": ["health", "medical", "wellness", "intermittent fasting"], "finance": ["finance", "financial", "market", "crisis"], "history": ["history", "revolution", "before 1900"]} # Dense retriever simulates semantic search using topic keywords class DenseRetriever:

def \_\_init\_\_(self, docs): self.docs = docs

def retrieve(self, query: str, top\_k: int = 5): query\_lower = query.lower() relevant\_docs = [] for doc in self.docs:

keywords = topic\_keywords.get(doc["topic"], []) if any(k.lower() in query\_lower for k in keywords):

relevant\_docs.append({"id": doc["id"], "text": doc["text"], "

score": 1.0})

return relevant\_docs[:top\_k] # Sparse retriever simulates keyword matching class SparseRetriever:

def \_\_init\_\_(self, docs): self.docs = docs

def retrieve(self, query: str, top\_k: int = 5): # simple word matching query\_words = set(query.lower().split()) relevant\_docs = [] for doc in self.docs:

doc\_words = set(doc["text"].lower().split())

## if query\_words & doc\_words: # intersection relevant\_docs.append({"id": doc["id"], "text": doc["text"], " score": 1.0}) return relevant\_docs[:top\_k] # Hybrid retriever combining dense and sparse results class HybridRetriever:

def \_\_init\_\_(self, dense\_retriever, sparse\_retriever, top\_k=2):

## self.dense = dense\_retriever self.sparse = sparse\_retriever self.top\_k = top\_k def retrieve(self, query: str):

dense\_results = self.dense.retrieve(query, top\_k=self.top\_k) sparse\_results = self.sparse.retrieve(query, top\_k=self.top\_k)

## # Merge by unique doc id seen = set() merged = [] for r in dense\_results + sparse\_results: if r["id"] not in seen: merged.append(r) seen.add(r["id"]) return merged[:self.top\_k]

\# 5. Simple QA chain that formats answers with sources from # retriever results def qa\_chain(query: str, retriever: HybridRetriever):

results = retriever.retrieve(query) if not results:

return "No relevant documents found." output = "" for r in results:

output += f"Answer: {r['text']} (Source: {r['id']})\n" return output.strip() # 3. Setup dense, sparse and hybrid retriever

## dense\_retriever = DenseRetriever(documents) sparse\_retriever = SparseRetriever(documents) hybrid\_retriever = HybridRetriever(dense\_retriever, sparse\_retriever, t

op\_k=2) # 4. Prepare example queries queries = [

"Tell me about health", "Financial events after 2005", "History events before 1900"

## ] # 6. Execute Queries and Print Results with Sources for q in queries: print(f"Query: {q}") answer = qa\_chain(q, hybrid\_retriever) print(answer)

## print() Output:

**Query: Tell me about health**

**Answer: Alice wrote about intermittent fasting and health. (Source: doc1) Query: Financial events after 2005**

**Answer: The 2008 financial crisis impacted global markets. (Source: doc2) Query: History events before 1900 Answer: The French Revolution began in 1789. (Source: doc3)**

## Metadata filtered self-query chain

The metadata filtered self-query chain enhances retrieval by allowing the model to automatically reformulate user queries into structured searches that include both semantic meaning and metadata filters. Instead of relying only on text similarity, it leverages attributes such as author, date, document type, or domain-specific tags to narrow down results. This ensures that retrieval is not only relevant but also precise, targeting the most appropriate subset of documents. By combining self-querying with metadata filtering, this chain is particularly useful in enterprise, legal, and scientific settings where context and constraints are as important as content.

**Recipe 109** This recipe demonstrates how to implement the metadata filtered self-query chain:

1. Create sample documents with metadata for filtering.

2. Create local embeddings using **SentenceTransformers**.

3. Create a FAISS vector store from documents with metadata.

4. Example queries with expected categories.

5. Execute queries and print results with metadata filtering.

6. Install the required packages: **pip install langchain langchain-community faiss-cpu sentencetransformers metadata\_filtered\_self\_query\_chain.py**

## Refer to the following code: # metadata\_filtered\_self\_query\_chain.py # Example of metadata-# filtered retrieval using FAISS and local embeddings from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain.chains import RetrievalQA from langchain\_community.chat\_models import ChatOpenAI from langchain\_core.documents import Document import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Sample Documents with metadata for filtering

## docs = [

Document(page\_content="Alice wrote about intermittent fasting an d health.", metadata={"category": "health"}),

Document(page\_content="The 2008 financial crisis impacted globa l markets.", metadata={"category": "finance"}),

Document(page\_content="The French Revolution began in 1789.", metadata={"category": "history"})

## ]

\# 2. Create local embeddings using SentenceTransformers embedding = SentenceTransformerEmbeddings(model\_name="all-MiniLM-L6-v2") # Fully local # 3. Create FAISS vector store from documents with metadata vectorstore = FAISS.from\_documents(docs, embedding) # filter function by metadata def filter\_by\_category(category):

return vectorstore.similarity\_search(

query="", filter={"category": category}, k=3

) # 4. Example Queries with expected categories queries = [

("Tell me about health", "health"), ("Financial events after 2005", "finance"), ("History events before 1900", "history")

## ]

\# 5. Execute queries and print results with metadata filtering for q\_text, category in queries:

results = filter\_by\_category(category)

print(f"Query: {q\_text}")

for res in results:

print(f"Answer: {res.page\_content} (Source category: {res.metad ata['category']})")

![](images/page_420_equation_3.jpg)

## Output:

**Query: Tell me about health**

**Answer: Alice wrote about intermittent fasting and health. (Source category: health) -------------------------------------------------- Query: Financial events after 2005**

**Answer: The 2008 financial crisis impacted global markets. (Source category: finance) -------------------------------------------------- Query: History events before 1900**

**Answer: The French Revolution began in 1789. (Source category: history) --------------------------------------------------**

## Re-rank chain

The re-rank chain improves retrieval quality by applying a secondary ranking step after the initial retriever has fetched candidate documents. Instead of relying solely on vector similarity, it uses a more precise scoring model, often a cross-encoder or reranked, to reorder the documents based on their true relevance to the query. This ensures that the most useful and contextually aligned documents appear at the top, which leads to more accurate and trustworthy answers. The re-rank chain is particularly valuable when working with large document collections where recall is high, but precision is critical.

**Recipe 110** This recipe demonstrates how to implement the re-rank chain:

1. Load or create an FAISS index with a local embeddings model.

2. If the FAISS index already exists, load it; otherwise, build from a small sample corpus.

3. Create a retriever from the FAISS index.

4. Initialize **CrossEncoder** for re-ranking.

5. Execute the re-rank chain with an example query and print results.

6. Install the required packages: **pip install langchain sentence-transformers faiss-cpu rerank\_chain.py** Refer to the following code: # rerank\_chain.py # Example of a rerank chain using FAISS and CrossEncoder for reran king from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from sentence\_transformers import CrossEncoder import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load or create FAISS index with local embeddings model embedding\_model = HuggingFaceEmbeddings(model\_name="senten ce-transformers/all-MiniLM-L6-v2") # 2. If FAISS index already exists, load it # Otherwise, build from a small sample corpus try: vectorstore = FAISS.load\_local("faiss\_index", embedding\_model) except: texts = [

## "Intermittent fasting improves insulin sensitivity.", "It may help with weight loss by reducing calorie intake.", "Fasting can reduce inflammation and support cellular repair.", "Drinking water during fasting helps with hydration.", "Exercise combined with intermittent fasting can boost fat

loss."

] vectorstore = FAISS.from\_texts(texts, embedding\_model) vectorstore.save\_local("faiss\_index") # 3. Create retriever from FAISS index retriever = vectorstore.as\_retriever(search\_kwargs={"k": 5}) # 4. Initialize CrossEncoder for reranking reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2") # Rerank function using CrossEncoder def rerank\_results(query, docs): pairs = [(query, d.page\_content) for d in docs] scores = reranker.predict(pairs) for i, doc in enumerate(docs): doc.metadata["score"] = float(scores[i]) reranked = sorted(docs, key=lambda d: d.metadata["score"], revers e=True)

return reranked # 5. Execute the rerank chain with an example query and print results def run\_rerank\_chain(query): docs = retriever.invoke(query) reranked\_docs = rerank\_results(query, docs)

![](images/page_422_equation_4.jpg)

## return reranked\_docs # Example query

run\_rerank\_chain("What are the benefits of intermittent fasting?") Output:

**=== Top Reranked Documents ===**

**Score: 8.5342 | Intermittent fasting improves insulin sensitivity.**

**Score: 6.0997 | Exercise combined with intermittent fasting can boost fat loss.**

**Score: 3.8877 | Fasting can reduce inflammation and support cellular repair.**

**Score: 1.2349 | Drinking water during fasting helps with hydration.**

**Score: -6.5435 | It may help with weight loss by reducing calorie intake.**

## Step back chain

The step back chain is a retrieval-augmented reasoning approach designed to improve answer accuracy by decomposing questions into simpler, intermediate steps. Instead of directly querying a knowledge base or model for a final answer, the chain first steps back to reformulate the original question into smaller, more manageable sub-questions or clarifications. Each sub-question is then processed using retrieval mechanisms or reasoning modules, and the results are aggregated to produce a precise, context-aware final answer. This method is particularly effective for complex queries where a direct answer may be prone to errors, as it allows the system to iteratively refine its understanding and leverage supporting context from multiple sources, ensuring higher reliability and traceability in responses.

**Recipe 111** This recipe demonstrates how to implement the step back chain:

1. Create a query for the recipe.

2. Create a text generation pipeline using a small model for demonstration

## purposes.

3. Create a vector store from the documents using Hugging Face embeddings.

4. Create a simple dataset for demonstration purposes.

5. Create a prompt for step back question generation.

6. Create a question and answer prompt for the step back chain recipe.

7. Reformulate the original query using the step back chain.

8. Retrieve the document using the step back question.

9. Print the returned original question, step back question, retrieved context, and final answer.

10. Install the required packages: **pip install langchain langchain-community transformers sentencetransformers faiss-cpu step\_back\_chain.py**

## Refer to the following code: from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings, HuggingFacePipeline

from langchain\_core.prompts import PromptTemplate from langchain\_core.documents import Document from transformers.pipelines import pipeline import warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 2. Create a text generation pipeline using a small model for # demonstration purposes generator = pipeline("text2text-generation", model="google/flan-t5- base", max\_length=256) llm = HuggingFacePipeline(pipeline=generator) # 3. Create a vector store from the documents using # HuggingFace embeddings

```txt
embedding_model =
HuggingFaceEmbeddings(model_name="sentence-transformers/all-
MiniLM-L6-v2")
# 4. Create a simple dataset for demonstration purposes
docs = [
 Document(page_content="The Eiffel Tower is located in Paris,
France."),
 Document(page_content="The Great Wall of China is a historic
fortification."),
 Document(page_content="The Colosseum is an ancient
amphitheater in Rome."),
]
vectorstore = FAISS.from_documents(docs, embedding_model)
retriever = vectorstore.as_retriever(search_kwargs={"k": 2})
# 5. Step-Back question generator prompt
step_back_prompt = PromptTemplate(
 input_variables=["question"],
 template=(
 "You are a reasoning assistant. Reformulate the user’s question
into a broader, "
 "more general step-back question that captures its essence.\n\n"
 "Examples:\n"
 "Q: Who discovered penicillin?\n"
 "Step-back: What are important discoveries in the history of
medicine?\n\n"
 "Q: When was the iPhone first released?\n"
 "Step-back: What are major product launch events in technology
history?\n\n"
 "Q: {question}\n"
 "Step-back:"
 ),
)
```

step\_back\_chain = step\_back\_prompt | llm # 6. Create a QAprompt qa\_prompt = PromptTemplate(input\_variables=["context", "question"], template=(

"Use the following context to answer the user’s question.\n\n" “Context:\n{context}\n\n” "Question: {question}\n\n" "Answer:"

),) qa\_chain = qa\_prompt | llm # --- Orchestration function --- def step\_back\_rag(question: str):

\# 7. Reformulate the original query step\_back\_question = step\_back\_chain.invoke({"question": question}).strip()

\# 8. Retrieve the document using step-back question retrieved\_docs = retriever.invoke(step\_back\_question) context = "\n".join([doc.page\_content for doc in retrieved\_docs]) # Generate final answer

final\_answer = qa\_chain.invoke({"context": context, "question": question}).strip()

## return {"original\_question": question, "step\_back\_question": step\_back\_question, "retrieved\_context": context, "final\_answer": final\_answer,

} # --- Run example ---

![](images/page_426_equation_8.jpg)

## query = "Where is the Eiffel Tower located?" result = step\_back\_rag(query) #9. Print

![](images/page_427_equation_1.jpg)

Output:

**=== Step-Back Chain Execution ===**

**Original Question: Where is the Eiffel Tower located?**

**Step-Back Reformulation: What is the location of the Eiffel Tower?**

**Retrieved Context: The Eiffel Tower is located in Paris, France. The Great Wall of China is a historic fortification.**

**Final Answer: Paris, France**

## Conclusion

In this chapter, we explored how chains bring structure, modularity, and reliability to RAG pipelines. By implementing different chain recipes, we learned how to control retrieval, enforce factual grounding, and enhance the overall quality of responses. Chains act as the building blocks that transform RAG from simple query–answer systems into more versatile applications capable of reasoning and adapting to user needs. However, while static chains provide consistency, they lack the ability to dynamically adjust retrieval strategies based on context or task requirements. This sets the stage for the next chapter, where we go beyond static orchestration and introduce agent-like behaviors that allow RAG systems to adapt retrieval and reasoning processes in real time, unlocking greater flexibility and intelligence.

## CHAPTER 11

## Agentic RAG with Dynamic Retrieval

## Introduction

The agentic RAG with dynamic retrieval chapter introduces the next evolution of retrieval-augmented generation, where static pipelines are replaced by adaptive, decision-making agents capable of reasoning about when, how, and what to retrieve. Unlike traditional RAG systems that rely on fixed retrievers and query-response flows, agentic RAG leverages autonomous agents to dynamically select retrieval strategies, filter or rerank documents, and even call external tools when needed. This approach empowers systems to handle complex, multi-step tasks, adapt to evolving user queries, and provide more accurate, contextually relevant answers. By combining retrieval with agentic reasoning, this chapter sets the stage for building intelligent, flexible, and goal-driven RAG architectures that move beyond simple knowledge lookup toward interactive problem-solving.

## Structure

## In this chapter, we will be covering the following topics: Software requirements

Self-querying agent
Task oriented tool-augmented agent
Context-aware conversational agent
Dynamic re-ranking agent
Adaptive summarization agent
Chain-of-thought retrieval agent
Hybrid retrieval agent
Time-aware retrieval agent
Streaming retrieval agent
Query expansion agent

## Objectives

By the end of this chapter, the readers will be equipped with the understanding and practical skills needed to design retrieval-augmented systems that go beyond static pipelines and adopt adaptive, chain-driven approaches, as this chapter aims to demonstrate how agents can dynamically choose retrieval strategies, reformulate queries, re-rank results, or invoke specialized tools depending on the task at hand. By mastering these techniques, readers will learn how to build RAG systems that can intelligently adjust to user intent, context, and domain-specific requirements, ultimately delivering responses that are more accurate, explainable, and useful in real-world applications.

## Software requirements

Each concept in this book will be followed by a relevant recipe, which is a working code written in Python. You will find the code comments in all the recipes, which will explain the purpose of each code line by line. The following are the software requirements to run these recipes:

**System**: System with a minimum of 16.0 GB RAM

**Operation system**: Windows

## Python: Python 3.13.3 version or higher

**LangChain**: 1.0.5 **LLM model**: Ollama’s llama3.2:3b **Program input files**: The input files used in the program are available in the Git repository of this book.

To run the program, run the Python command **pip install &lt;packages name&gt;** to install the packages mentioned in the recipes. Once packages are installed, run the Python script, **.py** file mentioned in the recipes in your development environment.

Figure 11.1 illustrates the agentic RAG:

![](images/page_431_image_0.jpg)

Figure 11.1: Agentic RAG

## Self-querying agent

The self-querying agent is a specialized retrieval approach that enables an

LLM to reformulate user questions into structured queries by extracting both the search intent and relevant metadata filters. Instead of relying solely on raw similarity search, the agent interprets the query in natural language and translates it into constraints that guide retrieval, such as filtering by date, author, topic, or document type. This allows the system to fetch only the most relevant context from a knowledge base while avoiding noise, making it especially powerful for use cases where metadata plays a critical role in refining results. In the context of RAG, the self-querying agent demonstrates how reasoning can be combined with structured filtering to produce more accurate, targeted, and context-aware answers.

**Recipe 112** This recipe demonstrates how to implement the self-querying agent:

1. Create a text generation pipeline using a small model for demonstration purposes.

2. Create a simple dataset with metadata for demonstration purposes.

3. Create a vector store from the documents using Hugging Face embeddings.

4. Self-querying agent function processes the question, retrieves documents, and generates an answer.

5. Print the results.

6. Install the required packages: **pip install langchain langchain-community transformers sentencetransformers faiss-cpu self\_querying\_agent.py**

## Refer to the following code: # self\_querying\_agent.py from langchain\_huggingface import HuggingFacePipeline from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document from transformers import pipeline

## import json import warnings

warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Create a text generation pipeline using a small model for

## # demonstration purposes generator = pipeline("text2text-generation", model="t5- small", max\_length=256) llm = HuggingFacePipeline(pipeline=generator) # 2. Create a simple dataset with metadata for demonstration purposes

## docs = [

Document(page\_content="Intermittent fasting improves insulin sen sitivity.", metadata={"topic": "health"}),

Document(page\_content="The capital of France is Paris.", metadata={"topic": "geography"}),

Document(page\_content="Python is a popular programming langua ge for AI.", metadata={"topic": "technology"}),] # 3. Create a vector store from the documents using HuggingFace # embeddings

![](images/page_433_equation_7.jpg)

## # 4. Self- #querying agent function which processes the question, # retrieves documents and generates an answer def self\_query\_agent(question: str): # Step 1: Generate query + filters (JSON string) prompt = f""" Convert the user question into JSON with fields:

\- query: the search query text - filters: metadata filters (dictionary, or {{}} if none) User question: {question} """

raw = llm.invoke(prompt) try:

parsed = json.loads(raw) except:

start, end = raw.find("{"), raw.rfind("}")

parsed = json.loads(raw[start:end+1]) if start != -1 else

{"query": question, "filters": {}} query = parsed.get("query", question) filters = parsed.get("filters", {}) retrieved\_docs = vectorstore.similarity\_search(query, k=2, filter=fil

ters or None) context = "\n\n".join([f"{d.page\_content}" for d in retrieved\_docs]) answer\_prompt = f"Answer the question using the context below.\n \nQuestion: {question}\n\nContext:\n{context}" answer = llm.invoke(answer\_prompt) return answer, retrieved\_docs, parsed

\# Demo Run if \_\_name\_\_ == "\_\_main\_\_":

\# Example query q1 = "What do we know about health and insulin sensitivity?" ans1, docs1, parsed1 = self\_query\_agent(q1) # 5. Print the results print("\nParsed Query:", parsed1) print("\nRetrieved Docs:", [d.page\_content for d in docs1]) print("\nAnswer:", ans1) Output: **Parsed Query: {'query': 'What do we know about health and** **insulin sensitivity?', 'filters': {}}**

**Retrieved Docs: ['Intermittent fasting improves insulin sensitivity.', 'The capital of France is Paris.']**

**Answer: Intermittent fasting**

## Task oriented tool-augmented agent

The task oriented tool-augmented agent extends the capabilities of a RAG system by equipping it with external tools that can be invoked when solving user queries that require actions beyond text retrieval. Instead of only searching and generating answers, the agent can dynamically decide when to call tools such as calculators, knowledge-based lookups, or APIs to complete a task more effectively. This task-oriented design allows the agent to handle both reasoning and execution, enabling it to answer numerical, factual, or operational questions with higher reliability. Within the chapter, this agent highlights how integrating tools into the retrieval-augmented workflow transforms the system from a passive retriever into an active problem solver capable of addressing diverse real-world needs.

**Recipe 113** This recipe demonstrates how to implement the task-oriented toolaugmented agent:

1. Load a small LLM locally using the Hugging Face pipeline for text generation.

2. Create a simple dataset with metadata for demonstration purposes.

3. Create a vector store from the documents using Hugging Face embeddings.

4. Task examples to demonstrate the retrieval and calculation capabilities of the agent.

5. Run the loop for each task to demonstrate the agent's capabilities of retrieval and calculation, and print the results.

6. Install the required packages: **pip install langchain langchain-community transformers sentencetransformers faiss-cpu**

**task\_oriented\_agent.py** Refer to the following code: # task\_oriented\_agent.py # A task-oriented agent that can handle both document retrieval and # simple math calculations. from langchain\_huggingface import HuggingFacePipeline from langchain\_community.vectorstores import FAISS from langchain\_huggingface import HuggingFaceEmbeddings from langchain\_core.documents import Document from transformers import pipeline import reimport warnings warnings.filterwarnings("ignore", category=FutureWarning, module="torch") # 1. Load small LLM locally using HuggingFace pipeline for text # generation generator = pipeline("text2text-generation", model="t5- small", max\_length=256) llm = HuggingFacePipeline(pipeline=generator) # 2. Create a simple dataset with metadata for demonstration # purpose docs = [

Document(page\_content="The capital of France is Paris.", metadata={"topic": "geography"}),

Document(page\_content="Python is a popular programming langua ge for AI.", metadata={"topic": "technology"}),

Document(page\_content="Intermittent fasting improves insulin sen sitivity.", metadata={"topic": "health"}),]

\# 3. Create a vector store from the documents using HuggingFace # embeddings

![](images/page_437_equation_1.jpg)

\# Tool for simple math calculations def calculator\_tool(query: str) -> str:

"""Evaluate simple math expressions.""" query = query.lower() query = query.replace("multiplied by", "\*") query = query.replace("times", "\*") query = query.replace("plus", "+") query = query.replace("minus", "-") query = query.replace("divided by", "/") query = re.sub(r”[^0-9\+\-\*\/\. ]”, “”, query) try:

return str(eval(query)) except Exception as e:

return f"Error: {e}" # Tool for document retrieval and summarization def doc\_search\_tool(query: str) -> str: """Retrieve the most relevant document and summarize it.""" # Retrieve only the top document retrieved\_docs = vectorstore.similarity\_search(query, k=1) if not retrieved\_docs: return "No relevant information found." context = retrieved\_docs[0].page\_content # Generate a clean, full-sentence answer prompt = f"Answer the question using the following context. Make your answer concise and in full sentences.\n\nQuestion: {query}\nCon text: {context}"

return llm.invoke(prompt) # Simple computing to determine if the task is a math problem # or a document retrieval def is\_math\_task(task: str) -> bool:

task\_lower = task.lower()

if re.search(r"\d", task\_lower):

return True

math\_words = ["calculate", "plus", "minus", "multiply", "times", "divided by", "add"]

return any(word in task\_lower for word in math\_words) # Task-oriented agent function def task\_oriented\_agent(task: str) -> str:

if is\_math\_task(task): return calculator\_tool(task)

else: return doc\_search\_tool(task) if \_\_name\_\_ == "\_\_main\_\_": # 4. Task examples to demonstrate retrieval and calculation # capabilities of the agent tasks = ["What is 25 multiplied by 4?", "Tell me about health and insulin sensitivity.", "What is the capital of France?"

] # 5. Run the loop for each task to demonstrate the agent's # capabilities of retrieval and calculation and print the results for task in tasks: print("\n--- Task ---") print(task) result = task\_oriented\_agent(task)

print("\nAnswer:", result)

Output:

**What is 25 multiplied by 4?**

**Answer: 100**

**--- Task --- Tell me about health and insulin sensitivity. Answer: Intermittent fasting improves insulin sensitivity. Context: Intermittent fasting improves insulin sensitivity. --- Task --- What is the capital of France? Answer: Paris**

## Context-aware conversational agent

The context-aware conversational agent focuses on maintaining continuity and coherence across multi-turn interactions in a RAG system. Unlike a simple retriever that treats each query independently, this agent leverages conversational history, user intent, and contextual cues to refine retrieval and generation. By grounding answers in both past dialogue and relevant documents, it produces responses that feel natural, consistent, and user centered. This approach is especially valuable in scenarios such as customer support, tutoring, or research assistance, where understanding context is critical to delivering accurate and meaningful answers. Within the chapter, it illustrates how RAG systems can evolve into more intelligent and humanlike conversational partners.

**Recipe 114** This recipe demonstrates how to implement a context-aware conversational agent: 1. Create a pipeline for text generation using a local model (e.g., t5- small).

2. Create a sample document store.

3. Create a vector store from documents using HuggingFace embeddings.

4. Example inputs to test the agent with context awareness and math handling.

5. Run the agent with example inputs and print responses.

6. Install the required packages: **pip install transformers angchain-community faiss-cpu torch sentence-transformers context\_aware\_conversational\_agent.py**

## Refer to the following code:

1. # context\_aware\_conversational\_agent.py

2. # A context-# aware conversational agent that uses a local LLM, a document store,

3. # and a calculator tool to answer user queries with conversatio

## n # memory.

4. from langchain\_huggingface import HuggingFacePipeline

5. from langchain\_community.vectorstores import FAISS

6. from langchain\_huggingface import HuggingFaceEmbeddings

7. from langchain\_core.documents import Document

8. from transformers import pipeline

9. import reimport warnings

10. warnings.filterwarnings("ignore", category=FutureWarning, module="torch") 11.

12. # 1. Create a pipeline for text generation using a local model

13. # (e.g., t5-small)

14. generator = pipeline("text2text-generation", model="t5- small", max\_length=256)

![](images/page_441_equation_0.jpg)

## 17. # 2. Create a sample document store

18. docs = [

19. Document(page\_content="The capital of France is Paris.", metadat a={"topic": "geography"}),

20. Document(page\_content="Python is a popular programming langu age for AI.", metadata={"topic": "technology"}),

21. Document(page\_content="Intermittent fasting improves insulin sensitivity.", metadata={"topic": "health"}),

22. ]

## 23.

24. # 3. Create vector store from documents using

25. # HuggingFace embeddings

26. embeddings = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

27. vectorstore = FAISS.from\_documents(docs, embeddings) 28.

## 29. # Calculator tool

30. def calculator\_tool(query: str) -> str:

31. query = query.lower()

32. query = query.replace("multiplied by", "\*").replace("times", "\*")

33. query = query.replace("plus", "+").replace("minus", "-")

34. query = query.replace("divided by", "/")

35. query = re.sub(r”[^0-9\+\-\*\/\. ]”, “”, query) 36. try: 37. return str(eval(query)) 38. except Exception as e: 39. return f"Error: {e}"

41. def is\_math\_task(task: str) -> bool:

42. return bool(re.search(r"\d", task)) or any(

## 43. word in task.lower() for word in ["plus", "minus", "multiply", "t

imes", "divided

by", "add"]

## 44. 45.

)

## 46. # Document search tool

47. def doc\_search\_tool(query: str) -> str:

48. retrieved\_docs = vectorstore.similarity\_search(query, k=1)

49. if not retrieved\_docs:

50. return "No relevant information found."

51. context = retrieved\_docs[0].page\_content

52. prompt = (

53. f"Answer the question concisely in full sentences using the following context if relevant.\n\n" f"Context: {context}\n" f"Question: {query}\nAnswer:"

![](images/page_442_equation_16.jpg)

## # Remove instruction echoing

59. response = re.sub(r"(Answer concisely.\*|Benutzer:)", "", response, flags=re.IGNORECASE).strip()

60. return response 61.

## 62. # Conversation history to maintain context

63. conversation\_history = [] 64.

65. # Context-#

aware conversational agent with memory and repetition avoida nce

66. def context\_aware\_agent(user\_input: str) -> str:

67. """

68. Generate a response considering conversation history and relevant documents.

69. Repetition-free.

70. """

71. retrieved\_info = doc\_search\_tool(user\_input) 72.

73. # Minimal prom pt with context only

74. prompt\_for\_llm = (

75. f"Using the following context, answer the question concisely in full sentences.\n\n"

76. f"Context: {retrieved\_info}\n"

77. f"Question: {user\_input}\nAnswer:" 78.)

79. 80. response = llm.invoke(prompt\_for\_llm)

81. # Remove repeated input or instruction echo

82. response = re.sub(rf" {re.escape(user\_input)}", "", response, flags=re.IGNORECASE).stri p()

83. response = re.sub(r" (Answer concisely.\*|User:.\*|Benutzer:)", "", response, flags=re.IGN ORECASE).strip()

## 84. 85. # Update conversation history

86. conversation\_history.append(f"User: {user\_input}")

87. conversation\_history.append(f"Assistant: {response}") 88. 89. return response

## 91. # Math-aware conversational agent

92. def agent(user\_input: str) -> str:

93. if is\_math\_task(user\_input):

94. return calculator\_tool(user\_input)

95. else:

96. return context\_aware\_agent(user\_input) 97.

98. # Example usage

## 99. if \_\_name\_\_ == "\_\_main\_\_":

100. # 3. Example inputs to test the agent with context awarenes

## s and math handling

101. inputs = [102. "Hello! Can you tell me about health and insulin

sensitivity?", 103. "What is the capital of France?", 104. "Also, what programming language is popular for AI?", 105. "Thanks! And what is 10 plus 5?" 106.]

107. 108. # 4. Run the agent with example inputs and print responses 109. for user\_input in inputs: 110. print("\n--- User ---") 111. print(user\_input) 112. answer = agent(user\_input) 113. print("\n--- Assistant ---") 114. print(answer) Output:

**--- User --- Hello! Can you tell me about health and insulin sensitivity?**

**--- Assistant --- Intermittent fasting improves insulin sensitivity. --- User --- What is the capital of France? --- Assistant --- France**

**--- User --- Also, what programming language is popular for AI? --- Assistant --- Python --- User --- Thanks! And what is 10 plus 5? --- Assistant --- 15**

## Dynamic re-ranking agent

The dynamic re-ranking agent enhances RAG systems by intelligently reordering retrieved documents based on their contextual relevance to the user’s query. Instead of relying solely on static similarity scores, this agent applies additional reasoning layers such as semantic alignment, query intent, or response quality to dynamically prioritize the most useful evidence. This ensures that the generative model receives the most contextually appropriate documents, reducing noise and improving answer accuracy. Within the chapter, it demonstrates how adaptive re-ranking can significantly improve retrieval precision, especially in complex or ambiguous queries where initial retrieval may surface mixed-quality results.

**Recipe 115** This recipe demonstrates how to implement dynamic re-ranking agent:

1. Load small LLM locally using Hugging Face pipeline for text generation.

2. Create a simple dataset with metadata for demonstration purposes.

3. Create a vector store from the documents using Hugging Face embeddings.

4. Dynamically re-rank the retrieved doc and print the response based on ranking.

5. Install the required packages: **pip install langchain langchain-community transformers torch faiss-cpu sentence-transformers dynamic\_reranking\_agent.py** Refer to the following code:

## 1. # dynamic\_reranking\_agent.py

2. from langchain\_huggingface import HuggingFacePipeline

3. from langchain\_community.vectorstores import FAISS

4. from langchain\_huggingface import HuggingFaceEmbeddings

5. from langchain\_core.documents import Document

6. from transformers.pipelines import pipelineimport re

7. import warnings

8. warnings.filterwarnings("ignore", category=FutureWarning, module="torch") 9.

10. # 1. Load small LLM locally using HuggingFace pipeline for tex

## t

11. # generation

12. generator = pipeline("text2text-generation", model="t5- small", max\_length=256)

![](images/page_446_equation_17.jpg)

15. # 2. Create a simple dataset with metadata for demonstration # purposes

```python
16. docs = [
17. Document(page_content="The capital of France is Paris.", metadat
a={"topic":
"geography"}),
18. Document(page_content="Python is a popular programming langu
age
for AI.", metadata={"topic": "technology"}),
19. Document(page_content="Regular exercise helps improve insulin
sensitivity.", metadata={"topic": "health"}),
20. ]
21.
22. # 3. Create a vector store from the documents using HuggingF
ace
23. # embeddings
24. embeddings = HuggingFaceEmbeddings(model_name="all-
MiniLM-L6-v2")
25. vectorstore = FAISS.from_documents(docs, embeddings)
26.
27. # Document search and simple scoring
28. def filtered_similarity_search(query, k=2):
29. results = vectorstore.similarity_search(query, k=k)
30. query_words = set(query.lower().split())
31. scored_docs = []
32. for doc in results:
33. score = len(set(doc.page_content.lower().split()) & query_word
s)
34. scored_docs.append((score, doc))
35. # sort descending by score
36. scored_docs.sort(reverse=True, key=lambda x: x[0])
37. return scored_docs
38.
39. # Calculator tool
```

```python
40. def calculator_tool(query: str) -> str:
41. query = query.lower()
42. query = query.replace("multiplied by", "*").replace("times", "*")
43. query = query.replace("plus", "+").replace("minus", "-")
44. query = query.replace("divided by", "/")
45. query = re.sub(r”[^0-9\+\-\*\/\.\(\) ]”, “”, query)
46. try:
47. return str(eval(query))
48. except Exception as e:
49. return f"Error: {e}"
50.
51. def is_math_task(task: str) -> bool:
52. return bool(re.search(r"\d", task)) or any(
53. word in task.lower() for word in ["plus", "minus",
"multiply", "times", "divided by", "add"]
54. )
55.
56. # Agent function
57. def agent(user_input: str) -> str:
58. if is_math_task(user_input):
59. return calculator_tool(user_input)
60.
61. # Retrieve and rank relevant documents
62. scored_docs = filtered_similarity_search(user_input, k=2)
63.
64. print("\n--- Retrieved & Ranked Documents ---")
65. for i, (score, doc) in enumerate(scored_docs, start=1):
66. print(f"{i}. Score: {score}, Content: {doc.page_content}")
67.
68. # Take only top document for context to avoid repetition
69. context = scored_docs[0][1].page_content if scored_docs else ""
```

## # Simple prompt: avoid repeating question in multiple places

72. prompt = f"Context: {context}\nAnswer the following question co ncisely:\n{user\_input}"

![](images/page_449_equation_3.jpg)

## # Remove any repeated question or instruction that T5 som etim#es # adds

77. response = re.sub(r"^.\*?Answer\s\* [:\-]?", "", response, flags=re.IGNORECASE).strip()

78. 79. return response 80.

## 81. # Example conversation

82. if \_\_name\_\_ == "\_\_main\_\_":

83. inputs = [

84. "What is the capital of France?",

85. "Which programming language is popular for AI?",

86. "What is 10 plus 5?"

87. ] 88.

90. #

89. # 4. Dynamically rerank the retrieved doc and print the response based on rankin g

91. for user\_input in inputs:

92. print("\n--- User ---")

93. print(user\_input)

94. answer = agent(user\_input)

print("\n--- Assistant ---")

print(answer)

Output: **--- User --- What is the capital of France? --- Retrieved & Ranked Documents ---**

**1. Score: 4, Content: The capital of France is Paris.**

## 2. Score: 1, Content: Python is a popular programming language for AI.

**--- Assistant --- The capital of France is Paris. --- User --- Which programming language is popular for AI? --- Retrieved & Ranked Documents ---**

## 1. Score: 5, Content: Python is a popular programming language for AI.

**2. Score: 1, Content: The capital of France is Paris. --- Assistant --- Python is a popular programming language for AI. --- User --- What is 10 plus 5? --- Assistant --- 15**

## Adaptive summarization agent

The adaptive summarization agent is designed to generate concise, contextaware summaries that adapt to the user’s query and information needs. Instead of producing a fixed-length summary, it tailors the level of detail by dynamically providing high-level overviews for broad queries and more fine-grained insights for specific questions. By leveraging retrieval results and applying flexible summarization strategies, this agent helps reduce cognitive load, avoids overwhelming users with excessive detail, and ensures that the most relevant points are highlighted. The chapter illustrates how adaptive summarization improves user experience in RAG systems by balancing completeness with clarity.

**Recipe 116** This recipe demonstrates how to write a program for the adaptive summarization agent:

1. Generate a pipeline for text generation using a local model (e.g., t5- small).

2. Create a sample document store.

3. Create a vector store from documents using Hugging Face embeddings.

4. Sample inputs to test the agent with adaptive summarization and math handling.

5. Run the agent with example inputs and print responses.

6. Install the required packages: **pip install langchain-community transformers faiss-cpu adaptive\_summarization\_agent.py** Refer to the following code:

## 1. # adaptive\_summarization\_agent.py

2. from langchain\_huggingface import HuggingFacePipeline

3. from langchain\_community.vectorstores import FAISS

4. from langchain\_huggingface import HuggingFaceEmbeddings

5. from langchain\_core.documents import Document

6. from transformers.pipelines import pipeline

7. import reimport warnings

8. warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

9. 10. # 1. Generate a pipeline for text generation using a local mode l

## 11. # (e.g., t5-small)

12. generator = pipeline("text2text-generation", model="t5- small", max\_length=256)

![](images/page_452_equation_2.jpg)

## 15. # 2. Create a sample document store

16. docs = [17. Document(page\_content="The capital of France is Paris.", metadata={"topic": "geography"}), 18. ]

## 19.

## 20. # 3. Create vector store from documents using HuggingFace e mbeddings

21. embeddings = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

22. vectorstore = FAISS.from\_documents(docs, embeddings) 23.

## 24. # Calculator tool

25. def calculator\_tool(query: str) -> str:

26. query = query.lower()

27. query = query.replace("multiplied by", "\*").replace("times", "\*")

28. query = query.replace("plus", "+").replace("minus", "-")

29. query = query.replace("divided by", "/")

30. query = re.sub(r”[^0-9\+\-\*\/\. ]”, “”, query) 31. try: 32. return str(eval(query)) 33. except Exception as e: 34. return f"Error: {e}"

35. 36. def is\_math\_task(task: str) -> bool:

37. return bool(re.search(r"\d", task)) or any(

## 38. word in task.lower() for word in ["plus", "minus", "multiply", "times", "divided by", "add"] 39. ) 40.

## 41. # Adaptive Summarization Agent

42. def summarize\_query(query: str) -> str:

43. retrieved\_docs = vectorstore.similarity\_search(query, k=3)

44. if not retrieved\_docs:

45. return "No relevant information found."

## 46. 47. # If top document seems highly relevant, return it directly

48. top\_doc = retrieved\_docs[0]

49. if len(retrieved\_docs) == 1 or query.lower() in top\_doc.page\_conte nt.lower():

50. return top\_doc.page\_content

## 51. 52. # Otherwise, summarize top documents

53. context = " ".join([doc.page\_content for doc in retrieved\_docs])

54. prompt = f"Summarize the following information in 1-2 concise English sentences:\n{context}"

55. response = generator(prompt)[0][‹generated\_text'].strip()

56. return response 57.

## 58. # Combined agent with math handling

59. def agent(user\_input: str) -> str:

60. if is\_math\_task(user\_input):

61. return calculator\_tool(user\_input)

62. else:

63. return summarize\_query(user\_input) 64.

65. # Example conversation

## 66. if \_\_name\_\_ == "\_\_main\_\_":

67. # 4. Sample inputs to test the agent with adaptive summarizati on and

68. # math handling

69. inputs = [

70. "What is the capital of France?", 71. "What is 10 plus 5?"

## 72.

] 73. # 5. Run the agent with example inputs and print responses

74. for user\_input in inputs: 75. print("\n--- User ---") 76. print(user\_input) 77. answer = agent(user\_input) 78. print("\n--- Assistant ---") 79. print(answer) Output: **--- User --- What is the capital of France? --- Assistant --- The capital of France is Paris. --- User --- What is 10 plus 5? --- Assistant --- 15**

## Chain-of-thought retrieval agent

The chain-of-thought retrieval agent enhances reasoning in RAG systems by explicitly breaking down complex queries into smaller, logical steps before retrieving information. Instead of directly generating an answer from retrieved documents, the agent reasons through intermediate steps, asking clarifying sub-questions, identifying knowledge gaps, and progressively gathering supporting evidence. This structured reasoning process improves retrieval precision, reduces hallucinations, and ensures that the final response is better grounded in the source material. In this chapter, it demonstrates how incorporating chain-of-thought reasoning into retrieval makes RAG systems more transparent, reliable, and capable of handling multi-step or intricate queries.

**Recipe 117** The recipe demonstrates how to write a program for the chain-of-thought retrieval agent:

1. Generate a pipeline for text generation using a local model (e.g., t5- small).

2. Create a sample document with metadata.

3. Create a vector store from documents using Hugging Face embeddings.

4. Based on queries, return a response based on chain-of-thoughts and print the responses.

5. Install the required packages: **pip install langchain langchain\_community transformers torch faiss-cpu cot\_rag\_agent.py** Refer to the following code:

## 1. # cot\_rag\_agent.py

2. from langchain\_huggingface import HuggingFacePipeline

3. from langchain\_community.vectorstores import FAISS

4. from langchain\_huggingface import HuggingFaceEmbeddings

5. from langchain\_core.documents import Document

6. from transformers.pipelines import pipeline

7. import warnings

8. warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

10. # 1. Generate a pipeline for text generation using a local mode l

11. # (e.g., t5-small)

12. generator = pipeline("text2text-generation", model="t5- small", max\_length=256)

![](images/page_456_equation_4.jpg)

## 15. # 2. Create a sample document

16. rag\_docs = [

17. Document(

18. page\_content="RAG combines retrieval and generation to improve answer accuracy. "

19. "It retrieves relevant documents before generating responses.",

20. metadata={"topic": "RAG basics"}

21. ),

22. Document(

23. page\_content="Dense retrieval uses embeddings to find semantically similar text chunks. "

24. "FAISS is commonly used for fast vector retrieval.",

25. metadata={"topic": "Dense Retrieval"}

26. ),

27. Document(

28. page\_content="Chain-of-Thought prompting encourages stepby-step reasoning for complex queries. "

29. "It helps the model produce more logical answers.", metadata={"topic": "CoT"}),

30.

31.

32. ]

34. # 3. Create vector store from documents using HuggingFace e mbeddings

35. embeddings = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

36. vectorstore = FAISS.from\_documents(rag\_docs, embeddings) 37.

## 38. # Chain-of-Thought Retrieval Agent

39. def cot\_rag\_agent(query: str) -> str:

40. # Retrieve top 2 relevant RAG documents

41. retrieved\_docs = vectorstore.similarity\_search(query, k=2)

42. if not retrieved\_docs:

43. return "No relevant information found."

## 44. 45. # Chain-of-Thought reasoning prompt

46. context\_text = " ".join([doc.page\_content for doc in retrieved\_doc s])

47. prompt = (

48. f"Think step by step and answer the question using the context from the RAG documents.\n\n" f”Context: {context\_text}\n” f"Question: {query}\nAnswer:"

![](images/page_457_equation_14.jpg)

## # Generate answer

## 55. return response

![](images/page_457_equation_17.jpg)

58. queries = [

59. "What is RAG and how does it help?",

## "Explain dense retrieval in simple terms.", 61. "Why use Chain-of-Thought prompting?" 62. ] 63.

64. # 4. Based on query, return response based on

65. # Chain-Of-Thoughts and print the responses

66. for q in queries: 67. 68. print(q)

print("\n--- User ---")

69.

answer = cot\_rag\_agent(q)

70.

print("\n--- Assistant ---")

71.

print(answer)

Output:

## --- User ---

**What is RAG and how does it help?**

## --- Assistant ---

**Context: RAG combines retrieval and generation to improve answer accuracy. It retrieves relevant documents before generating responses. Dense retrieval uses embeddings to find semantically similar text chunks. FAISS is commonly used for fast vector retrieval.**

## --- User ---

**Explain dense retrieval in simple terms.**

## --- Assistant ---

**Dense retrieval uses embeddings to find semantically similar text chunks. FAISS is commonly used for fast vector retrieval. RAG combines retrieval and generation to improve answer accuracy. It retrieves relevant documents before generating responses. --- User --- Why use Chain-of-Thought prompting?**

**--- Assistant --- Chain-of-Thought prompting encourage step-by-step reasoning for complex queries. It helps the model produce more logical answers. RAG combines retrieval and generation to improve answer accuracy.**

## Hybrid retrieval agent

The hybrid retrieval agent combines the strengths of both dense and sparse retrieval methods to deliver more accurate and comprehensive results in RAG systems. Dense retrieval, powered by embeddings, captures semantic meaning, while sparse retrieval, such as BM25, excels at keyword-based matching. By blending these approaches, the agent balances recall and precision, ensuring that both contextually relevant and explicitly keywordmatching documents are retrieved. This hybrid strategy reduces the chances of missing critical information and improves robustness across diverse query types. This chapter highlights how hybrid retrieval empowers RAG systems to perform effectively in real-world scenarios where queries may vary in complexity, phrasing, or specificity.

**Recipe 118** This recipe demonstrates how to implement the hybrid retrieval agent:

1. Create a sample document store.

2. Create a vector store from documents using Hugging Face embeddings.

3. Prepare a query for the program.

4. Generate a response using hybrid retrieval, which uses both dense and sparse techniques

5. Install the required packages: **pip install langchain langchain\_community transformers sentence-transformers faiss-cpu torch hybrid\_retrieval\_agent.py** Refer to the following code:

## 1. # hybrid\_retrieval\_agent.py

2. from langchain\_huggingface import HuggingFacePipeline

3. from langchain\_community.vectorstores import FAISS

4. from langchain\_core.documents import Document

5. from sklearn.feature\_extraction.text import TfidfVectorizer

6. from sklearn.metrics.pairwise import cosine\_similarity

7. from langchain\_huggingface import HuggingFaceEmbeddingsimport warnings

8. warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## 9.

## 10. # 1. Create a sample document store

11. docs = [

12. Document(page\_content="RAG stands for Retrieval-Augmented Generation.", metadata={"topic": "RAG"}),

13. Document(page\_content="Dense embeddings capture semantic m eaning of text.", metadata={"topic": "RAG"}),

14. Document(page\_content="BM25 is a sparse retrieval method base d on keyword matching.", metadata={"topic": "RAG"}),

15. Document(page\_content="Hybrid retrieval combines dense and sparse methods for better results.", metadata={"topic": "RAG"}),

16. ]

## 17.

## 18. # 2. Create vector store from documents using HuggingFace e mbeddings

19. embeddings = HuggingFaceEmbeddings(model\_name="all-MiniLM-L6-v2")

20. vectorstore = FAISS.from\_documents(docs, embeddings) 21. 22. def dense\_retrieval(query, k=2):

![](images/page_461_equation_1.jpg)

return [doc.page\_content for doc in results]

## 25.

## 26. # Sparse retrieval (BM25 / TF-IDF)

27. tfidf\_vectorizer = TfidfVectorizer()

28. tfidf\_matrix = tfidf\_vectorizer.fit\_transform([doc.page\_content for d oc in docs])

## 29.

30. def sparse\_retrieval(query, k=2):

31. query\_vec = tfidf\_vectorizer.transform([query])

32. scores = cosine\_similarity(query\_vec, tfidf\_matrix)[0]

33. top\_indices = scores.argsort()[::-1][:k]

34. return [docs[i].page\_content for i in top\_indices] 35.

## 36. # Hybrid retrieval (dense + sparse)

37. def hybrid\_retrieval(query, k=2):

38. dense\_results = dense\_retrieval(query, k=5)

39. sparse\_results = sparse\_retrieval(query, k=5)

40. # Combine results and remove duplicates

41. combined = list(dict.fromkeys(dense\_results + sparse\_results))

42. return combined[:k] 43. 44.

45. # Agent

46. def agent(query):

47. # Simple math detection

48. if re.search(r"\d", query) or any(op in query for op in ["plus","min us","multiply","divided"]): 49. try: 50. return str(eval(query.replace("plus","+").replace("minus","- ").replace("multiply","\*").replace("divided","/")))

except:

return "Error in calculation"

53. # Otherwise do hybrid retrieval

54. results = hybrid\_retrieval(query)

55. return "Relevant info:\n" + "\n".join(results) 56.

57. # Example

58. if \_\_name\_\_ == "\_\_main\_\_":

59. # 3. Prepare a query for the program

60. queries = [61.

"What is RAG?",

62.

"Explain hybrid retrieval",

63.

"10 plus 5"

## 64. 65.

]

66. # 4. Generate a response using hybrid retrieval which uses bot h dense

67. # and sparse techniques

68. for q in queries: 69. 70. print(q)

print("\n--- User ---")

71.

print("\n--- Assistant ---")

72.

print(agent(q))

Output:

**--- User ---**

**What is RAG?**

**--- Assistant ---**

**Relevant info: RAG stands for Retrieval-Augmented Generation.**

**BM25 is a sparse retrieval method based on keyword matching. --- User --- Explain hybrid retrieval --- Assistant ---**

**Relevant info: Hybrid retrieval combines dense and sparse methods for better results. BM25 is a sparse retrieval method based on keyword matching. --- User ---**

## 10 plus 5

**--- Assistant ---**

**15**

## Time-aware retrieval agent

The time-aware retrieval agent enhances RAG systems by incorporating temporal context into the retrieval process, ensuring that responses are not only relevant but also the latest. Many queries, such as those about financial events, legal updates, or health guidelines, require awareness of when the information was published or became valid. By leveraging document metadata like timestamps and applying temporal filtering or ranking, the agent prioritizes the most up-to-date and contextually appropriate sources. This capability reduces outdated or misleading outputs and makes the system especially valuable for dynamic domains where knowledge evolves quickly. In this chapter, it demonstrates how time-awareness adds an essential layer of precision and reliability to RAG-based applications.

**Recipe 119** This recipe demonstrates how to implement the time-aware retrieval agent: 1. Install the required packages: **pip install langchain-community faiss-cpu sentence-transformers**

**time\_aware\_retrieval\_agent.py** Refer to the following code:

1. # time\_aware\_retrieval\_agent.py

2. from datetime import datetime

3. from langchain\_huggingface import HuggingFaceEmbeddingsfrom langchain\_community.vectorstores import FAISSimport warnings

4. warnings.filterwarnings("ignore", category=FutureWarning, module="torch")

## 5.

6. # 1. Setup local embeddings using HuggingFace embeddings

7. embeddings = HuggingFaceEmbeddings(model\_name="sentencetransformers/all-MiniLM-L6-v2")

## 8.

## 9. # 2. Example documents with timestamps

10. docs = [

11. {"page\_content": "RAG improves document-

## grounded responses.", "metadata": {"date": "2024-09-01"}},

12. {"page\_content": "FAISS is a library for efficient similarity

## search.", "metadata": {"date": "2025-01-10"}},

13. ] 14.

## 15. # 3. Build FAISS vector store

16. vectorstore = FAISS.from\_texts(

17. texts=[doc["page\_content"] for doc in docs],

18. embedding=embeddings,

19. metadatas=[doc["metadata"] for doc in docs] 20. )

## 21.

## 22. # Time-aware retriever (prioritize recent docs)

23. def time\_aware\_retrieve(query, top\_k=1):

24. retriever = vectorstore.as\_retriever(search\_kwargs={"k": top\_k})

![](images/page_465_equation_0.jpg)

28. results.sort(key=lambda x: x.metadata.get("date", "1900-01-01"), reverse=True)

29. return results 30.

31. # 4. Simulated queries example

32. queries = [

33. "How does RAG work?",

34. "Tell me about FAISS."

35. ]

## 36.

37. # 5. For the example queries, retrieve based on time interval a nd

38. # print the responses

39. for q in queries:

![](images/page_465_equation_12.jpg)

## 44. if results: 45. for r in results:

46. print(f"{r.page\_content} (Date: {r.metadata['date']})")

47. else:

48. print("No relevant information found.") Output: **--- User --- How does RAG work? --- Assistant ---**

**RAG improves document-grounded responses. (Date: 2024-09-01) --- User --- Tell me about FAISS.**

**--- Assistant --- FAISS is a library for efficient similarity search. (Date: 2025-01-10)**

## Streaming retrieval agent

The streaming retrieval agent focuses on handling real-time or continuously updating information streams, making it well-suited for scenarios where knowledge is dynamic and evolves rapidly, such as financial markets, live news, or sensor data. Instead of relying solely on static document collections, this agent can retrieve, process, and integrate incoming data as it arrives, ensuring that responses reflect the latest available context. By combining streaming inputs with retrieval and generation, it enables systems to stay current and responsive to fast-changing user needs. This chapter highlights how streaming-aware retrieval brings agility and immediacy to RAG applications, bridging the gap between static knowledge bases and real-time intelligence.

**Recipe 120** This recipe demonstrates how to implement the streaming retrieval agent:

1. Sample documents to showcase streaming retrieval.

2. Create a vector store from the documents using HuggingFace embeddings.

3. Load a small local model.

4. Prepare a query for streaming.

5. Create a prompt for streaming.

6. Get the output from the streaming agent and print.

7. Install the required packages: **pip install langchain langchain-community faiss-cpu sentence-**

**transformers transformers**

**streaming\_retrieval\_agent.py**

## Refer to the following code:

1. # streaming\_retrieval\_agent.py

2. from langchain\_community.vectorstores import FAISS

3. from langchain\_community.embeddings import HuggingFaceEmbed dings

4. from transformers import AutoTokenizer, AutoModelForSeq2SeqLM, pipeline

## 5.

## 6. # 1. Sample docs to showcase streaming retrieval

7. docs = [

8. "RAG improves answers by grounding them in retrieved documents.",

9. "FAISS is a library for fast similarity search in vector databases.",

10. "Python is widely used in artificial intelligence." 11. ]

## 12.

13. # 2. Create a vector store from the documents using HuggingF

## ace

14. # embeddings

15. embeddings = HuggingFaceEmbeddings(model\_name="sentence-

![](images/page_467_equation_18.jpg)

## 18. # 3. Load small local model

19. model\_id = "google/flan-t5-small"

20. tokenizer = AutoTokenizer.from\_pretrained(model\_id)

21. model = AutoModelForSeq2SeqLM.from\_pretrained(model\_id)

## 22. 23. pipe = pipeline("text2text-

generation", model=model, tokenizer=tokenizer, max\_length=128) 24.

## 25. # 4. Prepare a query for streaming

26. query = "How does RAG work?"

27. print("\n--- User ---")

28. print(query)

## 29. 30. retriever = vectorstore.as\_retriever() 31. docs = retriever.invoke(query) # new method (instead of get\_rel

evant\_documents)

32. context = " ".join([d.page\_content for d in docs]) 33.

## 34. # 5. Create a prompt for streaming

35. prompt = f"Answer concisely using context: {context}. Question: {query}"

## 36.

## 37. # 6. Get the output from streaming agent and print

38. print("\n--- Assistant (streaming) ---")

39. output = pipe(prompt, max\_new\_tokens=50, clean\_up\_tokenization\_ spaces=True)[0]["generated\_text"] 40.

41. # simulate streaming

42. for word in output.split():

![](images/page_468_equation_17.jpg)

## Output:

**--- User ---**

**How does RAG work?**

**--- Assistant (streaming) ---**

**improves answers by grounding them in retrieved documents**

## Query expansion agent

The query expansion agent enhances retrieval effectiveness by reformulating or enriching user queries with additional context, synonyms, or related concepts. Instead of relying on the exact wording of the original query, this agent broadens the search space to capture more relevant documents and reduce the risk of missing important information due to vocabulary mismatches. For example, a query about a heart attack may be expanded to include terms like myocardial infarction or cardiac arrest. In the chapter, this agent demonstrates how query expansion improves recall, balances precision, and ensures that RAG systems can interpret user intent more effectively across diverse domains.

**Recipe 121** This recipe demonstrates how to implement the query expansion agent:

1. Create a simple dataset with an ID for demonstration purposes.

2. Create queries to demonstrate query expansion.

3. For each query, perform query expansion and use a dense retriever to get the response.

4. Print the query and received responses

5. Install the required packages: **pip install sentence-transformers faiss-cpu nltk torch query\_expansion\_agent.py** Refer to the following code:

## 1. # query\_expansion\_agent.py

2. import nltk

3. from nltk.corpus import wordnet as wn

4. from sentence\_transformers import SentenceTransformer

5. import faiss

6. import numpy as np

## 8. # ---------------- Setup ----------------

9. nltk.download("wordnet", quiet=True)

10. nltk.download("omw-1.4", quiet=True) 11.

12. EMBED\_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

13. TOP\_K = 2 # results per expanded query 14.

## 15. # 1. Create a simple dataset with id for demonstration purpose s

16. DOCS = [

17. {"id": "doc1", "text": "Alice wrote about intermittent fasting and health."},

18. {"id": "doc2", "text": "The 2008 financial crisis impacted global markets."},

19. {"id": "doc3", "text": "The French Revolution began in 1789."},

20. {"id": "doc4", "text": "Research shows fasting improves insulin sensitivity."},

21. {"id": "doc5", "text": "Global financial markets collapsed in 2008."},

22. ]

## 23.

## 24. # ---------------- Query Expansion ----------------

25. def expand\_query(query: str, max\_synonyms: int = 2):

26. tokens = query.lower().split()

27. expansions = set([query]) # include original 28.

29. for word in tokens:

30. for syn in wn.synsets(word):

31. for lemma in syn.lemmas()[:max\_synonyms]:

new\_q = query.replace(word, lemma.name().replace("\_", "

")) 33. expansions.add(new\_q) 34. return list(expansions) 35. 36.

37. # ---------------- Dense Index ----------------

38. class DenseRetriever:

39. def \_\_init\_\_(self, docs): 40. self.docs = docs

41. self.model = SentenceTransformer(EMBED\_MODEL)

42. self.embeddings = np.array(self.model.encode([d["text"] for d i n docs], convert\_to\_numpy=True))

43. self.index = faiss.IndexFlatL2(self.embeddings.shape[1])

44. self.index.add(self.embeddings) 45.

46. def search(self, query: str, k: int = TOP\_K):

47. q\_vec = self.model.encode([query], convert\_to\_numpy=True)

48. D, I = self.index.search(q\_vec, k) 49. results = [] 50. for idx, dist in zip(I[0], D[0]): 51. results.append({"id": self.docs[idx] ["id"], "text": self.docs[idx]["text"], "score": float(dist)}) 52. return results 53. 54.

55. # ---------------- Query Expansion Agent ----------------

56. class QueryExpansionAgent:

57. def \_\_init\_\_(self, docs):

58. self.retriever = DenseRetriever(docs) 59.

def run(self, query: str):

expanded = expand\_query(query)

62. print(f"Original Query: {query}")

63. print(f"Expanded Queries: {expanded}\n") 64. 65. seen = {} 66. for q in expanded:

67.

hits = self.retriever.search(q, k=TOP\_K)

68. for h in hits: 69. if h["id"] not in seen or h["score"] < seen[h["id"]]["score"]: 70. seen[h["id"]] = h

71. # sort by similarity score

72. results = sorted(seen.values(), key=lambda x: x["score"]) 73. return results

74.

## 75. # ---------------- Example ----------------

76. if \_\_name\_\_ == "\_\_main\_\_":

77. agent = QueryExpansionAgent(DOCS) 78.

## 79. # 2. Create queries to demonstrate query expansion

80. queries = [81. "Tell me about health", 82. "Financial events after 2005", 83. "History before 1900"]

## 84. 85.

86. # 3. For each query, perform query expansion and use dense r etriever

87. # get the response.

88. # 4. Print the query and received responses

89. for q in queries:

results = agent.run(q)

print(f"Results for '{q}':")

92.

for r in results[:3]:

93. print(f"{r['text']} (id={r[‹id']}, score={r['score']:.4f})") 94. print("-" \* 60)

## Output:

**Original Query: Tell me about health**

**Expanded Queries: ['Tell me almost health', 'Tell me about wellness', 'Tell me approximately health', 'Tell me around health', 'Tell me about health', 'Tell Pine Tree State about health', 'Tell Maine about health', 'Tell me astir health'] Results for 'Tell me about health':**

**Alice wrote about intermittent fasting and health. (id=doc1, score=1.2788)**

**Research shows fasting improves insulin sensitivity. (id=doc4, score=1.5752)**

**------------------------------------------------------------ Original Query: Financial events after 2005 Expanded Queries: ['Financial events after 2005', 'Financial events later 2005', 'Financial case after 2005', 'Financial events subsequently 2005', 'Financial event after 2005', 'Financial consequence after 2005', 'Financial effect after 2005'] Results for 'Financial events after 2005':**

**The 2008 financial crisis impacted global markets. (id=doc2, score=1.0439)**

**Global financial markets collapsed in 2008. (id=doc5, score=1.1847) ------------------------------------------------------------ Original Query: History before 1900**

**Expanded Queries: ['History ahead 1900', 'History earlier 1900', 'History before 1900', 'History in front 1900'] Results for 'History before 1900':**

**The French Revolution began in 1789. (id=doc3, score=1.3599) The 2008 financial crisis impacted global markets. (id=doc2, score=1.7255) ------------------------------------------------------------**

## Conclusion

To conclude, this chapter highlighted how retrieval systems can evolve from static pipelines into adaptive, decision-making agents capable of reasoning about context, task requirements, and temporal or semantic nuances. By leveraging dynamic retrieval strategies, these agents do not just fetch information but intelligently determine what, when, and how to retrieve knowledge to best support the user’s intent. This agentic layer enables greater flexibility, improved accuracy, and richer interactions compared to traditional RAG methods.

**Join our Discord space** Join our Discord workspace for latest updates, offers, tech happenings around the world, new releases, and sessions with the authors: [**https://discord.bpbonline.com**](https://discord.bpbonline.com/)

![](images/page_474_image_5.jpg)

A

## Index

Adaptive Chunk 200 Adaptive Chunk, demonstrating 200-202 Adaptive Summarization Agent 369 Adaptive Summarization Agent, demonstrating 369 Agentic RAG 352 Agentic RAG, strategies

Adaptive Summarization 369 Chain-of-Thought Retrieval 372 Context-Aware Conversational 360 Dynamic Re-ranking 365 Hybrid Retrieval 375 Query Expansion 384 Self-Querying 353 Streaming Retrieval 381 Task Oriented Tool-Augmented 356

Time-Aware Retrieval 379 ANN Index, demonstrating 171-173 Approximate Nearest Neighbor (ANN) Index 171 Async Indexing 157 Async Indexing, benefits 157 Async Indexing, demonstrating 158-160 Auto-Summarized Chunks 153 Auto-Summarized Chunks, demonstrating 153-156 Auto-Summarized Chunks, process

Embedding 153

Generating 153

B

Batch Embedding 115 Batch Embedding, benefits

Efficiency 143 Fault Tolerance 144 Parallelization 144 Scalability 143 Batch Embedding, demonstrating 115 Batch Retrieval 304 Batch Retrieval, demonstrating 305

BM25 Keyword Search 284 BM25 Keyword Search, demonstrating 284 Bulk Loading 58 Bulk Loading, recipes

LangChain Document 58

Token Count 61

C

Cache Frequent Queries 177 Cache Frequent Queries, demonstrating 177-179 Chain-of-Thought 253 Chain-of-Thought, demonstrating 253-256 Chain-of-Thought Guided Response 217 Chain-of-Thought Guided Response, demonstrating 217-220 Chain-of-Thought Retrieval Agent 372 Chain-of-Thought Retrieval Agent, demonstrating 372 Chains 316 Chains, techniques

Cited Answer 325 Conversational RAG 319 Hybrid 338 Knowledge Retrieval Question 317 Metadata Filtered Self-Query 342 Re-rank 344 Source Aware 335 Step Back 347 Stuff Documents 328 Summarization 322 Tool-Augmented RAG 332 ChromaDB 146 ChromaDB, demonstrating 147, 149 ChromaDB, features 146, 147 Chunking Strategy 300 Chunking Strategy, demonstrating 301 Chunk Size Optimization 173 Chunk Size Optimization, demonstrating 174-176 Cited Answer Chain 325 Cited Answer Chain, demonstrating 325, 326 Cited Response 222, 268 Cited Response, demonstrating 222, 268 Confidence-Aware 264 Confidence-Aware, demonstrating 264, 265 Confidence Scored Response 232 Confidence Scored Response, demonstrating 232-234 Context-Aware Conversational Agent 360 Context-Aware Conversational Agent, demonstrating 360 Context-Enriched Response 240

Context-Enriched Response, demonstrating 241, 242 Context-Grounded 249 Context-Grounded, demonstrating 250 Conversational RAG Chain 319 Conversational RAG Chain, demonstrating 320 Convert Text 103 Convert Text, demonstrating 103, 104 Critical Verification 229 Critical Verification, demonstrating 229-231 Custom Document Loader 65 Custom Document Loader, implementing 65, 66 Customer Separator Splitting 93 Customer Separator Splitting, recipes

Custom Separator 96 DOCX Paragraph-Wise 98 JSON File Content 95 Speaker Conersation 97 Specific Keywords 94 Customizing Function 112 Customizing Function, demonstrating 112, 113

D

Dense Retrieval 281 Dense Retrieval, demonstrating 281, 282 Dimensionality Reduction 193 Dimensionality Reduction, demonstrating 193-195 Direct Answer Response 211 Direct Answer Response, demonstrating 211-213 Distributed Index 186 Distributed Index, demonstrating 186, 188 Document Loader, components

Document 38

Loader Interface 38

Metadata 38 Document Loader, configuring 39 Document Loader, formats 38 Document Loader, recipes CSV File 42 Excel File 44 HTML File 45 JSON Documents 48 Markdown 40 WebBaseLoader 50 Document Loader, sources CSV/Excel 40 HTML/Web Pages 40 JSON 40

Markdown Files 40 PDF Documents 40 Plain Text 40 Word Documents 40 Document Splitting, categories

Customer Separator 93 HTML Tag-Based 89 Markdown-Based 82 Metadata-Based 84 N-Gram Text Splitter 71 Page-Based 92 Regex-Based 79 Table-Based 91 Time-Based 86 Topic-Based 75 Document Splitting, concepts 70, 71 Dynamic Re-ranking Agent 365 Dynamic Re-ranking Agent, demonstrating 365

Efficient Retrieval 170 Efficient Retrieval, techniques

Adaptive Chunk 200

E

Approximate Nearest Neighbor (ANN) Index 171 Cache Frequent Queries 177 Chunk Size Optimization 173 Dimensionality Reduction 193 Distributed Index 186 Evaluate/Tune Parameters 189 Partitioning 197

Re-Rank/Cross-Encoders 181

Storage Separation 204 Embedding Chunk Graphs 128, 129 Embedding Chunk Graphs, demonstrating 129-131 Embedding Models 110 Embedding Models, demonstrating 110 Embeddings 14 Embeddings, recipes

FAISS Index 16

LangChain 14 Embed Only Summaries 123 Embed Only Summaries, demonstrating 123, 124 Evaluate/Tune Parameters 189 Evaluate/Tune Parameters, demonstrating 189, 191 Evidence Highlighting 275 Evidence Highlighting, demonstrating 275, 276

F

FAISS 107 FAISS, demonstrating 108 FAISS Vector Store 135 FAISS Vector Store, demonstrating 136, 137 FAISS Vector Store, steps Document Preparation 135 Embedding Generation 135 Indexing 135

G

Generation 33 Generation, demonstrating 33-36

H

Hierarchical Retrieval 297 Hierarchical Retrieval, demonstrating 298 HTML Tag-Based Splitting 89 HTML Tag-Based Splitting, demonstrating 89 Hybrid Chain 338 Hybrid Chain, demonstrating 339 Hybrid Expansion Retrieval 290 Hybrid Expansion Retrieval, demonstrating 290, 291 Hybrid Response 225 Hybrid Response, demonstrating 225-228 Hybrid Retrieval Agent 375 Hybrid Retrieval Agent, demonstrating 376 Hybrid Search 141 Hybrid Search, demonstrating 141-143 Hybrid Search Retrieval 286 Hybrid Search Retrieval, demonstrating 286, 287

K

Knowledge Retrieval Question 317 Knowledge Retrieval Question, demonstrating 318

L

Load Document 3 Load Document, ensuring 3, 4

M

Markdown-Based Splitting 82

Markdown-Based Splitting, demonstrating 82 Metadata-Aware Retrieval 307 Metadata-Aware Retrieval, demonstrating 308 Metadata-Based Splitting 84 Metadata-Based Splitting, demonstrating 84 Metadata Extraction 51 Metadata Extraction, implementing 51, 52 Metadata Filtered Self-Query Chain 342 Metadata Filtered Self-Query Chain, demonstrating 342 Metadata Filtering 120 Metadata Filtering, demonstrating 121 Multi-Prompt Ensemble 260 Multi-Prompt Ensemble, demonstrating 261 Multi-Vector Retrieval 163 Multi-Vector Retrieval, demonstrating 164-166 Multi-Vector Retrieval, strategy

Dense 164

Sparse 164

N

N-Gram Text Splitter 71 N-Gram Text Splitter, configuring 72 N-Gram Text Splitter, demonstrating 72, 73 Noise-Resistant Embedding 126 Noise-Resistant Embedding, demonstrating 126, 127

P

Page-Based Splitting 92 Page-Based Splitting, implementing 92 Partitioning 197 Partitioning, demonstrating 197-199 Persistent Vector Store 138 Persistent Vector Store, demonstrating 138-140 Persistent Vector Store, steps

Loading 138

Querying 138 Progressive Disclosure Response 243 Progressive Disclosure Response, demonstrating 243 Prompt Engineering 248 Prompt Engineering, strategies

Chain-of-Thought 253 Cited Response 268 Confidence-Aware 264 Context-Grounded 249 Evidence Highlighting 275 Multi-Prompt Ensemble 260

Query Decomposition Response 235 Query Decomposition Response, demonstrating 235 Query Expansion Agent 384 Query Expansion Agent, demonstrating 384 Query Reformulation 257 Query Reformulation, demonstrating 257

RAG, components Embeddings 14 Generation 33 Load Document 3 Retrieval 22 Split Document 6 Store 18 RAG, requirements 2 Regex-Based Splitting 79 Regex-Based Splitting, advantages 79 Regex-Based Splitting, demonstrating 79, 80 Regex-Based Splitting, process 79 Re-rank Chain 344 Re-rank Chain, demonstrating 344, 345 Re-Rank/Cross-Encoders 181 Re-Rank/Cross-Encoders, demonstrating 181-184 Response Generation 210 Response Generation, strategies Chain-of-Thought Guided 217 Cited 222 Confidence Scored 232 Context-Enriched 240 Critical Verification 229 Direct Answer 211 Hybrid 225 Progressive Disclosure 243 Query Decomposition 235 Structured 213 Retrieval 22 Retrieval, configuring 280 Retrieval, section FAISS 24 LangChain Hugging Face 22

## Q

## R

Relevant Text Chunks 26 Retrieval, technologies

Batch 304 BM25 Keyword Search 284 Chunking Strategy 300 Dense 281 Hierarchical 297 Hybrid Expansion 290 Hybrid Search 286 Metadata-Aware 307 Semantic Filtering 295 Time-Aware 311

S

Self-Querying Agent 353 Self-Querying Agent, demonstrating 354 Semantic Filtering Retrieval 295 Semantic Filtering Retrieval, demonstrating 295 Semantic Retrieval 134 Semantic Retrieval, techniques

Async Indexing 157

Auto-Summarized Chunks 153

Batch Embedding 143

ChromaDB 146

FAISS Vector Store 135

Hybrid Search 141

Multi-Vector Retrieval 163

Persistent Vector Store 138

Vector Store 149 Vector Store Retrieval Performance 161 Source Aware Chain 335 Source Aware Chain, demonstrating 335 Split Document 6 Split Document, techniques LangChains 10 LLM Context 9 NLTK Tokenizer 12 Split Documents 7 Step Back Chain 347 Step Back Chain, demonstrating 347 Storage Separation 204 Storage Separation, demonstrating 204-207 Store Persistently 117 Store Persistently, demonstrating 118, 119 Streaming Retrieval Agent 381 Streaming Retrieval Agent, demonstrating 382

Structured Output, demonstrating 270, 271 Structured Response 213 Structured Response, demonstrating 214 Stuff Documents Chain 328 Stuff Documents Chain, demonstrating 328, 329 Summarization Chain 322 Summarization Chain, demonstrating 322, 323 Summarization Prompt 273 Summarization Prompt, demonstrating 273

T

Table-Based Splitting 91 Table-Based Splitting, demonstrating 91 Task Oriented Tool-Augmented Agent 356 Task Oriented Tool-Augmented Agent, demonstrating 356, 357 Text Documents 105 Text Documents, demonstrating 105 Text Normalization 53 Text Normalization, recipes

LangChain Community 56

Text Documents 53, 55 Time-Aware Retrieval 311 Time-Aware Retrieval Agent 379 Time-Aware Retrieval Agent, demonstrating 379 Time-Aware Retrieval, demonstrating 311 Time-Based Splitting 86 Time-Based Splitting, demonstrating 86, 87 Tool-Augmented RAG Chain 332 Tool-Augmented RAG Chain, demonstrating 332 Topic-Based Splitting 75 Topic-Based Splitting, demonstrating 76 Topic-Based Splitting, guidelines 75 Topic-Based Splitting, scenarios 75

Vector Retrieval 102 Vector Retrieval, strategies

Batch Embedding 115 Convert Text 103 Customizing Function 112 Embedding Chunk Graphs 128 Embedding Models 110 Embed Only Summaries 123

V

FAISS 107

Metadata Filtering 120

Noise-Resistant Embedding 126

Store Persistently 117

Text Documents 105

Vector Store 18, 149

Vector Store, advantages 149, 150

Vector Store, demonstrating 150-152

Vector Store, recipes

Face Embeddings 18

FAISS Vector 20-22

Vector Store Retrieval Performance 161

Vector Store Retrieval Performance, demonstrating 161-163