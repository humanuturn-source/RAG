from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_ollama import OllamaEmbeddings, OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
import os

# 1. Ask the user for the document name at runtime
pdf_file_path = input("Enter the name of the document: ").strip()

# Check if the file actually exists before proceeding
if not os.path.exists(pdf_file_path):
    print(f"Error: The file '{pdf_file_path}' could not be found. Please check the spelling and try again.")
    exit(1)

# Load your local data dynamically using the interactive input
try:
    loader = PyPDFLoader(pdf_file_path)
    docs = loader.load()
except Exception as e:
    print(f"Error loading PDF file '{pdf_file_path}': {e}")
    exit(1)

# 2. Split text into manageable chunks
text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=100)
chunks = text_splitter.split_documents(docs)

# 3. Initialize local Ollama Embeddings and store chunks in ChromaDB
embeddings = OllamaEmbeddings(model="nomic-embed-text")
vector_store = Chroma.from_documents(chunks, embeddings)

# 4. Set up the local Ollama LLM
llm = OllamaLLM(model="llama3")

# 5. Create a system prompt that forces the AI to use the context
system_prompt = (
    "You are an assistant for question-answering tasks. "
    "Use the following pieces of retrieved context to answer the question. "
    "If you don't know the answer, say that you don't know.\n\n"
    "Context:\n{context}"
)
prompt = ChatPromptTemplate.from_messages([
    ("system", system_prompt),
    ("human", "{input}"),
])

# 6. Build the RAG chain using LCEL (LangChain Expression Language)
retriever = vector_store.as_retriever(search_kwargs={"k": 3}) # Retrieves top 3 chunks

# Helper function to combine retrieved document contents into one string
def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# The pipe (|) operator chains components together sequentially
rag_chain = (
    {
        "context": retriever | format_docs, 
        "input": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

# 7. Ask a dynamic question interactively
query = input("Enter your question: ").strip()

# Make sure the user didn't just hit enter without typing a question
if not query:
    print("Error: Question cannot be empty.")
    exit(1)

print("\nProcessing your question with local RAG...")
response = rag_chain.invoke(query)

print("\nAnswer:\n", response)