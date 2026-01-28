# Campus Handbook AI - RAG Project

A Retrieval Augmented Generation (RAG) system built to study and experiment with conversational chat using vector embeddings and large language models.

## Overview

This project implements a conversational RAG chat system that processes PDF documents, creates vector embeddings, and enables natural, multi-turn conversations about document content. It maintains conversation history and context across interactions, serving as a learning project to understand RAG architecture, vector databases, and conversational LLM integration.

# Screenshots
<img width="903" height="887" alt="image" src="https://github.com/user-attachments/assets/192585d9-c06a-4230-ac90-dcb8faca62ab" />

<img width="951" height="242" alt="image" src="https://github.com/user-attachments/assets/9b08e352-2e04-4e55-a82a-d981819b12b2" />

## Features

- 📄 **PDF Document Processing** - Parse and chunk PDF documents for indexing
- 🔍 **Semantic Search** - Vector-based similarity search for relevant content retrieval
- 💬 **Conversational Chat** - Interactive chat with conversation memory and context retention
- 📊 **Observability** - LangFuse integration for tracing and monitoring
- 💾 **Persistent Storage** - Vector index persistence to avoid rebuilding
- ⚙️ **Configurable** - Adjustable chunking, retrieval, and model parameters

## Tech Stack

- **LlamaIndex** - RAG framework for document processing and vector search
- **OpenAI** - GPT-4o-mini for generation, text-embedding-3-small for embeddings
- **OpenRouter** - Unified API gateway for LLM access
- **LangFuse** - Observability and performance monitoring
- **Python** - Core implementation language

## Installation

### Prerequisites

- Python 3.11+
- OpenAI API key (via OpenRouter)
- LangFuse account (optional, for monitoring)

### Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd campushandbook-ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
Create a `.env` file in the `src/` directory:
```env
OPENROUTER_API_KEY=your_openrouter_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
```

4. Add your PDF documents to the `data/` directory

## Usage

Run the application:
```bash
cd src
python main.py
```

The application will:
1. Load or build the vector index from documents in `data/`
2. Start an interactive conversational chat session
3. Maintain conversation context and history throughout the session

Example conversation:
```
You: What are the penalties for late submission?
LLM: [Response based on retrieved document content]

You: Can you explain that in more detail?
LLM: [Follow-up response that references previous context]

You: What about the appeal process?
LLM: [Response that maintains conversation flow]
```

Type `exit`, `quit`, or `bye` to end the conversation.

## Project Structure

```
campushandbook-ai/
├── data/                  # PDF documents to index
├── docs/                  # Documentation
├── src/
│   ├── config/           # Configuration settings
│   ├── indexing/         # Document loading and indexing
│   ├── models/           # LLM and embedding models
│   ├── prompts/          # System prompts
│   ├── query/            # Query engine setup
│   ├── utils/            # Utility functions
│   └── main.py           # Entry point
├── storage/              # Persistent vector index
└── requirements.txt      # Python dependencies
```

## Configuration

Key settings can be adjusted in `src/config/settings.py`:

- **Chunking**: Size (1024), Overlap (150)
- **Retrieval**: Top-K (2), Similarity cutoff (0.15)
- **Models**: LLM (gpt-4o-mini), Embedding (text-embedding-3-small)
- **Memory**: Conversation buffer (2000 tokens)

See [docs/architecture-and-tool-used.md](docs/architecture-and-tool-used.md) for detailed architecture information.

## Future Work

### AWS Lambda Deployment

Planned improvements for serverless deployment:

- **Lambda Function Architecture**
  - Separate functions for indexing and querying
  - API Gateway integration for REST endpoints
  - Event-driven document processing

- **Storage Solutions**
  - S3 for document storage and vector index persistence
  - DynamoDB for conversation history and metadata
  - EFS for Lambda file system access (if needed)

- **Optimizations**
  - Pre-built vector index in S3 to reduce cold start times
  - Lambda layers for dependencies to minimize package size
  - Async processing for document indexing
  - Caching layer (ElastiCache) for frequent queries

- **Monitoring & Scaling**
  - CloudWatch integration for logging and metrics
  - X-Ray for distributed tracing
  - Auto-scaling based on request volume
  - Cost optimization through reserved concurrency

- **API Design**
  - RESTful API endpoints for chat and indexing
  - WebSocket support for real-time conversational chat
  - Session management for maintaining conversation state
  - Batch processing endpoints for bulk operations

## Contributing

This is a personal learning project. Contributions and suggestions are welcome!
