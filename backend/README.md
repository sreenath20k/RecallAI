# RecallAI

RecallAI is an AI-powered memory assistant that helps users retrieve information from past conversations using natural language questions.

Instead of searching with exact keywords, users can ask questions such as:

* When did I receive an internship offer?
* What was the budget for the Pondicherry trip?
* When did the RecallAI project start?

RecallAI uses semantic search and Retrieval-Augmented Generation (RAG) to understand conversation history and provide relevant answers.

## Features

* WhatsApp chat export parsing
* Semantic search using sentence embeddings
* FAISS vector database for fast retrieval
* Date and time aware memory recall
* Natural language question answering
* Groq LLM integration
* Interactive command-line interface

## Architecture

Chat Export
→ Parser
→ Message Chunks
→ Embeddings
→ FAISS Index
→ Retrieval
→ Groq LLM
→ Final Answer

## Technologies Used

* Python
* Sentence Transformers
* FAISS
* Groq API
* Retrieval-Augmented Generation (RAG)

## Example Questions

* When did I get shortlisted for the interview?
* When did I receive the internship offer?
* What was the budget for the Pondicherry trip?
* When did the RecallAI project start?

## Future Improvements

* Manglish support
* Mobile application
* Multi-platform chat support
* OCR support
* Voice note processing
* Intelligent chunking
