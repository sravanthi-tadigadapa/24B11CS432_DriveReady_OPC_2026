# Day 4 – Sweet Crumbs Home Bakery AI Agent

## Project Overview

This project builds an AI-powered chatbot for Sweet Crumbs Home Bakery using LangChain and Groq.

Unlike a basic chatbot, this AI agent can use tools to perform tasks such as checking product prices, checking bakery opening hours, preparing customer orders, and saving confirmed orders.

The project also uses Pydantic for data validation and Google Sheets for order storage, with a local CSV fallback if Google authentication is unavailable.

## Objectives

- Understand the difference between a chatbot and an AI agent.
- Learn how AI agents use tools.
- Create custom tools using LangChain.
- Use Pydantic for structured data validation.
- Connect Google Sheets using gspread.
- Handle errors and authentication problems.
- Maintain conversation history.

## Technologies Used

- Python
- Google Colab
- Groq API
- LangChain
- Pydantic
- Google Sheets
- gspread
- CSV

## Features

### 1. AI Agent

Uses the Groq language model `openai/gpt-oss-20b` through LangChain.

### 2. Price Checking Tool

The agent can calculate product prices.

| Product | Price |
|---|---:|
| Plum Cake | ₹500 |
| Chocolate Cake | ₹650 |
| Cupcake | ₹80 |

### 3. Opening Hours Tool

The agent checks bakery opening hours for each day of the week.

### 4. Order Preparation Tool

Collects customer details:

- Customer name
- Product name
- Quantity
- Requested pickup date
- Eggless preference

### 5. Pydantic Validation

Validates order information and prevents invalid quantities or unsupported products.

### 6. Google Sheets Integration

Saves confirmed customer orders to a Google spreadsheet.

### 7. CSV Fallback

If Google Sheets authentication fails, the application can save orders in a local CSV file instead.

### 8. Order Confirmation

The customer must type `CONFIRM ORDER` after reviewing the order summary before it is saved.

### 9. Conversation Memory

Maintains recent conversation messages during the current notebook runtime.

### 10. Error Handling

Handles invalid orders, unavailable products, and Google Sheets connection errors.

## Project Structure

```text
Day-4/
│
├── task.py
└── README.md
```

The complete implementation can be executed in one Google Colab cell.

## Setup Instructions

### Step 1: Open Google Colab

Open https://colab.research.google.com/

Create a new Python notebook.

### Step 2: Configure Groq API Key

1. Open Google Colab Secrets.
2. Add a secret named `GROQ_API_KEY`.
3. Paste your Groq API key.
4. Enable Notebook access.

Never share your API key publicly.

### Step 3: Install Libraries

The notebook installs the required libraries:

```python
%pip install -q langchain langchain-groq gspread pydantic
```

### Step 4: Run the Code

Paste the complete Day 4 implementation into one Colab cell and execute it.

### Step 5: Start the Chatbot

Run:

```python
start_chat()
```

## Sample Interactions

**Example 1 – Check Price**

Customer:
How much are 2 chocolate cakes?

Assistant:
2 chocolate cakes = ₹1300.

**Example 2 – Check Opening Hours**

Customer:
Are you open on Sunday?

Assistant:
Sweet Crumbs is open on Sunday from 10 AM to 6 PM.

**Example 3 – Prepare an Order**

Customer:
I need 2 eggless chocolate cakes for 24 December. My name is Ravi.

Assistant:
Prepares the order and displays its details for confirmation.

**Example 4 – Confirm an Order**

Customer:
CONFIRM ORDER

Assistant:
Order saved successfully!

## Order Storage

Orders are saved in Google Sheets when authentication succeeds.

If Google Sheets authentication is unavailable, the application uses:

```text
sweet_crumbs_orders.csv
```

The CSV file is stored in the current Colab runtime and may not persist after the runtime is deleted.

## Learning Outcomes

After completing Day 4, I learned:

- How AI agents work with external tools.
- How to create custom tools using LangChain.
- How to use Pydantic models.
- How to validate customer order details.
- How to integrate Google Sheets with Python.
- How to maintain conversation history.
- How to handle errors and authentication failures.
- How to implement a customer confirmation workflow.

## Important Notes

- Orders require at least 24 hours' notice.
- The requested pickup date is stored as text; this implementation does not independently validate the 24-hour rule.
- Orders are saved only after customer confirmation.
- Google Sheets requires successful Google account authentication.
- CSV fallback uses temporary Colab storage.
- Never upload API keys or private credentials to GitHub.

## Conclusion

Day 4 demonstrates how to build a practical AI agent that does more than generate text. It can use tools, validate information, prepare customer orders, and save confirmed data.

**Project:** Sweet Crumbs Home Bakery AI Agent  
**Workshop:** AI Agents – Level 2, Day 4  
**Developer:** Your Name
