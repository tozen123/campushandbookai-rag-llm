from langfuse.llama_index import LlamaIndexCallbackHandler
from config.settings import LANGFUSE_PUBLIC_KEY, LANGFUSE_SECRET_KEY, LANGFUSE_HOST


def get_langfuse_callback_handler():
    langfuse_callback_handler = LlamaIndexCallbackHandler(
        public_key=LANGFUSE_PUBLIC_KEY,
        secret_key=LANGFUSE_SECRET_KEY,
        host=LANGFUSE_HOST,
    )
    return langfuse_callback_handler
