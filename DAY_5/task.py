
# ============================================================
# DAY 4 - SWEET CRUMBS HOME BAKERY AI AGENT
# SINGLE CELL - GOOGLE SHEETS + CSV FALLBACK
# ============================================================

# 1. INSTALL LIBRARIES
%pip install -q langchain langchain-groq gspread pydantic

# 2. IMPORTS
import os
import csv

from typing import Literal
from pydantic import BaseModel, Field, ValidationError

from google.colab import userdata
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent

# 3. GROQ CONNECTION
GROQ_API_KEY = userdata.get("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("Please add GROQ_API_KEY in Colab Secrets.")

os.environ["GROQ_API_KEY"] = GROQ_API_KEY

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

print("Groq connected successfully!")

# 4. GOOGLE SHEETS CONNECTION WITH CSV FALLBACK
SHEET_NAME = "Sweet Crumbs Orders"
CSV_FILE = "/content/sweet_crumbs_orders.csv"

ws = None
sh = None

HEADERS = ["name", "item", "qty", "date", "eggless", "total"]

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
    print("Google Sheets authentication unavailable.")
    print("Reason:", str(e))
    print("Using local CSV storage instead.")

    # Create CSV file if it does not exist
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

# 5. BAKERY DATA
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

# 6. PYDANTIC ORDER MODEL
class Order(BaseModel):
    name: str = Field(min_length=1)
    item: Literal["plum cake", "chocolate cake", "cupcake"]
    qty: int = Field(ge=1, le=50)
    date: str = Field(min_length=1)
    eggless: bool

# 7. PRICE TOOL
@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate the price of a bakery item."""

    item = item.lower().strip()

    if item not in MENU:
        return "Item unavailable. Available items: " + ", ".join(MENU)

    if qty < 1 or qty > 50:
        return "Quantity must be between 1 and 50."

    return f"{qty} {item} = Rs {MENU[item] * qty}"

# 8. OPENING HOURS TOOL
@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a weekday."""

    day = day.lower().strip()

    if day not in HOURS:
        return "Please provide a valid weekday."

    return f"Open on {day.title()}: {HOURS[day]}"

# 9. ORDER PREPARATION TOOL
pending_order = None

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

    global pending_order

    try:
        order = Order(
            name=name.strip(),
            item=item.lower().strip(),
            qty=qty,
            date=date.strip(),
            eggless=eggless
        )

        pending_order = order
        total = MENU[order.item] * order.qty

        return (
            f"Order prepared: {order.name}, "
            f"{order.qty} {order.item}, "
            f"date {order.date}, "
            f"eggless {order.eggless}, "
            f"total Rs {total}. "
            "Ask customer to type CONFIRM ORDER."
        )

    except ValidationError as e:
        return f"Invalid order: {e}"

# 10. SYSTEM PROMPT
SYSTEM = """
You are a friendly assistant for Sweet Crumbs Home Bakery.

MENU:
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80.

All cakes have eggless versions.
Orders require at least 24 hours notice.
Never promise delivery times or locations.
For unknown information say: I'll check with the owner.

Use get_price for prices.
Use is_open for opening hours.
Use log_order only after collecting all order details.
Never invent missing customer details.
Never say an order is saved before confirmation.
Keep answers under 60 words.
Reply in English or Telugu according to the customer.
"""

# 11. CREATE AGENT
agent = create_agent(
    model=llm,
    tools=[get_price, is_open, log_order],
    system_prompt=SYSTEM
)

history = []

# 12. SAVE ORDER
def save_order():

    global pending_order

    if pending_order is None:
        return "There is no pending order."

    order = pending_order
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
            ws.append_row(row, value_input_option="USER_ENTERED")
            location = "Google Sheets"
        else:
            with open(CSV_FILE, "a", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(row)
            location = "local CSV file"

        pending_order = None

        return (
            f"Order saved successfully in {location}! "
            f"Total: Rs {total}."
        )

    except Exception as e:
        return f"Unable to save order: {e}"

# 13. MAIN CHAT FUNCTION
def chat(question):

    global history, pending_order

    question = question.strip()

    if not question:
        return "Please enter a message."

    if pending_order is not None:

        if question.upper() == "CONFIRM ORDER":
            return save_order()

        pending_order = None

    try:
        result = agent.invoke({
            "messages": history + [
                {"role": "user", "content": question}
            ]
        }, config={"recursion_limit": 10})

        history = result["messages"][-20:]

        answer = history[-1].content

        if isinstance(answer, list):
            return str(answer)

        return str(answer)

    except Exception as e:
        print("Agent error:", str(e))
        return "Sorry, please try again."

# 14. TEST TOOLS
print("\n========== TOOL TESTS ==========")

print(get_price.invoke({
    "item": "plum cake",
    "qty": 2
}))

print(is_open.invoke({
    "day": "Sunday"
}))

# 15. PYDANTIC TEST
try:
    test_order = Order(
        name="Ravi",
        item="plum cake",
        qty=2,
        date="24 December",
        eggless=True
    )
    print("Pydantic validation successful!")

except ValidationError as e:
    print(e)

# 16. INTERACTIVE CHAT
def start_chat():

    print("\n================================")
    print(" SWEET CRUMBS AI AGENT")
    print("================================")
    print("Type exit to stop.")
    print("Type CONFIRM ORDER to save a prepared order.")

    while True:

        question = input("\nCustomer: ").strip()

        if question.lower() in ["exit", "quit", "bye"]:
            print("Thank you for visiting Sweet Crumbs!")
            break

        answer = chat(question)
        print("\nAssistant:", answer)

# 17. COMPLETION
print("\n================================")
print("DAY 4 AGENT READY!")
print("================================")

print("Groq: Connected")
print("Price tool: Ready")
print("Opening hours tool: Ready")
print("Order tool: Ready")
print("Pydantic: Ready")

if ws is not None:
    print("Storage: Google Sheets")
    print("Sheet:", sh.url)
else:
    print("Storage: Local CSV")
    print("CSV:", CSV_FILE)

print("\nRun start_chat() to begin!")
