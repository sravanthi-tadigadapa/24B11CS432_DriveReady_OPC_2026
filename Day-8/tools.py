import csv
import json
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.2,
    max_retries=3,
)

# Confirmed Sweet Crumbs Home Bakery menu prices (INR per item).
MENU = {
    "Plum Cake": 500,
    "Chocolate Cake": 650,
    "Cupcake": 80,
}

# Only established business information is included.
FAQS = [
    "Sweet Crumbs Home Bakery sells Plum Cake for Rs 500.",
    "Sweet Crumbs Home Bakery sells Chocolate Cake for Rs 650.",
    "Sweet Crumbs Home Bakery sells Cupcakes for Rs 80 each.",
    "Eggless versions are available at the same price as regular versions.",
    "Regular orders require 24 hours' advance notice.",
    "The bakery owner must review and approve an order before it is confirmed.",
]


def save_order(order: dict, path: str = "data/orders.csv") -> None:
    """Append one owner-approved Sweet Crumbs order to CSV."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    is_new = not os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "items", "pickup_time", "total"],
        )
        if is_new:
            writer.writeheader()
        writer.writerow({
            "name": order["name"],
            "items": json.dumps(order["items"], ensure_ascii=False),
            "pickup_time": order["pickup_time"],
            "total": order["total"],
        })


@tool
def get_price(item: str, qty: int = 1) -> str:
    """Calculate the price for a Sweet Crumbs menu item and quantity.

    Args:
        item: Exact menu item name: Plum Cake, Chocolate Cake, or Cupcake.
        qty: Quantity requested; must be at least one.
    """
    normalized = next(
        (name for name in MENU if name.lower() == item.lower().strip()),
        None,
    )
    if normalized is None:
        return (
            f"'{item}' is not on the menu. Available items: "
            f"{', '.join(MENU)}."
        )
    if qty < 1:
        return "Quantity must be at least 1."
    return f"{qty} x {normalized} = Rs {MENU[normalized] * qty}"


@tool
def search_faq(question: str) -> str:
    """Search confirmed Sweet Crumbs bakery facts and policies.

    Args:
        question: Customer question about the bakery, menu, or policies.
    """
    terms = {
        word.lower().strip(".,?!'\"")
        for word in question.split()
        if len(word) > 2
    }
    ranked = []
    for fact in FAQS:
        fact_terms = {
            word.lower().strip(".,?!'\"")
            for word in fact.split()
            if len(word) > 2
        }
        score = len(terms & fact_terms)
        if score:
            ranked.append((score, fact))
    ranked.sort(key=lambda item: item[0], reverse=True)

    if ranked:
        return "\n".join(fact for _, fact in ranked[:3])
    return (
        "That information is not confirmed in Sweet Crumbs Home Bakery's "
        "current FAQ. Please ask the owner."
    )
