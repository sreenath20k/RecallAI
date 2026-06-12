# RecallAI

RecallAI is an AI-powered memory retrieval system that enables semantic search over WhatsApp chat exports using Retrieval-Augmented Generation (RAG).

## Features

* WhatsApp chat parsing
* Message chunking
* Semantic embeddings
* FAISS vector search
* Retrieval-Augmented Generation (RAG)
* Natural language querying
* Groq/OpenAI LLM integration

## Tech Stack

* Python
* Sentence Transformers
* FAISS
* Groq API
* OpenAI API
* JSON

## Example Queries

* What did Rahul say about placements?
* When did we discuss the AI project?
* What were our plans for the Pondicherry trip?
* Summarize our discussions about internships.

## Project Structure

backend/

* parser.py
* embed.py
* faiss_search.py
* rag_search.py

data/

* sample_chat.txt
* sample_chat_english.txt

## Future Improvements

* Timeline-based memory search
* Multi-chat support
* Mobile application
* Conversation summarization
* Memory analytics dashboard
