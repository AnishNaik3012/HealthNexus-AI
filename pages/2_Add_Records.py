import streamlit as st
from datetime import date
from backend import ClinicalBackend

st.set_page_config(
    page_title="Nexus Intelligence | Operations", 
    page_icon="🧬", 
    layout="wide"
)

def main():
    backend = ClinicalBackend()
    st.markdown(backend.get_styles(), unsafe_allow_html=True)
    
    st.markdown("""
        <div class="bento-card" style="margin-bottom: 30px; border-top: 5px solid var(--nexus-accent);">
            <h1 style="margin: 0; font-size: 2.5rem; background: linear-gradient(135deg, #fff, #34d399); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">OPERATIONS CENTER</h1>
            <p style="color: var(--nexus-muted); margin-top: 5px; font-weight: 600; text-transform: uppercase; letter-spacing: 0.15em;">Subject Node Initialization</p>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="bento-card">', unsafe_allow_html=True)
    st.subheader("Initialize New Subject Node")
    with st.form("new_patient_form", border=False):
        c1, c2 = st.columns(2)
        with c1:
            first_name = st.text_input("GIVEN NAME")
            gender = st.selectbox("BIOLOGICAL SEX", ["Male", "Female", "Other"])
            email = st.text_input("COMMUNICATION CHANNEL (EMAIL)")
        with c2:
            last_name = st.text_input("SURNAME")
            dob = st.date_input("TEMPORAL ORIGIN (DOB)", date(1980, 1, 1))
            phone = st.text_input("SIGNAL ID (PHONE)")
        
        address = st.text_area("GEOGRAPHICAL COORDINATES (ADDRESS)")
        submitted = st.form_submit_button("INITIALIZE REGISTRY")
        
        if submitted:
            if first_name and last_name:
                patient_id = backend.add_patient(first_name, last_name, gender, dob.isoformat(), phone, email, address)
                if patient_id:
                    st.success(f"SUBJECT NODE {patient_id} INITIALIZED SUCCESSFULLY.")
                else:
                    st.error("REGISTRY INITIALIZATION FAILED: SYSTEM OVERLOAD.")
            else:
                st.error("INCOMPLETE DATA DETECTED.")
    st.markdown('</div>', unsafe_allow_html=True)

if __name__ == "__main__":
    main()
