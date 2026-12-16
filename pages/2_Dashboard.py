"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""
import pandas as pd
import streamlit as st
import io
import plotly.express as px
import reportlab

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login
from app_model.Theme import apply_theme

st.set_page_config(page_title="Dashboard", layout="wide")

require_login()
apply_theme()

st.title("Dashboard")
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())

# World map
st.subheader("COVID-19 Global Map")

# Select country and cases columns
country_col = st.selectbox("Select Country Column",text_columns)
cases_col = st.selectbox("Select Cases Column",number_columns)

# Group data by country
map_df = df.groupby(country_col, as_index=False)[cases_col].sum()

# Create world map
fig = px.choropleth(
    map_df,
    locations=country_col,
    locationmode="country names",
    color=cases_col,
    hover_name=country_col,
    color_continuous_scale="Reds",
    title="World Map showcasing COVID-19 affected countries",
    projection="robinson"
)

# Display map
st.plotly_chart(fig, width="stretch")

# CHARTS

# Calculate average cases per country
country_data = (
    df.groupby(category)[value]
    .mean()
    .reset_index()
)

# Sort from highest to lowest
country_data = country_data.sort_values(
    by=value,
    ascending=False
)

# Select top 10 countries
top_10 = country_data.head(10)

# Display charts

st.subheader(f"Top 10 Countries by {value}")

st.bar_chart(
    top_10,
    x=category,
    y=value,
    horizontal=True
)

st.divider()
st.subheader(f"Average {value} per {category}")

st.bar_chart(
    country_data,
    x=category,
    y=value
)
st.divider()

st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))

# DOWNLOAD REPORTS

import io

st.divider()

st.subheader("📥 Download Reports")

st.write("Download your COVID-19 data in your preferred format.")

# CSV DOWNLOAD

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="corona_scope_data.csv",
    mime="text/csv"
)


# EXCEL DOWNLOAD

excel_buffer = io.BytesIO()

with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="COVID Data")

st.download_button(
    label="Download Excel",
    data=excel_buffer.getvalue(),
    file_name="corona_scope_data.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)


# PDF DOWNLOAD

from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

pdf_buffer = io.BytesIO()

document = SimpleDocTemplate(pdf_buffer)

styles = getSampleStyleSheet()

content = []

content.append(
    Paragraph("Corona Scope - COVID-19 Report", styles["Title"])
)

content.append(Spacer(1, 20))

# Convert dataframe into table
table_data = [df.columns.tolist()] + df.astype(str).values.tolist()

table = Table(table_data)

table.setStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ("FONTSIZE", (0, 0), (-1, -1), 7),
])

content.append(table)

document.build(content)

st.download_button(
    label="Download PDF",
    data=pdf_buffer.getvalue(),
    file_name="corona_scope_report.pdf",
    mime="application/pdf"
)