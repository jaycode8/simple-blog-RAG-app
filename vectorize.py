from langchain_chroma import Chroma
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv
from chunking import chunk_data

load_dotenv()

vector_store = None

def create_vector_store():
    """
    Creates a Chroma vector store from the chunked data.

    This function first chunks the data, then uses the Google
    Generative AI embedding model to convert each chunk into a vector.
    Finally, it stores these vectors and their corresponding text
    in the Chroma database.
    """
    print("Creating vector store...")
    all_splits = chunk_data()

    if not all_splits:
        print("No documents to embed. Exiting.")
        return

    embeddings_model = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    vector_store = Chroma.from_documents(
        documents=all_splits,
        embedding=embeddings_model
    )
    print("Vector store created successfully.")

    # Optional: Print a few IDs to confirm the store is populated.
    # print(f"Sample document IDs: {vector_store._collection.get()['ids'][:3]}")
    return vector_store


if __name__ == '__main__':
    create_vector_store()

    # You can also run a test query here to see what is retrieved.
    if vector_store:
        test_query = "What is Task Decomposition?"
        retrieved_docs = vector_store.similarity_search(test_query)
        print(f"\nTest retrieval for query: '{test_query}'")
        for i, doc in enumerate(retrieved_docs):
            print(f"--- Retrieved Document {i + 1} ---")
            print(f"Content: {doc.page_content[:200]}...")
            print("-" * 20)