"""
app.py — MediAgent AI · Hadri Anass · Design Premium Dark
"""
import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="MediAgent AI · Hadri Anass",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: #0f1117 !important;
    font-family: 'Inter', sans-serif !important;
}
#MainMenu, footer, header,
[data-testid="stToolbar"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"] { display: none !important; }

/* ── TOPBAR ── */
.topbar {
    display: flex; align-items: center; justify-content: space-between;
    padding: 18px 40px;
    background: #161b27;
    border-bottom: 1px solid #1e2a3a;
}
.logo { display: flex; align-items: center; gap: 12px; }
.logo-box {
    width: 40px; height: 40px;
    background: linear-gradient(135deg, #2563eb, #0ea5e9);
    border-radius: 10px;
    display: flex; align-items: center; justify-content: center;
    font-size: 20px;
}
.logo-name { font-size: 20px; font-weight: 800; color: #fff; letter-spacing: -0.5px; }
.logo-name span { color: #38bdf8; }
.topbar-center { font-size: 14px; color: #64748b; }
.topbar-center b { color: #38bdf8; font-weight: 600; }
.badge {
    display: flex; align-items: center; gap: 7px;
    background: #1e2a3a; border: 1px solid #2a3a50;
    color: #38bdf8; font-size: 12px; font-weight: 500;
    padding: 7px 16px; border-radius: 100px;
}
.badge::before {
    content: ''; width: 7px; height: 7px;
    background: #22c55e; border-radius: 50%;
    animation: pulse 2s infinite;
}
@keyframes pulse { 0%,100%{opacity:1;transform:scale(1)} 50%{opacity:.6;transform:scale(1.3)} }

/* ── HERO ── */
.hero { padding: 50px 40px 30px; }
.hero-tag {
    font-family: 'JetBrains Mono', monospace;
    font-size: 12px; color: #38bdf8;
    letter-spacing: 3px; text-transform: uppercase;
    margin-bottom: 18px;
}
.hero-h1 {
    font-size: 52px; font-weight: 800;
    color: #f1f5f9; letter-spacing: -2px; line-height: 1.08;
    margin-bottom: 16px;
}
.hero-h1 em { color: #38bdf8; font-style: normal; }
.hero-p { font-size: 17px; color: #64748b; line-height: 1.7; max-width: 560px; margin-bottom: 28px; }
.tags { display: flex; gap: 10px; flex-wrap: wrap; }
.tag {
    background: #1e2a3a; border: 1px solid #2a3a50;
    color: #94a3b8; font-size: 12px; font-weight: 500;
    padding: 6px 14px; border-radius: 100px;
}

/* ── STEPPER ── */
.stepper {
    display: flex; align-items: center;
    padding: 0 40px; margin-bottom: 40px;
    max-width: 700px;
}
.s-step { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.s-circle {
    width: 38px; height: 38px; border-radius: 50%;
    border: 2px solid #1e2a3a; background: #161b27;
    display: flex; align-items: center; justify-content: center;
    font-size: 14px; font-weight: 700; color: #334155;
    font-family: 'JetBrains Mono', monospace;
}
.s-circle.on {
    border-color: #2563eb; color: #38bdf8;
    background: rgba(37,99,235,0.12);
    box-shadow: 0 0 0 4px rgba(37,99,235,0.15);
}
.s-circle.done { border-color: #22c55e; background: #22c55e; color: #fff; font-size: 16px; }
.s-lbl { font-size: 11px; color: #475569; font-weight: 500; }
.s-lbl.on { color: #38bdf8; font-weight: 600; }
.s-line { flex: 1; height: 2px; background: #1e2a3a; margin: 0 8px; margin-bottom: 24px; border-radius: 1px; }
.s-line.done { background: #2563eb; }

/* ── CARD ── */
.card {
    background: #161b27; border: 1px solid #1e2a3a;
    border-radius: 18px; padding: 28px; margin-bottom: 16px;
}
.card-top { display: flex; align-items: center; gap: 14px; margin-bottom: 22px; padding-bottom: 18px; border-bottom: 1px solid #1e2a3a; }
.card-ico { width: 42px; height: 42px; background: rgba(37,99,235,0.15); border: 1px solid rgba(37,99,235,0.25); border-radius: 11px; display: flex; align-items: center; justify-content: center; font-size: 18px; }
.card-title { font-size: 17px; font-weight: 700; color: #f1f5f9; }
.card-sub { font-size: 12px; color: #475569; font-family: 'JetBrains Mono', monospace; margin-top: 2px; }

/* ── CHAT ── */
.chat { display: flex; flex-direction: column; gap: 14px; margin-bottom: 16px; }
.msg-a { display: flex; gap: 12px; align-items: flex-start; }
.av { width: 36px; height: 36px; background: linear-gradient(135deg,#2563eb,#0ea5e9); border-radius: 10px; display: flex; align-items: center; justify-content: center; font-size: 16px; flex-shrink: 0; }
.av.u { background: #1e2a3a; border: 1px solid #2a3a50; }
.bubble { background: rgba(37,99,235,0.08); border: 1px solid rgba(37,99,235,0.18); border-radius: 4px 16px 16px 16px; padding: 13px 18px; font-size: 15px; color: #cbd5e1; line-height: 1.65; max-width: 80%; }
.bubble.u { background: #1e2a3a; border-color: #2a3a50; border-radius: 16px 4px 16px 16px; }
.msg-u { display: flex; justify-content: flex-end; gap: 12px; align-items: flex-start; }

/* ── PROGRESS ── */
.prog { margin-bottom: 18px; }
.prog-row { display: flex; justify-content: space-between; margin-bottom: 8px; }
.prog-label { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #475569; text-transform: uppercase; letter-spacing: 1.5px; }
.prog-num { font-family: 'JetBrains Mono', monospace; font-size: 13px; color: #38bdf8; font-weight: 600; }
.prog-bg { height: 4px; background: #1e2a3a; border-radius: 2px; }
.prog-fill { height: 100%; background: linear-gradient(90deg, #2563eb, #38bdf8); border-radius: 2px; }

/* ── SYNTH ── */
.synth {
    background: rgba(37,99,235,0.06);
    border: 1px solid rgba(37,99,235,0.2);
    border-left: 4px solid #2563eb;
    border-radius: 0 14px 14px 0;
    padding: 18px 20px; margin-bottom: 14px;
}
.synth-lbl { font-family: 'JetBrains Mono', monospace; font-size: 10px; color: #38bdf8; letter-spacing: 2px; text-transform: uppercase; margin-bottom: 10px; font-weight: 500; }
.synth-body { font-size: 15px; color: #94a3b8; line-height: 1.8; }

/* ── REPORT ── */
.report { background: #161b27; border: 1px solid #1e2a3a; border-radius: 18px; padding: 30px; }
.rep-top { display: flex; align-items: center; justify-content: space-between; margin-bottom: 22px; padding-bottom: 18px; border-bottom: 1px solid #1e2a3a; }
.rep-title { font-size: 20px; font-weight: 800; color: #f1f5f9; }
.rep-ok { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #22c55e; background: rgba(34,197,94,0.1); border: 1px solid rgba(34,197,94,0.25); padding: 5px 14px; border-radius: 100px; font-weight: 600; letter-spacing: 1px; }
.rep-body { font-size: 15px; color: #94a3b8; line-height: 1.9; white-space: pre-wrap; }

/* ── SIDEBAR ── */
.ag-card { display: flex; align-items: center; gap: 12px; padding: 13px 16px; border-radius: 12px; border: 1px solid #1e2a3a; background: #161b27; margin-bottom: 8px; }
.ag-card.active { border-color: #2563eb; background: rgba(37,99,235,0.08); box-shadow: 0 0 0 3px rgba(37,99,235,0.12); }
.ag-ico { font-size: 20px; }
.ag-name { font-size: 14px; font-weight: 600; color: #e2e8f0; }
.ag-role { font-size: 11px; color: #475569; font-family: 'JetBrains Mono', monospace; margin-top: 2px; }
.ag-dot { width: 7px; height: 7px; border-radius: 50%; background: #1e2a3a; margin-left: auto; }
.ag-dot.on { background: #38bdf8; box-shadow: 0 0 8px rgba(56,189,248,0.6); }

/* ── FOOTER ── */
.footer { margin-top: 60px; padding: 24px 40px; border-top: 1px solid #1e2a3a; background: #161b27; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px; }
.footer-l { font-size: 13px; color: #475569; }
.footer-l b { color: #38bdf8; }
.f-chips { display: flex; gap: 8px; flex-wrap: wrap; }
.f-chip { font-family: 'JetBrains Mono', monospace; font-size: 11px; color: #475569; background: #161b27; border: 1px solid #1e2a3a; padding: 4px 12px; border-radius: 100px; }

/* ── STREAMLIT OVERRIDES ── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea,
.stNumberInput > div > div > input {
    background: #1e2a3a !important;
    border: 1.5px solid #2a3a50 !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 16px !important;
    padding: 14px 18px !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 4px rgba(37,99,235,0.15) !important;
}
.stSelectbox > div > div {
    background: #1e2a3a !important;
    border: 1.5px solid #2a3a50 !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
    font-size: 16px !important;
}
label, .stSelectbox label, .stNumberInput label, .stTextArea label {
    color: #64748b !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    text-transform: uppercase !important;
    letter-spacing: 1.5px !important;
    font-family: 'JetBrains Mono', monospace !important;
    margin-bottom: 8px !important;
}
.stButton > button {
    background: linear-gradient(135deg, #2563eb, #0ea5e9) !important;
    color: #fff !important; border: none !important;
    border-radius: 12px !important;
    padding: 16px 32px !important;
    font-family: 'Inter', sans-serif !important;
    font-weight: 700 !important; font-size: 16px !important;
    width: 100% !important;
    box-shadow: 0 4px 20px rgba(37,99,235,0.35) !important;
    transition: all 0.2s !important;
}
.stButton > button:hover { opacity: 0.9 !important; box-shadow: 0 6px 28px rgba(37,99,235,0.45) !important; }
.stDownloadButton > button {
    background: #1e2a3a !important; border: 1px solid #2a3a50 !important;
    color: #94a3b8 !important; border-radius: 12px !important;
    font-family: 'Inter', sans-serif !important; font-size: 15px !important;
    width: 100% !important; padding: 14px !important;
}
.stForm { background: transparent !important; border: none !important; }
[data-testid="stChatInput"] > div {
    background: #1e2a3a !important;
    border: 1.5px solid #2a3a50 !important;
    border-radius: 14px !important;
}
[data-testid="stChatInput"] textarea {
    color: #f1f5f9 !important; font-size: 16px !important;
    font-family: 'Inter', sans-serif !important;
}
[data-testid="stChatInput"] button {
    background: linear-gradient(135deg,#2563eb,#0ea5e9) !important;
    border-radius: 10px !important;
}
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: #0f1117; }
::-webkit-scrollbar-thumb { background: #2563eb; border-radius: 2px; }
</style>
""", unsafe_allow_html=True)

# Session State
for k, v in {"thread_id": None, "step": "start", "messages": [], "question_count": 0,
              "diagnostic_summary": "", "interim_care": "", "final_report": ""}.items():
    if k not in st.session_state:
        st.session_state[k] = v

def add_msg(role, content):
    st.session_state.messages.append({"role": role, "content": content})

def step_idx():
    return {"start": 0, "questions": 1, "physician": 2, "report": 3}[st.session_state.step]

def stepper():
    steps = ["Patient", "Diagnostic", "Médecin", "Rapport"]
    cur = step_idx()
    html = '<div class="stepper">'
    for i, lbl in enumerate(steps):
        nc = "done" if i < cur else ("on" if i == cur else "")
        lc = "on" if i == cur else ""
        ic = "✓" if i < cur else str(i+1)
        html += f'<div class="s-step"><div class="s-circle {nc}">{ic}</div><div class="s-lbl {lc}">{lbl}</div></div>'
        if i < len(steps)-1:
            html += f'<div class="s-line {"done" if i<cur else ""}"></div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

def render_chat():
    if not st.session_state.messages:
        return
    html = '<div class="chat">'
    for m in st.session_state.messages:
        if m["role"] == "user":
            html += f'<div class="msg-u"><div class="bubble u">{m["content"]}</div><div class="av u">👤</div></div>'
        else:
            av = "👨‍⚕️" if m["role"] == "physician" else "🧬"
            html += f'<div class="msg-a"><div class="av">{av}</div><div class="bubble">{m["content"]}</div></div>'
    html += '</div>'
    st.markdown(html, unsafe_allow_html=True)

# ── TOPBAR
st.markdown("""
<div class="topbar">
  <div class="logo">
    <div class="logo-box">🧬</div>
    <div class="logo-name">Medi<span>Agent</span></div>
  </div>
  <div class="topbar-center">Développé par <b>Hadri Anass</b></div>
  <div class="badge">Système actif</div>
</div>""", unsafe_allow_html=True)

# ── HERO
st.markdown("""
<div class="hero">
  <div class="hero-tag">// Multi-Agent Clinical Workflow</div>
  <div class="hero-h1">Orientation<br>Clinique <em>IA</em></div>
  <div class="hero-p">Système multi-agents intelligent basé sur LangGraph et Groq LLaMA 3.3.
  Collecte, analyse et oriente — avec validation humaine intégrée.</div>
  <div class="tags">
    <span class="tag">LangGraph · LangChain</span>
    <span class="tag">Groq · LLaMA 3.3-70b</span>
    <span class="tag">FastAPI · MCP</span>
    <span class="tag">Human-in-the-Loop</span>
  </div>
</div>""", unsafe_allow_html=True)

stepper()

col_main, col_side = st.columns([2.2, 1], gap="large")

with col_main:

    # ── ÉCRAN 1
    if st.session_state.step == "start":
        st.markdown("""<div class="card"><div class="card-top">
          <div class="card-ico">📋</div>
          <div><div class="card-title">Nouveau dossier patient</div>
          <div class="card-sub">agent::diagnostic_agent → initialize</div></div>
        </div></div>""", unsafe_allow_html=True)

        with st.form("pf"):
            c1, c2 = st.columns(2)
            with c1:
                age = st.number_input("Âge du patient", min_value=1, max_value=120, value=35)
            with c2:
                gender = st.selectbox("Sexe biologique", ["Homme", "Femme", "Autre"])
            chief = st.text_area("Motif de consultation principal",
                placeholder="Ex : Fièvre depuis 3 jours avec toux sèche et fatigue...",
                height=130)
            sub = st.form_submit_button("Démarrer la consultation →")

        if sub and chief:
            info = f"{gender}, {age} ans — {chief}"
            with st.spinner("Initialisation du workflow multi-agents..."):
                try:
                    r = requests.post(f"{API_URL}/consultation/start", json={"patient_info": info})
                    d = r.json()
                    st.session_state.thread_id = d["thread_id"]
                    st.session_state.question_count = 0
                    st.session_state.step = "questions"
                    add_msg("user", f"Patient · {info}")
                    add_msg("agent", d["message"])
                    st.rerun()
                except Exception as e:
                    st.error(f"Erreur : {e}")

    # ── ÉCRAN 2
    elif st.session_state.step == "questions":
        pct = int((st.session_state.question_count / 5) * 100)
        st.markdown(f"""<div class="prog">
          <div class="prog-row">
            <span class="prog-label">collecte_données_cliniques</span>
            <span class="prog-num">{st.session_state.question_count} / 5</span>
          </div>
          <div class="prog-bg"><div class="prog-fill" style="width:{pct}%"></div></div>
        </div>""", unsafe_allow_html=True)

        render_chat()
        ans = st.chat_input("Votre réponse...")
        if ans:
            add_msg("user", ans)
            with st.spinner("Diagnostic Agent en cours..."):
                try:
                    r = requests.post(f"{API_URL}/consultation/answer",
                        json={"thread_id": st.session_state.thread_id, "user_message": ans})
                    if r.status_code != 200:
                        st.error(f"Erreur API : {r.text}")
                    else:
                        d = r.json()
                        if d.get("message"):
                            add_msg("agent", d["message"])
                        st.session_state.question_count += 1
                        if d.get("status") == "waiting_physician":
                            st.session_state.diagnostic_summary = d.get("diagnostic_summary", "")
                            st.session_state.interim_care = d.get("interim_care", "")
                            st.session_state.step = "physician"
                    st.rerun()
                except Exception as e:
                    st.error(f"Erreur : {e}")

    # ── ÉCRAN 3
    elif st.session_state.step == "physician":
        st.markdown("""<div class="card"><div class="card-top">
          <div class="card-ico">👨‍⚕️</div>
          <div><div class="card-title">Validation médicale — Human-in-the-Loop</div>
          <div class="card-sub">agent::physician_review → awaiting_input</div></div>
        </div></div>""", unsafe_allow_html=True)

        if st.session_state.diagnostic_summary:
            st.markdown(f"""<div class="synth">
              <div class="synth-lbl">synthèse_clinique_préliminaire</div>
              <div class="synth-body">{st.session_state.diagnostic_summary}</div>
            </div>""", unsafe_allow_html=True)

        if st.session_state.interim_care:
            st.markdown(f"""<div class="synth">
              <div class="synth-lbl">recommandation_intermédiaire</div>
              <div class="synth-body">{st.session_state.interim_care}</div>
            </div>""", unsafe_allow_html=True)

        with st.form("pf2"):
            treatment = st.text_area("Traitement & conduite à tenir",
                placeholder="Prescription, durée, suivi, examens complémentaires...",
                height=140)
            val = st.form_submit_button("Valider et générer le rapport →")

        if val and treatment:
            add_msg("physician", f"Médecin · {treatment}")
            with st.spinner("Report Agent — génération du rapport final..."):
                try:
                    r = requests.post(f"{API_URL}/consultation/physician",
                        json={"thread_id": st.session_state.thread_id,
                              "physician_treatment": treatment})
                    d = r.json()
                    st.session_state.final_report = d.get("final_report", "")
                    st.session_state.step = "report"
                    st.rerun()
                except Exception as e:
                    st.error(f"Erreur : {e}")

    # ── ÉCRAN 4
    elif st.session_state.step == "report":
        st.markdown("""<div class="card"><div class="card-top">
          <div class="card-ico">📄</div>
          <div><div class="card-title">Rapport d'orientation clinique</div>
          <div class="card-sub">agent::report_agent → completed</div></div>
        </div></div>""", unsafe_allow_html=True)

        if st.session_state.final_report:
            st.markdown(f"""<div class="report">
              <div class="rep-top">
                <div class="rep-title">Rapport Final Généré</div>
                <div class="rep-ok">✓ VALIDATED</div>
              </div>
              <div class="rep-body">{st.session_state.final_report}</div>
            </div>""", unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            st.download_button("⬇  Télécharger le rapport",
                data=st.session_state.final_report,
                file_name=f"mediagent_{st.session_state.thread_id[:8]}.txt",
                mime="text/plain")

        if st.button("＋  Nouvelle consultation"):
            for k in list(st.session_state.keys()):
                del st.session_state[k]
            st.rerun()

# ── SIDEBAR
with col_side:
    cur = st.session_state.step
    agents = [
        ("🎯","Supervisor","workflow_orchestrator", cur=="start"),
        ("🔬","Diagnostic Agent","clinical_analysis", cur=="questions"),
        ("👨‍⚕️","Physician Review","human_in_the_loop", cur=="physician"),
        ("📄","Report Agent","report_generator", cur=="report"),
    ]
    st.markdown("""<div class="card"><div class="card-top">
      <div class="card-ico">⚙️</div>
      <div><div class="card-title">Agents actifs</div>
      <div class="card-sub">langgraph::workflow</div></div>
    </div></div>""", unsafe_allow_html=True)

    for ico, name, role, active in agents:
        ac = "active" if active else ""
        dot = "on" if active else ""
        st.markdown(f"""<div class="ag-card {ac}">
          <div class="ag-ico">{ico}</div>
          <div><div class="ag-name">{name}</div><div class="ag-role">{role}</div></div>
          <div class="ag-dot {dot}"></div>
        </div>""", unsafe_allow_html=True)

    if st.session_state.thread_id:
        st.markdown(f"""<div style="margin-top:14px;padding:12px 16px;
            background:#1e2a3a;border:1px solid #2a3a50;border-radius:12px;">
          <div style="font-family:'JetBrains Mono',monospace;font-size:10px;
              color:#475569;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:6px">Session ID</div>
          <div style="font-family:'JetBrains Mono',monospace;font-size:11px;
              color:#38bdf8;word-break:break-all">{st.session_state.thread_id}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("""<div style="margin-top:10px;padding:12px 16px;
        background:rgba(234,179,8,0.06);border:1px solid rgba(234,179,8,0.2);border-radius:12px;">
      <div style="font-size:12px;color:rgba(234,179,8,0.7);line-height:1.7;">
        🎓 Projet académique<br>Ce système ne remplace pas un professionnel de santé.
      </div>
    </div>""", unsafe_allow_html=True)

# ── FOOTER
st.markdown("""
<div class="footer">
  <div class="footer-l"><b>Hadri Anass</b> · MediAgent AI · Système Multi-Agents · 2026</div>
  <div class="f-chips">
    <span class="f-chip">LangGraph</span>
    <span class="f-chip">Groq LLaMA 3.3</span>
    <span class="f-chip">FastAPI</span>
    <span class="f-chip">MCP Protocol</span>
    <span class="f-chip">HITL</span>
    <span class="f-chip">Streamlit</span>
  </div>
</div>""", unsafe_allow_html=True)