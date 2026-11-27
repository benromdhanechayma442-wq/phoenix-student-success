import json
from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Repérage du risque d'échec", page_icon="🎓", layout="centered")
MODEL_PATH=Path(__file__).parent / "model.joblib"

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

st.title("🎓 Repérage précoce du risque d'échec")
st.caption("Projet Machine Learning — Student Performance (portugais, UCI)")
st.warning("Cette application est une démonstration pédagogique. Elle ne remplace pas l'évaluation humaine et ne doit pas servir à sanctionner ou prendre une décision automatique.")

if not MODEL_PATH.exists():
    st.error("Le fichier model.joblib est absent. Exécutez le Notebook 3 et placez le modèle exporté à côté de app.py.")
    st.stop()
try:
    model=load_model()
except Exception as exc:
    st.error(f"Impossible de charger le modèle. Vérifiez la version scikit-learn et model.joblib. Détail : {exc}")
    st.stop()

with st.form("profil_eleve"):
    st.subheader("Informations de l'élève (début d'année)")
    col1,col2=st.columns(2)
    with col1:
        school=st.selectbox("Établissement",["GP","MS"],help="Codes des établissements du jeu de données")
        age=st.number_input("Âge",min_value=15,max_value=22,value=16,step=1)
        address=st.selectbox("Zone de résidence",["U","R"],format_func=lambda x:{"U":"Urbaine","R":"Rurale"}[x])
        famsize=st.selectbox("Taille de la famille",["GT3","LE3"],format_func=lambda x:{"GT3":"> 3 personnes","LE3":"≤ 3 personnes"}[x])
        Pstatus=st.selectbox("Parents",["T","A"],format_func=lambda x:{"T":"Ensemble","A":"Séparés"}[x])
        Medu=st.select_slider("Niveau d'études de la mère (0–4)",options=[0,1,2,3,4],value=2)
        Fedu=st.select_slider("Niveau d'études du père (0–4)",options=[0,1,2,3,4],value=2)
        Mjob=st.selectbox("Profession de la mère",["teacher","health","services","at_home","other"])
        Fjob=st.selectbox("Profession du père",["teacher","health","services","at_home","other"])
        reason=st.selectbox("Motif du choix du lycée",["home","reputation","course","other"])
        guardian=st.selectbox("Tuteur",["mother","father","other"])
        traveltime=st.select_slider("Temps de trajet (1–4)",options=[1,2,3,4],value=1)
        studytime=st.select_slider("Temps d'étude hebdomadaire (1–4)",options=[1,2,3,4],value=2)
        failures=st.select_slider("Échecs scolaires passés (0–3)",options=[0,1,2,3],value=0)
    with col2:
        schoolsup=st.selectbox("Soutien scolaire",["no","yes"])
        famsup=st.selectbox("Soutien familial",["no","yes"])
        paid=st.selectbox("Cours payants",["no","yes"])
        activities=st.selectbox("Activités extra-scolaires",["no","yes"])
        nursery=st.selectbox("A fréquenté la maternelle",["no","yes"])
        higher=st.selectbox("Souhaite poursuivre des études supérieures",["yes","no"])
        internet=st.selectbox("Accès Internet à domicile",["yes","no"])
        romantic=st.selectbox("Relation amoureuse",["no","yes"])
        famrel=st.select_slider("Qualité des relations familiales (1–5)",options=[1,2,3,4,5],value=4)
        freetime=st.select_slider("Temps libre après l'école (1–5)",options=[1,2,3,4,5],value=3)
        goout=st.select_slider("Sorties avec amis (1–5)",options=[1,2,3,4,5],value=3)
        Dalc=st.select_slider("Consommation d'alcool en semaine (1–5)",options=[1,2,3,4,5],value=1)
        Walc=st.select_slider("Consommation d'alcool le week-end (1–5)",options=[1,2,3,4,5],value=1)
        health=st.select_slider("État de santé déclaré (1–5)",options=[1,2,3,4,5],value=4)
        absences=st.number_input("Absences (0–32)",min_value=0,max_value=32,value=0,step=1)
    submitted=st.form_submit_button("Évaluer le profil",type="primary")

if submitted:
    row=pd.DataFrame([locals_data for locals_data in [{
      "school":school,"age":age,"address":address,"famsize":famsize,"Pstatus":Pstatus,
      "Medu":Medu,"Fedu":Fedu,"Mjob":Mjob,"Fjob":Fjob,"reason":reason,"guardian":guardian,
      "traveltime":traveltime,"studytime":studytime,"failures":failures,"schoolsup":schoolsup,
      "famsup":famsup,"paid":paid,"activities":activities,"nursery":nursery,"higher":higher,
      "internet":internet,"romantic":romantic,"famrel":famrel,"freetime":freetime,"goout":goout,
      "Dalc":Dalc,"Walc":Walc,"health":health,"absences":absences
    }]])
    pred=int(model.predict(row)[0])
    probability=float(model.predict_proba(row)[0,1]) if hasattr(model,"predict_proba") else None
    st.divider()
    if pred==1:
        st.error("Le modèle signale un risque d'échec (classe prédite : échec).")
    else:
        st.success("Le modèle prédit une réussite (classe prédite : réussite).")
    if probability is not None:
        st.metric("Score estimé d'échec (non calibré)",f"{probability:.1%}")
        st.caption("Ce score issu de predict_proba n’a pas fait l’objet d’une calibration probabiliste.")
        st.progress(min(max(probability,0.0),1.0))
    st.info("Suggestion : discuter du profil avec l'élève et, si pertinent, proposer un accompagnement. La prédiction est incertaine et ne constitue pas un diagnostic.")
    st.caption("Modèle de classification; le seuil de décision par défaut du classifieur est utilisé. Les performances hors du dataset d'origine ne sont pas garanties.")
