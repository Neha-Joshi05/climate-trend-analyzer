import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -------------------------------
# Page Config
# -------------------------------
st.set_page_config(page_title="Climate Trend Analyzer", layout="wide")

# -------------------------------
# Title Animation Style
# -------------------------------
st.markdown(
    """
    <h1 style='text-align: center; color: #00BFFF;'>
    🌍 Climate Trend Analyzer Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

# -------------------------------
# Load Data
# -------------------------------
df = pd.read_csv('data/GlobalTemperatures.csv')

df['dt'] = pd.to_datetime(df['dt'])
df['Year'] = df['dt'].dt.year
df['Month'] = df['dt'].dt.month

df = df.dropna(subset=['LandAverageTemperature'])

# Yearly aggregation
yearly_temp = df.groupby('Year')['LandAverageTemperature'].mean().reset_index()
yearly_temp['RollingAvg'] = yearly_temp['LandAverageTemperature'].rolling(window=10).mean()

# -------------------------------
# Anomaly Detection
# -------------------------------
mean_temp = yearly_temp['LandAverageTemperature'].mean()
std_temp = yearly_temp['LandAverageTemperature'].std()

yearly_temp['Anomaly'] = abs(yearly_temp['LandAverageTemperature'] - mean_temp) > (2 * std_temp)
anomalies = yearly_temp[yearly_temp['Anomaly'] == True]

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.title("⚙️ Controls")
option = st.sidebar.radio(
    "Select View",
    ["📈 Trend", "🔥 Heatmap", "⚠️ Anomalies"]
)

# -------------------------------
# 📈 Trend (Animated Plotly Graph)
# -------------------------------
if option == "📈 Trend":

    st.subheader("📈 Global Temperature Trend")

    fig = go.Figure()

    fig.add_trace(go.Scatter(
        x=yearly_temp['Year'],
        y=yearly_temp['LandAverageTemperature'],
        mode='lines',
        name='Yearly Temp',
        line=dict(color='lightblue')
    ))

    fig.add_trace(go.Scatter(
        x=yearly_temp['Year'],
        y=yearly_temp['RollingAvg'],
        mode='lines',
        name='Trend',
        line=dict(color='red', width=3)
    ))

    fig.add_trace(go.Scatter(
        x=anomalies['Year'],
        y=anomalies['LandAverageTemperature'],
        mode='markers',
        name='Anomalies',
        marker=dict(color='black', size=8)
    ))

    fig.update_layout(
        template='plotly_dark',
        hovermode='x unified'
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------
# 🔥 Heatmap
# -------------------------------
elif option == "🔥 Heatmap":

    st.subheader("🔥 Monthly Heatmap")

    pivot = df.pivot_table(
        values='LandAverageTemperature',
        index='Month',
        columns='Year'
    )

    fig = px.imshow(
        pivot,
        color_continuous_scale='RdBu_r',
        aspect='auto'
    )

    st.plotly_chart(fig, use_container_width=True)

# -------------------------------
# ⚠️ Anomalies Table
# -------------------------------
elif option == "⚠️ Anomalies":

    st.subheader("⚠️ Detected Anomalies")

    st.dataframe(anomalies)

# -------------------------------
# 📊 Animated Metrics
# -------------------------------
col1, col2, col3 = st.columns(3)

col1.metric("🌡 Avg Temp", f"{mean_temp:.2f} °C")
col2.metric("📊 Std Dev", f"{std_temp:.2f}")
col3.metric("⚠️ Anomalies", len(anomalies))

# -------------------------------
# Insights Section
# -------------------------------
st.markdown("---")
st.markdown("### 💡 Insights")

st.success("✔ Temperature is increasing over time")
st.info("✔ Clear warming trend visible in recent years")
st.warning("✔ Some years show abnormal spikes")