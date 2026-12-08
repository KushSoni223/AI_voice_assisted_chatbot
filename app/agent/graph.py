
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from app.agent.state import AssistantState
from app.agent.nodes import (
    llm_node,
    tool_node,
    prepare_message
)
from app.agent.router import route_after_llm


def build_graph():
    builder = StateGraph(AssistantState)

    builder.add_node("prepare", prepare_message)
    builder.add_node("llm", llm_node)
    builder.add_node("tools", tool_node)

    builder.add_edge(START, "prepare")
    builder.add_edge("prepare", "llm")

    builder.add_conditional_edges(
        "llm",
        route_after_llm,
        {
            "tools": "tools",
            "end": END
        }
    )

    builder.add_edge("tools", "llm")

    memory = MemorySaver()

    return builder.compile(checkpointer=memory)
