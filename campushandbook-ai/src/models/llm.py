from llama_index.llms.openai import OpenAI
from llama_index.core import Settings
from llama_index.core.callbacks import CallbackManager
from utils.langfuse_setup import get_langfuse_callback_handler
from config.settings import (
    LLM_MODEL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
    API_BASE,
    API_KEY,
)


# LlamaIndex LLM via OpenRouter
llm = OpenAI(
    model=LLM_MODEL,
    temperature=LLM_TEMPERATURE,
    max_tokens=LLM_MAX_TOKENS,
    api_base=API_BASE,
    api_key=API_KEY,
)

# Set Llama Index to use the OpenAI LLM
Settings.llm = llm

# set the langfuse callback handler to the llama index callback manager
Settings.callback_manager = CallbackManager([get_langfuse_callback_handler()])


def get_llm():
    """Get the configured LLM instance."""
    return llm
