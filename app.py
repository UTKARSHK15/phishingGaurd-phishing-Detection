from datetime import datetime
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

from src.feature_extraction import extract_features


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="PhishGuard - URL Detector",
    page_icon="🛡️",
    layout="centered"
)


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

MODEL_PATH = Path("models/phishing_model.pkl")


@st.cache_resource
def load_model():
    saved_data = joblib.load(MODEL_PATH)
    return saved_data["model"], saved_data["features"]


# ==========================================
# SESSION STATE - SCAN HISTORY
# ==========================================

if "scan_history" not in st.session_state:
    st.session_state.scan_history = []


# ==========================================
# APPLICATION HEADING
# ==========================================

st.title("🛡️ PhishGuard")

st.subheader("AI-Powered Phishing URL Detection")

st.write(
    "Check a website URL using our "
    "Machine Learning phishing detection model."
)

st.info(
    "This application analyses URL characteristics. "
    "It does not guarantee that a website is safe."
)


# ==========================================
# CHECK MODEL AVAILABILITY
# ==========================================

if not MODEL_PATH.exists():
    st.error("Model not found. Please train the model first.")
    st.stop()

try:
    model, feature_names = load_model()

except Exception as error:
    st.error(f"Could not load model: {error}")
    st.stop()

st.success("Machine Learning model loaded successfully!")


# ==========================================
# URL INPUT
# ==========================================

st.markdown("### Enter Website URL")

url = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)


# ==========================================
# URL SCANNING
# ==========================================

if st.button("🔍 Scan URL", use_container_width=True):

    if not url.strip():

        st.warning("Please enter a website URL.")

    elif any(char.isspace() for char in url):

        st.error("Please enter a valid URL without spaces.")

    else:

        try:

            # Extract URL features
            features = extract_features(url.strip())

            input_data = pd.DataFrame(
                [features],
                columns=feature_names
            )

            # Predict website classification
            prediction = model.predict(input_data)[0]

            probabilities = model.predict_proba(input_data)[0]

            confidence = max(probabilities) * 100

            # ==================================
            # SAVE SCAN RESULT
            # ==================================

            scan_record = {
                "Date": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "URL": url.strip(),
                "Prediction": (
                    "Phishing" if prediction == 1
                    else "Legitimate"
                ),
                "Confidence": round(confidence, 2)
            }

            st.session_state.scan_history.append(scan_record)

            # ==================================
            # DISPLAY SCAN RESULTS
            # ==================================

            st.markdown("---")
            st.markdown("### Scan Results")

            if prediction == 1:

                st.error(
                    "🚨 PHISHING URL DETECTED"
                )

                st.write(
                    "The model identified suspicious "
                    "URL characteristics."
                )

            else:

                st.success(
                    "✅ CLASSIFIED AS LEGITIMATE"
                )

                st.write(
                    "The model did not identify enough "
                    "suspicious characteristics."
                )

            st.metric(
                "Model Prediction Confidence",
                f"{confidence:.2f}%"
            )

            st.caption(
                "Confidence is not a safety guarantee. "
                "A legitimate prediction does not prove "
                "that a website is safe."
            )

            # ==================================
            # SHOW EXTRACTED FEATURES
            # ==================================

            with st.expander("View URL Features"):

                feature_table = pd.DataFrame(
                    list(features.items()),
                    columns=["Feature", "Value"]
                )

                st.dataframe(
                    feature_table,
                    use_container_width=True
                )

        except Exception as error:

            st.error(f"Scanning error: {error}")


# ==========================================
# SCAN HISTORY SECTION
# ==========================================

st.markdown("---")

st.header("📋 Scan History")

if st.session_state.scan_history:

    history_df = pd.DataFrame(
        st.session_state.scan_history
    )

    st.dataframe(
        history_df,
        use_container_width=True
    )

    # Download scan history as CSV
    csv_data = history_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Scan History",
        data=csv_data,
        file_name="phishguard_scan_history.csv",
        mime="text/csv"
    )

else:

    st.info(
        "No URLs scanned yet. Start scanning!"
    )


# ==========================================
# FOOTER
# ==========================================

st.markdown("---")

st.caption(
    "PhishGuard | Cybersecurity Machine Learning Project"
)

st.caption(
    "Educational tool. Never enter passwords or "
    "sensitive information into suspicious websites."
)