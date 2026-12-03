import streamlit as st

st.set_page_config(page_title="Proyecto Final de IA", page_icon=":material/home:", layout="wide")

# Context Section
context_page = st.Page(
        "views/context.py", 
        title="1. Context", 
        icon=":material/home:", 
        default=True
    )

# Data Analysis section
general_eda_page = st.Page(
        "views/general_eda.py", 
        title="2.1 General Data Exploration", 
        icon=":material/chart_data:"
    )

scatter_eda_page = st.Page(
        "views/scatter_eda.py", 
        title="2.2 Target Data Exploration", 
        icon=":material/chart_data:"
    )

# Machine Learning Section
model_page = st.Page(
        "views/model.py",
        title="3. Model Evaluation",
        icon=":material/model_training:"
        )
demo_page = st.Page(
        "views/live_demo.py", 
        title="4. Live Predictions Demo", 
        icon=":material/play_circle:"
        )

pg = st.navigation(
        {
            "1. PROJECT": [context_page],
            "2. DATA EXPLORATION" :[general_eda_page, scatter_eda_page],
            "3. MACHINE LEARNING" :[model_page, demo_page],
        }, position="sidebar"
        )
pg.run()
