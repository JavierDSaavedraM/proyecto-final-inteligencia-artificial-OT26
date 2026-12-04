import streamlit as st
from datetime import date

st.title("Artificial Intelligence Final Exam")
today = date.today()

with st.container(border=True):
    col1, col2 = st.columns(2)

    with col1:
        st.markdown( """
            **Authors**:
              - Javier Djorkaef Saavedra Mendiola 624198 ITC
              - Diego Bruno Jiménez  Velázquez 673609 IMT
            """)
    with col2:
        st.write(f"Date: {today}")
    st.subheader("Honor Pledge")
    st.write("We hereby affirm that we have done this activity with academic integrity.")
    st.subheader("References")
    st.caption( "Jadikar, M. (2021). Gas-Turbine CO and NOx Emission Data. https://www.kaggle.com/datasets/muniryadi/gasturbine-co-and-nox-emission-data")


st.subheader("Project objectives")
st.markdown(
        """ 
    This project explores whether environmental measurements around a gas
    turbine can be used to estimate the amount of energy it produces, as well as two emissions outputs: **carbon monoxide (CO)** and **nitrogen oxides (NOX)**.

    The dataset contains measurements associated with gas-turbine electricity
    generation in Turkey. The initial modelling experiment uses three environmental
    inputs and other process variables that were measured on the turbine.
        """
)

c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**Predict TEY**")
    st.write("Estimate Turbine Energy Yield from the environmental and turbine conditions")
with c2:
    st.markdown("**Predict NOX**")
    st.write("Estimate nitrogen oxides emissions from environmental conditions.")
with c3:
    st.markdown("**Predict CO**")
    st.write("Estimate carbon monoxide emissions from environmental conditions.")

st.subheader("Variables used in the experiment")
st.dataframe(
    {
        "Variable": [ "AT", "AP", "AH", "AFDP", "GTEP", "TIT", "TAT", "CDP", "TEY", "CO", "NOX"],
        "Meaning": [
            "Ambient temperature",
            "Ambient pressure",
            "Ambient humidity",
            "Air filter difference pressure", 
            "Gas turbine exhaust pressure ",
            "Turbine inlet temperature", 
            "Turbine after temperature ", 
            "Compressor discharge pressure",
            "Turbine energy yield (target)",
            "Carbon monoxide (target)",
            "Nitrogen oxides (target)",
        ],
        "Role": [
        "Input", "Input", "Input", "Input", "Input", "Input", "Input", "Input", 
        "Prediction target", "Prediction target", "Prediction target"],
    },
    hide_index=True)

st.info(
    "For the TEY it avoids CO and NOX. "
    "For the CO and NOX it avoids also includes TEY. "
    "It compares multiple linear regression with degree-3 polynomial regression."
)

