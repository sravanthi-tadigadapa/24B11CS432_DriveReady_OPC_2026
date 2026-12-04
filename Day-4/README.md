# 🍰 Sweet Crumbs Home Bakery – Day 5
## AI Agent with Memory, ChromaDB & RAG

### 📌 Project Overview

Day 5 focuses on building a smarter AI-powered bakery assistant using different types of memory and Retrieval-Augmented Generation (RAG).

The assistant can remember conversations, retrieve bakery information from a knowledge base, answer customer questions, check prices, and prepare orders.

The project uses **LangChain, LangGraph, Groq and ChromaDB**.

---

### 🎯 Day 5 Objectives

- Understand the three types of memory in AI agents.
- Implement conversation memory using LangGraph.
- Understand embeddings and vector databases.
- Store bakery information in ChromaDB.
- Learn text chunking.
- Implement Retrieval-Augmented Generation (RAG).
- Connect knowledge retrieval with an AI agent.
- Test memory and knowledge retrieval.

---

### 🚀 Features

**1. Conversation Memory**
- Remembers previous messages.
- Uses `InMemorySaver` for conversation checkpoints.
- Uses unique `thread_id` values to separate conversations.

**2. Knowledge Base**
- Stores bakery FAQs and business information.
- Organizes information into smaller text chunks.
- Uses ChromaDB for storing and retrieving knowledge.

**3. RAG (Retrieval-Augmented Generation)**

The assistant follows three main steps:

1. Retrieve: Finds relevant information from the bakery knowledge base.
2. Augment: Provides the retrieved information as context.
3. Generate: Uses the AI model to generate an answer.

**4. Bakery Tools**
- `get_price()` – Checks product prices.
- `is_open()` – Checks bakery opening hours.
- `log_order()` – Prepares customer orders.
- `search_faq()` – Retrieves answers from the FAQ knowledge base.

**5. Order Confirmation**
- Prepares customer order details.
- Waits for customer confirmation.
- Saves confirmed orders to Google Sheets or a local CSV file.

**6. Automated Testing**
- Tests FAQ retrieval.
- Tests product prices.
- Tests bakery opening hours.
- Tests text chunking.
- Tests order validation.

---

### 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Google Colab | Development environment |
| Groq API | AI model connection |
| LangChain | AI agent development |
| LangGraph | Conversation memory |
| ChromaDB | Vector database |
| Pydantic | Data validation |
| Google Sheets | Order storage (optional) |
| CSV | Local order storage fallback |

---

### 🧠 Three Types of Memory

| Memory Type | Purpose |
|---|---|
| Conversation Memory | Remembers the current conversation |
| Customer Memory | Stores useful customer information |
| Knowledge Memory | Stores bakery FAQs and business facts |

---

### 📂 Project Structure

```text
Sweet-Crumbs-Home-Bakery/
│
├── Day-1/
│   ├── task.py
│   └── README.md
│
├── Day-2/
│   ├── task.py
│   └── README.md
│
├── Day-3/
│   ├── task.py
│   └── README.md
│
├── Day-4/
│   ├── task.py
│   └── README.md
│
└── Day-5/
    ├── task.py
    └── README.md
```

---

### ⚙️ Installation

Install the required libraries:

```bash
pip install langchain langchain-groq langgraph chromadb gspread pydantic
```

### 🔑 API Configuration

Add your Groq API key to Google Colab Secrets using the name:

```text
GROQ_API_KEY
```

Enable notebook access for the secret.

Never upload your API key to GitHub.

---

### 🧪 Example Questions

```text
What is the price of chocolate cake?

Do you provide eggless cakes?

Do you deliver cakes?

What payment methods do you accept?

What are your bakery opening hours?

Can I order two cupcakes?
```

### 📊 Expected Learning Outcomes

After completing Day 5, I learned how to:

- Build AI agents with conversation memory.
- Store and retrieve information using ChromaDB.
- Understand embeddings and vector databases.
- Implement text chunking.
- Build a basic RAG pipeline.
- Connect knowledge retrieval with an AI agent.
- Manage separate customer conversations.
- Test an AI-powered customer support assistant.

---

### ⚠️ Important Notes

- `InMemorySaver` stores conversation memory temporarily.
- The default in-memory ChromaDB collection may not persist after a runtime restart.
- Google Sheets integration is optional; CSV is used as a fallback.
- Customer orders should only be saved after explicit confirmation.
- Bakery information should come from the configured knowledge base.

---

### 👩‍💻 Project Status

**Day 5 – AI Agent with Memory and RAG**

This project demonstrates how an AI agent can combine tools, memory, and a knowledge base to provide more useful and context-aware customer support.

**Built using Python, LangChain, LangGraph, Groq and ChromaDB.**
