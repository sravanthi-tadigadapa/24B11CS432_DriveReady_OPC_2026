# ================================================================
# DAY 5 - SWEET CRUMBS HOME BAKERY AI AGENT
# COMPLETE SINGLE-CELL PROJECT
#
# Topics:
# 1. Conversation memory and threads
# 2. Embeddings
# 3. ChromaDB vector database
# 4. Chunking
# 5. RAG and search_faq tool
# 6. LangChain agent with InMemorySaver
# 7. Day 4 tools and order confirmation
# 8. Testing and sign-off
# ================================================================


# ================================================================
# STEP 1: INSTALL LIBRARIES
# ================================================================

%pip install -q langchain langchain-groq langgraph chromadb gspread pydantic


# ================================================================
# STEP 2: IMPORT LIBRARIES
# ================================================================

import os
import csv

from typing import Literal
from pydantic import BaseModel, Field, ValidationError

from google.colab import userdata

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

from langgraph.checkpoint.memory import InMemorySaver

import chromadb

print("All libraries imported successfully!")


# ================================================================
# STEP 3: CONNECT GROQ API
# ================================================================

GROQ_API_KEY = userdata.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError(
        "GROQ_API_KEY not found. Add it in Google Colab Secrets."
    )

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

MODEL_NAME = "openai/gpt-oss-20b"

llm = ChatGroq(
    model=MODEL_NAME,
    temperature=0.2,
    max_retries=3
)

print("Groq API connected successfully!")
print("Model:", MODEL_NAME)


# ================================================================
# STEP 4: GOOGLE SHEETS OR CSV STORAGE
# ================================================================

# Keep False while Google authentication is failing.
# Change to True when Google Colab authentication works.

ENABLE_GOOGLE_SHEETS = False

SHEET_NAME = "Sweet Crumbs Orders"
CSV_FILE = "/content/sweet_crumbs_orders.csv"

HEADERS = [
    "name",
    "item",
    "qty",
    "date",
    "eggless",
    "total"
]

ws = None
sh = None

if ENABLE_GOOGLE_SHEETS:

    try:
        from google.colab import auth
        from google.auth import default
        import gspread

        print("Connecting Google Sheets...")

        auth.authenticate_user()

        creds, _ = default()
        gc = gspread.authorize(creds)

        try:
            sh = gc.open(SHEET_NAME)
        except gspread.exceptions.SpreadsheetNotFound:
            sh = gc.create(SHEET_NAME)

        ws = sh.sheet1

        if not ws.get_all_values():
            ws.append_row(HEADERS)

        print("Google Sheets connected!")
        print("Sheet URL:", sh.url)

    except Exception as e:
        print("Google Sheets unavailable:", str(e))
        print("Switching to CSV storage.")

if ws is None:

    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

    print("CSV storage ready:", CSV_FILE)


# ================================================================
# STEP 5: BAKERY MENU AND OPENING HOURS
# ================================================================

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

HOURS = {
    "monday": "9 AM to 8 PM",
    "tuesday": "9 AM to 8 PM",
    "wednesday": "9 AM to 8 PM",
    "thursday": "9 AM to 8 PM",
    "friday": "9 AM to 8 PM",
    "saturday": "9 AM to 8 PM",
    "sunday": "10 AM to 6 PM"
}

print("Bakery information loaded!")


# ================================================================
# STEP 6: PYDANTIC ORDER MODEL
# ================================================================

class Order(BaseModel):

    name: str = Field(min_length=1)

    item: Literal[
        "plum cake",
        "chocolate cake",
        "cupcake"
    ]

    qty: int = Field(ge=1, le=50)

    date: str = Field(min_length=1)

    eggless: bool


print("Pydantic order model created!")


