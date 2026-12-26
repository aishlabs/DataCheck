import os

import pandas as pd
import streamlit as st

from pandas_checks import (
    load_dataframe, quality_score_pd, count_missing_pd,
    find_duplicates_pd, find_invalid_ages_pd, find_inconsistent_pd,
    suggest_all_fixes_pd, apply_all_fixes_pd, preview_all_changes_pd,
    add_line_numbers_pd,
)


def show_table(table):
    table = table.copy()
    if "Line in file" in table.columns:
        table["Line in file"] = table["Line in file"].astype(str)
    st.dataframe(
        table,
        hide_index=True,
        column_config={
            "Line in file": st.column_config.TextColumn("Line", width="small"),
        },
    )
    

st.title("DataCheck")
st.write("Upload a CSV file to check its quality.")

uploaded = st.file_uploader("Choose a CSV file", type="csv")

if uploaded is not None:
    df = load_dataframe(uploaded)
    uploaded.seek(0)
    raw = load_dataframe(uploaded, strip=False)

    st.subheader("Your data")
    show_table(add_line_numbers_pd(df))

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
        show_table(add_line_numbers_pd(duplicates))

    if "age" in df.columns:
        st.subheader("Invalid ages")
        not_numbers, out_of_range = find_invalid_ages_pd(df)
        if len(not_numbers) + len(out_of_range) == 0:
            st.success("No invalid ages found.")
        else:
            st.write("Not a number:")
            show_table(add_line_numbers_pd(not_numbers))
            st.write("Out of range (below 0 or above 120):")
            show_table(add_line_numbers_pd(out_of_range))

    st.subheader("Inconsistent spellings")
    column = st.selectbox("Column to check", list(df.columns))
    inconsistent = find_inconsistent_pd(df, column)
    if not inconsistent:
        st.success("No inconsistent spellings found in this column.")
    else:
        st.write(inconsistent)

    st.subheader("Suggested fixes")
    all_fixes = suggest_all_fixes_pd(df)

    if not all_fixes:
        st.info("No fixes needed in any column.")
    else:
        fix_all = st.checkbox("Fix all columns at once", value=True)
        if fix_all:
            chosen = all_fixes
        elif column in all_fixes:
            chosen = {column: all_fixes[column]}
        else:
            chosen = {}

        if not chosen:
            others = ", ".join(all_fixes)
            st.info(
                f"No fixes needed for '{column}'. "
                f"Other columns with fixes: {others}. Tick the box above to include them."
            )
        else:
            st.write(chosen)

            changes = preview_all_changes_pd(raw, chosen)
            st.write(f"Preview: {len(changes)} cells would change.")
            show_table(
                pd.DataFrame(changes, columns=["Line in file", "Column", "Old value", "New value"])
            )

            fixed = apply_all_fixes_pd(raw, chosen)
            base_name = os.path.splitext(uploaded.name)[0]
            st.download_button(
                "Download cleaned CSV",
                data=fixed.to_csv(index=False).encode("utf-8"),
                file_name=base_name + "_cleaned.csv",
                mime="text/csv",
            )