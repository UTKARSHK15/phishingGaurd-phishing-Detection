# PHISHING DETECTION SYSTEM
# Stage 5: Test Individual URLs

import joblib
import pandas as pd

from src.feature_extraction import extract_features

print("=" * 45)
print("       PHISHING URL DETECTION SYSTEM")
print("=" * 45)

# Load trained model
try:
    saved_data = joblib.load("models/phishing_model.pkl")

    model = saved_data["model"]
    feature_names = saved_data["features"]

    print("\nMachine Learning model loaded successfully!")

except FileNotFoundError:
    print("Model file not found!")
    print("Please complete Stage 4 first.")
    raise SystemExit

# URL prediction function
def check_url(url):

    features = extract_features(url)

    # Arrange features in training order
    input_data = pd.DataFrame(
        [features],
        columns=feature_names
    )

    prediction = model.predict(input_data)[0]

    probabilities = model.predict_proba(input_data)[0]

    confidence = max(probabilities) * 100

    print("\nURL:", url)

    if prediction == 1:
        print("RESULT: PHISHING")
        print("Warning: This URL has suspicious characteristics!")
    else:
        print("RESULT: LEGITIMATE")
        print("No phishing indicators detected by this model.")

    print(f"Model confidence: {confidence:.2f}%")

    print("-" * 45)


# User input
while True:

    user_url = input(
        "\nEnter website URL (or type exit): "
    ).strip()

    if user_url.lower() == "exit":
        print("\nThank you for using the detector!")
        break

    if not user_url:
        print("Please enter a URL.")
        continue

    if " " in user_url:
        print("Invalid URL: spaces are not allowed.")
        continue

    check_url(user_url)