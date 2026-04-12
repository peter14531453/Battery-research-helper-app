import math
import streamlit as st

# --- Cathode material library (practical specific capacities in mAh/g) ---
CATHODE_MATERIALS = {
    "LFP (LiFePO₄)":        170,
    "NMC 111":               160,
    "NMC 622":               180,
    "NMC 811":               200,
    "LCO (LiCoO₂)":         140,
    "NCA":                   200,
    "Sulfur (Li-S)":        1675,
    "Custom":               None,
}

C_RATES = [0.1, 0.2, 0.5, 1, 2, 5, 10, 20]

# --- Theme definitions ---
THEMES = {
    "Light": {
        "bg":         "#FFFFFF",
        "sidebar_bg": "#F0F2F6",
        "text":       "#1A1A2E",
        "subtext":    "#555555",
        "accent":     "#FF4B4B",
        "card_bg":    "#F7F7F7",
        "border":     "#DDDDDD",
    },
    "Dark": {
        "bg":         "#0E1117",
        "sidebar_bg": "#1A1D27",
        "text":       "#FAFAFA",
        "subtext":    "#AAAAAA",
        "accent":     "#FF4B4B",
        "card_bg":    "#1E2130",
        "border":     "#333333",
    },
    "Ocean Blue": {
        "bg":         "#0A1628",
        "sidebar_bg": "#0D1F3C",
        "text":       "#E8F4FD",
        "subtext":    "#90BDD9",
        "accent":     "#00B4D8",
        "card_bg":    "#112240",
        "border":     "#1E4D78",
    },
    "Forest Green": {
        "bg":         "#0D1F0D",
        "sidebar_bg": "#122212",
        "text":       "#E8F5E9",
        "subtext":    "#A5D6A7",
        "accent":     "#4CAF50",
        "card_bg":    "#1B2E1B",
        "border":     "#2E5C2E",
    },
    "Deep Purple": {
        "bg":         "#12001F",
        "sidebar_bg": "#1A0030",
        "text":       "#F3E5F5",
        "subtext":    "#CE93D8",
        "accent":     "#AB47BC",
        "card_bg":    "#1E0035",
        "border":     "#4A1060",
    },
    "Sunset Yellow": {
        "bg":         "#1A1400",
        "sidebar_bg": "#261C00",
        "text":       "#FFF8E1",
        "subtext":    "#FFD54F",
        "accent":     "#FFC107",
        "card_bg":    "#2C2200",
        "border":     "#5C4400",
    },
    "Soft Yellow": {
        "bg":         "#FFFDE7",
        "sidebar_bg": "#FFF9C4",
        "text":       "#3E2C00",
        "subtext":    "#795500",
        "accent":     "#F9A825",
        "card_bg":    "#FFFBF0",
        "border":     "#FFE082",
    },
    "Hot Pink": {
        "bg":         "#1A0010",
        "sidebar_bg": "#28001A",
        "text":       "#FCE4EC",
        "subtext":    "#F48FB1",
        "accent":     "#E91E8C",
        "card_bg":    "#2C0020",
        "border":     "#6A0040",
    },
    "Soft Pink": {
        "bg":         "#FFF0F5",
        "sidebar_bg": "#FFE4EE",
        "text":       "#3E0020",
        "subtext":    "#C2185B",
        "accent":     "#E91E8C",
        "card_bg":    "#FFF5F8",
        "border":     "#F8BBD0",
    },
}

# --- Page config ---
st.set_page_config(page_title="Battery C-rate Calculator", layout="centered")

# --- Theme selector in sidebar ---
st.sidebar.title("Appearance")
theme_name = st.sidebar.selectbox("Color theme", list(THEMES.keys()), index=0)
t = THEMES[theme_name]

# --- Inject CSS ---
st.markdown(f"""
<style>
    /* Main background */
    .stApp {{
        background-color: {t['bg']};
        color: {t['text']};
    }}
    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {t['sidebar_bg']};
    }}
    [data-testid="stSidebar"] * {{
        color: {t['text']} !important;
    }}
    /* All text */
    html, body, [class*="css"], p, span, label, div {{
        color: {t['text']};
    }}
    /* Subtext / captions */
    .stCaption, [data-testid="stCaptionContainer"] p {{
        color: {t['subtext']} !important;
    }}
    /* Metric labels */
    [data-testid="stMetricLabel"] p {{
        color: {t['subtext']} !important;
    }}
    [data-testid="stMetricValue"] {{
        color: {t['text']} !important;
    }}
    /* Divider */
    hr {{
        border-color: {t['border']};
    }}
    /* Input boxes */
    input, [data-baseweb="input"] input {{
        background-color: {t['card_bg']} !important;
        color: {t['text']} !important;
        border-color: {t['border']} !important;
    }}
    /* Select box - closed state */
    [data-baseweb="select"] > div {{
        background-color: {t['card_bg']} !important;
        border-color: {t['border']} !important;
    }}
    [data-baseweb="select"] span,
    [data-baseweb="select"] div {{
        color: {t['text']} !important;
    }}
    /* Dropdown popover / open list */
    [data-baseweb="popover"],
    [data-baseweb="menu"],
    ul[role="listbox"],
    [role="listbox"] {{
        background-color: {t['card_bg']} !important;
        border: 1px solid {t['border']} !important;
    }}
    /* Each option in the dropdown */
    [role="option"],
    [data-baseweb="menu"] li,
    [data-baseweb="list"] li {{
        background-color: {t['card_bg']} !important;
        color: {t['text']} !important;
    }}
    /* Hovered option */
    [role="option"]:hover,
    [data-baseweb="menu"] li:hover {{
        background-color: {t['border']} !important;
        color: {t['text']} !important;
    }}
    /* Dataframe */
    [data-testid="stDataFrame"] {{
        background-color: {t['card_bg']};
        border: 1px solid {t['border']};
        border-radius: 8px;
    }}
    /* Button */
    .stButton > button {{
        background-color: {t['accent']};
        color: #FFFFFF;
        border: none;
        border-radius: 6px;
        font-weight: 600;
    }}
    .stButton > button:hover {{
        opacity: 0.85;
        color: #FFFFFF;
    }}
    /* Radio */
    [data-testid="stRadio"] label {{
        color: {t['text']} !important;
    }}
    /* Headings */
    h1, h2, h3 {{
        color: {t['text']} !important;
    }}
</style>
""", unsafe_allow_html=True)

