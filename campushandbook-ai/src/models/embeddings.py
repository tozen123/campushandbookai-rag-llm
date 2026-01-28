from llama_index.embeddings.openai import OpenAIEmbedding
from llama_index.core import Settings
from config.settings import EMBEDDING_MODEL, API_KEY, API_BASE


# Configure the Llama Index to use the OpenAI Embedding model
embed_model = OpenAIEmbedding(
    model=EMBEDDING_MODEL,
    api_key=API_KEY,
    api_base=API_BASE,
)

# Set Llama Index to use the OpenAI Embedding model
Settings.embed_model = embed_model


def get_embed_model():
    """Get the configured embedding model instance."""
    return embed_model
