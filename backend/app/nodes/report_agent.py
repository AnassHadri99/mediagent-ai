"""
report_agent.py — Génère le rapport final structuré.
"""
import os
from dotenv import load_dotenv
load_dotenv(override=True)

from datetime import datetime
from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from ..state import MedicalState


def report_agent_node(state: MedicalState) -> MedicalState:
    """
    Génère le rapport final en combinant :
    - Les infos patient
    - La synthèse clinique
    - La recommandation intermédiaire
    - Le traitement du médecin
    """

    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile"),
        temperature=0.2,
        groq_api_key=os.getenv("GROQ_API_KEY"),
    )

    patient_info        = state.get("patient_info", "Non renseigné")
    diagnostic_summary  = state.get("diagnostic_summary", "")
    interim_care        = state.get("interim_care", "")
    physician_treatment = state.get("physician_treatment", "")
    patient_answers     = state.get("patient_answers", [])
    date_now            = datetime.now().strftime("%d/%m/%Y à %H:%M")

    report_prompt = f"""
Génère un rapport médical final structuré avec ces sections exactes :

## RAPPORT D'ORIENTATION CLINIQUE PRÉLIMINAIRE
Date : {date_now}

## 1. INFORMATIONS PATIENT
{patient_info}

## 2. RÉPONSES AUX QUESTIONS CLINIQUES
{chr(10).join([f"- Q{i+1} : {a}" for i, a in enumerate(patient_answers)])}

## 3. SYNTHÈSE CLINIQUE PRÉLIMINAIRE
{diagnostic_summary}

## 4. RECOMMANDATION INTERMÉDIAIRE
{interim_care}

## 5. TRAITEMENT ET CONDUITE À TENIR (Médecin traitant)
{physician_treatment}

## 6. CONCLUSION
Rédige une conclusion courte et professionnelle.

⚠️ MENTION OBLIGATOIRE EN FIN DE RAPPORT :
"Ce système ne remplace pas une consultation médicale. 
Ce rapport est généré à titre d'orientation clinique préliminaire uniquement."
"""

    response = llm.invoke([
        SystemMessage(content="Tu es un assistant médical. Génère un rapport structuré, professionnel et clair."),
        HumanMessage(content=report_prompt)
    ])

    final_report = response.content

    return {
        "messages": [AIMessage(content=f"📄 Rapport final généré :\n\n{final_report}")],
        "final_report": final_report,
    }