# --- App title ---
st.title("Battery C-rate Current Calculator")
st.markdown("Calculate the charge/discharge current at each C-rate based on your cathode parameters.")

st.divider()

# --- Inputs ---
st.subheader("Cathode Parameters")

col1, col2 = st.columns(2)

with col1:
    material = st.selectbox("Cathode material", list(CATHODE_MATERIALS.keys()))

    if material == "Custom":
        specific_capacity = st.number_input(
            "Custom specific capacity (mAh/g)",
            min_value=1.0,
            max_value=5000.0,
            value=150.0,
            step=1.0,
        )
    else:
        specific_capacity = CATHODE_MATERIALS[material]
        st.metric("Specific capacity", f"{specific_capacity} mAh/g")

with col2:
    mass_loading = st.number_input(
        "Mass loading (mg/cm²)",
        min_value=0.1,
        max_value=100.0,
        value=2.0,
        step=0.1,
    )

    area_mode = st.radio("Electrode shape", ["Enter area directly", "Circular (enter radius)"], horizontal=True)

    if area_mode == "Circular (enter radius)":
        radius = st.number_input(
            "Electrode radius (cm)",
            min_value=0.01,
            max_value=100.0,
            value=0.564,
            step=0.01,
        )
        electrode_area = math.pi * radius ** 2
        st.caption(f"Calculated area: **{electrode_area:.4f} cm²**")
    else:
        electrode_area = st.number_input(
            "Electrode area (cm²)",
            min_value=0.01,
            max_value=1000.0,
            value=1.0,
            step=0.01,
        )

st.divider()

# --- Calculation ---
areal_capacity = mass_loading * specific_capacity / 1000
total_capacity = areal_capacity * electrode_area

st.subheader("Electrode Capacity")
m1, m2 = st.columns(2)
m1.metric("Areal capacity", f"{areal_capacity:.4f} mAh/cm²")
m2.metric("Total capacity", f"{total_capacity:.4f} mAh")

st.divider()

# --- Standard C-rate table ---
st.subheader("C-rate Table")

table_html = (
    f'<table style="width:100%; border-collapse:collapse; background-color:{t["card_bg"]}; '
    f'color:{t["text"]}; border-radius:8px; overflow:hidden; font-size:15px;">'
    f'<thead><tr style="background-color:{t["border"]}; color:{t["text"]};">'
    f'<th style="padding:10px 14px; text-align:left;">C-rate</th>'
    f'<th style="padding:10px 14px; text-align:right;">Discharge time (h)</th>'
    f'<th style="padding:10px 14px; text-align:right;">Current density (mA/cm\u00b2)</th>'
    f'<th style="padding:10px 14px; text-align:right;">Total current (mA)</th>'
    f'</tr></thead><tbody>'
)

for c in C_RATES:
    discharge_time = 1 / c
    current_density = c * areal_capacity
    total_current = current_density * electrode_area
    table_html += (
        f'<tr>'
        f'<td style="padding:8px 14px;">{c}C</td>'
        f'<td style="padding:8px 14px; text-align:right;">{discharge_time:.2f}</td>'
        f'<td style="padding:8px 14px; text-align:right;">{current_density:.4f}</td>'
        f'<td style="padding:8px 14px; text-align:right;">{total_current:.4f}</td>'
        f'</tr>'
    )

table_html += '</tbody></table>'
st.markdown(table_html, unsafe_allow_html=True)

st.divider()

# --- Custom C-rate calculator ---
st.subheader("Custom C-rate")
st.markdown("Enter any C-rate to calculate the result.")

custom_col, button_col = st.columns([3, 1])

with custom_col:
    custom_c = st.number_input(
        "C-rate",
        min_value=0.001,
        max_value=1000.0,
        value=1.0,
        step=0.1,
        label_visibility="collapsed",
        key="custom_c",
    )
    st.caption("C-rate value")

with button_col:
    calculate = st.button("Calculate", use_container_width=True)

if calculate:
    custom_time = 1 / custom_c
    custom_density = custom_c * areal_capacity
    custom_current = custom_density * electrode_area

    r1, r2, r3 = st.columns(3)
    r1.metric("Discharge time", f"{custom_time:.4f} h")
    r2.metric("Current density", f"{custom_density:.4f} mA/cm²")
    r3.metric("Total current", f"{custom_current:.4f} mA")
