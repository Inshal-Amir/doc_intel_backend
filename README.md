Here is the updated and complete content for the `README.md` file. This single block includes the System Architecture, Project Structure, **Setup & Installation**, How to Run, and API documentation all in one place.

You can copy this entire block and save it as `README.md` in your project folder.

```markdown
# 🧠 Mini AI Document Intelligence Agent

A robust, modular backend system designed to ingest documents (PDFs, Images), process them using AI agents, and allow users to ask questions via a chat interface. This project demonstrates a **multi-agent workflow**, **RAG (Retrieval-Augmented Generation)**, and **clean architecture**.

---

## 🏗 System Architecture

The system follows an **Agentic Design Pattern** where distinct responsibilities are separated into specialized agents orchestrated by a central controller.

### **The Agents**
1.  **👀 Ingestion Agent (`ingestion.py`)**:
    * **Role**: The "Eyes" of the system.
    * **Function**: Detects file types, performs OCR on images (using Tesseract), and parses text from PDFs.
2.  **🧠 Indexing Agent (`indexing.py`)**:
    * **Role**: The "Memory" of the system.
    * **Function**: Splits raw text into semantic chunks, generates vector embeddings using OpenAI, and stores them in a local FAISS vector database.
3.  **🗣️ QA Agent (`qa.py`)**:
    * **Role**: The "Brain" of the system.
    * **Function**: Performs semantic search to retrieve relevant context and uses an LLM (GPT-4o-mini) to synthesize an answer.

### **The Stack**
* **Backend**: FastAPI (Async REST API)
* **AI Framework**: LangChain (LCEL Syntax)
* **LLM**: OpenAI GPT-4o-mini
* **Vector Store**: FAISS (Facebook AI Similarity Search)
* **Frontend**: Streamlit (Chat Interface)
* **OCR**: Tesseract & PyTesseract

---

## 📂 Project Structure

```text
doc_intel_backend/
├── app/
│   ├── api/routes.py           # REST API Endpoints
│   ├── agents/                 # AI Logic
│   │   ├── ingestion.py        # File Parsing & OCR
│   │   ├── indexing.py         # Embeddings & Vector Store
│   │   └── qa.py               # RAG & Answer Generation
│   ├── core/config.py          # Configuration settings
│   └── services/orchestrator.py# Logic Controller
├── storage/                    # Local storage for uploaded files
├── vector_store/               # Local storage for FAISS index
├── frontend/
│   └── ui.py                   # Streamlit Chat Interface
├── main.py                     # Backend Entrypoint
├── requirements.txt            # Python Dependencies
└── .env                        # API Keys (Not committed)

```

---

## 🚀 Setup & Installation

Follow these steps to set up the project locally.

### **1. Prerequisites**

* **Python 3.10+** installed.
* **Tesseract OCR** (Required for processing images).
* *Mac*: `brew install tesseract`
* *Windows*: [Download Installer](https://www.google.com/search?q=https://github.com/UB-Mannheim/tesseract/wiki) (Add to PATH during installation)
* *Linux*: `sudo apt install tesseract-ocr`



### **2. Clone & Environment**

```bash
# Clone the repository (if applicable)
# git clone <repo-url>
# cd doc_intel_backend

# Create a virtual environment
python -m venv venv

# Activate the environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

```

### **3. Install Dependencies**

```bash
pip install -r requirements.txt
pip install -U langchain langchain-community  # Ensure latest versions

```

### **4. Configuration**

Create a `.env` file in the root directory and add your OpenAI API Key:

```ini
OPENAI_API_KEY=sk-proj-your-actual-api-key-here
STORAGE_DIR=storage
VECTOR_STORE_DIR=vector_store

```

---

## 🏃‍♂️ How to Run

You need to run the **Backend** and the **Frontend** in two separate terminal windows.

### **Terminal 1: Backend (FastAPI)**

Start the API server. It will run on `http://localhost:8000`.

```bash
python main.py

```

### **Terminal 2: Frontend (Streamlit)**

Start the user interface. It will open in your browser automatically.

```bash
streamlit run frontend/ui.py

```

---

## 📖 Usage Guide

1. **Open the Web UI**: Go to the URL provided by Streamlit (usually `http://localhost:8501`).
2. **Upload a Document**:
* Open the Sidebar (left panel).
* Click "Browse files" and select a PDF or Image (JPG/PNG).
* Click **"Process Document"**.
* *Wait for the "Indexed!" success message.*


3. **Ask a Question**:
* Use the chat input at the bottom of the screen.
* Example: *"What are the admission requirements?"* or *"Summarize this document."*
* The agent will reply with an answer and cite the source file.



---

## 🔌 API Endpoints

If you want to use the API directly (via Postman or Curl):

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/upload/` | Uploads a file, extracts text, and indexes it. |
| `POST` | `/query/` | Accepts a question and returns an AI-generated answer. |

---

## 🛠 Technical Details & Trade-offs

### **Why this architecture?**

* **Separation of Concerns**: The API doesn't know about Tesseract; the QA agent doesn't know about file parsing. This makes the code testable and easy to upgrade.
* **LCEL (LangChain Expression Language)**: We use the modern pipe `|` syntax for chains, which allows for easier streaming and debugging compared to legacy chains.

### **Trade-offs & Future Improvements**

1. **Synchronous Processing**: Currently, the upload endpoint waits for the embedding to finish. For large files, this should be moved to a background task (Celery/Redis) to avoid timeouts.
2. **Vector Store**: We use FAISS (local). In a production environment with millions of documents, a managed solution like Pinecone or Weaviate would be preferred for scalability and persistence.
3. **Context Window**: The system uses a standard retrieval chain. For very large documents requiring full summarization, a "Map-Reduce" strategy would be needed to handle token limits.

```

```