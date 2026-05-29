"""
state.py — État partagé du graphe LangGraph
Tous les agents lisent et écrivent dans ce même état.
"""

from typing import Annotated, Literal
from typing_extensions import TypedDict
from langgraph.graph.message import add_messages


class MedicalState(TypedDict, total=False):
    # Historique complet des messages (patient ↔ agents)
    messages: Annotated[list, add_messages]

    # Prochain nœud à exécuter (décidé par le Supervisor)
    next: Literal[
        "diagnostic_agent",
        "physician_review",
        "report_agent",
        "FINISH"
    ]

    # Informations de base saisies par le patient au départ
    patient_info: str

    # Compteur de questions posées par le DiagnosticAgent (max 5)
    question_count: int

    # Réponses collectées du patient
    patient_answers: list[str]

    # Synthèse clinique produite par le DiagnosticAgent
    diagnostic_summary: str

    # Recommandation intermédiaire prudente
    interim_care: str

    # Traitement saisi par le médecin (Human-in-the-Loop)
    physician_treatment: str

    # Rapport final structuré
    final_report: str