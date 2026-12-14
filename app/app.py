import streamlit as st
import pandas as pd
import joblib
from pathlib import Path


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Customer Churn Predictor",
    page_icon="📊",
    layout="wide"
)

st.title('📊 Customer Churn Predictor')

st.write('Welcome to the Customer Churn Predictor App!')

st.success('Streamlit app is working successfully!')

# =========================================================
# LOAD MODEL FILES
# =========================================================

# =========================================================
# LOAD MODEL FILES - DEBUG VERSION
# =========================================================

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "Random_Forest_Model.pkl"
FEATURE_PATH = MODEL_DIR / "feature_names.pkl"
DEFAULT_INPUT_PATH = MODEL_DIR / "default_input.pkl"

st.write("### Model Loading Diagnostics")

st.write("App location:", str(BASE_DIR))
st.write("Model folder:", str(MODEL_DIR))

st.write("Model file exists:", MODEL_PATH.exists())
st.write("Feature file exists:", FEATURE_PATH.exists())
st.write("Default input exists:", DEFAULT_INPUT_PATH.exists())

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

@st.cache_data
def load_features():
    return joblib.load(FEATURE_PATH)

@st.cache_data
def load_default_input():
    return joblib.load(DEFAULT_INPUT_PATH)

try:
    model = load_model()
    st.success("Random Forest model loaded!")

    feature_names = load_features()
    st.success("Feature names loaded!")

    default_input = load_default_input()
    st.success("Default input loaded!")

except Exception as e:
    st.error("MODEL LOADING FAILED")
    st.exception(e)
    st.stop()






 

# =========================================================
# HEADER
# =========================================================



st.markdown(
    """
    ### Predict whether a customer is likely to churn

    Enter the customer's information below and the trained
    **Random Forest model** will predict the likelihood of churn.
    """
)

st.divider()


# =========================================================
# HELPER FUNCTION
# =========================================================

def set_feature(row, possible_names, value):
    """
    Updates a feature if the corresponding column exists.
    Works with both normal columns and one-hot encoded columns.
    """

    for name in possible_names:

        if name in row.columns:
            row.loc[:, name] = value
            return

    # Handle one-hot encoded columns
    for name in possible_names:

        matching_columns = [
            col for col in row.columns
            if col.lower() == name.lower()
        ]

        if matching_columns:
            row.loc[:, matching_columns[0]] = value
            return


def set_one_hot(row, prefix, selected_value):
    """
    Handles one-hot encoded categorical variables.
    """

    matching_columns = [
        col for col in row.columns
        if col.lower().startswith(prefix.lower())
    ]

    if not matching_columns:
        return

    for col in matching_columns:
        row.loc[:, col] = 0

    selected_column = f"{prefix}{selected_value}"

    for col in matching_columns:
        if col.lower() == selected_column.lower():
            row.loc[:, col] = 1


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.header("👤 Customer Information")

st.sidebar.subheader("Basic Information")

tenure = st.sidebar.number_input(
    "Tenure (Months)",
    min_value=0,
    max_value=100,
    value=12
)

monthly_charge = st.sidebar.number_input(
    "Monthly Charge",
    min_value=0.0,
    value=70.0,
    step=1.0
)

total_charges = st.sidebar.number_input(
    "Total Charges",
    min_value=0.0,
    value=800.0,
    step=10.0
)

satisfaction = st.sidebar.slider(
    "Satisfaction Score",
    min_value=1,
    max_value=5,
    value=3
)

churn_score = st.sidebar.slider(
    "Churn Score",
    min_value=0,
    max_value=100,
    value=50
)

number_referrals = st.sidebar.number_input(
    "Number of Referrals",
    min_value=0,
    max_value=20,
    value=0
)


st.sidebar.subheader("Customer Details")

senior_citizen = st.sidebar.selectbox(
    "Senior Citizen",
    ["No", "Yes"]
)

married = st.sidebar.selectbox(
    "Married",
    ["No", "Yes"]
)

dependents = st.sidebar.selectbox(
    "Dependents",
    ["No", "Yes"]
)

contract = st.sidebar.selectbox(
    "Contract",
    ["Month-to-Month", "One Year", "Two Year"]
)

internet_type = st.sidebar.selectbox(
    "Internet Type",
    ["DSL", "Fiber Optic", "Cable", "No Internet"]
)

payment_method = st.sidebar.selectbox(
    "Payment Method",
    [
        "Bank Withdrawal",
        "Credit Card",
        "Mailed Check"
    ]
)


# =========================================================
# CREATE COMPLETE INPUT
# =========================================================

input_data = default_input.copy()

# Make sure the columns are in exactly the same order
input_data = input_data[feature_names]


