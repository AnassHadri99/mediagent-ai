"""
physician_review.py — Nœud Human-in-the-Loop
Le workflow s'arrête ici et attend la validation du médecin.
LangGraph gère l'interruption via interrupt().
"""

from langchain_core.messages import AIMessage
from langgraph.types import interrupt
from ..state import MedicalState


def physician_review_node(state: MedicalState) -> MedicalState:
    """
    Nœud HITL — s'interrompt et attend la saisie du médecin.
    
    LangGraph sauvegarde l'état complet, puis reprend
    quand l'API reçoit la réponse du médecin.
    """

    diagnostic_summary = state.get("diagnostic_summary", "")
    interim_care = state.get("interim_care", "")

    # Message présenté au médecin
    review_message = f"""
🏥 REVUE MÉDICALE REQUISE

📋 Synthèse clinique préliminaire :
{diagnostic_summary}

💊 Recommandation intermédiaire du système :
{interim_care}

👨‍⚕️ En tant que médecin traitant, veuillez indiquer :
- Votre traitement recommandé
- La conduite à tenir
- Toute observation complémentaire
"""

    # interrupt() stoppe le graphe et renvoie le message au frontend
    # Le graphe reprend quand physician_treatment est fourni via l'API
    physician_input = interrupt(review_message)

    return {
        "messages": [AIMessage(content=f"👨‍⚕️ Traitement du médecin : {physician_input}")],
        "physician_treatment": physician_input,
    }