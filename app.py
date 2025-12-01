# app.py – LOYERAI LUXE 2025 (Accueil + Estimateur dans un seul fichier)

import streamlit as st
import pandas as pd
import joblib
import json

# ================= CONFIG GÉNÉRALE =================
st.set_page_config(
    page_title="LoyerAI – Estimation de loyer en Allemagne",
    page_icon="🏠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ================= CSS PROFESSIONNEL LUXE =================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

    .stApp {
        background: #0d1117;
        color: #e6edf3;
        font-family: 'Inter', sans-serif;
    }

    /* Hero */
    .hero-title {
        font-size: 5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #ffd700, #f0e6d2, #ffd700);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -2px;
        margin-bottom: 0.5rem;
    }
    .hero-subtitle {
        font-size: 1.5rem;
        text-align: center;
        opacity: 0.85;
        max-width: 900px;
        margin: 2rem auto 4rem;
        line-height: 1.5;
    }

    /* Stat cards */
    .stat-card {
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,215,0,0.15);
        border-radius: 20px;
        padding: 2rem 1rem;
        text-align: center;
        backdrop-filter: blur(12px);
        transition: all 0.4s;
    }
    .stat-card:hover {
        border-color: rgba(255,215,0,0.5);
        transform: translateY(-8px);
    }
    .stat-number {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(90deg, #ffd700, #f5d000);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    /* Cards form */
    .card {
        background: rgba(255,255,255,0.03);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255,215,0,0.15);
        backdrop-filter: blur(12px);
        box-shadow: 0 10px 40px rgba(0,0,0,0.3);
        transition: all 0.4s;
        margin-bottom: 2rem;
    }
    .card:hover {
        border-color: rgba(255,215,0,0.4);
        transform: translateY(-5px);
    }

    /* Result */
    .result {
        font-size: 6.5rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(90deg, #ffd700, #f5d000, #ffd700);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }

    /* Buttons */
    .big-button {
        background: linear-gradient(135deg, #1e3a8a, #3b82f6);
        color: white;
        padding: 18px 60px;
        font-size: 1.5rem;
        font-weight: 600;
        border-radius: 50px;
        text-align: center;
        box-shadow: 0 15px 40px rgba(59,130,246,0.4);
        margin: 2rem 0;
        width: 100%;
    }

    /* Footer */
    .footer {
        text-align:center;
        padding:4rem 0 2rem;
        opacity:0.6;
        font-size:0.95rem;
    }
</style>
""", unsafe_allow_html=True)

# ================= CHARGEMENT MODÈLE =================
@st.cache_resource
def load_assets():
    model = joblib.load("best_lasso_model.joblib")
    with open("feature_options.json", "r", encoding="utf-8") as f:
        opts = json.load(f)
    return model, opts

model, opts = load_assets()

# ================= PAGE D'ACCUEIL =================
if 'show_estimator' not in st.session_state:
    st.session_state.show_estimator = False

if not st.session_state.show_estimator:
    # Hero
    col1, col2, col3 = st.columns([1,3,1])
    with col2:
        st.image("https://img.icons8.com/fluency-systems-regular/120/ffd700/home.png", width=120)
        st.markdown("<h1 class='hero-title'>LoyerAI</h1>", unsafe_allow_html=True)
        st.markdown("<p class='hero-subtitle'>L’estimation de loyer la plus précise d’Allemagne<br>268 000 annonces réelles • Modèle Lasso • R² = 0.832</p>", unsafe_allow_html=True)

    # Stats
    c1, c2, c3, c4 = st.columns(4, gap="large")
    with c1:
        st.markdown("<div class='stat-card'><div class='stat-number'>268k</div>Annonces analysées</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<div class='stat-card'><div class='stat-number'>0.832</div>Score R²</div>", unsafe_allow_html=True)
    with c3:
        st.markdown("<div class='stat-card'><div class='stat-number'>16</div>Régions</div>", unsafe_allow_html=True)
    with c4:
        st.markdown("<div class='stat-card'><div class='stat-number'>100%</div>Gratuit & Open source</div>", unsafe_allow_html=True)

    # Bouton pour aller à l’estimateur
    if st.button("Commencer l’estimation maintenant", use_container_width=True):
        st.session_state.show_estimator = True
        st.rerun()

else:
    # ================= ESTIMATEUR =================
    st.markdown("### Estimation du loyer", unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="large")

    with c1:
        st.markdown("<div class='card'>### Localisation</div>", unsafe_allow_html=True)
        grande_region = st.selectbox("Grande Région", sorted(opts["Grande_region"]))
        villes = opts["villes_par_region"].get(grande_region, [])
        ville = st.selectbox("Ville", sorted(villes))

        st.markdown("<div class='card'>### Surface & Pièces</div>", unsafe_allow_html=True)
        superficie = st.slider("Superficie (m²)", 20, 300, 90, step=5)
        nb_pieces = st.selectbox("Nombre de pièces", [1,1.5,2,2.5,3,3.5,4,4.5,5,6,7,8,9,10], index=4)

    with c2:
        st.markdown("<div class='card'>### Équipements</div>", unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            balcon = st.checkbox("Balcon", True)
            ascenseur = st.checkbox("Ascenseur")
        with col_b:
            jardin = st.checkbox("Jardin")
            cuisine_equipee = st.checkbox("Cuisine équipée", True)

        st.markdown("<div class='card'>### État & Confort</div>", unsafe_allow_html=True)
        etat_general = st.selectbox("État général", opts["Etat_general"])
        qualite_interieure = st.selectbox("Qualité intérieure", opts["Qualite_interieure"])
        animaux_autorises = st.selectbox("Animaux autorisés", opts["Animaux_autorises"])
        type_chauffage = st.selectbox("Type de chauffage", opts["Type_chauffage"])
        annee_construction = st.slider("Année de construction", 1900, 2025, 1995)

    if st.button("Estimer le loyer", type="primary", use_container_width=True):
        with st.spinner("Analyse en cours..."):
            data = {
                "Grande_region": grande_region, "Ville": ville, "Quartier": "Inconnu",
                "Superficie": superficie, "Nb_pieces": float(nb_pieces),
                "Etage": 2.0, "Nb_etages_total": 5.0,
                "Balcon": balcon, "Jardin": jardin, "Ascenseur": ascenseur,
                "Etat_general": etat_general, "Qualite_interieure": qualite_interieure,
                "Animaux_autorises": animaux_autorises, "Cuisine_equipee": cuisine_equipee,
                "Type_chauffage": type_chauffage, "Annee_construction": float(annee_construction),
                "Loyer_hors_charges": 800.0, "Code_postal": 10115, "Equipements": None
            }
            prediction = model.predict(pd.DataFrame([data]))[0]

        st.balloons()
        st.markdown(f"<div class='result'>{prediction:,.0f} €</div>", unsafe_allow_html=True)
        st.markdown("<p style='text-align:center; font-size:2rem; opacity:0.8; margin-top:-20px;'>Loyer total par mois</p>", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1: st.metric("Fourchette basse", f"{prediction*0.85:,.0f} €", "-15%")
        with col2: st.metric("Prix cible", f"{prediction:,.0f} €", "IA")
        with col3: st.metric("Fourchette haute", f"{prediction*1.15:,.0f} €", "+15%")

    if st.button("Retour à l'accueil"):
        st.session_state.show_estimator = False
        st.rerun()

# ================= FOOTER =================
st.markdown("""
<div class='footer'>
    LoyerAI © 2025 • Open source • Données ImmobilienScout24
</div>
""", unsafe_allow_html=True)
