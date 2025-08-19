from typing import Optional, List
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.documents import Document
from pydantic import BaseModel
from langgraph.graph import StateGraph, END
from vectorize import create_vector_store
from dotenv import load_dotenv

load_dotenv()

# First, ensure the vector store is created and populated.
vector_store = create_vector_store()

# Define the prompt template for the LLM.
prompt = ChatPromptTemplate.from_template("""
You are a helpful assistant. Use the provided context to answer the question.
If you don't know the answer, say "I don't know" and do not make up information.

Question:
{question}

Context:
{context}
""")

# Initialize the LLM.
llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash")


# Define the state of our graph. This is what's passed between nodes.
class State(BaseModel):
    question: str
    context: Optional[List[Document]] = None
    answer: Optional[str] = None


# Define the retrieval step (a node in the graph).
def retrieve(state: State):
    """Retrieves relevant documents from the vector store."""
    if vector_store is None:
        raise ValueError("Vector store has not been initialized.")

    print(f"Retrieving documents for question: '{state.question}'")
    retrieved_docs = vector_store.similarity_search(state.question)
    return {"context": retrieved_docs}


# Define the generation step (another node in the graph).
def generate(state: State):
    """Generates an answer using the LLM and the retrieved context."""
    print("Generating answer using the LLM...")
    docs_content = "\n\n".join(doc.page_content for doc in state.context)
    messages = prompt.invoke({"question": state.question, "context": docs_content})
    response = llm.invoke(messages)
    return {"answer": response.content}


# Build the LangGraph.
graph_builder = StateGraph(State)
graph_builder.add_node("retrieve", retrieve)
graph_builder.add_node("generate", generate)
graph_builder.add_edge("retrieve", "generate")
graph_builder.add_edge("generate", END)
graph_builder.set_entry_point("retrieve")
graph = graph_builder.compile()

# Invoke the application with a specific question.
question_to_ask = "What is deserialization?"
print(f"User Question: {question_to_ask}")
result = graph.invoke({"question": question_to_ask})

# Print the full context and the final answer.
print(f"\n--- Retrieved Context ---")
for i, doc in enumerate(result['context']):
    print(f"Document {i + 1}: {doc.page_content[:200]}...")
print("\n" + "=" * 50 + "\n")
print(f"--- Final Answer ---")
print(result['answer'])
print("\n" + "=" * 50 + "\n")