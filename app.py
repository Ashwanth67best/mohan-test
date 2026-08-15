import streamlit as st
import pandas as pd

# 1. PAGE ENGINE CONFIGURATION
st.set_page_config(page_title="Nexus Enterprise OS", page_icon="🟢", layout="wide")

# 2. BRANDING STYLES (Clean enterprise white & green layout themes)
st.markdown("""
<style>
    /* Main body aesthetic layout styling */
    .stApp {
        background-color: #f8fafc;
        color: #0f172a;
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

    .brand-title {
        color: #0f172a;
        font-weight: 800;
        font-size: 1.8rem;
    }

    .brand-title span {
        color: #00A878; /* Premium enterprise emerald green accent */
    }

    /* Status tags selectors components */
    .status-tag-active {
        background-color: #dcfce7;
        color: #15803d;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-weight: bold;
        font-size: 0.85rem;
    }

    [data-testid="stHeader"] {
        background-color: rgba(0,0,0,0);
    }
</style>
""", unsafe_allow_html=True)

# 3. INITIALIZE NAVIGATION STATE PORTS
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "current_view" not in st.session_state:
    st.session_state.current_view = "login"  # Options: login, forgot_password

# ==========================================
# GATE SCREEN A: MAIN ADMINISTRATIVE LOGIN SIGN-IN
# ==========================================
if not st.session_state.logged_in and st.session_state.current_view == "login":
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align:center;' class='brand-title'>NEX<span>US</span> Gateway</h2>",
                    unsafe_allow_html=True)

        with st.container(border=True):
            st.write("### System Authorization")
            st.caption("Please login to enter your administrative data workspace dashboard node.")

            user = st.text_input("Enter User Name", placeholder="e.g. admin")
            password = st.text_input("Enter Password", type="password", placeholder="••••••••")

            st.markdown("<br>", unsafe_allow_html=True)

            # Action layout grids for Login and Forgot Password links
            btn_col, link_col = st.columns([2, 1])
            with btn_col:
                if st.button("AUTHORIZE SYSTEM ACCESS &rarr;", use_container_width=True, type="primary"):
                    if user.strip() == "admin" and password.strip() == "nexus123":
                        st.session_state.logged_in = True
                        st.rerun()
                    else:
                        st.error("Invalid database master credential match records!")
            with link_col:
                if st.button("Forgot Password? ❓", use_container_width=True):
                    st.session_state.current_view = "forgot_password"
                    st.rerun()

        st.markdown(
            "<p style='text-align:center; color:#94a3b8; font-size:0.8rem; margin-top:2rem;'>Copyright © 1998, 2024, All rights reserved.</p>",
            unsafe_allow_html=True)

