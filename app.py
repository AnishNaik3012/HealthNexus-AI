import streamlit as st
import pandas as pd
import plotly.express as px
from database import init_database
from backend import ClinicalBackend

st.set_page_config(
    page_title="HealthNexus AI | Intelligence HUB", 
    page_icon="🧬", 
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    # Initialize DB on first load
    init_database()
    
    backend = ClinicalBackend()
    st.markdown(backend.get_styles(), unsafe_allow_html=True)
    
    # Custom Sidebar Branding
    st.sidebar.markdown("""
        <div style="padding: 20px; text-align: center; margin-bottom: 20px;">
            <h1 style="font-size: 1.5rem; margin: 0; background: linear-gradient(135deg, #fff, #818cf8); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">NEXUS CORE</h1>
            <p style="font-size: 0.7rem; color: var(--nexus-muted); text-transform: uppercase; letter-spacing: 0.2em;">Intelligence HUB</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Sidebar Patient Selection
    st.sidebar.header("SELECT SUBJECT")
    all_patients = backend.get_all_patients()
    
    if all_patients.empty:
        st.sidebar.warning("Node Empty: No subjects found.")
        st.stop()
        
    patient_options = all_patients.apply(
        lambda x: f"{x['patient_id']} - {x['first_name']} {x['last_name']}", axis=1
    )
    selected_option = st.sidebar.selectbox("Active Protocol", patient_options)
    patient_id = selected_option.split(" - ")[0]
    
    # Get Data
    patient = backend.get_patient_details(patient_id)
    labs = backend.get_patient_labs(patient_id)
    meds = backend.get_patient_medications(patient_id)
    
    # --- MAIN HUD LAYOUT ---
    
    # Top Section: Subject HUD
    if patient:
        st.markdown(f"""
        <div class="bento-card" style="margin-bottom: 30px; border-left: 5px solid var(--nexus-primary);">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <h2 style="margin: 0; font-size: 2.5rem; color: #fff;">{patient['first_name']} {patient['last_name']}</h2>
                    <div style="display: flex; gap: 15px; margin-top: 10px;">
                        <span style="color: var(--nexus-primary); font-weight: 700; font-family: 'JetBrains Mono'; font-size: 0.9rem;">ID: #{patient['patient_id']}</span>
                        <span style="color: var(--nexus-muted);">|</span>
                        <span style="color: var(--nexus-accent); font-weight: 700; font-size: 0.9rem;">STATUS: STABLE</span>
                    </div>
                </div>
                <div style="display: flex; gap: 40px; text-align: center;">
                    <div>
                        <div class="hud-label">Age</div>
                        <div class="hud-value">{patient['age']}</div>
                    </div>
                    <div>
                        <div class="hud-label">Sex</div>
                        <div class="hud-value">{patient['gender'][0]}</div>
                    </div>
                    <div>
                        <div class="hud-label">Protocol</div>
                        <div class="hud-value" style="color: var(--nexus-primary); font-size: 1.2rem;">RAG-V3</div>
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Grid System for Body
        col_main, col_side = st.columns([2.5, 1])
        
        with col_main:
            # --- INTELLIGENCE ENGINE (Centerpiece) ---
            st.markdown("""
                <div class="bento-card" style="margin-bottom: 30px; background: rgba(99, 102, 241, 0.05);">
                    <div style="display: flex; align-items: center; gap: 15px; margin-bottom: 20px;">
                        <div style="width: 12px; height: 12px; border-radius: 50%; background: var(--nexus-primary); box-shadow: 0 0 10px var(--nexus-primary);"></div>
                        <h3 style="margin: 0; font-size: 1.2rem; letter-spacing: 0.1em; color: var(--nexus-primary);">NEXUS INTELLIGENCE QUERY</h3>
                    </div>
            """, unsafe_allow_html=True)
            
            query = st.text_input("Consult Subject Record:", placeholder="e.g. 'Analyze BP trends vs medical dosage'...")
            
            if query:
                with st.status("Initializing Neural Decryption...", expanded=True) as status:
                    st.write("Fetching record slices...")
                    response, df_trend = backend.run_analysis_query(query, patient_id)
                    st.markdown(f"""
                        <div style="margin-top: 20px; border-radius: 16px; background: rgba(0,0,0,0.3); padding: 25px; border: 1px solid var(--nexus-border); line-height: 1.7; color: #e5e7eb;">
                            {response}
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if df_trend is not None and not df_trend.empty:
                        st.write("Synthesizing longitudinal trend...")
                        fig_ai = px.line(df_trend, x='result_date', y='value', color='test_name', markers=True,
                                        color_discrete_sequence=['#818cf8', '#34d399', '#f43f5e', '#fbbf24'])
                        fig_ai.update_layout(
                            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                            font_color='#f3f4f6', margin=dict(l=0, r=0, t=30, b=0),
                            xaxis=dict(showgrid=False), yaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                            height=350, legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                        )
                        st.plotly_chart(fig_ai, use_container_width=True)
                        
                    status.update(label="Analysis Synapse Ready", state="complete")
            
            st.markdown("</div>", unsafe_allow_html=True)
            
            # --- TREND ANALYTICS ---
            st.markdown('<div class="bento-card">', unsafe_allow_html=True)
            st.markdown('<h3 style="margin-bottom: 20px; color: var(--nexus-accent);">BIOMETRIC TELEMETRY</h3>', unsafe_allow_html=True)
            
            labs_df = backend.get_patient_labs(patient_id)
            if not labs_df.empty:
                test_types = labs_df['test_name'].unique()
                selected_test = st.selectbox("TELEMETRY CHANNEL", test_types)
                filtered_labs = labs_df[labs_df['test_name'] == selected_test].sort_values('result_date')
                
                fig = px.line(filtered_labs, x='result_date', y='value', markers=True,
                              color_discrete_sequence=['#818cf8'])
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                    font_color='#f3f4f6', margin=dict(l=0, r=0, t=20, b=0),
                    xaxis=dict(showgrid=False), yaxis=dict(gridcolor='rgba(255,255,255,0.05)'),
                    height=300
                )
                st.plotly_chart(fig, use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

        with col_side:
            # --- QUICK STATS (BENTO SIDE) ---
            st.markdown(f"""
                <div class="bento-card" style="margin-bottom: 20px;">
                    <h4 class="hud-label">Primary Diagnosis</h4>
                    <div style="font-size: 1.1rem; font-weight: 700; color: #fff;">{patient['primary_diagnosis']}</div>
                </div>
                
                <div class="bento-card" style="margin-bottom: 20px; border-top: 2px solid var(--nexus-accent);">
                    <h4 class="hud-label">Active Medications</h4>
                    <div style="font-size: 2.5rem; font-weight: 800; color: var(--nexus-accent);">{len(meds[meds['status'] == 'Active'])}</div>
                </div>
                
                <div class="bento-card">
                    <h4 class="hud-label">Upcoming Proto-Nodes</h4>
                    <div style="color: var(--nexus-muted); font-size: 0.9rem;">
                        No pending appointments detected in next 72H.
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Detailed Tabs in Sidebar area or bottom
            st.markdown("<br>", unsafe_allow_html=True)
            with st.expander("📝 CORE MEDICAL LOG"):
                st.dataframe(meds[['medication_name', 'status', 'start_date']], use_container_width=True)

if __name__ == "__main__":
    main()
