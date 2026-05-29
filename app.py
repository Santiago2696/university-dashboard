
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("university_student_data.csv")

# Dashboard title
st.title("University Student Dashboard")

# Sidebar filters
st.sidebar.header("Filters")

selected_year = st.sidebar.selectbox(
    "Select Year",
    sorted(df["Year"].unique())
)

selected_term = st.sidebar.selectbox(
    "Select Term",
    df["Term"].unique()
)

# Filter data
filtered_df = df[
    (df["Year"] == selected_year) &
    (df["Term"] == selected_term)
]

# KPI Cards
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Applications",
    int(filtered_df["Applications"].sum())
)

col2.metric(
    "Admitted",
    int(filtered_df["Admitted"].sum())
)

col3.metric(
    "Enrolled",
    int(filtered_df["Enrolled"].sum())
)

# Chart 1
st.subheader("Retention Rate by Year")

fig1, ax1 = plt.subplots(figsize=(8,5))

retention = df.groupby("Year")["Retention Rate (%)"].mean()

ax1.plot(
    retention.index,
    retention.values,
    marker='o'
)

ax1.set_xlabel("Year")
ax1.set_ylabel("Retention Rate (%)")

st.pyplot(fig1)

# Chart 2
st.subheader("Student Satisfaction")

fig2, ax2 = plt.subplots(figsize=(8,5))

sns.barplot(
    x="Year",
    y="Student Satisfaction (%)",
    data=df,
    ax=ax2
)

st.pyplot(fig2)

# Chart 3
st.subheader("Spring vs Fall Retention")

fig3, ax3 = plt.subplots(figsize=(8,5))

sns.boxplot(
    x="Term",
    y="Retention Rate (%)",
    data=df,
    ax=ax3
)

st.pyplot(fig3)