# ==========================================
# GATE SCREEN B: UPGRADED FORGOT PASSWORD LINKS MODULE
# ==========================================
elif not st.session_state.logged_in and st.session_state.current_view == "forgot_password":
    col1, col2, col3 = st.columns([1, 2, 1])

    with col2:
        st.markdown("<br><br><br>", unsafe_allow_html=True)
        st.markdown("<h2 style='text-align:center;' class='brand-title'>NEX<span>US</span> Recovery</h2>",
                    unsafe_allow_html=True)

        with st.container(border=True):
            st.write("### Password Reset Link Manager")
            st.caption("Provide your registered email account to fetch authentication profiles.")

            user_recovery = st.text_input("Enter User Name Verification", placeholder="e.g. admin")
            email_target = st.text_input("Enter Registered E-Mail Address", placeholder="username@nexus.ai")

            st.markdown("<br>", unsafe_allow_html=True)

            if st.button("TRIGGER PASSWORD RESET DISPATCH 📬", use_container_width=True, type="primary"):
                if email_target.strip() and user_recovery.strip() == "admin":
                    st.success(f"Success! A secure reset link has been dispatched to {email_target}.")

                    # Custom Enterprise Email Layout Render Container Box
                    st.markdown(f"""
                    <div style="background-color: #ffffff; border: 1px solid #cbd5e1; border-left: 6px solid #00A878; padding: 1.5rem; border-radius: 8px; margin-top: 1.5rem;">
                        <p style="color: #64748b; font-weight: bold; font-size: 0.8rem; margin: 0;">FROM: dispatch@nexus.ai</p>
                        <p style="color: #64748b; font-weight: bold; font-size: 0.8rem; margin: 0;">TO: {email_target}</p>
                        <p style="color: #0f172a; font-weight: bold; font-size: 1.1rem; margin: 0.5rem 0 1rem 0;">SUBJECT: Secure Password Reset Token Request Verification</p>
                        <hr style="border-color: #e2e8f0; margin: 0.5rem 0;">
                        <p style="color: #334155; font-size: 0.95rem; line-height: 1.5;">
                            Hello Administrator,<br><br>
                            A request was made to clear credentials for your Nexus Enterprise OS profile node. Click the secure gateway link below to modify your configuration ruleset parameters:
                        </p>
                        <div style="text-align: center; margin: 1.5rem 0;">
                            <a href="#" style="background-color: #00A878; color: white; padding: 0.6rem 1.5rem; text-decoration: none; border-radius: 6px; font-weight: bold; font-size: 0.9rem;">Reset Access Password Key</a>
                        </div>
                        <p style="color: #94a3b8; font-size: 0.75rem; margin: 1rem 0 0 0;">Token Registry ID Code: TXN-{user_recovery.upper()}-9942183</p>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error("No account matching those validation entry keys found inside system registry maps!")

            if st.button("&larr; Back to System Authorization", use_container_width=True):
                st.session_state.current_view = "login"
                st.rerun()

        st.markdown(
            "<p style='text-align:center; color:#94a3b8; font-size:0.8rem; margin-top:2rem;'>Copyright © 1998, 2024, All rights reserved.</p>",
            unsafe_allow_html=True)

# ==========================================
# PHASE 3: MAIN INTERACTIVE DASHBOARD SYSTEM
# ==========================================
else:
    # Render custom top navbar header
    st.markdown("""
    <div class="enterprise-header">
        <div class="brand-title">NEX<span>US</span> Enterprise System</div>
        <div><span class="status-tag-active">● SUBSCRIPTION ACTIVE</span></div>
    </div>
    """, unsafe_allow_html=True)

    # Left Navigation Sidebar Selection Rules
    st.sidebar.markdown("### 🗺️ MODULE SELECTOR")
    module_page = st.sidebar.radio(
        "Navigate Dashboard Rooms:",
        ["📋 Work List & Payments", "👥 Employee Registry", "🤝 Customer Directory", "📦 Products & Expenses"]
    )

    st.sidebar.markdown("<hr style='margin:2rem 0;'>", unsafe_allow_html=True)
    if st.sidebar.button("EXIT SECURE SESSION 🚪", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.current_view = "login"
        st.rerun()

    # MODULE CHANNEL A: WORK LIST LOGS
    if module_page == "📋 Work List & Payments":
        st.subheader("📋 Core Work List Ledger")
        st.caption("Track payment approvals, items, and aging records across regional locations.")

        work_data = {
            "Select": [True, False],
            "Submission Date": ["12/08/2026 10:15:30", "15/08/2026 11:24:12"],
            "Submitted By": ["R/RL-234567", "R/RL-234567"],
            "Expense Head": ["Project Guindy", "Purchase Guindy"],
            "Transfer To": ["Guindy Branch", "Guindy Storage"],
            "Amount (₹)": [10000.00, 15500.00],
            "Ageing (Days)": [10, 14]
        }
        df_work = pd.DataFrame(work_data)
        st.data_editor(df_work, hide_index=True, use_container_width=True, height=180)

        st.markdown("<br>", unsafe_allow_html=True)
        st.subheader("💰 Payment Purchase Orders (PO)")
        po_data = {
            "Submission Date": ["14/08/2026", "15/08/2026"],
            "Submitted By": ["R/RL-234567", "R/RL-234567"],
            "Vendor Name": ["Guindy Supply Corp", "Guindy Supply Corp"],
            "PO Number": ["2026001", "2026002"],
            "PO Amount (₹)": [10000.00, 20000.00]
        }
        st.table(pd.DataFrame(po_data))

    # MODULE CHANNEL B: EMPLOYEE REGISTRY
    elif module_page == "👥 Employee Registry":
        st.subheader("👥 Internal Employee Management Matrix")

        with st.expander("➕ Add New Employee Profile Record"):
            col_e1, col_e2 = st.columns(2)
            col_e1.text_input("Employee Full Name")
            col_e1.text_input("Employee ID Designation Code")
            col_e2.text_input("Contact Mobile Phone Number")
            col_e2.text_input("Official Corporate E-Mail Handle")
            st.button("Save New Employee to Core Database", type="primary")

        emp_data = {
            "Employee ID": ["230510678", "230510679"],
            "Employee Name": ["Ashwanth Dev", "R/RL-234567"],
            "Designation": ["Lead Engineering Prodigy", "Technical Analyst Support"],
            "Contact Number": ["+91 98401 23456", "+91 98401 99887"],
            "E-Mail Status": ["ashwanth@nexus.ai", "support@nexus.ai"],
            "Status": ["Active", "In-Active"]
        }
        st.data_editor(pd.DataFrame(emp_data), hide_index=True, use_container_width=True, height=180)

    # MODULE CHANNEL C: CUSTOMER DIRECTORY
    elif module_page == "🤝 Customer Directory":
        st.subheader("🤝 Customer Accounts & Invoice Profiles")

        with st.expander("➕ Register New Enterprise Client Customer Profile"):
            c_col1, c_col2 = st.columns(2)
            c_col1.selectbox("Business Type Category", ["Indus", "Infra", "Supply", "Audit"])
            c_col1.text_input("Customer Legal Name")
            c_col1.text_input("Tax Account GST Number Identification")
            c_col2.selectbox("GST Parameter Type", ["SGST", "IGST", "NA"])
            c_col2.selectbox("Invoice Profiling Group", ["B2B", "B2C", "Cash"])
            st.button("Commit Customer to Accounts Registry", type="primary")

        cust_data = {
            "Business Type": ["Indus", "Supply", "Infra"],
            "Customer ID": ["230510678", "230510678", "230510678"],
            "Customer Name": ["Indus Towers Ltd", "Guindy Supply Infrastructure", "Guindy Local Office"],
            "GST Number": ["33ASMPM8643F", "33ASMPM8643F", "NA"],
            "GST Type": ["SGST", "IGST", "NA"],
            "Invoice Type": ["B2B", "B2C", "Cash"],
            "Status": ["Active", "In-Active", "Active"]
        }
        st.data_editor(pd.DataFrame(cust_data), hide_index=True, use_container_width=True, height=200)

    # MODULE CHANNEL D: PRODUCTS & EXPENSES
    elif module_page == "📦 Products & Expenses":
        tab_p, tab_e = st.tabs(["📦 Dynamic Inventory Products", "💸 Operational Expenses Ledger"])

        with tab_p:
            st.write("#### Enterprise Supply Products Records")
            prod_data = {
                "Product Head": ["Materials Core", "Hardware Capex", "Electronics"],
                "Product Code": ["230510678", "230510678", "230510678"],
                "HSN Code": ["HSN-9844", "HSN-1022", "HSN-4410"],
                "Product Description": ["Guindy Project Materials Type A", "Tower Infra Framing Beam",
                                        "Data Port Module Switch"],
                "GST Rate": ["18%", "12%", "5%"],
                "Status": ["Active", "In-Active", "Active"]
            }
            st.data_editor(pd.DataFrame(prod_data), hide_index=True, use_container_width=True, height=180)

        with tab_e:
            st.write("#### Corporate Operational Expenses Logging")
            exp_data = {
                "Expense Head": ["Office Logistics", "Travel Allowance", "Site Subcontracting"],
                "Expense Code": ["230510678", "230510678", "230510678"],
                "SAC Code": ["SAC-5421", "SAC-8871", "SAC-2033"],
                "Expense Description": ["Office Supplies and Maintenances", "Project Travel Guindy Local",
                                        "Site Installation Labor Cost"],
                "TDS Rate": ["2%", "1%", "10%"],
                "GST Rate": ["18%", "5%", "12%"],
                "Status": ["Active", "Active", "In-Active"]
            }
            st.data_editor(pd.DataFrame(exp_data), hide_index=True, use_container_width=True, height=180)
