# Architecture and Tools

## Tools Used

- **LlamaIndex** - Document parsing, chunking, vector search, and RAG pipeline
- **OpenRouter** - API gateway for accessing OpenAI LLM and embeddings
- **LangFuse** - Tracing and monitoring LLM calls and metrics

## Architecture

RAG system flow:
1. Load PDF documents → Chunk into 1024-token pieces
2. Convert chunks to embeddings → Store in vector database
3. User query → Embed query → Find similar chunks (top 2, similarity > 0.15)
4. Pass context to LLM → Generate response
5. Log everything to LangFuse

## Configuration

- **Embedding Model**: `text-embedding-3-small` (OpenAI)
- **LLM Model**: `gpt-4o-mini` (OpenAI via OpenRouter)
- **Chunk Size**: 1024 tokens, 150 overlap
- **Retrieval**: Top 2 chunks, similarity cutoff 0.15
- **Memory**: 2000-token conversation buffer
- **Storage**: Persistent vector index in `storage/` directory
