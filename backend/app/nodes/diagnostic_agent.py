"""
diagnostic_agent.py — Version corrigée
Le graphe s'arrête après avoir posé chaque question (interrupt).
"""

import os
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

# Charger le .env explicitement
load_dotenv(override=True)
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langgraph.types import interrupt
from ..state import MedicalState

SYSTEM_PROMPT = """Tu es un assistant médical de triage préliminaire.
Tu NE poses PAS de diagnostic définitif.
Utilise toujours : synthèse clinique préliminaire, orientation clinique.
Ce système ne remplace pas une consultation médicale."""

QUESTIONS = [
    "Quel est votre symptôme principal et depuis combien de jours ?",
    "Avez-vous de la fièvre ? Si oui, quelle température ?",
    "Avez-vous des douleurs ? Si oui, où et sur une échelle de 1 à 10 ?",
    "Prenez-vous des médicaments en ce moment ? Lesquels ?",
    "Avez-vous des antécédents médicaux importants (maladies chroniques, allergies) ?"
]


def diagnostic_agent_node(state: MedicalState) -> MedicalState:
    patient_answers = list(state.get("patient_answers", []))
    question_count  = len(patient_answers)

    # --- Pas encore toutes les réponses : poser la question suivante ---
    if question_count < 5:
        question = QUESTIONS[question_count]

        # interrupt() stoppe le graphe et attend la réponse du patient
        patient_answer = interrupt(
            f"❓ Question {question_count + 1}/5 : {question}"
        )

        # Quand le graphe reprend, on ajoute la réponse
        patient_answers.append(patient_answer)

        return {
            "messages": [AIMessage(content=f"❓ Question {question_count + 1}/5 : {question}")],
            "patient_answers": patient_answers,
            "question_count": len(patient_answers),
        }

    # --- Toutes les réponses collectées : générer la synthèse ---
    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        temperature=0.3,
        groq_api_key=os.getenv("GROQ_API_KEY"),
    )

    patient_info = state.get("patient_info", "Non renseigné")
    qa_text = "\n".join([
        f"Q{i+1} : {QUESTIONS[i]}\nR{i+1} : {answer}"
        for i, answer in enumerate(patient_answers)
    ])

    synthesis_response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"""
Patient : {patient_info}

Réponses aux questions cliniques :
{qa_text}

Génère une synthèse clinique préliminaire structurée avec :
1. Résumé des symptômes
2. Points d'attention (red flags si présents)
3. Orientation clinique générale

Ne pose pas de diagnostic définitif.
""")
    ])

    diagnostic_summary = synthesis_response.content

    care_response = llm.invoke([
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=f"""
Synthèse : {diagnostic_summary}

Génère une recommandation intermédiaire courte et prudente
(repos, hydratation, surveillance, quand consulter en urgence).
Maximum 5 points. Ne remplace pas l'avis médical.
""")
    ])

    return {
        "messages": [AIMessage(content=f"✅ Synthèse générée.\n\n{diagnostic_summary}")],
        "diagnostic_summary": diagnostic_summary,
        "interim_care": care_response.content,
    }