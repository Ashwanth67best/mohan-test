import streamlit as st
import pandas as pd

# 1. PAGE ENGINE CONFIGURATION
st.set_page_config(page_title="Nexus Enterprise OS", page_icon="🟢", layout="wide")

# 2. STRICT DESIGN RULES
st.markdown("""
<style>
    /* Main body background theme styling */
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
    }

    /* Center columns adjustments */
    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0);
    }

    .brand-title {
        color: #0f172a;
        font-weight: 800;
        font-size: 1.8rem;
        text-align: center;
    }
    .brand-title span {
        color: #00df89;
    }

    /* Top Navigation bar header */
    .enterprise-header {
        background-color: #ffffff;
        padding: 1rem 2rem;
        border-bottom: 2px solid #e2e8f0;
        display: flex;
        justify-content: space-between;
        align-items: center;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }
    .status-tag-active {
        background-color: #dcfce7;
        color: #15803d;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: bold;
        font-size: 0.85rem;
    }

    /* Custom CSS to build your exact green update card matching the screenshot */
    .green-reset-card {
        background-color: #00df89 !important;
        border-radius: 16px !important;
        padding: 2.5rem !important;
        box-shadow: 0 10px 25px rgba(0, 223, 137, 0.2);
        color: white !important;
        text-align: center;
    }

    /* Make input text inside the green card clean white */
    .green-reset-card input {
        background-color: rgba(255, 255, 255, 0.9) !important;
        color: #333333 !important;
        border-radius: 8px !important;
    }
</style>
""", unsafe_allow_html=True)

# 3. INITIALIZE SECURE STATE PORTS
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_view" not in st.session_state:
    st.session_state.current_view = "login"  # Options: login, forgot_password, reset_screen
if "master_password" not in st.session_state:
    st.session_state.master_password = "nexus123"

# ==========================================
# GATE SCREEN A: LOGIN SIGN-IN
# ==========================================
if not st.session_state.logged_in and st.session_state.current_view == "login":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 class='brand-title'>NEX<span>US</span> Gateway</h2>", unsafe_allow_html=True)
        with st.container(border=True):
            st.write("### System Authorization")
            user = st.text_input("Enter User Name", placeholder="e.g. admin")
            password = st.text_input("Enter Password", type="password", placeholder="••••••••")
            st.markdown("<br>", unsafe_allow_html=True)

            btn_col, link_col = st.columns(2)
            with btn_col:
                if st.button("AUTHORIZE SYSTEM ACCESS &rarr;", use_container_width=True, type="primary"):
                    if user.strip() == "admin" and password.strip() == st.session_state.master_password:
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error("Invalid database master credential match records!")
            with link_col:
                if st.button("Forgot Password? ❓", use_container_width=True):
                    st.session_state.current_view = "forgot_password"
                    st.rerun()

# ==========================================
# GATE SCREEN B: FORGOT PASSWORD LINKS MODULE
# ==========================================
elif not st.session_state.logged_in and st.session_state.current_view == "forgot_password":
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 class='brand-title'>NEX<span>US</span> Recovery</h2>", unsafe_allow_html=True)
        with st.container(border=True):
            st.write("### Password Reset Link Manager")
            user_recovery = st.text_input("Enter User Name Verification", placeholder="e.g. admin")
            email_target = st.text_input("Enter Registered E-Mail Address", placeholder="username@nexus.ai")
            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("TRIGGER PASSWORD RESET DISPATCH 📬", use_container_width=True, type="primary"):
                if email_target.strip() and user_recovery.strip() == "admin":
                    st.success(f"Success! Secure instructions sent to {email_target}.")
                    st.session_state.dispatch_ready = True
                else:
                    st.error("No account validation entry keys found!")

            if st.session_state.get("dispatch_ready", False):
                st.markdown(f"""
                <div style="background-color: #ffffff; border: 1px solid #cbd5e1; border-left: 6px solid #00df89; padding: 1.5rem; border-radius: 8px; margin-top: 1.5rem;">
                    <p style="color: #64748b; font-weight: bold; font-size: 0.8rem; margin: 0;">FROM: dispatch@nexus.ai</p>
                    <p style="color: #64748b; font-weight: bold; font-size: 0.8rem; margin: 0;">TO: {email_target}</p>
                    <p style="color: #0f172a; font-weight: bold; font-size: 1.1rem; margin: 0.5rem 0 1rem 0;">SUBJECT: Security Password Reset Token Request</p>
                    <p style="color: #334155; font-size: 0.95rem;">Hello Admin, click the button link below to update your configuration profile passkey parameters:</p>
                </div>
                """, unsafe_allow_html=True)
                if st.button("GO TO INTERACTIVE RESET SCREEN &rarr;", use_container_width=True):
                    st.session_state.current_view = "reset_screen"
                    st.rerun()

            if st.button("&larr; Back to System Authorization", use_container_width=True):
                st.session_state.current_view = "login"
                st.rerun()

