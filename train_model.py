# PHISHING DETECTION SYSTEM
# Stage 4: Machine Learning Model Training

import pandas as pd
import joblib

from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from src.feature_extraction import extract_features

print("PHISHING DETECTION - MODEL TRAINING")
print("-----------------------------------")

# 1. Load dataset
print("\nLoading dataset...")

df = pd.read_csv("data/raw/urls.csv")

print("Total URLs:", len(df))

# 2. Extract features
print("\nExtracting URL features...")

X = pd.DataFrame(
    df["url"].apply(extract_features).tolist()
)

y = df["label"]

print("Feature extraction completed!")
print("Number of features:", len(X.columns))

# 3. Split dataset
print("\nSplitting dataset...")

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("Training records:", len(X_train))
print("Testing records:", len(X_test))

# 4. Create Random Forest model
print("\nCreating Random Forest model...")

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42,
    n_jobs=-1,
    class_weight="balanced"
)

# 5. Train model
print("\nTraining model. Please wait...")

model.fit(X_train, y_train)

print("Model training completed!")

# 6. Test model
print("\nTesting model...")

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nMODEL ACCURACY:")
print(f"{accuracy * 100:.2f}%")

# 7. Classification report
print("\nCLASSIFICATION REPORT:")

print(
    classification_report(
        y_test,
        predictions,
        target_names=["Legitimate", "Phishing"]
    )
)

# 8. Confusion matrix
print("\nCONFUSION MATRIX:")

print(confusion_matrix(y_test, predictions))

# 9. Save trained model
Path("models").mkdir(exist_ok=True)

joblib.dump(
    {
        "model": model,
        "features": list(X.columns)
    },
    "models/phishing_model.pkl"
)

print("\nModel saved successfully!")
print("Location: models/phishing_model.pkl")

print("\nSTAGE 4 COMPLETED!")