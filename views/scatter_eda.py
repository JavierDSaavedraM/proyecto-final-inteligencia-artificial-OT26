import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from services.data import (
        TARGETS, AMBIENT_FEATURES, PROCESS_FEATURES,
        load_dataset, load_raw_dataset, get_numeric_data, 
        get_process_features, get_ambient_features 
        )
st.title("2.2 Target Data Analysis")
st.write(
    "Explore the target, correlations and relationships "
    "between environmental inputs and emissions targets."
)
with st.spinner("Loading data and drawing graphs ..."):
    target = st.selectbox("Select target", TARGETS)
    with st.container(border=True):
        st.subheader("Ambient Variables vs Target")
        try: 
            data = get_ambient_features(target)
            fig, axes = plt.subplots(1, len(AMBIENT_FEATURES), figsize=(15, 5))
            for index, feature in enumerate(AMBIENT_FEATURES):
                sns.scatterplot(
                        x=feature,
                        y=target,
                        data=data,
                        s=25,
                        alpha=0.35,
                        ax=axes[index],
                        )
                axes[index].set_title(f"{feature} vs. {target}")
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)
        except Exception as exc:
            st.error(str(exc))

    with st.container(border=True):
        st.subheader("Process Variables vs Target")
        if target == "TEY" and target in PROCESS_FEATURES:
            PROCESS_FEATURES.remove(target)
        try: 
            data = get_process_features(target)
            fig, axes = plt.subplots(1, len(PROCESS_FEATURES), figsize=(15, 5))
            for index, feature in enumerate(PROCESS_FEATURES):
                sns.scatterplot(
                        x=feature,
                        y=target,
                        data=data,
                        s=25,
                        alpha=0.35,
                        color="yellow",
                        ax=axes[index],
                        )
                axes[index].set_title(f"{feature} vs. {target}")
            fig.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)
        except Exception as exc:
            st.error(str(exc))
