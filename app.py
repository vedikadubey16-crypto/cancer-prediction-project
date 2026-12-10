
import os
import requests
import streamlit as st


# ==========================================================
# 1. PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="Cancer Cell Detection | AI Prediction",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================================
# 2. BACKEND CONFIGURATION
# ==========================================================

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")

PREDICT_URL = f"{API_URL}/predict"


# ==========================================================
# 3. FEATURE CONFIGURATION
# Exact features expected by final_model.pkl
# ==========================================================

FEATURE_GROUPS = {
    "Worst Cell Measurements": [
        "worst texture",
        "worst radius",
        "worst concave points",
        "worst area",
        "worst perimeter",
        "worst symmetry",
        "worst smoothness"
    ],

    "Mean Cell Measurements": [
        "mean texture",
        "mean concave points",
        "mean area",
        "mean radius"
    ],

    "Measurement Error": [
        "radius error",
        "area error"
    ]
}

# Exact order used during model training
FEATURE_ORDER = [
    "worst texture",
    "worst radius",
    "worst concave points",
    "worst area",
    "worst perimeter",
    "radius error",
    "mean texture",
    "mean concave points",
    "area error",
    "worst symmetry",
    "mean area",
    "worst smoothness",
    "mean radius"
]


# ==========================================================
# 4. PROFESSIONAL WEBSITE STYLING
# ==========================================================

