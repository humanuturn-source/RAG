
# Local RAG System Setup Guide

This document provides step-by-step instructions to install and configure a completely local Retrieval-Augmented Generation (RAG) system using **Ollama** and **AnythingLLM**. This setup ensures your data remains completely private and processes entirely on your local machine.

---

## Step 1: Install Ollama (The Model Engine)

Ollama acts as the engine that runs Large Language Models (LLMs) locally on your hardware.

1. **Download and Install:** Go to the official website to download and install Ollama for your specific operating system:
   * 📥 **[Download Ollama for Windows, Mac, or Linux](https://ollama.com/download)**

2. **Download the Models:**
   Open your terminal (macOS/Linux) or Command Prompt/PowerShell (Windows) and run the following commands to download an LLM for text generation and an embedding model for vector-searching your documents:
   
   ```bash
   # Download and run the Llama 3 language model
   ollama run llama3
   
   # Download the Nomic text embedding model
   ollama pull nomic-embed-text

## Step 2: Install AnythingLLM (The Frontend & Vector Database)

AnythingLLM handles the user interface, splits your documents into readable chunks, and manages the secure vector storage.

1. **Download and Install:** Get the desktop application here:
   * 📥 **[Download AnythingLLM Desktop](https://anythingllm.com/desktop)**

2. **Configure Settings:** Open the AnythingLLM application and navigate to **Settings**, then configure the following providers:
   * **LLM Provider:** Select **Ollama** and choose `llama3` (or the specific model you downloaded).
   * **Embedding Provider:** Select **Ollama** and choose `nomic-embed-text`.
   * **Vector Database:** Keep the default built-in option (**LanceDB**).

---

## Step 3: Upload and Chat

With the engine and frontend configured, you can now index your private documents and query them.

1. **Create a Workspace:** Open AnythingLLM and create a new **Workspace** (this acts as a container for specific topics or document sets).
2. **Upload Documents:** Click the upload button, drag and drop your local PDFs or text files, and click **Move to Workspace**.
3. **Index Data:** Click **Save and Embed**. AnythingLLM will automatically parse your files and turn them into vectors via Ollama.
4. **Start Chatting:** Begin typing your prompts! The AI will now pull highly accurate answers directly from your local documents.