# ==========================================
# GATE SCREEN C: YOUR AMAZING GREEN PASSWORD CHANGER VIEW CARD
# ==========================================
elif not st.session_state.logged_in and st.session_state.current_view == "reset_screen":
    col1, col2, col3 = st.columns([1, 1.8, 1])
    with col2:
        st.markdown("<br><br><br><br>", unsafe_allow_html=True)

        # Injecting your exact green box shape layout frame
        st.markdown('<div class="green-reset-card">', unsafe_allow_html=True)
        new_pass = st.text_input("New Password", type="password", placeholder="Enter new secret key...")
        confirm_pass = st.text_input("Confirm Password", type="password", placeholder="Repeat your new key...")
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Giant green checkmark box button to commit changes!
        if st.button("✅", use_container_width=True):
            if new_pass.strip() == "" or confirm_pass.strip() == "":
                st.error("Password string parameters cannot be left blank!")
            elif new_pass == confirm_pass:
                st.session_state.master_password = new_pass
                st.success("Database Security Keys updated perfectly! Returning to Gateway...")
                import time

                st.session_state.current_view = "login"
                st.session_state.dispatch_ready = False
                st.rerun()
            else:
                st.error("Passwords mismatch parameter strings error!")

# ==========================================
# MAIN INTERACTIVE CORE DATA DASHBOARD
# ==========================================
else:
    st.markdown("""
    <div class="enterprise-header">
        <div class="brand-title">NEX<span>US</span> Enterprise System</div>
        <div><span class="status-tag-active">● SUBSCRIPTION ACTIVE</span></div>
    </div>
    """, unsafe_allow_html=True)

    st.sidebar.markdown("### 🗺️ MODULE SELECTOR")
    module_page = st.sidebar.radio(
        "Navigate Dashboard Rooms:",
        ["📋 Work List & Payments", "👥 Employee Registry"]
    )

    if st.sidebar.button("EXIT SECURE SESSION 🚪", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.current_view = "login"
        st.rerun()

    if module_page == "📋 Work List & Payments":
        st.subheader("📋 Core Work List Ledger")
        work_data = {
            "Select": [True, False],
            "Submission Date": ["12/08/2026 10:15:30", "15/08/2026 11:24:12"],
            "Submitted By": ["R/RL-234567", "R/RL-234567"],
            "Expense Head": ["Project Guindy", "Purchase Guindy"],
            "Transfer To": ["Guindy Branch", "Guindy Storage"],
            "Amount (₹)": [10000.00, 15500.00],
            "Ageing (Days)": [12, 14]
        }
        st.data_editor(pd.DataFrame(work_data), hide_index=True, use_container_width=True)

    elif module_page == "👥 Employee Registry":
        st.subheader("👥 Internal Employee Management Matrix")
        emp_data = {
            "Employee ID": ["230510678", "230510679"],
            "Employee Name": ["Ashwanth Dev", "R/RL-234567"],
            "Designation": ["Lead Engineering Prodigy", "Technical Analyst Support"],
            "Contact Number": ["+91 98401 23456", "+91 98401 99887"]
        }
        st.data_editor(pd.DataFrame(emp_data), hide_index=True, use_container_width=True)
