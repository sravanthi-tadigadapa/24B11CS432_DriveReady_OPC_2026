from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt
from tools import llm, MENU, save_order


MenuItem = Literal[
    "Plum Cake",
    "Chocolate Cake",
    "Cupcake",
]


class OrderItem(BaseModel):
    item: MenuItem = Field(description="Exact item name from the Sweet Crumbs menu")
    qty: int = Field(description="Quantity ordered", ge=1)
    eggless: bool = Field(
        default=False,
        description="Whether this item should be eggless; eggless versions cost the same"
    )


class BakeryOrder(BaseModel):
    """A pickup order placed with Sweet Crumbs Home Bakery."""

    name: str = Field(description="Customer's name")
    items: list[OrderItem] = Field(
        description="All bakery items and quantities in the customer's order",
        min_length=1,
    )
    pickup_time: str = Field(
        description="Pickup date and time exactly as stated by the customer"
    )


class SweetCrumbsState(TypedDict, total=False):
    message: str
    order: dict
    approved: bool
    reply: str


extractor = llm.with_structured_output(BakeryOrder)


def sales(state: SweetCrumbsState) -> dict:
    """Sales & Support: understand the customer's message and draft the bakery order."""
    instructions = """
    You are extracting a pickup order for Sweet Crumbs Home Bakery.
    The customer may write in English or Telugu. Understand both.
    Extract the customer's name, every menu item with its quantity,
    whether each item is eggless, and the pickup date/time as stated.
    Do not invent missing details, quantities, dates, or menu items.
    Use only these exact menu item names:
    Plum Cake, Chocolate Cake, Cupcake.
    Eggless versions are available at the same price as regular versions.
    Regular orders require 24 hours' advance notice. Do not promise that an
    order is available; the owner will review and approve every order.
    Customer message:
    """
    order = extractor.invoke(instructions + "\n" + state["message"])
    order_data = order.model_dump()
    total = sum(MENU[item["item"]] * item["qty"] for item in order_data["items"])
    return {"order": {**order_data, "total": total}}


def owner_approval(state: SweetCrumbsState) -> dict:
    """Pause the workflow until the bakery owner approves or rejects."""
    decision = interrupt(
        {
            "question": "Approve this Sweet Crumbs Home Bakery order?",
            "order": state["order"],
        }
    )
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def operations(state: SweetCrumbsState) -> dict:
    """Operations: save the order only after owner approval."""
    order = state["order"]
    save_order(order)
    items = ", ".join(
        f"{item['qty']} x {item['item']}"
        f"{' (eggless)' if item.get('eggless', False) else ''}"
        for item in order["items"]
    )
    return {
        "reply": (
            f"Order confirmed, {order['name']}! {items}. "
            f"Pickup: {order['pickup_time']}. Total: Rs {order['total']}."
        )
    }


def decline(state: SweetCrumbsState) -> dict:
    return {
        "reply": (
            "Your order has not been confirmed. "
            "Please contact Sweet Crumbs Home Bakery if you need help."
        )
    }


def after_approval(state: SweetCrumbsState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(SweetCrumbsState)
builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

builder.add_edge(START, "sales")
builder.add_edge("sales", "owner_approval")
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
