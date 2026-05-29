"""
supervisor.py — Nœud Supervisor
Décide quel agent appeler ensuite selon l'état actuel.
"""

import os
import os
from dotenv import load_dotenv
load_dotenv(override=True)
from langchain_groq import ChatGroq
from ..state import MedicalState


def get_llm():
    return ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        temperature=0,
        groq_api_key=os.getenv("GROQ_API_KEY"),
    )


def supervisor_node(state: MedicalState) -> MedicalState:
    # Pas encore de synthèse → aller au DiagnosticAgent
    if not state.get("diagnostic_summary"):
        print("[Supervisor] → diagnostic_agent")
        return {"next": "diagnostic_agent"}

    # Synthèse prête mais médecin pas encore intervenu → HITL
    if not state.get("physician_treatment"):
        print("[Supervisor] → physician_review")
        return {"next": "physician_review"}

    # Médecin a validé → générer le rapport
    if not state.get("final_report"):
        print("[Supervisor] → report_agent")
        return {"next": "report_agent"}

    # Tout est terminé
    print("[Supervisor] → FINISH")
    return {"next": "FINISH"}


def supervisor_router(state: MedicalState) -> str:
    """LangGraph appelle cette fonction pour savoir où aller."""
    return state["next"]