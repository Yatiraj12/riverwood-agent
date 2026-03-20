from langgraph.graph import StateGraph, END
from typing import TypedDict
from app.agents.riverwood_call_agent import riverwood_call_agent


class AgentState(TypedDict):
    user_message: str
    agent_response: str


async def agent_node(state: AgentState):
    """
    LangGraph node that runs the Riverwood agent
    """

    response = await riverwood_call_agent(state["user_message"])

    return {
        "agent_response": response
    }


def build_graph():
    """
    Builds the LangGraph workflow
    """

    workflow = StateGraph(AgentState)

    workflow.add_node("agent", agent_node)

    workflow.set_entry_point("agent")

    workflow.add_edge("agent", END)

    return workflow.compile()