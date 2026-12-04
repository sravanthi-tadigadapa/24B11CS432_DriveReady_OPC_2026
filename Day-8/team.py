import logging
from typing import Literal

from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver

from agents import sales, marketing, owner_approval, operations, decline

log = logging.getLogger("sweet_crumbs.team")


class TeamState(TypedDict, total=False):
    message: str
    reply: str
    order: dict
    approved: bool
    invoice: str
    post: str
    done: list
    next: str


def supervisor(state: TeamState) -> dict:
    """Route owner marketing requests and customer requests to the right agent."""
    done = state.get("done", [])

    if "approved" in state or "operations" in done or "decline" in done:
        nxt, reason = "FINISH", "order processing completed"
    elif "marketing" in done or "sales" in done:
        nxt, reason = "FINISH", "request handled"
    elif state.get("message", "").strip().lower().startswith("owner:"):
        nxt, reason = "marketing", "owner requested marketing content"
    else:
        nxt, reason = "sales", "customer support or order request"

    log.info("supervisor -> %s (%s)", nxt, reason)
    return {"next": nxt}


def route(state: TeamState) -> str:
    return state["next"]


def after_sales(state: TeamState) -> str:
    return "owner_approval" if "order" in state else "finish"


def after_approval(state: TeamState) -> str:
    return "operations" if state["approved"] else "decline"


builder = StateGraph(TeamState)

for name, fn in [
    ("supervisor", supervisor),
    ("sales", sales),
    ("marketing", marketing),
    ("owner_approval", owner_approval),
    ("operations", operations),
    ("decline", decline),
]:
    builder.add_node(name, fn)

builder.add_edge(START, "supervisor")
builder.add_conditional_edges(
    "supervisor",
    route,
    {"sales": "sales", "marketing": "marketing", "FINISH": END},
)
builder.add_conditional_edges(
    "sales",
    after_sales,
    {"owner_approval": "owner_approval", "finish": END},
)
builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {"operations": "operations", "decline": "decline"},
)
builder.add_edge("marketing", END)
builder.add_edge("operations", END)
builder.add_edge("decline", END)

# In-memory checkpointing supports approval resume while this process is running.
# Use a durable database checkpointer for restart-safe production persistence.
graph = builder.compile(checkpointer=InMemorySaver())
