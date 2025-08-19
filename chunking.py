from langchain_text_splitters import RecursiveCharacterTextSplitter
from docs_loader import load_docs


def chunk_data():
    """
    Splits the loaded documents into smaller, overlapping chunks.

    This is a critical step for RAG. We want the chunks to be small enough
    to fit within the LLM's context window, but large enough to retain
    meaningful context. The overlap helps ensure that important
    information isn't lost at the boundaries of the chunks.
    """
    docs = load_docs()

    if not docs:
        return []

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        add_start_index=True,
    )
    all_splits = text_splitter.split_documents(docs)

    print(f"Split blog post into {len(all_splits)} sub-documents (chunks).")

    return all_splits


if __name__ == '__main__':
    chunk_data()