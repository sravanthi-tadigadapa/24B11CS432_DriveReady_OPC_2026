import logging
import uuid

from langgraph.types import Command
from langgraph.errors import GraphRecursionError

from team import graph

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(message)s",
    handlers=[
        logging.FileHandler("team.log", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)


def format_order(order: dict) -> str:
    items = ", ".join(
        f"{item['qty']} x {item['item']}"
        f"{' (eggless)' if item.get('eggless', False) else ''}"
        for item in order["items"]
    )
    return (
        f"{order['name']} · {items} · "
        f"Pickup: {order['pickup_time']} · Rs {order['total']}"
    )


print(
    "Sweet Crumbs Home Bakery — Multi-Agent Team is running.\n"
    "Type a customer message, or start with 'Owner:' for a marketing request.\n"
    "Type 'quit' to stop."
)

while True:
    msg = input("\n> ").strip()

    if msg.lower() == "quit":
        print("Goodbye!")
        break
    if not msg:
        continue

    config = {
        "configurable": {"thread_id": str(uuid.uuid4())},
        "recursion_limit": 15,
    }

    try:
        result = graph.invoke({"message": msg, "done": []}, config)

        if "__interrupt__" in result:
            order = result["__interrupt__"][0].value["order"]
            print(f"\nOWNER APPROVAL REQUIRED:\n{format_order(order)}")
            answer = input("Approve this order? (yes/no): ").strip()
            result = graph.invoke(Command(resume=answer), config)

        print("Sweet Crumbs Bot:", result.get("reply", "Request completed."))

    except GraphRecursionError:
        print(
            "Sweet Crumbs Bot: Sorry, that took longer than expected. "
            "Please contact the bakery owner."
        )
    except Exception:
        logging.getLogger("sweet_crumbs.team").exception("Application error")
        print("Sweet Crumbs Bot: Something went wrong. Please try again.")
