import os
from dotenv import load_dotenv

load_dotenv()

# Chunking settings
# Adjust based on the LangFuse metrics
CHUNK_SIZE = 1024
CHUNK_OVERLAP = 150
CHUNK_SEPARATOR = " "

# Query engine settings
# Adjust based on the LangFuse metrics
SIMILARITY_TOP_K = 2
SIMILARITY_CUTOFF = 0.15
RESPONSE_MODE = "compact"

# LLM settings
LLM_MODEL = "gpt-5o-mini"
LLM_TEMPERATURE = 0
LLM_MAX_TOKENS = 3000

# Embedding model settings
EMBEDDING_MODEL = "text-embedding-3-small"

# API settings
API_BASE = "https://openrouter.ai/api/v1"
API_KEY = os.getenv("OPENROUTER_API_KEY")

# Paths
DATA_DIR = "data"
PERSIST_DIR = "storage"

# LangFuse settings
LANGFUSE_PUBLIC_KEY = os.getenv("LANGFUSE_PUBLIC_KEY")
LANGFUSE_SECRET_KEY = os.getenv("LANGFUSE_SECRET_KEY")
LANGFUSE_HOST = "https://us.cloud.langfuse.com"