# ================================================================
# STEP 7: CREATE PRICE TOOL
# ================================================================

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate the price of a bakery product."""

    item = item.lower().strip()

    if item not in MENU:
        return (
            "Product not available. Available products: "
            + ", ".join(MENU.keys())
        )

    if qty < 1 or qty > 50:
        return "Quantity must be between 1 and 50."

    total = MENU[item] * qty

    return f"{qty} {item} = Rs {total}"


# ================================================================
# STEP 8: CREATE OPENING HOURS TOOL
# ================================================================

@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a particular weekday."""

    day = day.lower().strip()

    if day not in HOURS:
        return "Please provide a valid weekday."

    return f"Open on {day.title()}: {HOURS[day]}"


# ================================================================
# STEP 9: ORDER PREPARATION TOOL
# ================================================================

# Separate pending orders for different conversation threads.

pending_orders = {}

# The active thread is set before each agent invocation.
ACTIVE_THREAD_ID = "default"


@tool
def log_order(
    name: str,
    item: str,
    qty: int,
    date: str,
    eggless: bool
) -> str:
    """Prepare an order after collecting all customer details.
    The customer must confirm before the order is saved."""

    global pending_orders, ACTIVE_THREAD_ID

    try:

        order = Order(
            name=name.strip(),
            item=item.lower().strip(),
            qty=qty,
            date=date.strip(),
            eggless=eggless
        )

        pending_orders[ACTIVE_THREAD_ID] = order

        total = MENU[order.item] * order.qty

        return (
            f"Order prepared. Name: {order.name}. "
            f"Item: {order.item}. Quantity: {order.qty}. "
            f"Date: {order.date}. "
            f"Eggless: {order.eggless}. "
            f"Total: Rs {total}. "
            "Ask the customer to type CONFIRM ORDER."
        )

    except ValidationError as e:

        return f"Order validation failed: {e}"


# ================================================================
# STEP 10: SAVE CONFIRMED ORDERS
# ================================================================

def save_order(thread_id):

    order = pending_orders.get(thread_id)

    if order is None:
        return "No pending order found."

    total = MENU[order.item] * order.qty

    row = [
        order.name,
        order.item,
        order.qty,
        order.date,
        "yes" if order.eggless else "no",
        total
    ]

    try:

        if ws is not None:

            ws.append_row(
                row,
                value_input_option="USER_ENTERED"
            )

            storage = "Google Sheets"

        else:

            with open(CSV_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(row)

            storage = "CSV file"

        del pending_orders[thread_id]

        return (
            f"Order saved successfully in {storage}! "
            f"Total amount: Rs {total}."
        )

    except Exception as e:

        return f"Unable to save the order: {e}"


# ================================================================
# STEP 11: THREE KINDS OF MEMORY
# ================================================================

print("\n========== THREE KINDS OF MEMORY ==========")

print("""
1. Conversation Memory:
   Remembers messages in the current conversation.

2. Customer Memory:
   Remembers long-term customer details across conversations.

3. Knowledge Memory:
   Stores bakery policies and FAQ documents.

Today's implementation:
Conversation Memory = InMemorySaver
Customer Memory = Explained as a future feature
Knowledge Memory = ChromaDB
""")


# ================================================================
# STEP 12: CREATE BAKERY KNOWLEDGE BASE
# ================================================================

FAQS = {

    "delivery":
    "We deliver within 5 km of the bakery. Delivery is Rs 50, free for orders above Rs 1,000.",

    "payment":
    "We accept UPI and cash. Orders above Rs 1,000 need a 50% advance by UPI.",

    "cancellation":
    "Cancellation is free up to 12 hours before pickup. After that, the advance is not refunded.",

    "photo_cake":
    "Photo cakes and custom designs need 48 hours' notice.",

    "notice":
    "Regular orders need 24 hours' notice.",

    "eggless":
    "All our cakes have eggless versions at the same price.",

    "allergens":
    "Plum cake contains nuts and dried fruit. Cupcakes and chocolate cake are nut-free.",

    "storage":
    "Keep cakes in the fridge and eat them within 3 days.",

    "message":
    "A message on the cake is free, up to 20 letters.",

    "candles":
    "Candles are free with every cake.",

    "discounts":
    "Bulk-order discounts need the owner's approval.",

    "pickup":
    "Pickup is during opening hours: Monday to Saturday 9 AM to 8 PM, Sunday 10 AM to 6 PM."
}

print("Bakery FAQ documents created:", len(FAQS))


# ================================================================
# STEP 13: CHUNKING
# ================================================================

def chunk(
    text: str,
    size: int = 300,
    overlap: int = 50
) -> list:

    """Split a long document into smaller overlapping pieces."""

    if size <= 0:
        raise ValueError("Chunk size must be positive.")

    if overlap < 0 or overlap >= size:
        raise ValueError("Overlap must be smaller than chunk size.")

    pieces = []
    start = 0

    while start < len(text):

        pieces.append(text[start:start + size])

        start += size - overlap

    return pieces


# Each FAQ is already a short, separate policy.
# Therefore, each FAQ is one natural chunk.

faq_ids = list(FAQS.keys())
faq_documents = list(FAQS.values())

print("\nChunking completed!")
print("Number of FAQ chunks:", len(faq_documents))

# Demonstrate chunking on a longer sample policy.

sample_policy = " ".join(FAQS.values())

sample_chunks = chunk(
    sample_policy,
    size=300,
    overlap=50
)

print("Long policy sample chunks:", len(sample_chunks))


# ================================================================
# STEP 14: CREATE CHROMADB VECTOR DATABASE
# ================================================================

print("\nCreating ChromaDB database...")

client = chromadb.Client()

faq = client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=faq_ids,
    documents=faq_documents
)

