# System Requirements and Setup Guide for Local RAG Script

To run the local RAG (Retrieval-Augmented Generation) script (`local_rag_final.py`) on your local machine (macOS, Windows, or Unix), you need to set up the **Ollama application** to host your local AI models and a **Python environment** with the specific required libraries.

Below is the comprehensive breakdown of requirements followed by a step-by-step installation and execution guide.

---

## 1. Required Software, Tools, and Models

### Core Software & Tools
* **Python (v3.10 to v3.12 recommended):** The programming environment required to run the script.
* **Ollama:** A lightweight desktop application/background service that downloads, orchestrates, and runs LLMs and embedding models entirely locally on your hardware.

### Ollama Models
The script explicitly relies on two specific models that must be pre-downloaded via Ollama:
1. `nomic-embed-text`: A high-performance local embedding model used to transform your PDF document text into vector math chunks.
2. `llama3`: The foundational Large Language Model (LLM) responsible for synthesizing retrieved context and generating an intelligent answer.

### Python Libraries
* `langchain`: The foundational orchestration library.
* `langchain-core`: Contains core abstractions and the LangChain Expression Language (LCEL).
* `langchain-community`: Contains community-maintained integrations, including the vector store wrappers and PDF text loaders.
* `langchain-ollama`: The specialized interface module connecting LangChain to your running Ollama instance.
* `pypdf`: A robust PDF parsing library required by `PyPDFLoader` to read and extract text from raw PDF files.
* `chromadb`: An open-source, serverless vector database used to store embedded text chunks and perform fast similarity lookups.

---

## 2. Step-by-Step Installation Instructions

### Step 1: Install Ollama and Download the Models
Ollama manages your AI hardware acceleration automatically and exposes a local API for the Python script.

1. Go to the official website: [ollama.com](https://ollama.com) and download the appropriate installer for your Operating System (macOS, Windows, or Linux).
2. Complete the installation wizard and verify that the Ollama app is running (look for the Ollama icon in your macOS menu bar, Windows system tray, or check with `systemctl` on Linux).
3. Open your terminal (macOS/Linux) or Command Prompt/PowerShell (Windows) and run the following commands to download the models:
   ```bash
   # Download and initialize the LLM
   ollama run llama3
   
   # Download the embedding model
   ollama pull nomic-embed-text
   ```
3. Install Python libraries

# Install core LangChain components
pip install langchain langchain-core langchain-community

# Install the specialized Ollama integration module
pip install langchain-ollama

# Install the PDF parsing engine
pip install pypdf

# Install the local vector database
pip install chromadb
