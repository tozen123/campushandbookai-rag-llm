from pathlib import Path
from llama_index.core.memory import ChatMemoryBuffer
from config.settings import SIMILARITY_TOP_K, SIMILARITY_CUTOFF


def load_system_prompt():
    prompt_path = Path(__file__).parent.parent / "prompts" / "system_prompt.txt"

    if prompt_path.exists():
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read().strip()


def create_chat_engine(index):
    # Load system prompt
    system_prompt = load_system_prompt()

    # Create memory buffer for conversation history
    memory = ChatMemoryBuffer.from_defaults(token_limit=2000)

    # Create chat engine with memory
    chat_engine = index.as_chat_engine(
        chat_mode="context",
        memory=memory,
        similarity_top_k=SIMILARITY_TOP_K,
        similarity_cutoff=SIMILARITY_CUTOFF,
        system_prompt=system_prompt,
    )
    return chat_engine