print("ChromaDB created successfully!")
print("Total facts stored:", faq.count())


# ================================================================
# STEP 15: TEST EMBEDDINGS AND VECTOR SEARCH
# ================================================================

print("\n========== EMBEDDING SEARCH TEST ==========")

test_question = "Can you send the cake to my home?"

search_results = faq.query(
    query_texts=[test_question],
    n_results=3
)

for index, document in enumerate(
    search_results["documents"][0],
    start=1
):

    print(f"\nResult {index}:")
    print(document)


# ================================================================
# STEP 16: CREATE search_faq TOOL
# ================================================================

@tool
def search_faq(question: str) -> str:
    """Search Sweet Crumbs policies and FAQs.

    Use this tool for questions about:
    delivery, payment, cancellation, photo cakes, order notice,
    eggless cakes, allergens, storage, candles and cake messages.

    Do not use it for prices or opening hours.
    """

    if faq.count() == 0:
        return "No bakery policies are available."

    results = faq.query(
        query_texts=[question],
        n_results=min(3, faq.count())
    )

    documents = results["documents"][0]

    if not documents:
        return "No relevant policy was found. Check with the owner."

    return "\n".join(
        f"- {document}" for document in documents
    )


print("\nRAG search_faq tool created successfully!")


# ================================================================
# STEP 17: CREATE SYSTEM PROMPT
# ================================================================

SYSTEM = """
ROLE:
You are a friendly AI assistant for Sweet Crumbs Home Bakery.

MENU:
Plum cake: Rs 500.
Chocolate cake: Rs 650.
Cupcake: Rs 80.

IMPORTANT POLICIES:
All cakes have eggless versions.
Orders require at least 24 hours' notice.
Never promise delivery times or locations.

TOOL RULES:

1. Use get_price for prices and totals.
2. Use is_open for opening hours.
3. Use search_faq for bakery policies and FAQs.
4. Answer policy questions only using the information
   returned by search_faq.
5. If the answer is not available in the retrieved facts,
   say "I'll check with the owner."
6. Never invent bakery policies.
7. Use log_order only after collecting the customer's
   name, item, quantity and requested pickup date.
8. Show the order summary and ask for confirmation.
9. Never claim that an order is saved before confirmation.
10. Never invent customer details.

MEMORY:
Remember earlier messages in the same conversation.
Never mix information between different customers.

FORMAT:
Keep answers friendly and under 60 words.
Reply in English or Telugu according to the customer.
"""


# ================================================================
# STEP 18: CREATE AGENT WITH CONVERSATION MEMORY
# ================================================================

print("\nCreating agent with conversation memory...")

memory = InMemorySaver()

