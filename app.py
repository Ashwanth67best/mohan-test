import streamlit as st
import pandas as pd

# 1. Page Configuration (Makes the dashboard wide and clean)
st.set_page_config(page_title="Nexus Work List", layout="wide")

# 2. Advanced Styling to match your dad's screen exactly
st.markdown("""
<style>
    /* Reset background colors to clean white */
    .stApp {
        background-color: #ffffff !important;
        color: #333333 !important;
    }

    /* Top Nexus Header Navigation Bar */
    .nexus-navbar {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0.5rem 2rem;
        background-color: #ffffff;
        border-bottom: 2px solid #e5e7eb;
    }

    .nexus-logo {
        font-family: 'Arial', sans-serif;
        font-size: 1.8rem;
        font-weight: bold;
        color: #4b5563;
    }
    .nexus-logo span {
        color: #10b981;
    }

    /* Green Work List Section Bar */
    .work-list-bar {
        background-color: #00df89 !important;
        color: white !important;
        font-family: 'Arial', sans-serif;
        font-weight: bold;
        font-size: 1.2rem;
        padding: 0.6rem 1rem;
        margin-top: 0.5rem;
        border-radius: 4px;
    }

    /* Custom Stylings for Table Data Containers */
    .table-container {
        margin-top: 1rem;
        font-family: 'Arial', sans-serif;
    }

    /* Styling for the bottom green toggle blocks */
    .bottom-badge-container {
        margin-top: 2rem;
        display: flex;
        gap: 10px;
    }
    .badge-gray {
        background-color: #f3f4f6;
        color: #4b5563;
        padding: 6px 16px;
        border-radius: 4px;
        font-weight: bold;
        font-size: 0.9rem;
    }
    .badge-green {
        background-color: #00df89;
        color: white;
        padding: 6px 16px;
        border-radius: 4px;
        font-weight: bold;
        font-size: 0.9rem;
    }
</style>
""", unsafe_allow_html=True)

# 3. Render Top Navigation Bar
st.markdown("""
<div class="nexus-navbar">
    <div class="nexus-logo">ne<span>x</span>us</div>
    <div style="font-size: 1.5rem; color: #9ca3af;">🗄️ 🏠 👤 🔔 🛒 🏢 👤 ⚙️</div>
</div>
""", unsafe_allow_html=True)

# 4. Render Green Work List Header Bar
st.markdown('<div class="work-list-bar">Work List</div>', unsafe_allow_html=True)

# 5. Build the Table Data Frame Matrix
# Replicating the columns and rows from your dad's tracker grid
data = {
    "Select": ["🟢", "⚪"],
    "Submit By": ["R/RL-234567", "R/RL-234567"],
    "Submission Date": ["DD/MM/YYYY\nHH:mm:ss", "DD/MM/YYYY\nHH:mm:ss"],
    "Approved By": ["R/RL-234567", "R/RL-234567"],
    "Expense Head": ["Project", "Purchase"],
    "Transfer To": ["Guindy", "Guindy"],
    "Approved Amount": [10000.00, 10000.00],
    "Transferred Amount": ["", ""],
    "Payable Amount": ["", ""],
    "Ageing": [10, 10]
}

df = pd.DataFrame(data)

# 6. Action Control Row (The Sigma Sum symbol and export buttons area)
col_left, col_right = st.columns(2)
with col_left:
    st.markdown("<h2 style='color:#2563eb; margin: 10px 0;'>∑</h2>", unsafe_allow_html=True)
with col_right:
    st.markdown(
        "<div style='text-align: right; margin-top: 15px;'>🗑️ 💾 <span style='background-color:#10b981; color:white; padding:3px 6px; border-radius:3px; font-size:0.8rem; font-weight:bold;'>CSV</span></div>",
        unsafe_allow_html=True)

# 7. Print the main data table view window
st.data_editor(
    df,
    hide_index=True,
    use_container_width=True,
)

# 8. Render the bottom row badges row
st.markdown("""
<div class="bottom-badge-container">
    <div class="badge-gray">Payment</div>
    <div class="badge-green">PO</div>
</div>
""", unsafe_allow_html=True)