st.markdown("""
<style>

/* Main website background */
.stApp {
    background-color: #f3f7fb;
}

/* Main content width */
.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main title */
h1 {
    color: #15364d !important;
    font-size: 2.4rem !important;
    font-weight: 800 !important;
    text-align: center;
    letter-spacing: -0.7px;
}

/* Section headings */
h2, h3 {
    color: #15364d !important;
    font-weight: 750 !important;
}

/* General text */
.stApp p {
    color: #40596c;
}

/* Input labels */
[data-testid="stWidgetLabel"] p {
    color: #24445a !important;
    font-size: 0.95rem !important;
    font-weight: 650 !important;
}

/* Number input fields */
div[data-testid="stNumberInput"] input {
    background-color: #ffffff !important;
    color: #17364d !important;
    border: 1px solid #cbd8e2 !important;
    border-radius: 9px !important;
}

/* Input buttons */
div[data-testid="stNumberInput"] button {
    color: #087e8b !important;
}

/* Form submit button */
.stFormSubmitButton button {
    background: linear-gradient(
        90deg,
        #087e8b,
        #12a4a0
    ) !important;

    color: white !important;
    border: none !important;
    border-radius: 11px !important;
    min-height: 52px;
    font-size: 17px !important;
    font-weight: 750 !important;
    width: 100%;
    transition: 0.2s ease;
}

/* Button hover effect */
.stFormSubmitButton button:hover {
    background: #066875 !important;
    transform: translateY(-2px);
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: #ffffff;
    border: 1px solid #dce6ed;
    border-radius: 15px;
}

/* Metrics */
[data-testid="stMetric"] {
    background: #f7fafc;
    border: 1px solid #e1eaf0;
    border-radius: 12px;
    padding: 16px;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 11px;
}

/* Progress bar */
.stProgress > div > div > div {
    background-color: #0b9295;
}

/* Footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 5. WEBSITE HEADER
# ==========================================================

st.title("🧬 Cancer Cell Detection")

st.markdown(
    """
    <p style="
        text-align:center;
        color:#647b8c;
        font-size:17px;
    ">
        Intelligent Cancer Classification Using Machine Learning
    </p>
    """,
    unsafe_allow_html=True
)

st.write("")

# Top information section
col1, col2, col3 = st.columns(3)

with col1:
    st.container(border=True).markdown(
        "**🧠 Machine Learning**\n\n"
        "Trained Logistic Regression model"
    )

with col2:
    st.container(border=True).markdown(
        "**🔬 13 Selected Features**\n\n"
        "Optimized cell measurement inputs"
    )

with col3:
    st.container(border=True).markdown(
        "**⚡ Instant Prediction**\n\n"
        "Connected through FastAPI"
    )

st.divider()


# ==========================================================
# 6. INTRODUCTION
# ==========================================================

st.subheader("Cell Measurement Analysis")

st.write(
    "Enter the required cell measurement values below. "
    "The trained machine learning model will analyze the "
    "provided features and generate a classification."
)

st.info(
    "Please enter measurements using the same units and "
    "scale as the dataset used to train the model."
)


# ==========================================================
# 7. INPUT FORM
# ==========================================================

input_data = {}

with st.form("cancer_prediction_form"):

    st.subheader("Patient Cell Measurement Inputs")

    st.caption(
        "Complete all 13 selected feature measurements."
    )

    for group_name, features in FEATURE_GROUPS.items():

        st.divider()

        st.markdown(f"### {group_name}")

        col1, col2 = st.columns(2)

        for index, feature in enumerate(features):

            with col1 if index % 2 == 0 else col2:

                input_data[feature] = st.number_input(
                    label=feature.title(),
                    min_value=0.0,
                    value=0.0,
                    step=0.01,
                    format="%.4f",
                    key=f"input_{feature}"
                )

    st.divider()

    submitted = st.form_submit_button(
        "🔍  Predict Cancer Classification",
        use_container_width=True
    )


# ==========================================================
# 8. FASTAPI BACKEND CONNECTION
# ==========================================================

if submitted:

    # Prepare input in the exact model feature order
    payload = {
        feature: float(input_data[feature])
        for feature in FEATURE_ORDER
    }

    try:

        with st.spinner(
            "Analyzing cell measurements. Please wait..."
        ):

            response = requests.post(
                PREDICT_URL,
                json={"data": payload},
                timeout=30
            )

        # --------------------------------------------------
        # SUCCESSFUL RESPONSE
        # --------------------------------------------------

        if response.status_code == 200:

            result_data = response.json()

            classification = result_data["result"]

            probability = float(
                result_data["cancer_probability"]
            )

            # Validate backend response
            if classification not in ["Benign", "Malignant"]:

                st.error(
                    "Unexpected classification returned by backend."
                )

            elif not 0 <= probability <= 1:

                st.error(
                    "Invalid probability returned by backend."
                )

            else:

                st.divider()

                st.subheader("📋 Prediction Analysis Report")

                # ------------------------------------------
                # RESULT CARD
                # ------------------------------------------

                with st.container(border=True):

                    if classification == "Benign":

                        st.success(
                            "✓ Model Classification: BENIGN"
                        )

                    else:

                        st.error(
                            "⚠ Model Classification: MALIGNANT"
                        )

                    st.write("")

                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            label="Predicted Classification",
                            value=classification
                        )

                    with col2:

                        st.metric(
                            label="Model-Estimated Malignant Probability",
                            value=f"{probability:.2%}"
                        )

                    st.write("")

                    st.markdown(
                        "**Malignant probability indicator**"
                    )

                    st.progress(
                        probability,
                        text=f"{probability:.2%}"
                    )

                    st.caption(
                        "The probability represents the model's "
                        "estimated probability for the malignant "
                        "class, assuming the backend maps class 1 "
                        "to malignant."
                    )

                st.success(
                    "Prediction successfully received from FastAPI!"
                )

        # --------------------------------------------------
        # BACKEND ERROR
        # --------------------------------------------------

        else:

            st.error(
                f"Backend Error: {response.status_code}"
            )

            st.code(response.text)

    # ------------------------------------------------------
    # CONNECTION ERRORS
    # ------------------------------------------------------

    except requests.exceptions.ConnectionError:

        st.error(
            "Unable to connect to the FastAPI backend. "
            "Please make sure your backend is running."
        )

    except requests.exceptions.Timeout:

        st.error(
            "The backend response timed out. Please try again."
        )

    except (KeyError, TypeError, ValueError) as error:

        st.error(
            f"Unable to process the prediction response: {error}"
        )

    except requests.exceptions.RequestException as error:

        st.error(
            f"Request failed: {error}"
        )


# ==========================================================
# 9. PROFESSIONAL FOOTER
# ==========================================================

st.divider()

st.markdown(
    """
    <div style="
        text-align:center;
        padding:15px 5px;
        color:#718394;
        font-size:13px;
    ">
        <b>Cancer Cell Detection System</b>
        <br>
        Machine Learning Project
        <br><br>
        Developed using Python | Scikit-learn | FastAPI | Streamlit
        <br><br>
        Educational demonstration only. This application is
        not a medical diagnostic tool and must not be used
        for healthcare decisions. Please consult a qualified
        healthcare professional for medical evaluation.
    </div>
    """,
    unsafe_allow_html=True
)