agent = create_agent(
    model=llm,

    tools=[
        get_price,
        is_open,
        log_order,
        search_faq
    ],

    system_prompt=SYSTEM,

    checkpointer=memory
)

print("AI agent created successfully!")
print("Conversation checkpointer connected!")


# ================================================================
# STEP 19: CREATE CHAT FUNCTION WITH THREAD_ID
# ================================================================

def chat(thread_id: str, text: str) -> str:

    global ACTIVE_THREAD_ID

    thread_id = str(thread_id).strip()
    text = text.strip()

    if not thread_id:
        return "Please provide a valid thread ID."

    if not text:
        return "Please enter a message."

    # Handle order confirmation separately.
    if thread_id in pending_orders:

        if text.upper() == "CONFIRM ORDER":

            return save_order(thread_id)

        # A different message cancels the pending order.
        del pending_orders[thread_id]

    # Set active thread so log_order stages the order
    # under the correct conversation.

    ACTIVE_THREAD_ID = thread_id

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": text
                    }
                ]
            },
            config=config
        )

        answer = result["messages"][-1].content

        if isinstance(answer, list):
            return str(answer)

        return str(answer)

    except Exception as e:

        print("Agent error:", str(e))

        return "Sorry, I'm a little busy. Please try again."


# ================================================================
# STEP 20: TEST SEPARATE CONVERSATION THREADS
# ================================================================

print("\n========== THREAD MEMORY TEST ==========")

print("\nRAVI:")
print(
    chat(
        "ravi",
        "Hi, my name is Ravi. I want 2 plum cakes."
    )
)

print("\nSRAVANI:")
print(
    chat(
        "sravani",
        "Hello! My name is Sravani. Do you make cupcakes?"
    )
)

print("\nRAVI FOLLOW-UP:")
print(
    chat(
        "ravi",
        "Please make them eggless."
    )
)

print("\nSRAVANI FOLLOW-UP:")
print(
    chat(
        "sravani",
        "What product did I ask about?"
    )
)

print("\nRAVI MEMORY CHECK:")
print(
    chat(
        "ravi",
        "What is my name and what did I order?"
    )
)


# ================================================================
# STEP 21: TEST RAG POLICY QUESTIONS
# ================================================================

print("\n========== RAG TESTING ==========")

print("\nQuestion: Do you deliver?")

print(
    chat(
        "rag_delivery",
        "Do you deliver cakes to my home?"
    )
)

print("\nQuestion: Does plum cake contain nuts?")

print(
    chat(
        "rag_allergy",
        "Does your plum cake contain nuts?"
    )
)

print("\nQuestion: How much notice for a photo cake?")

print(
    chat(
        "rag_photo",
        "How early should I order a photo cake?"
    )
)

print("\nQuestion: Can I pay using UPI?")

print(
    chat(
        "rag_payment",
        "Can I pay using UPI?"
    )
)

print("\nQuestion: Do you sell biryani?")

print(
    chat(
        "rag_unknown",
        "Do you sell biryani?"
    )
)


# ================================================================
# STEP 22: TEST PRICE AND OPENING HOURS
# ================================================================

print("\n========== DAY 4 TOOL TESTS ==========")

print(
    get_price.invoke({
        "item": "chocolate cake",
        "qty": 3
    })
)

print(
    is_open.invoke({
        "day": "Sunday"
    })
)


# ================================================================
# STEP 23: TEST ORDER VALIDATION
# ================================================================

print("\n========== PYDANTIC TEST ==========")

try:

    valid_order = Order(
        name="Ravi",
        item="plum cake",
        qty=2,
        date="24 December",
        eggless=True
    )

    print("Valid order accepted!")
    print(valid_order)

except ValidationError as e:

    print("Validation failed:", e)


try:

    invalid_order = Order(
        name="Ravi",
        item="plum cake",
        qty=0,
        date="24 December",
        eggless=True
    )

    print("Unexpected: invalid order accepted.")

except ValidationError:

    print("Invalid quantity correctly rejected!")


# ================================================================
# STEP 24: AUTOMATED BASIC TESTS
# ================================================================

