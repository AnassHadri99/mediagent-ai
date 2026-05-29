"""
api.py — Corrigé pour gérer les interrupts LangGraph correctement
"""

import uuid
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from langgraph.types import Command
import traceback

from .graph import graph

load_dotenv()

app = FastAPI(
    title="Medical MultiAgent API",
    description="API d'orientation clinique simulée — exercice académique",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class StartConsultationRequest(BaseModel):
    patient_info: str

class ResumeRequest(BaseModel):
    thread_id: str
    user_message: str

class PhysicianReviewRequest(BaseModel):
    thread_id: str
    physician_treatment: str


@app.get("/")
def root():
    return {"message": "Medical MultiAgent API", "status": "running"}


@app.post("/consultation/start")
def start_consultation(request: StartConsultationRequest):
    """Démarre une consultation et retourne la première question."""
    try:
        thread_id = str(uuid.uuid4())
        config = {"configurable": {"thread_id": thread_id}}

        initial_state = {
            "patient_info": request.patient_info,
            "patient_answers": [],
            "question_count": 0,
        }

        # Lancer le graphe — va s'arrêter au premier interrupt()
        list(graph.stream(initial_state, config, stream_mode="values"))

        # Récupérer le message d'interruption (la première question)
        state = graph.get_state(config)
        interrupt_msg = None
        if state.tasks:
            for task in state.tasks:
                if hasattr(task, 'interrupts') and task.interrupts:
                    interrupt_msg = task.interrupts[0].value

        if not interrupt_msg:
            interrupt_msg = "❓ Question 1/5 : Quel est votre symptôme principal et depuis combien de jours ?"

        return {
            "thread_id": thread_id,
            "message": interrupt_msg,
            "question_count": 0,
            "status": "waiting_patient_answer"
        }

    except Exception as e:
        print(f"[ERROR start] {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/consultation/answer")
def submit_answer(request: ResumeRequest):
    """Soumet la réponse du patient et retourne la question suivante ou la synthèse."""
    config = {"configurable": {"thread_id": request.thread_id}}

    try:
        # Reprendre le graphe avec la réponse du patient
        list(graph.stream(
            Command(resume=request.user_message),
            config,
            stream_mode="values"
        ))

        state = graph.get_state(config)
        state_values = state.values
        question_count = len(state_values.get("patient_answers", []))

        # Chercher message d'interruption
        interrupt_msg = None
        if state.tasks:
            for task in state.tasks:
                if hasattr(task, 'interrupts') and task.interrupts:
                    interrupt_msg = task.interrupts[0].value

        # Synthèse disponible → attendre médecin
        if state_values.get("diagnostic_summary"):
            return {
                "thread_id": request.thread_id,
                "message": "✅ Synthèse clinique générée. En attente de la revue du médecin.",
                "status": "waiting_physician",
                "diagnostic_summary": state_values.get("diagnostic_summary", ""),
                "interim_care": state_values.get("interim_care", ""),
            }

        # Question suivante
        return {
            "thread_id": request.thread_id,
            "message": interrupt_msg or f"❓ Question {question_count + 1}/5",
            "question_count": question_count,
            "status": "waiting_patient_answer"
        }

    except Exception as e:
        print(f"[ERROR answer] {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/consultation/physician")
def physician_review(request: PhysicianReviewRequest):
    """Soumet le traitement du médecin et génère le rapport final."""
    try:
        config = {"configurable": {"thread_id": request.thread_id}}

        # Reprendre avec la réponse du médecin
        list(graph.stream(
            Command(resume=request.physician_treatment),
            config,
            stream_mode="values"
        ))

        state = graph.get_state(config)
        state_values = state.values
        final_report = state_values.get("final_report", "")

        # Si rapport pas encore généré, continuer le graphe
        if not final_report:
            list(graph.stream(None, config, stream_mode="values"))
            state = graph.get_state(config)
            final_report = state.values.get("final_report", "Rapport en cours de génération...")

        return {
            "thread_id": request.thread_id,
            "status": "completed",
            "final_report": final_report,
            "message": "Rapport final généré avec succès."
        }

    except Exception as e:
        print(f"[ERROR physician] {e}")
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/consultation/{thread_id}")
def get_consultation(thread_id: str):
    try:
        config = {"configurable": {"thread_id": thread_id}}
        state = graph.get_state(config)
        if not state:
            raise HTTPException(status_code=404, detail="Session introuvable")
        return {"thread_id": thread_id, "state": state.values}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/consultation/{thread_id}/report")
def get_report(thread_id: str):
    try:
        config = {"configurable": {"thread_id": thread_id}}
        state = graph.get_state(config)
        if not state:
            raise HTTPException(status_code=404, detail="Session introuvable")
        final_report = state.values.get("final_report", "")
        if not final_report:
            raise HTTPException(status_code=404, detail="Rapport pas encore généré")
        return {"thread_id": thread_id, "final_report": final_report}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))