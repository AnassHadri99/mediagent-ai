"""
server.py — Serveur MCP (Model Context Protocol)
Expose des outils externes que les agents peuvent utiliser.
Outil fourni : recherche de médicaments courants.
"""

from mcp.server.fastmcp import FastMCP
import json
import os

# Initialisation du serveur MCP
mcp = FastMCP("medical-tools-server")


# Base de données simulée de médicaments
MEDICATIONS_DB = {
    "paracetamol": {
        "nom": "Paracétamol",
        "usage": "Antalgique et antipyrétique",
        "posologie": "500mg à 1g toutes les 6h, max 4g/jour",
        "contre_indications": "Insuffisance hépatique sévère",
        "disponibilite": "Sans ordonnance"
    },
    "ibuprofene": {
        "nom": "Ibuprofène",
        "usage": "Anti-inflammatoire, antalgique, antipyrétique",
        "posologie": "400mg toutes les 8h avec repas",
        "contre_indications": "Ulcère gastrique, insuffisance rénale, grossesse",
        "disponibilite": "Sans ordonnance (faibles doses)"
    },
    "amoxicilline": {
        "nom": "Amoxicilline",
        "usage": "Antibiotique (infections bactériennes)",
        "posologie": "500mg à 1g toutes les 8h selon prescription",
        "contre_indications": "Allergie aux pénicillines",
        "disponibilite": "Sur ordonnance uniquement"
    },
    "metformine": {
        "nom": "Metformine",
        "usage": "Antidiabétique oral (diabète type 2)",
        "posologie": "500mg à 1g avec les repas",
        "contre_indications": "Insuffisance rénale, alcoolisme",
        "disponibilite": "Sur ordonnance uniquement"
    },
    "salbutamol": {
        "nom": "Salbutamol",
        "usage": "Bronchodilatateur (asthme, BPCO)",
        "posologie": "1-2 bouffées en cas de crise",
        "contre_indications": "Hypersensibilité au produit",
        "disponibilite": "Sur ordonnance uniquement"
    }
}


@mcp.tool()
def search_medication(medication_name: str) -> str:
    """
    Recherche des informations sur un médicament.
    
    Args:
        medication_name: Nom du médicament à rechercher
    
    Returns:
        Informations sur le médicament (usage, posologie, contre-indications)
    """
    name_lower = medication_name.lower().strip()
    
    # Recherche exacte
    if name_lower in MEDICATIONS_DB:
        med = MEDICATIONS_DB[name_lower]
        return f"""
💊 {med['nom']}
- Usage : {med['usage']}
- Posologie : {med['posologie']}
- Contre-indications : {med['contre_indications']}
- Disponibilité : {med['disponibilite']}

⚠️ Consultez toujours un médecin avant toute prise médicamenteuse.
"""
    
    # Recherche partielle
    for key, med in MEDICATIONS_DB.items():
        if name_lower in key or name_lower in med['nom'].lower():
            return f"""
💊 {med['nom']}
- Usage : {med['usage']}
- Posologie : {med['posologie']}
- Contre-indications : {med['contre_indications']}
- Disponibilité : {med['disponibilite']}

⚠️ Consultez toujours un médecin avant toute prise médicamenteuse.
"""
    
    return f"Médicament '{medication_name}' non trouvé dans la base de données."


@mcp.tool()
def get_emergency_criteria() -> str:
    """
    Retourne les critères nécessitant une consultation d'urgence immédiate.
    """
    return """
🚨 CRITÈRES D'URGENCE ABSOLUE — Appeler le 15 (SAMU) :

- Douleur thoracique intense avec essoufflement
- Perte de conscience ou convulsions
- Paralysie soudaine d'un membre ou du visage
- Difficultés à parler ou à comprendre
- Douleur abdominale très intense et brutale
- Saignement important incontrôlable
- Fièvre > 40°C chez l'adulte
- Détresse respiratoire sévère
- Tentative de suicide ou idées suicidaires

En cas de doute : appelez le 15 (SAMU) ou le 18 (Pompiers).
"""


@mcp.tool()
def list_available_medications() -> str:
    """Liste tous les médicaments disponibles dans la base."""
    meds = [f"• {v['nom']} ({v['usage']})" for v in MEDICATIONS_DB.values()]
    return "Médicaments disponibles :\n" + "\n".join(meds)


if __name__ == "__main__":
    print("🚀 Serveur MCP médical démarré sur le port 8001")