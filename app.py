import streamlit as st
import pandas as pd
import os

from data_loader import DataLoader
from quality_checker import QualityChecker
from cleaner import clean_data
from report_generator import (
    generate_text_report,
    calculate_quality_score
)

st.set_page_config(page_title="Data Quality System", layout="wide")

st.title("📊 Data Quality & Cleaning Intelligence System")

uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:

    # Save uploaded file temporarily
    temp_path = "temp_uploaded.csv"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    try:
        # ----------------------------
        # Load Data
        # ----------------------------
        loader = DataLoader(temp_path)
        df = loader.load()

        st.subheader("🔎 Dataset Preview")
        st.dataframe(df.head())

        # ----------------------------
        # Quality Check
        # ----------------------------
        checker = QualityChecker(df)
        quality_report = checker.generate_report()

        st.subheader("📌 Missing Values")
        st.write(quality_report["missing"]["count"])

        st.subheader("📌 Duplicate Rows")
        st.write(quality_report["duplicates"])

        st.subheader("📌 Outliers Detected")
        st.write(quality_report["outliers"])

        st.subheader("📌 Rule Violations")
        st.write(quality_report["rule_violations"])

        # ----------------------------
        # Quality Score
        # ----------------------------
        score = calculate_quality_score(df, quality_report)

        st.subheader("⭐ Data Quality Score")
        st.metric(label="Quality Score", value=f"{score} / 100")

        # ----------------------------
        # Cleaning
        # ----------------------------
        cleaned_df, cleaning_summary = clean_data(df)

        st.subheader("🧹 Cleaned Dataset Preview")
        st.dataframe(cleaned_df.head())

        # Download cleaned file
        cleaned_csv = cleaned_df.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇ Download Cleaned CSV",
            data=cleaned_csv,
            file_name="cleaned_data.csv",
            mime="text/csv",
        )

    except Exception as e:
        st.error(f"Error: {str(e)}")