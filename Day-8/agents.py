import logging
from typing import Literal, Optional

from pydantic import BaseModel, Field
from langchain.agents import create_agent
from langgraph.types import interrupt

from tools import llm, MENU, get_price, search_faq, save_order

log = logging.getLogger("sweet_crumbs.team")

MenuItem = Literal["Plum Cake", "Chocolate Cake", "Cupcake"]


class OrderItem(BaseModel):
    item: MenuItem = Field(description="Exact Sweet Crumbs menu item")
    qty: int = Field(description="Quantity ordered", ge=1)
    eggless: bool = Field(
        default=False,
        description="True when the customer requests an eggless version",
    )


class Order(BaseModel):
    name: str = Field(description="Customer's name")
    items: list[OrderItem] = Field(
        description="All requested bakery items and quantities",
        min_length=1,
    )
    pickup_time: str = Field(
        description="Pickup date and time exactly as stated by the customer"
    )


class OrderCheck(BaseModel):
    complete: bool = Field(
        description="True only when name, items, quantities and pickup date/time "
                    "are all explicitly provided"
    )
    order: Optional[Order] = Field(
        default=None,
        description="Structured order only when complete is true",
    )


SALES_PROMPT = """You are Sales & Customer Support for Sweet Crumbs Home Bakery.
You can understand and respond in English or Telugu.

Use get_price for exact menu price calculations and search_faq for verified
business facts. Never invent menu items, prices, availability, delivery,
payment, cancellation, or other policies.

Confirmed menu (INR):
- Plum Cake: Rs 500
- Chocolate Cake: Rs 650
- Cupcake: Rs 80 each

Eggless versions are available at the same prices.
Regular orders require 24 hours' advance notice. This is not a guarantee of
availability; every complete order must be approved by the owner.

For an order, collect:
1. Customer name
2. Every menu item and its quantity
3. Whether each item should be eggless
4. Pickup date and time

Ask only for missing information. When all details are available, state that
the order is pending owner confirmation. Keep each response under 80 words.
Never claim an order is confirmed before owner approval.
"""

sales_agent = create_agent(
    model=llm,
    tools=[get_price, search_faq],
    system_prompt=SALES_PROMPT,
)
checker = llm.with_structured_output(OrderCheck)


def sales(state: dict) -> dict:
    """Answer bakery questions or collect a complete pickup order."""
    result = sales_agent.invoke({
        "messages": [{"role": "user", "content": state["message"]}]
    })
    reply = result["messages"][-1].content
    update = {"reply": reply, "done": state.get("done", []) + ["sales"]}

    check_prompt = (
        "Extract a Sweet Crumbs Home Bakery pickup order from this customer "
        "message. The message may be in English or Telugu. Do not infer or "
        "invent missing information. Exact menu names: Plum Cake, Chocolate "
        "Cake, Cupcake. Extract eggless preference only if stated. A complete "
        "order requires customer name, at least one item, quantity for every "
        "item, and pickup date/time. Set complete=false if any are missing.\n\n"
        f"Customer message: {state['message']}"
    )
    check = checker.invoke(check_prompt)

    if check.complete and check.order:
        order = check.order.model_dump()
        order["total"] = sum(
            MENU[item["item"]] * item["qty"] for item in order["items"]
        )
        update["order"] = order
        update["reply"] = (
            f"Your order total is Rs {order['total']}. "
            "It is pending confirmation from the Sweet Crumbs owner."
        )

    log.info("sales: complete_order=%s", "order" in update)
    return update


def marketing(state: dict) -> dict:
    """Draft social media content for the bakery owner to review."""
    post = llm.invoke([
        (
            "system",
            "You write short, appealing Instagram posts for Sweet Crumbs Home "
            "Bakery. Its confirmed menu is Plum Cake (Rs 500), Chocolate Cake "
            "(Rs 650), and Cupcake (Rs 80 each). Eggless versions are available "
            "at the same prices. Do not invent discounts, offers, opening hours, "
            "delivery, availability, or unconfirmed policies. Keep the post "
            "under 40 words. The owner reviews the draft before publishing.",
        ),
        ("human", state["message"]),
    ]).content

    log.info("marketing: draft post written")
    return {
        "post": post,
        "reply": "Draft social media post for your review:\n" + post,
        "done": state.get("done", []) + ["marketing"],
    }


def owner_approval(state: dict) -> dict:
    """Pause until the owner approves or rejects a complete order."""
    decision = interrupt({
        "question": "Approve this Sweet Crumbs Home Bakery order?",
        "order": state["order"],
    })
    approved = str(decision).strip().lower() in ("yes", "y")
    log.info("owner_approval: approved=%s", approved)
    return {"approved": approved}


def operations(state: dict) -> dict:
    """Save an owner-approved order and prepare its invoice."""
    order = state["order"]
    save_order(order)

    item_lines = "\n".join(
        f"{item['qty']} x {item['item']}"
        f"{' (eggless)' if item.get('eggless', False) else ''}"
        for item in order["items"]
    )
    invoice = (
        f"INVOICE · Sweet Crumbs Home Bakery\n"
        f"Customer: {order['name']}\n"
        f"{item_lines}\n"
        f"Pickup: {order['pickup_time']}\n"
        f"Total: Rs {order['total']}"
    )
    log.info("operations: approved order saved; total=%s", order["total"])

    return {
        "invoice": invoice,
        "reply": f"Your order is confirmed, {order['name']}!\n{invoice}",
        "done": state.get("done", []) + ["operations"],
    }


def decline(state: dict) -> dict:
    log.info("decline: owner rejected the order")
    return {
        "reply": (
            "Your order has not been confirmed. Please contact Sweet Crumbs "
            "Home Bakery if you need further assistance."
        ),
        "done": state.get("done", []) + ["decline"],
    }
