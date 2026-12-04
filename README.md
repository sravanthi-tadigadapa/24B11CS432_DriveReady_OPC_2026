# Drive Ready – AI Agents | One Person Company (OPC) Initiative

**Student Name:** Sravanthi Tadigadapa  
**Roll Number:** 24B11CS432  
**GitHub Username:** sravanthi-tadigadapa  
**Repository Name:** `24B11CS432_DriveReady_OPC_2026`  
**Institution:** Aditya University  
**Program:** Drive Ready – AI Agents / OPC Initiative  
**Year:** 2026

---

## About This Repository

This repository contains the daily practical tasks completed as part of the **Drive Ready – AI Agents / One Person Company (OPC) Initiative** at Aditya University.

The program focuses on learning and implementing AI agents using Python, LangChain, LangGraph, Groq API, tools, structured outputs, memory, Retrieval-Augmented Generation (RAG), and multi-agent architectures.

Each day's task is maintained in a separate folder containing Python source code and a `README.md` file explaining the concepts, implementation, and execution steps.

The practical implementations use **Sweet Crumbs Home Bakery** as a common business use case to understand how AI agents can automate customer support, order management, business operations, and marketing activities.

## Repository Structure

```text
24B11CS432_DriveReady_OPC_2026/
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
│   ├── tests.csv
│   └── README.md
│
├── Day-4/
│   ├── task.py
│   └── README.md
│
├── Day-5/
│   ├── task.py
│   └── README.md
│
├── Day-6/
│   ├── task.py
│   └── README.md
│
├── Day-7/
│   ├── app.py
│   ├── agents.py
│   ├── tools.py
│   └── README.md
│
├── Day-8/
│   ├── app.py
│   ├── agents.py
│   ├── team.py
│   ├── tools.py
│   └── README.md
│
└── README.md
```

*Note: The structure above represents the intended organization. Individual day folders may contain additional files such as datasets, test cases, configuration files, or generated outputs.*

---

## Daily Tasks and Implementations

### Day 1 – Sweet Crumbs Home Bakery Assistant

Built a basic AI-powered customer support assistant for Sweet Crumbs Home Bakery using Python, LangChain, and Groq.

**Concepts Covered:**
- Introduction to Artificial Intelligence and Large Language Models (LLMs)
- Introduction to AI Agents
- LangChain integration with Groq API
- System prompt engineering
- Interactive chatbot development
- API key management using environment variables
- Basic LLM interaction and response generation

**Outcome:** Developed a basic conversational AI assistant that responds to customer queries about the bakery.

### Day 2 – Sweet Crumbs Home Bakery Chatbot

Extended the basic bakery assistant by incorporating Python programming concepts and additional chatbot capabilities.

**Concepts Covered:**
- Chat messages and message roles
- System prompts and prompt engineering
- Few-shot prompting
- JSON-based structured responses
- Conversation history and manual memory
- Python dictionaries and JSON handling
- Functions and type hints
- Python decorators
- Exception handling using `try-except`
- Bakery menu and price calculation

**Outcome:** Developed an interactive bakery chatbot with menu-related responses, price calculations, conversation history, and structured order information.

### Day 3 – Building Your First AI Agent

Explored how AI agents work and developed a more structured conversational assistant using LangChain.

**Concepts Covered:**
- Understanding what an AI agent is
- Introduction to LangChain
- ChatPromptTemplate
- MessagesPlaceholder
- Chat history management
- LLM and output parser integration
- Prompt chaining using LCEL
- Introduction to agent creation using `create_agent`
- Testing and evaluating chatbot responses
- Prompt improvement and experimentation

**Implementation:**
- Built a Sweet Crumbs conversational assistant.
- Integrated Groq with LangChain.
- Used structured prompt templates and output parsers.
- Maintained conversation history.
- Created test cases in `tests.csv`.
- Evaluated chatbot responses using PASS/FAIL testing.
- Experimented with prompt variations and model temperature.

**Outcome:** Developed a structured AI assistant and learned how to test and improve its responses.

### Day 4 – Tools, Structured Output and Google Sheets

Explored how AI agents interact with external functions and business systems using tools and structured data.

