import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
from services.data import (
        TARGETS, 
        get_column_information, get_correlation_matrix, 
        get_dataset_summary, 
        get_descriptive_statistics, get_numeric_data, 
        load_dataset, load_raw_dataset
        )

st.title("Exploratory Data Analysis")
st.write(
    "Explore the dataset structure, distributions, correlations and relationships "
    "between environmental inputs and emissions targets."
)

try:
    summary = get_dataset_summary()
    df_info = get_column_information()
    stats =  get_descriptive_statistics()
    numeric_df = get_numeric_data()
except Exception as exc:
    st.error(str(exc))
    st.stop()

with st.container(border=True):
    st.subheader("Dataset overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", f"{summary['rows']:,}")
    c2.metric("Columns", summary["columns"])
    c3.metric("Missing values", f"{summary['missing']:,}")
    c4.metric("Duplicate rows", f"{summary['duplicates']:,}")

    tab_preview, tab_stats, tab_info, tab_hist, tab_corr = st.tabs(["Dataset Preview", "Descriptive statistic", "Dataset Info", "Distributions", "Correlation Matrix"])
    with tab_preview:
        st.subheader("Dataset preview")
        st.dataframe(load_raw_dataset().head(5), width='stretch')
    with tab_info:
        st.subheader("Dataset info")
        st.dataframe(df_info, width='stretch')
    with tab_stats: 
        st.subheader("Descriptive statistics") 
        st.dataframe(stats, width='stretch')
    with tab_corr:
        corr = get_correlation_matrix()
        fig, ax = plt.subplots(figsize=(11, 5))
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
        ax.set_title("Pearson Correlation Matrix")
        fig.tight_layout()
        st.pyplot(fig, width='stretch')
        plt.close(fig)
    with tab_hist:
        st.subheader("Histograma of Data") 
        variable = st.selectbox( "Select a variable:",
            ["TEY", "CO", "NOX", "AT", "AP", "AH",
             "AFDP", "GTEP", "TIT", "TAT", "CDP"]
        )
        fig, ax = plt.subplots(figsize=(15,5))
        ax.hist(load_dataset()[variable].dropna(), bins=20, edgecolor="black")
        ax.set_title(f"Histogram of {variable}")
        ax.set_xlabel(variable)
        ax.set_ylabel("Frequency")
# Display histogram
        st.pyplot(fig)

with st.container():
    st.subheader("General Conclusions")
    st.markdown("""
                The preliminary analysis shows that the dataset contains 12 columns, with no missing values or duplicated rows. The first column represents the measurement ID and will therefore be removed from the dataset, as it does not contribute to the predictive analysis. 
                The histograms indicate that most variables approximately follow a normal distribution, with a few exceptions exhibiting different distribution patterns. 
                Furthermore, the correlation matrix shows that, among the three target variables (TEY, CO, and NOx), TEY exhibits the strongest Pearson correlation coefficient with the other variables. This suggests that TEY has stronger linear relationships with the input features compared to CO and NOx.
                """,)