# =========================================================
# UPDATE NUMERICAL FEATURES
# =========================================================

set_feature(
    input_data,
    ["Tenure in Months", "Tenure"],
    tenure
)

set_feature(
    input_data,
    ["Monthly Charge"],
    monthly_charge
)

set_feature(
    input_data,
    ["Total Charges"],
    total_charges
)

set_feature(
    input_data,
    ["Satisfaction Score"],
    satisfaction
)

set_feature(
    input_data,
    ["Churn Score"],
    churn_score
)

set_feature(
    input_data,
    ["Number of Referrals"],
    number_referrals
)


# =========================================================
# UPDATE BINARY FEATURES
# =========================================================

set_feature(
    input_data,
    ["Senior Citizen"],
    1 if senior_citizen == "Yes" else 0
)

set_feature(
    input_data,
    ["Married"],
    1 if married == "Yes" else 0
)

set_feature(
    input_data,
    ["Dependents"],
    1 if dependents == "Yes" else 0
)


# =========================================================
# CONTRACT
# =========================================================

contract_encoding = {
    "Month-to-Month": 0,
    "One Year": 1,
    "Two Year": 2
}

set_feature(
    input_data,
    ["Contract"],
    contract_encoding[contract]
)

# If Contract was one-hot encoded
set_one_hot(
    input_data,
    "Contract_",
    contract
)


# =========================================================
# INTERNET TYPE
# =========================================================

set_one_hot(
    input_data,
    "Internet Type_",
    internet_type
)


# =========================================================
# PAYMENT METHOD
# =========================================================

set_one_hot(
    input_data,
    "Payment Method_",
    payment_method
)


# =========================================================
# MAIN SCREEN
# =========================================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Tenure",
        f"{tenure} months"
    )

with col2:
    st.metric(
        "Monthly Charge",
        f"₹{monthly_charge:,.2f}"
    )

with col3:
    st.metric(
        "Satisfaction",
        f"{satisfaction}/5"
    )


st.divider()


# =========================================================
# PREDICTION
# =========================================================

if st.button(
    "🔮 Predict Customer Churn",
    type="primary",
    use_container_width=True
):

    try:

        prediction = model.predict(input_data)[0]

        # Probability
        if hasattr(model, "predict_proba"):
            probability = model.predict_proba(input_data)[0]

            churn_probability = probability[1] * 100
            stay_probability = probability[0] * 100

        else:
            churn_probability = None
            stay_probability = None


        st.divider()

        # =================================================
        # RESULT
        # =================================================

        if prediction == 1:

            st.error(
                "⚠️ HIGH CHURN RISK\n\n"
                "This customer is likely to churn."
            )

        else:

            st.success(
                "✅ LOW CHURN RISK\n\n"
                "This customer is likely to stay."
            )


        # =================================================
        # PROBABILITY
        # =================================================

        if churn_probability is not None:

            col1, col2 = st.columns(2)

            with col1:

                st.metric(
                    "Churn Probability",
                    f"{churn_probability:.2f}%"
                )

                st.progress(
                    int(churn_probability)
                )

            with col2:

                st.metric(
                    "Stay Probability",
                    f"{stay_probability:.2f}%"
                )

                st.progress(
                    int(stay_probability)
                )


        # =================================================
        # CUSTOMER SUMMARY
        # =================================================

        st.subheader("📋 Customer Summary")

        summary = pd.DataFrame({
            "Feature": [
                "Tenure",
                "Monthly Charge",
                "Total Charges",
                "Satisfaction Score",
                "Churn Score",
                "Contract",
                "Internet Type",
                "Payment Method"
            ],
            "Value": [
                f"{tenure} months",
                f"₹{monthly_charge:,.2f}",
                f"₹{total_charges:,.2f}",
                f"{satisfaction}/5",
                churn_score,
                contract,
                internet_type,
                payment_method
            ]
        })

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )


        # =================================================
        # RECOMMENDATION
        # =================================================

        st.subheader("💡 Recommendation")

        if prediction == 1:

            st.warning(
                """
                Consider taking retention actions such as:
                
                • Offering a suitable plan or discount  
                • Contacting the customer to understand concerns  
                • Improving customer support  
                • Providing incentives for longer-term contracts
                """
            )

        else:

            st.info(
                """
                This customer currently appears to have a low
                probability of churn. Continue providing good
                service and monitor their engagement.
                """
            )


    except Exception as e:

        st.error("Prediction failed.")

        st.write("Error:")
        st.code(str(e))


# =========================================================
# FOOTER
# =========================================================

st.divider()

st.caption(
    "Customer Churn Prediction • Machine Learning Project "
    "using Random Forest"
)