**Concepts Covered:**
- Understanding tools in AI agents
- Creating custom Python tools
- Tool calling and function execution
- Pydantic models
- Structured output generation
- Data validation
- Type-safe information extraction
- Google Sheets integration concepts

**Implementation Focus:**
- Developed tools for bakery-related operations.
- Explored structured extraction of customer and order information.
- Used Pydantic for validating structured data.
- Explored connecting agent workflows with Google Sheets.

**Outcome:** Learned how to extend AI agents beyond simple text generation by connecting them with Python functions and structured business data.

### Day 5 – Memory and Retrieval-Augmented Generation (RAG)

Explored how AI assistants can retain useful information and retrieve relevant knowledge from external data sources.

**Concepts Covered:**
- Short-term conversation memory
- Long-term memory concepts
- Embeddings
- Vector databases
- Document loading and processing
- Semantic search
- Similarity-based retrieval
- Retrieval-Augmented Generation (RAG)
- Context-aware response generation

**Implementation Focus:**
- Explored memory-based conversational interactions.
- Worked with business knowledge and FAQ information.
- Learned how document retrieval can provide relevant context to an LLM.
- Explored vector database-based knowledge retrieval for bakery-related questions.

**Outcome:** Understood how memory and RAG help AI assistants provide more context-aware and knowledge-grounded responses.

### Day 6 – Workflows, Planning and LangGraph

Learned how to build structured AI workflows using LangGraph instead of relying only on a single conversational chain.

**Concepts Covered:**
- Introduction to LangGraph
- StateGraph
- TypedDict for workflow state
- Nodes and edges
- START and END
- Conditional routing
- Intent classification
- Workflow planning
- State management
- Workflow visualization

**Implementation Focus:**
- Created a workflow for Sweet Crumbs Home Bakery.
- Classified customer requests using Python and Pydantic.
- Designed separate FAQ and Order processing agents.
- Implemented nodes and conditional edges.
- Routed customer requests based on their intent.
- Tested interactions in English and Telugu-English.

**Outcome:** Built a structured workflow that routes customer requests to the appropriate processing path.

### Day 7 – VS Code, Hand-offs and Owner Approval

Explored how AI agents can coordinate business tasks and hand over important decisions to a human owner.

**Concepts Covered:**
- AI agent development using VS Code
- Agent hand-offs
- Multi-step business workflows
- Human-in-the-loop architecture
- Owner approval mechanisms
- Workflow interruption and resumption
- Order validation and processing
- Business operation automation

**Implementation Focus:**
- Developed a bakery order-processing workflow.
- Collected customer details and order information.
- Extracted structured order data.
- Calculated order totals using menu prices.
- Introduced owner approval before order confirmation.
- Used workflow interruption and resumption to handle approval decisions.
- Saved approved orders and generated invoices.

**Outcome:** Learned how to combine AI automation with human approval to maintain control over important business operations.

### Day 8 – AI Workforce with a Supervisor

Developed a multi-agent architecture in which multiple specialized AI agents work together under a supervisor to handle different business responsibilities.

**Concepts Covered:**
- Multi-agent AI systems
- Supervisor agent architecture
- Agent specialization
- Task delegation and routing
- Sales and Customer Support agents
- Marketing agents
- Owner approval workflows
- Operations automation
- LangGraph state management
- Agent coordination and hand-offs
- Logging and error handling

**Implementation:**

Built a multi-agent workflow for Sweet Crumbs Home Bakery with the following components:

**1. Supervisor Agent**
- Receives incoming requests.
- Determines which specialized agent should handle the request.
- Routes customer requests to Sales and Support.
- Routes owner marketing requests to the Marketing agent.

**2. Sales and Customer Support Agent**
- Answers bakery-related questions.
- Provides menu and price information.
- Uses tools for price calculation and FAQ retrieval.
- Collects customer names, items, quantities, and pickup details.
- Extracts structured order information.

**3. Marketing Agent**
- Generates social media captions and promotional content.
- Creates marketing drafts for owner review.
- Avoids inventing unverified business offers or policies.

**4. Owner Approval**
- Pauses order processing until the owner makes a decision.
- Allows the owner to approve or reject an order.
- Ensures orders are not confirmed without approval.

**5. Operations Agent**
- Saves approved orders into a CSV file.
- Generates an order invoice.
- Provides order confirmation after successful approval.

