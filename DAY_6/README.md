Day 6 – LangGraph Workflow and Conditional Routing
📌 Project Overview
In Day 6 of the AI Agents Workshop, I built a workflow-based AI assistant for Sweet Crumbs Home Bakery using LangGraph.

The main goal was to create an intelligent router that understands customer messages and sends them to the correct processing path.

The workflow classifies customer messages into three categories:

Order – Handles cake and cupcake order requests.
FAQ – Answers questions about prices, delivery, bakery timings, and policies.
Other – Handles greetings and general messages.
🎯 Learning Objectives
Understand the difference between workflows and AI agents.
Learn planning techniques such as ReAct and Plan-and-Execute.
Understand LangGraph state management.
Create workflow nodes.
Connect nodes using edges.
Implement conditional routing.
Visualize a LangGraph workflow.
Stream workflow execution results.
🛠️ Technologies Used
Python
Google Colab
Groq API
LangChain
LangGraph
Pydantic
IPython
⚙️ Workflow Architecture
The workflow follows this structure:

             Customer Message
                    |
                    v
             Intent Classifier
                    |
          ---------------------
          |         |         |
          v         v         v
        ORDER      FAQ       OTHER
          |         |         |
          v         v         v
      Order Agent FAQ Agent Greeting
          |         |         |
          ---------------------
                    |
                    v
                 Response
🧠 Main Components
1. Intent Classifier
The classifier understands the customer's message and identifies its intent.

It classifies messages into:

order
faq
other
2. FAQ Agent
The FAQ agent answers customer questions using the bakery's available tools and knowledge base.

Example questions:

Do you deliver cakes?
What is the price of chocolate cake?
What are your bakery timings?
3. Order Agent
The order agent helps customers begin placing an order.

It collects information such as:

Customer name
Cake or cupcake item
Quantity
Pickup date
Eggless preference
The agent can prepare an order for confirmation using the existing Day 5 order tools.

4. Other Node
This node handles greetings and messages that do not belong to the order or FAQ categories.

Example:

Customer: Good morning!

Assistant: Hello from Sweet Crumbs! I can help with cakes, prices, orders and bakery policies.

5. Conditional Routing
LangGraph uses conditional edges to send each customer message to the correct node based on its detected intent.

6. Workflow Visualization
The workflow graph was visualized using LangGraph's graph visualization functionality.

7. Streaming
The workflow uses streaming to display the execution results node by node.

🧪 Testing
I tested the workflow using three customer messages.

Test	Customer Message	Expected Intent	Result
1	Do you deliver cakes?	FAQ	Passed
2	I want to order 2 cupcakes.	Order	Passed
3	Good morning!	Other	Passed
Sample Output
Test 1 – FAQ

Customer: Do you deliver cakes?

Assistant: Yes, we deliver within 5 km of the bakery.
Delivery costs Rs 50, free for orders over Rs 1,000.
Test 2 – Order

Customer: I want to order 2 cupcakes.

Assistant: Sure! Could you please share your name,
the pickup date, and whether you'd like the cupcakes egg-free?
Test 3 – Other

Customer: Good morning!

Assistant: Hello from Sweet Crumbs! I can help with
cakes, prices, orders and bakery policies.
📂 Project Structure
AI-Agents-Workshop/
│
├── Day-1/
├── Day-2/
├── Day-3/
├── Day-4/
├── Day-5/
│
└── Day-6/
    ├── task.py
    └── README.md
Note: The code was developed and tested in Google Colab. Export the notebook as a Python file if you want to include task.py.

🚀 How to Run
Open the Day 6 notebook in Google Colab.
Install the required libraries.
Add your Groq API key using Colab Secrets.
Run the Day 5 setup cells to initialize the bakery tools and knowledge base.
Run the Day 6 workflow code.
Execute the three test messages.
Check the workflow execution and responses.
📚 Key Learnings
Through this task, I learned:

How workflows differ from standalone AI agents.
How to classify user messages using an LLM.
How to manage state in LangGraph.
How to create nodes and connect them.
How conditional edges control workflow execution.
How to combine multiple agents into one workflow.
How to visualize and stream graph execution.
⚠️ Notes
This Day 6 workflow reuses the tools and knowledge base created in Day 5.
The graph is a workflow prototype and does not add a persistent graph checkpointer.
Order staging and confirmation depend on the existing Day 5 order-handling logic.
✅ Conclusion
Successfully completed Day 6 by building an AI-powered bakery workflow using LangGraph.

The workflow can classify customer messages, route them to specialized agents, and generate suitable responses.

Status: Day 6 Completed Successfully!
