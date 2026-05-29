"""
patient_tools.py — Tools utilisés par le DiagnosticAgent
pour poser des questions au patient et collecter ses réponses.
"""

from langchain_core.tools import tool
from typing import Annotated


# Liste des 5 questions médicales prédéfinies
QUESTIONS = [
    "Quel est votre symptôme principal et depuis combien de jours ?",
    "Avez-vous de la fièvre ? Si oui, quelle température ?",
    "Avez-vous des douleurs ? Si oui, où et sur une échelle de 1 à 10 ?",
    "Prenez-vous des médicaments en ce moment ? Lesquels ?",
    "Avez-vous des antécédents médicaux importants (maladies chroniques, allergies) ?"
]


@tool
def ask_patient(question_index: Annotated[int, "Index de la question (0 à 4)"]) -> str:
    """
    Retourne la question à poser au patient selon son index.
    Le DiagnosticAgent appelle ce tool 5 fois successivement.
    """
    if 0 <= question_index <= 4:
        return QUESTIONS[question_index]
    return "Toutes les questions ont été posées."


@tool
def get_all_questions() -> list[str]:
    """Retourne la liste complète des 5 questions."""
    return QUESTIONS