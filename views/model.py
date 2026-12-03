import streamlit as st
from services.model import train_models

st.title("Model Training & Results")
st.write(
    "Train and compare multiple linear regression, degree-3 polynomial and XGBoost"
    "regression for CO, NOX and TEY."
)

with st.container(border=True):
    st.caption("Inputs: Both Ambiental and Process variables. Targets: TEY, CO, NOX.")

with st.spinner("Training and evaluating models..."):
    try:
        results, best_models, residuals = train_models()
        st.session_state["training_results"] = results
        st.session_state["best_models"] = best_models
        st.session_state["residuals"] = residuals
        st.success("Training completed. Best models were saved.")
    except Exception as exc:
        st.error(str(exc))

if "training_results" in st.session_state:
    with st.container(border=True):
        st.subheader("Model comparison")
        st.dataframe(
            st.session_state["training_results"].round(4),
            width='stretch',
            hide_index=True,
        )
    with st.container(border=True):
        st.subheader("Best model per target")
        st.dataframe(
            st.session_state["best_models"].round(4),
            width='stretch',
            hide_index=True,
        )
    with st.container(border=True):
        st.subheader("Residual Analysis")
        residuals = st.session_state["residuals"]
        st.write(
            "Residuals represent the difference between actual and "
            "predicted values for the best model selected for each target."
        )
        # Display residual values
        st.dataframe( residuals.round(4), width="stretch", hide_index=True,)
        # Residual plot
        st.subheader("Residual Plot")
        for target in residuals["Target"].unique():
            target_residuals = residuals[ residuals["Target"] == target ]
            st.write(f"**{target}**")
            st.scatter_chart( target_residuals, x="Predicted", y="Residual",)

    st.caption(
        "The best model for each target is selected by the lowest test RMSE. "
        "Models are saved in the artifacts/ directory for the prediction page."
    )
else:
    st.info("Run training to display evaluation metrics and save models.")

