import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(layout="centered")
st.title("📊 Team Cycle Time Analysis")
st.write("Upload your scouting CSV to analyze cycle time performance.")

# --- SAMPLE CSV DOWNLOAD ---
sample_data = pd.DataFrame({
    "TeamNumber": [1, 1, 1, 2, 2, 2, 3, 3],
    "AvgCycleTime": [15.0, 14.5, 16.0, 18.0, 17.5, 16.5, 20.0, 19.5]
})
csv = sample_data.to_csv(index=False)
st.download_button(
    label="📥 Download Sample CSV Template",
    data=csv,
    file_name="practice_scouting.csv",
    mime="text/csv"
)

# --- FILE UPLOADER ---
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Validate required columns
    required_columns = ["TeamNumber", "AvgCycleTime"]
    for col in required_columns:
        if col not in df.columns:
            st.error(f"Missing required column: {col}")
            st.stop()

    # Clean data
    df = df.dropna(subset=["AvgCycleTime"])

    if df.empty:
        st.warning("No cycle time data available.")
        st.stop()

    # Team selection
    teams = sorted(df["TeamNumber"].unique())
    selected_team = st.selectbox("Select Team", teams)

    team_df = df[df["TeamNumber"] == selected_team].reset_index(drop=True)

    st.divider()

    # --- Metrics Row ---
    col1, col2, col3 = st.columns(3)

    avg_time = team_df["AvgCycleTime"].mean()
    fastest = team_df["AvgCycleTime"].min()
    slowest = team_df["AvgCycleTime"].max()

    col1.metric("Average Cycle Time", f"{avg_time:.2f} sec")
    col2.metric("Fastest Cycle", f"{fastest:.2f} sec")
    col3.metric("Slowest Cycle", f"{slowest:.2f} sec")

    st.divider()

    # --- Scatter Plot ---
    st.subheader(f"Cycle Time per Match — Team {selected_team}")

    fig, ax = plt.subplots(figsize=(8, 5))

    x_values = range(1, len(team_df) + 1)  # Match numbers (whole numbers)
    y_values = team_df["AvgCycleTime"]

    ax.scatter(x_values, y_values, color="dodgerblue", s=80, alpha=0.7, edgecolors='k')

    # Optional trendline
    if len(team_df) > 1:
        z = np.polyfit(x_values, y_values, 1)
        p = np.poly1d(z)
        ax.plot(x_values, p(x_values), color="orange", linestyle="--", linewidth=2)

    ax.set_xlabel("Match Number")
    ax.set_ylabel("Average Cycle Time (seconds)")
    ax.set_title("Cycle Time Trend")
    ax.grid(True, linestyle='--', alpha=0.5)

    # --- Force x-axis to show only whole numbers ---
    ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True))

    st.pyplot(fig)
