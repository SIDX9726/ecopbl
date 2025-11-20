import pickle
import streamlit as st
import plotly.graph_objects as go

# -------------------- PAGE CONFIG --------------------
st.set_page_config(
    page_title="CPI Inflation Predictor",
    layout="wide",
    page_icon="📈"
)

# Custom CSS (Glassmorphism + Gradient)
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #b8c6db, #f5f7fa);
}
.main-card {
    background: rgba(255, 255, 255, 0.35);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border-radius: 20px;
    padding: 30px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.15);
}
.predict-card {
    background: rgba(255, 255, 255, 0.30);
    backdrop-filter: blur(12px);
    padding: 25px;
    border-radius: 20px;
}
</style>
""", unsafe_allow_html=True)

# -------------------- LOAD MODEL --------------------
model = pickle.load(open("eco_model.pkl", "rb"))

# -------------------- TITLE --------------------
st.markdown("<h1 style='text-align:center; font-size: 46px;'>📊 CPI Inflation Predictor (India)</h1>", unsafe_allow_html=True)
st.write("")

# -------------------- LAYOUT --------------------
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("<div class='main-card'>", unsafe_allow_html=True)

    st.markdown("### 🔢 Input Parameters")

    brent_price = st.slider("Brent Oil Price (USD)", 50, 150, 90)
    exchange_rate = st.slider("INR / USD Exchange Rate", 70, 100, 83)

    btn = st.button("🔮 Predict CPI Inflation", use_container_width=True)

    if btn:
        prediction = model.predict([[brent_price, exchange_rate]])[0]
        st.session_state["prediction"] = prediction
        st.session_state["B"] = brent_price
        st.session_state["E"] = exchange_rate

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            f"""
            <div class='predict-card'>
                <h2 style='text-align:center;'>📈 Predicted CPI Inflation</h2>
                <h1 style='text-align:center; font-size: 48px; color:#2b5876;'>{round(prediction, 2)} %</h1>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)

# -------------------- GRAPH --------------------
with col2:
    st.markdown("<div class='main-card'>", unsafe_allow_html=True)
    st.markdown("### 📉 Visualization")

    if "prediction" in st.session_state:

        fig = go.Figure()

        fig.add_trace(go.Bar(
            x=["Brent Oil (USD)", "INR/USD Rate", "CPI Inflation %"],
            y=[
                st.session_state["B"],
                st.session_state["E"],
                st.session_state["prediction"]
            ],
            textposition='auto'
        ))

        fig.update_layout(
            title="Input & Prediction Comparison",
            template="plotly_white",
            height=450,
            margin=dict(l=20, r=20, t=40, b=20),
            font=dict(size=14)
        )

        st.plotly_chart(fig, use_container_width=True)

    else:
        st.info("Make a prediction to see the interactive graph.")

    st.markdown("</div>", unsafe_allow_html=True)

