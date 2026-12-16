import os

import pandas as pd
import streamlit as st

from pandas_checks import (
    load_dataframe, quality_score_pd, count_missing_pd,
    find_duplicates_pd, find_invalid_ages_pd, find_inconsistent_pd,
    suggest_fixes_pd, apply_fixes_pd, preview_changes_pd,
)

st.title("DataCheck")
st.write("Upload a CSV file to check its quality.")

uploaded = st.file_uploader("Choose a CSV file", type="csv")

if uploaded is not None:
    df = load_dataframe(uploaded)

    st.subheader("Your data")
    st.dataframe(df)

    row_count, column_count = df.shape
    st.write(f"Rows: {row_count}, Columns: {column_count}")
    st.metric("Quality score", f"{quality_score_pd(df)} %")

    st.subheader("Missing values per column")
    st.bar_chart(pd.Series(count_missing_pd(df)))
    st.subheader("Duplicate rows")
    duplicates = find_duplicates_pd(df)
    if len(duplicates) == 0:
        st.success("No duplicate rows found.")
    else:
        st.dataframe(duplicates)

    if "age" in df.columns:
        st.subheader("Invalid ages")
        not_numbers, out_of_range = find_invalid_ages_pd(df)
        if len(not_numbers) + len(out_of_range) == 0:
            st.success("No invalid ages found.")
        else:
            st.write("Not a number:")
            st.dataframe(not_numbers)
            st.write("Out of range (below 0 or above 120):")
            st.dataframe(out_of_range)

    st.subheader("Inconsistent spellings")
    column = st.selectbox("Column to check", list(df.columns))
    inconsistent = find_inconsistent_pd(df, column)
    if not inconsistent:
        st.success("No inconsistent spellings found in this column.")
    else:
        st.write(inconsistent)

        st.subheader("Suggested fixes")
    fixes = suggest_fixes_pd(df, column)
    if not fixes:
        st.info("No fixes needed for this column.")
    else:
        st.write(fixes)

        changes = preview_changes_pd(df, column, fixes)
        st.write(f"Preview: {len(changes)} cells would change.")
        st.dataframe(
            pd.DataFrame(changes, columns=["Line in file", "Old value", "New value"])
        )

        fixed = apply_fixes_pd(df, column, fixes)
        base_name = os.path.splitext(uploaded.name)[0]
        st.download_button(
            "Download cleaned CSV",
            data=fixed.to_csv(index=False).encode("utf-8"),
            file_name=base_name + "_cleaned.csv",
            mime="text/csv",
        )