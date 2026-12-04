# Sweet Crumbs Home Bakery — Agentic AI Order Workflow

A simple LangGraph-powered order-taking assistant for **Sweet Crumbs Home Bakery**.

## What it does

1. A customer sends a bakery order in English or Telugu.
2. The LLM extracts the customer's name, items, quantities, eggless preferences, and pickup date/time.
3. The application calculates the total using the menu prices in `tools.py`.
4. LangGraph pauses and asks the owner to approve or reject the order.
5. Only approved orders are appended to `data/orders.csv`.

## Menu (INR)

| Item | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

Eggless versions are available at the same price.

Regular orders require 24 hours' advance notice. The owner reviews each order before confirmation. The current workflow records pickup orders; it does not implement delivery booking or FAQ/RAG responses.

## Project files

```text
Sweet_Crumbs_Bakery/
├── app.py
├── graph.py
├── tools.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── orders.csv
└── test.csv
```

At runtime, approved orders are saved to `data/orders.csv`.

## Setup

1. Create and activate a virtual environment.

   **Windows**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS/Linux**
   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies.

   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file by copying `.env.example`, then add your Groq API key:

   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

4. Run the application from this project folder:

   ```bash
   python app.py
   ```

5. Enter a customer order. When the owner approval prompt appears, type `yes` or `no`. Type `quit` to exit.

## Example customer message

```text
Hi, I'm Ravi. I want 2 plum cakes, both eggless, for pickup tomorrow at 5 PM.
```

## Important notes

- The menu and prices are defined in `tools.py`; update them there when your menu changes.
- The LLM extracts the order, but the total is calculated by Python using the fixed menu dictionary.
- The owner approval step runs before the order is saved.
- The graph uses `InMemorySaver`; checkpoint state is temporary and does not survive an application restart.
- `test.csv` contains example prompts and expected keywords. It is a reference test dataset, not an automated test runner.
- Never upload your real `.env` file or API key to GitHub.
