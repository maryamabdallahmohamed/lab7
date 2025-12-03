import asyncio
from langgraph.graph import StateGraph, END
from src.multi_agent.agents import researcher, writer
from src.multi_agent.memory import SimpleMemory



def supervisor(state: dict) -> str:
    if state.get("needs_more_research", False):
        return "researcher"
    else:
        return "writer"



def build_graph():
    graph = StateGraph(dict)
    graph.add_node("researcher", researcher)
    graph.add_node("writer", writer)
    graph.set_entry_point("researcher")
    graph.add_conditional_edges(
        "researcher",
        supervisor,
        {"researcher": "researcher", "writer": "writer"},
    )
    graph.add_edge("writer", END)
    return graph.compile()
graph = build_graph()
