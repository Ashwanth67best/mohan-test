import streamlit as st
import pandas as pd

# 1. Page Configuration (Centered to keep proper matching proportions)
st.set_page_config(page_title="Nexus Work List")

# 2. Tight CSS styling rules to perfectly mimic your dad's screenshot layout
st.markdown("""
<style>
    /* Reset main backgrounds to clean solid white */
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #ffffff !important;
        color: #333333 !important;
    }

    /* Clean out default top header graphics */
    header, [data-testid="stHeader"] {
        background-color: transparent !important;
    }

    /* Set narrow block size dimensions to match his layout frame */
    [data-testid="stMainBlockContainer"] {
        max-width: 1200px !important;
        padding-top: 1rem !important;
        padding-bottom: 2rem !important;
        margin: auto !important;
    }

    /* Top Spaced Navigation Bar Module Container */
    .nexus-navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.5rem 1rem;
        background-color: #ffffff;
        border-bottom: 1px solid #e2e8f0;
        margin-bottom: 0.5rem;
    }

    .nexus-logo {
        font-family: Arial, sans-serif;
        font-size: 1.6rem;
        font-weight: bold;
        color: #4b5563;
        letter-spacing: -0.5px;
    }

    /* Spaced out icon layouts */
    .icon-row {
        font-size: 1.5rem; 
        display: flex; 
        gap: 35px; 
        align-items: center; 
        opacity: 0.8; 
        font-family: sans-serif;
    }

    /* Clean sharp bright green list banner bar */
    .work-list-bar {
        background-color: #00df89 !important;
        color: white !important;
        font-family: Arial, sans-serif;
        font-weight: bold;
        font-size: 1rem;
        padding: 0.5rem 0.8rem;
        border-radius: 2px;
    }

    /* Inner items controls row configuration formatting */
    .control-row {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-top: 0.6rem;
        margin-bottom: 0.4rem;
    }

    .sigma-sym {
        color: #2563eb;
        font-size: 2rem;
        font-family: sans-serif;
    }

    .icon-group {
        display: flex;
        align-items: center;
        gap: 16px;
        font-size: 1.2rem;
    }

    .csv-badge {
        background-color: #10b981;
        color: white;
        padding: 2px 6px;
        border-radius: 2px;
        font-size: 0.7rem;
        font-weight: bold;
        font-family: Arial, sans-serif;
    }

    /* Force white data cells across the spreadsheet widget container blocks */
    div[data-testid="stDataEditor"] div {
        background-color: #ffffff !important;
    }

    /* Bottom status indicator row elements stylings handles */
    .bottom-badge-container {
        margin-top: 1.5rem;
        display: flex;
        gap: 8px;
    }

    .badge-gray {
        background-color: #ffffff;
        color: #4b5563;
        padding: 5px 16px;
        border: 1px solid #cfd5db;
        border-radius: 2px;
        font-weight: 500;
        font-size: 0.8rem;
    }

    .badge-green {
        background-color: #00df89;
        color: white;
        padding: 5px 16px;
        border-radius: 2px;
        font-weight: bold;
        font-size: 0.8rem;
    }
</style>
""", unsafe_allow_html=True)

# 3. Print Top Spaced Bar Component
st.markdown("""
<div class="nexus-navbar">
    <div class="nexus-logo">ne<span style="color: #00df89;">x</span>us</div>
    <div class="icon-row">
        <span>🥞</span>
        <span>🏠</span>
        <span>👤⁺</span>
        <span>🔔</span>
        <span>🛒</span>
        <span>🏢</span>
        <span>👤</span>
        <span style="color: #333; font-weight: bold;">⏻</span>
    </div>
</div>
""", unsafe_allow_html=True)

# 4. Print Bright Green List Heading Frame
st.markdown('<div class="work-list-bar">Work List</div>', unsafe_allow_html=True)

# 5. Print Sub-Header Control Symbols Rows Blocks
st.markdown("""
<div class="control-row">
    <div class="sigma-sym">Σ</div>
    <div class="icon-group">
        <span style="color: #cc0000; font-weight: bold;">ⓘ</span>
        <span>🗑️</span>
        <span class="csv-badge">📥 CSV</span>
    </div>
</div>
""", unsafe_allow_html=True)

# 6. Build the Clean Data Table Matrix Spreadsheet Framework
data = {
    "Select": ["🟢", "⚪"],
    "Submit By": ["R/RL-234567", "R/RL-234567"],
    "Submission Date": ["DD/MM/YYYY\nHH:mm:ss", "DD/MM/YYYY\nHH:mm:ss"],
    "Approved By": ["R/RL-234567", "R/RL-234567"],
    "Expense Head": ["Project", "Purchase"],
    "Transfer To": ["Guindy", "Guindy"],
    "Approved Amount": [10000.00, 10000.00],
    "Transferred Amount": [None, None],
    "Payable Amount": [None, None],
    "Ageing": [10, 10]
}

df = pd.DataFrame(data)

# 7. Print the main data sheets components tables modules
st.data_editor(
    df,
    hide_index=True,
    use_container_width=True,
    disabled=True,
    height=250 # Forces the table grid framework box to be taller!
)


# 8. Render Bottom Badge buttons rows items fields
st.markdown("""
<div class="bottom-badge-container">
    <div class="badge-gray">Payment</div>
    <div class="badge-green">PO</div>
</div>
""", unsafe_allow_html=True)
