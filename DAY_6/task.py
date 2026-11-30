# ============================================
# DAY 6 - SWEET CRUMBS LANGGRAPH WORKFLOW
# ============================================

from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langchain.agents import create_agent
from IPython.display import Image, display

print("Building Day 6 workflow...")

# --------------------------------------------
# 1. DEFINE THE SHARED STATE
# --------------------------------------------

class BakeryState(TypedDict):
    message: str
    intent: str
    reply: str


# --------------------------------------------
# 2. CREATE INTENT CLASSIFIER
# --------------------------------------------

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description=(
            "order = customer wants to buy or book cakes; "
            "faq = asks about prices, timings or bakery policies; "
            "other = greetings or unrelated messages"
        )
    )


classifier = llm.with_structured_output(Intent)

print("Intent classifier created!")


# --------------------------------------------
# 3. CREATE TWO SPECIALIST AGENTS
# --------------------------------------------

FAQ_PROMPT = """
You are the FAQ assistant for Sweet Crumbs Home Bakery.

Your responsibilities:
- Answer questions about bakery products.
- Use get_price for product prices.
- Use is_open for opening hours.
- Use search_faq for bakery policies.
- Never invent information.
- If information is unavailable, say:
  "I'll check with the owner."
- Keep answers under 50 words.
"""

ORDER_PROMPT = """
You are the order assistant for Sweet Crumbs Home Bakery.

Your responsibilities:
- Help customers prepare cake orders.
- Use get_price to calculate prices.
- Collect customer name, item, quantity and pickup date.
- Ask for missing information.
- Use log_order only when all required details are available.
- log_order stages an order for confirmation.
- Never claim that an order is saved or confirmed
  until the existing confirmation process completes.
- Keep answers under 60 words.
"""

faq_agent = create_agent(
    model=llm,
    tools=[search_faq, get_price, is_open],
    system_prompt=FAQ_PROMPT
)

order_agent = create_agent(
    model=llm,
    tools=[get_price, log_order],
    system_prompt=ORDER_PROMPT
)

print("FAQ agent created!")
print("Order agent created!")


# --------------------------------------------
# 4. CREATE CLASSIFICATION NODE
# --------------------------------------------

def classify(state: BakeryState) -> dict:

    result = classifier.invoke(state["message"])

    return {
        "intent": result.intent
    }


# --------------------------------------------
# 5. CREATE AGENT RESPONSE HELPER
# --------------------------------------------

def ask_agent(agent, message: str) -> str:

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ]
    })

    content = result["messages"][-1].content

    if isinstance(content, list):
        return " ".join(
            str(item.get("text", item))
            if isinstance(item, dict)
            else str(item)
            for item in content
        )

    return str(content)


# --------------------------------------------
# 6. CREATE FAQ NODE
# --------------------------------------------

def answer_faq(state: BakeryState) -> dict:

    reply = ask_agent(
        faq_agent,
        state["message"]
    )

    return {
        "reply": reply
    }


# --------------------------------------------
# 7. CREATE ORDER NODE
# --------------------------------------------

def take_order(state: BakeryState) -> dict:

    reply = ask_agent(
        order_agent,
        state["message"]
    )

    return {
        "reply": reply
    }


# --------------------------------------------
# 8. CREATE OTHER NODE
# --------------------------------------------

def other(state: BakeryState) -> dict:

    return {
        "reply": (
            "Hello from Sweet Crumbs! "
            "I can help with cakes, prices, orders "
            "and bakery policies."
        )
    }


# --------------------------------------------
# 9. CREATE ROUTING FUNCTION
# --------------------------------------------

def route(state: BakeryState) -> str:

    return state["intent"]


# --------------------------------------------
# 10. BUILD LANGGRAPH
# --------------------------------------------

builder = StateGraph(BakeryState)

# Add nodes
builder.add_node("classify", classify)
builder.add_node("faq", answer_faq)
builder.add_node("order", take_order)
builder.add_node("other", other)

# Starting edge
builder.add_edge(START, "classify")

# Conditional routing
builder.add_conditional_edges(
    "classify",
    route,
    {
        "order": "order",
        "faq": "faq",
        "other": "other"
    }
)

# Ending edges
builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)

# Compile graph
graph = builder.compile()

print("\nDay 6 LangGraph workflow created successfully!")


# --------------------------------------------
# 11. DISPLAY GRAPH
# --------------------------------------------

print("\nDisplaying workflow diagram...")

try:
    display(
        Image(
            graph.get_graph().draw_mermaid_png()
        )
    )
except Exception as error:
    print("Graph image could not be displayed:", error)
    print("\nMermaid graph:")
    print(graph.get_graph().draw_mermaid())


# --------------------------------------------
# 12. RUN AND STREAM THE WORKFLOW
# --------------------------------------------

def run_day6(message, thread_id="day6-demo"):

    global ACTIVE_THREAD_ID

    # Keep the existing Day 5 order tool
    # associated with this demo conversation.
    ACTIVE_THREAD_ID = thread_id

    print("\nCustomer:", message)
    print("Workflow execution:")

    final_state = None

    for step in graph.stream(
        {"message": message},
        stream_mode="updates"
    ):

        print(step)

        for node_update in step.values():
            if isinstance(node_update, dict):
                final_state = {
                    **(final_state or {}),
                    **node_update
                }

    print("\nAssistant:", (final_state or {}).get(
        "reply", "No reply generated."
    ))

    return final_state


print("\nDAY 6 SETUP COMPLETED!")
