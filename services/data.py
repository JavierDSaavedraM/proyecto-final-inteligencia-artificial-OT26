from pathlib import Path
import pandas as pd
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "gt_full.csv"

TARGETS = ["TEY", "CO", "NOX"]
AMBIENT_FEATURES = ["AT", "AP", "AH"]
PROCESS_FEATURES = ["AFDP", "GTEP", "TIT", "TAT", "CDP", "TEY"]
FEATURES = AMBIENT_FEATURES + PROCESS_FEATURES

@st.cache_data
def load_raw_dataset():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found at {DAtA_PATH}")
    return pd.read_csv(DATA_PATH)

@st.cache_data
def load_dataset():
    df = load_raw_dataset()
    return df.drop(columns=["Unnamed: 0"], errors="ignore")

@st.cache_data
def get_dataset_summary():
    df = load_dataset()
    return {
        "rows": int(df.shape[0]),
        "columns": int(df.shape[1]),
        "missing": int(df.isna().sum().sum()),
        "duplicates": int(df.duplicated().sum()),
    }

@st.cache_data
def get_column_information():
    df = load_dataset()
    return pd.DataFrame({
        "Data type": df.dtypes.astype(str),
        "Missing values": df.isna().sum(),
        "Unique values": df.nunique(),
    })

@st.cache_data
def get_descriptive_statistics():
    return load_raw_dataset().describe()

@st.cache_data
def get_numeric_data():
    return load_dataset().select_dtypes(include="number")

@st.cache_data
def get_correlation_matrix():
    return load_dataset().select_dtypes(include="number").corr()

@st.cache_data
def get_target_correlation_matrix_top(target):
    corr_target = load_dataset().select_dtypes(include="number").corr()[target].drop(target)
    return corr_target.abs().sort_values(ascending=False).head(3)

@st.cache_data
def get_ambient_features(target):
    df = load_dataset()
    required = AMBIENT_FEATURES + [target]
    return df[required]

@st.cache_data
def get_process_features(target):
    df = load_dataset()
    required = PROCESS_FEATURES + [target]
    return df[required]
