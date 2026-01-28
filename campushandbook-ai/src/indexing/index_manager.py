import os
from llama_index.core import StorageContext, load_index_from_storage
from indexing.index_builder import build_index
from config.settings import PERSIST_DIR


# Adding persistence to the index to avoid rebuilding the index from scratch every time
def load_or_build_index():
    # Check if index already exists
    if os.path.exists(PERSIST_DIR):
        print("Loading existing index from storage...")
        # Load the existing index
        storage_context = StorageContext.from_defaults(persist_dir=PERSIST_DIR)
        index = load_index_from_storage(storage_context)
        print("Index loaded successfully!")
        return index
    else:
        print("Building new index from documents...")
        index = build_index()

        # Persist the index to disk
        index.storage_context.persist(persist_dir=PERSIST_DIR)
        return index
