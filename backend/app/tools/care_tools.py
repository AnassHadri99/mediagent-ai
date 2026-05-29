"""
care_tools.py — Tool pour générer une recommandation intermédiaire prudente.
"""

from langchain_core.tools import tool
from typing import Annotated


@tool
def recommend_interim_care(
    symptoms: Annotated[str, "Résumé des symptômes du patient"]
) -> str:
    """
    Génère une recommandation intermédiaire générale et prudente.
    Ne remplace pas l'avis médical — oriente seulement.
    """

    # Recommandations générales selon mots-clés dans les symptômes
    symptoms_lower = symptoms.lower()

    recommendations = ["📋 Recommandations intermédiaires générales :"]

    # Fièvre
    if any(word in symptoms_lower for word in ["fièvre", "fievre", "température", "chaud"]):
        recommendations.append("🌡️ Surveiller la température toutes les 4 heures")
        recommendations.append("💧 Hydratation importante : boire au moins 2L d'eau par jour")
        recommendations.append("🛏️ Repos conseillé")

    # Douleur
    if any(word in symptoms_lower for word in ["douleur", "mal", "douleurs"]):
        recommendations.append("⚠️ Noter l'évolution de la douleur (intensité, localisation)")
        recommendations.append("🚨 Consulter en urgence si douleur thoracique ou abdominale intense")

    # Respiratoire
    if any(word in symptoms_lower for word in ["toux", "respir", "essoufflement", "poumon"]):
        recommendations.append("🫁 Éviter les efforts physiques intenses")
        recommendations.append("🚨 Consultation rapide si essoufflement au repos")

    # Recommandations systématiques
    recommendations.append("🏥 Consulter un médecin dans les 24-48h si pas d'amélioration")
    recommendations.append("⚠️ Ce système ne remplace pas une consultation médicale.")

    return "\n".join(recommendations)