print("\n========== AUTOMATED TESTS ==========")

tests = []

# Test 1: FAQ database contains all facts.
tests.append((
    "FAQ count",
    faq.count() == len(FAQS)
))

# Test 2: Delivery retrieval.
delivery_result = faq.query(
    query_texts=["Can you deliver to my house?"],
    n_results=3
)

delivery_text = " ".join(
    delivery_result["documents"][0]
).lower()

tests.append((
    "Delivery retrieval",
    "deliver" in delivery_text
))

# Test 3: Payment retrieval.
payment_result = faq.query(
    query_texts=["Can I pay using UPI?"],
    n_results=3
)

payment_text = " ".join(
    payment_result["documents"][0]
).lower()

tests.append((
    "Payment retrieval",
    "upi" in payment_text
))

# Test 4: Price calculation.
price_result = get_price.invoke({
    "item": "plum cake",
    "qty": 2
})

tests.append((
    "Price calculation",
    "1000" in price_result
))

# Test 5: Opening hours.
hours_result = is_open.invoke({
    "day": "Sunday"
})

tests.append((
    "Opening hours",
    "10 AM" in hours_result
))

# Test 6: Chunking.
tests.append((
    "Chunking",
    len(sample_chunks) > 1
))

# Test 7: Invalid quantity.
try:

    Order(
        name="Test",
        item="plum cake",
        qty=0,
        date="24 December",
        eggless=True
    )

    invalid_rejected = False

except ValidationError:

    invalid_rejected = True

tests.append((
    "Invalid order validation",
    invalid_rejected
))

passed = 0

for test_name, result in tests:

    status = "PASS" if result else "FAIL"

    print(f"{test_name}: {status}")

    if result:
        passed += 1

total_tests = len(tests)

pass_rate = (passed / total_tests) * 100

print("\nTests passed:", passed, "/", total_tests)
print(f"Pass rate: {pass_rate:.2f}%")


# ================================================================
# STEP 25: DISPLAY FINAL PROJECT INFORMATION
# ================================================================

print("\n==============================================")
print(" DAY 5 - SINGLE AGENT SIGN-OFF")
print("==============================================")

print("Groq API: Connected")
print("LangChain Agent: Created")
print("Price Tool: Ready")
print("Opening Hours Tool: Ready")
print("Order Tool: Ready")
print("RAG Search Tool: Ready")
print("ChromaDB: Created")
print("FAQ Documents:", faq.count())
print("Chunking: Completed")
print("Conversation Memory: Enabled")
print("Separate Customer Threads: Enabled")
print("Pydantic Validation: Enabled")
print("Order Confirmation: Enabled")

if ws is not None:
    print("Order Storage: Google Sheets")
    print("Sheet URL:", sh.url)
else:
    print("Order Storage: CSV")
    print("CSV File:", CSV_FILE)

print("----------------------------------------------")
print(f"TEST PASS RATE: {pass_rate:.2f}%")
print("----------------------------------------------")

if pass_rate >= 80:
    print("SIGN-OFF: BASIC TEST TARGET ACHIEVED!")
else:
    print("SIGN-OFF: Some tests need attention.")

print("\nDAY 5 TASK EXECUTION COMPLETED!")


# ================================================================
# STEP 26: INTERACTIVE CUSTOMER CHAT
# ================================================================

def start_chat():

    print("\n======================================")
    print(" SWEET CRUMBS HOME BAKERY AI AGENT")
    print("======================================")

    print("Enter a customer thread ID.")
    print("Different IDs have separate conversation memory.")
    print("Type exit to stop.")

    thread_id = input("Thread ID: ").strip()

    if not thread_id:
        print("Thread ID cannot be empty.")
        return

    print("\nChat started for:", thread_id)

    while True:

        question = input("\nCustomer: ").strip()

        if question.lower() in ["exit", "quit", "bye"]:
            print("Thank you for visiting Sweet Crumbs!")
            break

        answer = chat(thread_id, question)

        print("\nAssistant:", answer)


print("\nTo start the interactive chatbot, run:")
print("start_chat()")
