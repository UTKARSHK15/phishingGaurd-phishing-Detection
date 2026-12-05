import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

from src.feature_extraction import extract_features

# Page configuration
st.set_page_config(
    page_title="PhishGuard - URL Detector",
    page_icon="🛡️",
    layout="centered"
)

# Load trained model
MODEL_PATH = Path("models/phishing_model.pkl")

@st.cache_resource
def load_model():
    saved_data = joblib.load(MODEL_PATH)
    return saved_data["model"], saved_data["features"]

# Application heading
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

# Check model availability
if not MODEL_PATH.exists():
    st.error("Model not found. Please train the model first.")
    st.stop()

try:
    model, feature_names = load_model()
except Exception as error:
    st.error(f"Could not load model: {error}")
    st.stop()

st.success("Machine Learning model loaded successfully!")

# URL input
st.markdown("### Enter Website URL")

url = st.text_input(
    "Website URL",
    placeholder="https://example.com"
)

# Prediction button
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

            # Predict
            prediction = model.predict(input_data)[0]
            probabilities = model.predict_proba(input_data)[0]

            confidence = max(probabilities) * 100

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

            # Show extracted features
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

# Footer
st.markdown("---")

st.caption(
    "PhishGuard | Cybersecurity Machine Learning Project"
)

st.caption(
    "Educational tool. Never enter passwords or "
    "sensitive information into suspicious websites."
)