**Workflow:**

```text
Customer / Owner
       |
       v
Supervisor Agent
       |
       |----------------------|
       |                      |
       v                      v
Sales & Support Agent    Marketing Agent
       |
       v
Order Extraction
       |
       v
Owner Approval
       |
       |----------------|
       |                |
     Approve          Reject
       |                |
       v                v
Operations Agent     Decline
       |
       v
Save Order + Invoice
```

**Outcome:** Developed a multi-agent AI workforce where specialized agents collaborate to automate customer support, marketing, order processing, and business operations.

---

## Technologies Used

- Python
- LangChain
- LangGraph
- Groq API
- OpenAI-compatible APIs
- Large Language Models (LLMs)
- Pydantic
- ChromaDB
- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Google Sheets integration concepts
- CSV Data Storage
- VS Code
- Git and GitHub

---

## Learning Objectives

- Understand the fundamentals of AI agents and LLMs.
- Learn prompt engineering and few-shot prompting.
- Integrate LLMs into Python applications.
- Build conversational AI assistants.
- Implement memory and context-aware interactions.
- Understand tools and structured output generation.
- Explore embeddings, vector databases, and RAG.
- Design conditional workflows using LangGraph.
- Implement human-in-the-loop approval mechanisms.
- Build multi-agent systems with supervisor-based coordination.
- Automate practical business operations using AI agents.
- Improve Python programming, testing, debugging, and documentation skills.

---

## Progress Tracker

| Day | Task | Status |
|---|---|---|
| Day 1 | Sweet Crumbs Home Bakery Assistant | Completed |
| Day 2 | Advanced Bakery Chatbot | Completed |
| Day 3 | Building Your First AI Agent | Completed |
| Day 4 | Tools, Structured Output and Google Sheets | Completed |
| Day 5 | Memory and RAG | Completed |
| Day 6 | Workflows, Planning and LangGraph | Completed |
| Day 7 | VS Code, Hand-offs and Owner Approval | Completed |
| Day 8 | AI Workforce with a Supervisor | Completed |

---

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/sravanthi-tadigadapa/24B11CS432_DriveReady_OPC_2026.git
```

### 2. Navigate to the Repository

```bash
cd 24B11CS432_DriveReady_OPC_2026
```

### 3. Install Dependencies

Install the dependencies specified in the respective day's `requirements.txt` file or README.

Example:

```bash
pip install langchain langchain-groq langgraph pydantic python-dotenv typing-extensions
```

Additional dependencies may be required depending on the day's implementation.

### 4. Configure API Keys

Create a `.env` file in the appropriate project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

Never upload API keys, passwords, or other sensitive credentials to GitHub.

### 5. Run a Daily Task

For Day 1:

```bash
cd Day-1
python task.py
```

For Day 2:

```bash
cd ../Day-2
python task.py
```

For Day 3:

```bash
cd ../Day-3
python task.py
```

For Days 4–6, navigate to the corresponding folder and run the Python entry-point file specified in that day's README.

For Day 7:

```bash
cd ../Day-7
python app.py
```

For Day 8:

```bash
cd ../Day-8
python app.py
```

---

## About the Business Use Case – Sweet Crumbs Home Bakery

Sweet Crumbs Home Bakery is used as the common business scenario throughout the practical implementations.

The project demonstrates how AI agents can support bakery operations through:

- Customer query handling
- Menu and price information
- Order collection and processing
- Eggless product options
- FAQ-based responses
- Marketing content generation
- Human approval for orders
- Invoice generation
- Business workflow automation

### Bakery Menu

| Menu Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

Eggless versions are available at the same listed prices.

---

## Future Scope

- Integrate a Telegram customer support bot.
- Develop a web-based bakery ordering platform.
- Add persistent conversation memory.
- Improve the bakery knowledge base using RAG.
- Integrate Google Sheets for order management.
- Add order status tracking.
- Implement automated notifications.
- Expand the multi-agent architecture with additional business roles.

---

## Author

**Sravanthi Tadigadapa**  
**Roll Number:** 24B11CS432  
**GitHub:** [sravanthi-tadigadapa](https://github.com/sravanthi-tadigadapa)  
**Institution:** Aditya University

---

**Learn. Build. Implement. Grow.** 🚀
