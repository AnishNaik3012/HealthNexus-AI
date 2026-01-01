# HealthNexus AI v3.0 | Intelligence Hub

HealthNexus AI is a premium, state-of-the-art clinical intelligence platform. It leverages a custom **Neural RAG (Retrieval-Augmented Generation)** engine to provide deterministic, high-fidelity insights from patient records without hallucinations.

## 🚀 Key Features

- **Aurora Dark Bento UI**: A custom-engineered interface inspired by premium apps like Netflix and YouTube, featuring a high-poly HUD and translucent "glass" surfaces.
- **Neural Intelligence Engine**: Advanced natural language consultation with deterministic date filtering ("past 1 month", "since last year").
- **Biometric Telemetry**: Interactive, real-time longitudinal trend visualization using Plotly, integrated directly into AI query responses.
- **Subject Node Registry**: Streamlined operations for initializing new subjects into the clinical core database.
- **Deterministic RAG**: Fact-based retrieval from a private SQLite clinical node (`health_nexus_v3.db`).

## 🛠️ Technical Stack

- **Frontend**: Streamlit with custom CSS Injection (Nexus-Core Design System).
- **Backend**: Python-based Clinical Infrastructure.
- **Data Engine**: Pandas & SQL-based deterministic retrieval.
- **Visuals**: Plotly Express for telemetry.
- **Database**: SQLite with high-density synthetic clinical data.

## ⚙️ Installation & Operation

1. **Navigate to the core directory**:
   ```bash
   cd clinical-chatbot/clinical-chatbot
   ```

2. **Initialize the Hub**:
   ```bash
   python -m streamlit run app.py
   ```

3. **Consult the AI**:
   Use the search bar on the main dashboard to ask questions like:
   - *"Analyze BP trends of previous 1 months"*
   - *"Show glucose progression for the past year"*
   - *"List active medications for this subject"*

---


