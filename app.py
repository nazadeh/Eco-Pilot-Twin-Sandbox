import streamlit as st
import numpy as np
import pandas as pd
import time
import math
from datetime import datetime

# --- SET PAGE CONFIG ---
st.set_page_config(
    page_title="ECO PILOT | Digital Twin",
    page_icon="🛰️",
    layout="wide",
)

# --- ADVANCED UI/UX INJECTION (THE "GENIUS" LAYER) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;500;700&family=JetBrains+Mono:wght@400;700&display=swap');

    /* Global Overrides */
    :root {
        --neon-green: #00FFC2;
        --neon-orange: #FFAA00;
        --neon-red: #FF3131;
        --bg-glass: rgba(255, 255, 255, 0.05);
    }

    html, body, [class*="css"] {
        font-family: 'Space Grotesk', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at top right, #0e1525, #000000);
    }

    /* Glassmorphism Containers */
    .metric-card {
        background: var(--bg-glass);
        border: 1px solid rgba(255,255,255,0.1);
        backdrop-filter: blur(10px);
        padding: 25px;
        border-radius: 20px;
        border-left: 5px solid var(--neon-green);
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        border-left: 5px solid #fff;
        transform: translateY(-5px);
    }

    /* High-Tech Header */
    .header-container {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 1rem 2rem;
        background: rgba(0, 255, 194, 0.05);
        border-bottom: 1px solid rgba(0, 255, 194, 0.2);
        margin-bottom: 2rem;
        border-radius: 0 0 20px 20px;
    }

    .system-status {
        display: flex;
        align-items: center;
        gap: 10px;
        color: var(--neon-green);
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.8rem;
    }

    /* Pulsing Dot Animation */
    .pulsing-dot {
        height: 10px;
        width: 10px;
        background-color: var(--neon-green);
        border-radius: 50%;
        display: inline-block;
        box-shadow: 0 0 0 0 rgba(0, 255, 194, 1);
        animation: pulse 1.5s infinite;
    }

    @keyframes pulse {
        0% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 194, 0.7); }
        70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(0, 255, 194, 0); }
        100% { transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 255, 194, 0); }
    }

    /* Big Slider Styling */
    .stSlider [data-baseweb="slider"] {
        margin-top: 3rem;
        margin-bottom: 3rem;
    }

    /* Critical Alert Overlay */
    .critical-overlay {
        position: relative;
        background: linear-gradient(90deg, rgba(255,49,49,0.2) 0%, rgba(0,0,0,0) 100%);
        border-left: 10px solid var(--neon-red);
        padding: 30px;
        border-radius: 10px;
        animation: flash 1s infinite;
    }

    @keyframes flash {
        0% { opacity: 1; }
        50% { opacity: 0.6; }
        100% { opacity: 1; }
    }

    .data-label {
        color: #888;
        text-transform: uppercase;
        letter-spacing: 2px;
        font-size: 0.7rem;
        margin-bottom: 5px;
    }

    .data-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 2.2rem;
        font-weight: 700;
    }
    </style>
    """, unsafe_allow_html=True)

# --- SYSTEM HEADER ---
st.markdown(f"""
    <div class="header-container">
        <div>
            <h1 style="margin:0; font-weight:700; letter-spacing:-2px;">ECO PILOT <span style="color:#00FFC2;">TWIN</span></h1>
            <p style="margin:0; opacity:0.6; font-size:0.8rem;">SANDBOX v4.0.2 // ORBITAL TELEMETRY ACTIVE</p>
        </div>
        <div class="system-status">
            <span class="pulsing-dot"></span>
            LIVE LINK: {datetime.now().strftime('%H:%M:%S')}
        </div>
    </div>
    """, unsafe_allow_html=True)

# --- SIDEBAR CONTROL PANEL ---
with st.sidebar:
    st.markdown("### 🎛️ TWIN CONFIG")
    cultivar = st.selectbox("CULTIVAR SELECTION", ["Guba Apple", "Absheron Tomato"])
    
    st.divider()
    st.markdown("### 📡 SENSOR FEEDS")
    st.info("Container: #BX-9921\n\nRoute: Baku → Berlin\n\nSignal: Stable (LTE-M)")
    
    st.divider()
    st.caption("Simplified Arrhenius Decay Model engaged. Physics-based simulation active.")

# --- SET PARAMETERS BASED ON CULTIVAR ---
if cultivar == "Guba Apple":
    base_life, t_ref, k, unit_value = 90.0, 2.0, 0.08, 5000
else:
    base_life, t_ref, k, unit_value = 20.0, 12.0, 0.15, 3200

# --- MAIN INTERACTION ZONE ---
col_main, col_data = st.columns([2, 1])

with col_main:
    st.markdown("### 🌡️ SIMULATED AMBIENT TEMPERATURE")
    temp = st.slider("", -5.0, 45.0, float(t_ref), step=0.1, label_visibility="collapsed")
    
    # --- MATH ENGINE ---
    # Life = Base_Life * exp(-k * (T - T_ref))
    shelf_life_remaining = base_life * math.exp(-k * (temp - t_ref))
    freshness_pct = max(0.0, min(1.0, shelf_life_remaining / base_life))
    est_loss = unit_value * (1 - freshness_pct)
    value_saved = unit_value * 0.85 * (1 - freshness_pct)

    # Dynamic Chart Data
    chart_temps = np.linspace(t_ref - 5, t_ref + 25, 100)
    chart_life = [base_life * math.exp(-k * (t - t_ref)) for t in chart_temps]
    df_chart = pd.DataFrame({"Temp": chart_temps, "Days": chart_life})

    st.markdown("### 📊 PROJECTED DECAY CURVE")
    st.area_chart(df_chart, x="Temp", y="Days", color="#00FFC2")

with col_data:
    # Custom Data Pods
    st.markdown(f"""
        <div class="metric-card">
            <div class="data-label">Est. Shelf Life</div>
            <div class="data-value">{shelf_life_remaining:.1f} <small style="font-size:1rem;">DAYS</small></div>
        </div>
        <br>
        <div class="metric-card" style="border-left-color:#FF3131;">
            <div class="data-label">Financial Risk</div>
            <div class="data-value" style="color:#FF3131;">${est_loss:,.0f}</div>
        </div>
        <br>
        <div class="metric-card" style="border-left-color:#FFAA00;">
            <div class="data-label">Reroute Recovery</div>
            <div class="data-value" style="color:#FFAA00;">${value_saved:,.0f}</div>
        </div>
    """, unsafe_allow_html=True)

# --- FRESHNESS & ALERTS SECTION ---
st.divider()

# Progress Bar Styling Logic
bar_color = "#00FFC2" # Default Green
if freshness_pct < 0.5: bar_color = "#FFAA00" # Orange
if freshness_pct < 0.2: bar_color = "#FF3131" # Red

st.markdown(f"### 🧬 BIOLOGICAL INTEGRITY: {freshness_pct*100:.1f}%")
st.markdown(f"""
    <div style="width:100%; background:rgba(255,255,255,0.1); border-radius:10px; height:20px; margin-bottom:20px;">
        <div style="width:{freshness_pct*100}%; background:{bar_color}; height:100%; border-radius:10px; transition: width 0.5s ease-in-out;"></div>
    </div>
""", unsafe_allow_html=True)

if freshness_pct < 0.2:
    st.markdown("""
        <div class="critical-overlay">
            <h2 style="margin:0; color:#FF3131;">🚨 CRITICAL PROTOCOL ACTIVATED</h2>
            <p style="margin:0;">Shelf life exhausted below 20%. Initiate immediate reroute to nearest secondary market.</p>
        </div>
    """, unsafe_allow_html=True)
else:
    st.success(f"INTEGRITY NOMINAL: {cultivar} is holding stable at {temp}°C.")

# --- FOOTER TELEMETRY LOG ---
with st.expander("📝 SYSTEM LOGS (RAW DATA FEED)"):
    log_data = {
        "Timestamp": [datetime.now().strftime("%H:%M:%S") for _ in range(5)],
        "Event": ["Sensor Check", "Arrhenius Recalculation", "Thermal Drift Detection", "API Sync", "UI Render"],
        "Status": ["OK", "OK", "WARN" if temp > 25 else "OK", "SYNCED", "STABLE"]
    }
    st.table(pd.DataFrame(log_data))

st.caption("Developed for Eco Pilot Twin Sandbox. Encryption AES-256 Enabled.")
