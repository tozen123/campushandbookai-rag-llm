from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from config.settings import (
    DATA_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    CHUNK_SEPARATOR,
)


def load_documents():
    # load the data
    documents = SimpleDirectoryReader(DATA_DIR).load_data()
    return documents


def create_node_parser():
    # Parse the documents into chunks
    node_parser = SentenceSplitter(
        chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP, separator=CHUNK_SEPARATOR
    )
    return node_parser


def build_index():
    # load the data
    documents = load_documents()

    # Parse the documents into chunks
    node_parser = create_node_parser()

    # Create the index using LlamaIndex
    index = VectorStoreIndex.from_documents(documents, node_parser=node_parser)

    return index
