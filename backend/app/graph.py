"""
graph.py — Corrigé avec chargement explicite du .env
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Charger le .env depuis la racine du projet (3 niveaux au-dessus de graph.py)
env_path = Path(__file__).parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from .state import MedicalState
from .nodes.supervisor import supervisor_node, supervisor_router
from .nodes.diagnostic_agent import diagnostic_agent_node
from .nodes.physician_review import physician_review_node
from .nodes.report_agent import report_agent_node


def build_graph():
    builder = StateGraph(MedicalState)

    builder.add_node("supervisor",       supervisor_node)
    builder.add_node("diagnostic_agent", diagnostic_agent_node)
    builder.add_node("physician_review", physician_review_node)
    builder.add_node("report_agent",     report_agent_node)

    builder.add_edge(START, "supervisor")

    builder.add_conditional_edges(
        "supervisor",
        supervisor_router,
        {
            "diagnostic_agent": "diagnostic_agent",
            "physician_review": "physician_review",
            "report_agent":     "report_agent",
            "FINISH":           END,
        }
    )

    builder.add_edge("diagnostic_agent", "supervisor")
    builder.add_edge("physician_review", "supervisor")
    builder.add_edge("report_agent",     "supervisor")

    memory = MemorySaver()
    graph = builder.compile(checkpointer=memory)

    return graph


graph = build_graph()