from dotenv import load_dotenv

load_dotenv()

# Initialize models (this sets up Settings.llm and Settings.embed_model)
from models.llm import get_llm
from models.embeddings import get_embed_model

# get the langfuse callback handler
from utils.langfuse_setup import get_langfuse_callback_handler

# Initialize models to configure Settings
_ = get_llm()
_ = get_embed_model()

# Load or build the index
from indexing.index_manager import load_or_build_index

# Adding persistence to the index to avoid rebuilding the index from scratch every time
index = load_or_build_index()

# Create chat engine with memory
from query.engine import create_chat_engine

chat_engine = create_chat_engine(index)

# Interactive conversation loop
print("Campus Handbook AI")
print("Type 'exit', 'quit', or 'bye' to end the conversation")
print()
print()

# Give me the Penalties of Late Submission of Grades explain in tagalog
while True:
    # Get user input
    user_query = input("You: ").strip()

    # Check for exit commands
    if user_query.lower() in ["exit", "quit", "bye", ""]:
        break

    # Get response from chat engine
    try:
        response = chat_engine.chat(user_query)
        print(f"LLM: {response}\n")

        # Flush LangFuse events to ensure all traces are sent
        get_langfuse_callback_handler().flush()
    except Exception as e:
        print(f"\nError: {e}\n")
