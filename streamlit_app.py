import matplotlib.pyplot as plt
from pathlib import Path
import streamlit as st
import pandas as pd
import joblib

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Customer Churn Analytics",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# PREMIUM THEME
# ----------------------------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F0E6;
    color: #343C2B;
}

[data-testid="stSidebar"] {
    background-color: #E8E4D6;
}

/* Sidebar navigation text visibility */
[data-testid="stSidebar"] div[role="radiogroup"] label,
[data-testid="stSidebar"] div[role="radiogroup"] label p {
    color: #39452F !important;
    opacity: 1 !important;
}

h1, h2, h3 {
    color: #39452F !important;
    font-family: Georgia, serif;
}

.stButton > button {
    background-color: #68764B;
    color: white;
    border: none;
    border-radius: 12px;
    padding: 10px 24px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #4D5B38;
    color: white;
}

[data-testid="stMetric"] {
    background-color: #E5E6D5;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #D5D5C3;
}

[data-baseweb="select"] > div {
    background-color: #FFFDF7;
    border-radius: 10px;
}

[data-testid="stNumberInput"] input {
    background-color: #FFFDF7;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.markdown("""
<h2 style="color:#536047;">🌿 Churn Analytics</h2>
<p style="color:#888;">Customer Intelligence</p>
<hr>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Customer Analytics",
        "Churn Prediction",
        "Reports",
        "Settings"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Customer Churn Prediction System")

# ----------------------------------
# LOAD MODEL AND DATA
# ----------------------------------

try:
    model = joblib.load("models/churn_model.pkl")
    model_columns = joblib.load("models/model_columns.pkl")

    files = list(Path("data").glob("*.xlsx"))

    if not files:
        st.error("Dataset not found inside the data folder.")
        st.stop()

    df_dashboard = pd.read_excel(files[0])

except Exception as e:
    st.error(f"Unable to load project files: {e}")
    st.stop()

# ----------------------------------
# DASHBOARD CALCULATIONS
# ----------------------------------

total_customers = len(df_dashboard)

churned_customers = (
    df_dashboard["Churn Value"] == 1
).sum()

retained_customers = total_customers - churned_customers

churn_rate = (
    churned_customers / total_customers * 100
    if total_customers else 0
)

retention_rate = (
    retained_customers / total_customers * 100
    if total_customers else 0
)

# ----------------------------------
# OVERVIEW PAGE
# ----------------------------------

if page == "Overview":

    st.title("Customer Churn Prediction")
    st.write("Understand customers. Track retention. Predict churn.")

    st.divider()

    st.subheader("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        (col1, "Total Customers", f"{total_customers:,}", "#E5E8D7"),
        (col2, "Churned Customers", f"{churned_customers:,}", "#EBDDD3"),
        (col3, "Retention Rate", f"{retention_rate:.1f}%", "#E7E4C9"),
        (col4, "Churn Rate", f"{churn_rate:.1f}%", "#DCE5E2")
    ]

    for column, label, value, color in cards:
        with column:
            st.markdown(
                f"""
                <div style="
                    background-color: {color};
                    padding: 22px 18px;
                    border-radius: 16px;
                    border: 1px solid #DDDCCF;
                    min-height: 115px;
                ">
                    <p style="color:#536047; font-size:14px;">
                        {label}
                    </p>
                    <h2 style="color:#39452F; margin:0;">
                        {value}
                    </h2>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.divider()

    st.subheader("Welcome to Customer Churn Analytics")

    st.write("""
    This dashboard helps understand customer behaviour,
    analyse churn patterns and predict whether a customer
    is likely to leave the service.
    """)

    st.info("Use the sidebar to explore the different dashboard sections.")

# ----------------------------------
# CUSTOMER ANALYTICS PAGE
# ----------------------------------

elif page == "Customer Analytics":
    st.title("Customer Analytics")
    st.write("Explore customer retention and churn patterns.")

    st.divider()

    chart1, chart2 = st.columns(2)

    with chart1:

        st.subheader("Churn Distribution")

        churn_counts = df_dashboard[
            "Churn Label"
        ].value_counts()

        fig, ax = plt.subplots(figsize=(5, 4))

        ax.pie(
            churn_counts,
            labels=churn_counts.index,
            autopct="%1.1f%%",
            startangle=90,
            colors=["#87966B", "#D9A66C"],
            wedgeprops={"width": 0.38}
        )

        ax.set_title("Customer Retention Overview")
        fig.patch.set_facecolor("#F4F0E6")
        ax.set_facecolor("#F4F0E6")

        st.pyplot(fig)
        plt.close(fig)

    with chart2:

        st.subheader("Churn by Contract")

        contract_data = (
            df_dashboard.groupby("Contract")["Churn Value"].mean() * 100
        )

        fig, ax = plt.subplots(figsize=(5, 4))

        contract_data.plot(
            kind="bar",
            ax=ax,
            color=["#87966B", "#D9A66C", "#B98275"]
        )

        ax.set_ylabel("Churn Rate (%)")
        ax.set_xlabel("Contract Type")
        ax.set_title("Churn Rate by Contract")
        ax.tick_params(axis="x", rotation=15)

        fig.patch.set_facecolor("#F4F0E6")
        ax.set_facecolor("#F4F0E6")

        st.pyplot(fig)
        plt.close(fig)

    st.divider()

    st.subheader("Customer Summary")

    st.dataframe(
        df_dashboard[
            ["Gender", "Contract", "Monthly Charges",
             "Tenure Months", "Churn Label"]
        ].head(20),
        use_container_width=True
    )

# ----------------------------------
# CHURN PREDICTION PAGE
# ----------------------------------

elif page == "Churn Prediction":

    st.title("Customer Churn Prediction")
    st.write("Enter customer details to predict churn.")

    st.divider()

    with st.form("prediction_form"):

        st.subheader("Customer Information")

        col1, col2 = st.columns(2)

        with col1:

            gender = st.selectbox(
                "Gender", ["Female", "Male"]
            )

            senior = st.selectbox(
                "Senior Citizen", ["No", "Yes"]
            )

            partner = st.selectbox(
                "Partner", ["No", "Yes"]
            )

            dependents = st.selectbox(
                "Dependents", ["No", "Yes"]
            )

            tenure = st.slider(
                "Tenure Months", 0, 72, 12
            )

            phone = st.selectbox(
                "Phone Service", ["No", "Yes"]
            )

            multiple_lines = st.selectbox(
                "Multiple Lines",
                ["No", "Yes", "No phone service"]
            )

            internet = st.selectbox(
                "Internet Service",
                ["DSL", "Fiber optic", "No"]
            )

            online_security = st.selectbox(
                "Online Security",
                ["No", "Yes", "No internet service"]
            )

            online_backup = st.selectbox(
                "Online Backup",
                ["No", "Yes", "No internet service"]
            )

        with col2:

            device_protection = st.selectbox(
                "Device Protection",
                ["No", "Yes", "No internet service"]
            )

            tech_support = st.selectbox(
                "Tech Support",
                ["No", "Yes", "No internet service"]
            )

            streaming_tv = st.selectbox(
                "Streaming TV",
                ["No", "Yes", "No internet service"]
            )

            streaming_movies = st.selectbox(
                "Streaming Movies",
                ["No", "Yes", "No internet service"]
            )

            contract = st.selectbox(
                "Contract",
                ["Month-to-month", "One year", "Two year"]
            )

            paperless = st.selectbox(
                "Paperless Billing", ["No", "Yes"]
            )

            payment = st.selectbox(
                "Payment Method",
                [
                    "Electronic check",
                    "Mailed check",
                    "Bank transfer (automatic)",
                    "Credit card (automatic)"
                ]
            )

            monthly = st.number_input(
                "Monthly Charges",
                min_value=0.0,
                value=70.0
            )

            total = st.number_input(
                "Total Charges",
                min_value=0.0,
                value=840.0
            )

            cltv = st.number_input(
                "Customer Lifetime Value",
                min_value=0,
                value=3000
            )

        submitted = st.form_submit_button("Predict Churn")

    if submitted:

        input_data = pd.DataFrame([{
            "Gender": gender,
            "Senior Citizen": senior,
            "Partner": partner,
            "Dependents": dependents,
            "Tenure Months": tenure,
            "Phone Service": phone,
            "Multiple Lines": multiple_lines,
            "Internet Service": internet,
            "Online Security": online_security,
            "Online Backup": online_backup,
            "Device Protection": device_protection,
            "Tech Support": tech_support,
            "Streaming TV": streaming_tv,
            "Streaming Movies": streaming_movies,
            "Contract": contract,
            "Paperless Billing": paperless,
            "Payment Method": payment,
            "Monthly Charges": monthly,
            "Total Charges": total,
            "CLTV": cltv
        }])

        input_encoded = pd.get_dummies(
            input_data,
            drop_first=True
        )

        input_encoded = input_encoded.reindex(
            columns=model_columns,
            fill_value=0
        )

        prediction = model.predict(input_encoded)[0]
        probabilities = model.predict_proba(input_encoded)[0]

        st.divider()
        st.subheader("Prediction Result")

        if prediction == 1:
            st.error("Customer is likely to churn.")
        else:
            st.success("Customer is likely to stay.")

        st.metric(
            "Churn Probability",
            f"{probabilities[1] * 100:.2f}%"
        )

# ----------------------------------
# REPORTS PAGE
# ----------------------------------

elif page == "Reports":

    st.title("Customer Reports")
    st.write("Customer churn report and business summary.")

    st.divider()

    report_data = pd.DataFrame({
        "Metric": [
            "Total Customers",
            "Churned Customers",
            "Retained Customers",
            "Churn Rate",
            "Retention Rate"
        ],
        "Value": [
            total_customers,
            churned_customers,
            retained_customers,
            f"{churn_rate:.2f}%",
            f"{retention_rate:.2f}%"
        ]
    })

    st.dataframe(
        report_data,
        use_container_width=True,
        hide_index=True
    )

    csv = df_dashboard.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Customer Dataset",
        data=csv,
        file_name="customer_churn_report.csv",
        mime="text/csv"
    )

# ----------------------------------
# SETTINGS PAGE
# ----------------------------------

elif page == "Settings":

    st.title("Settings")
    st.write("Project information and model details.")

    st.divider()

    st.subheader("Project Information")

    st.write("**Project:** Customer Churn Prediction")
    st.write("**Technology:** Python, Streamlit, Pandas")
    st.write("**Machine Learning:** Scikit-learn")
    st.write("**Model:** Balanced Logistic Regression")

    st.divider()

    st.subheader("Dataset Information")

    st.write(f"Total records: {total_customers:,}")
    st.write(f"Total columns: {len(df_dashboard.columns)}")

    st.success("Model and dataset loaded successfully.")