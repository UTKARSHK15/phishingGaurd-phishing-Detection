import pandas as pd
from ucimlrepo import fetch_ucirepo

print("Downloading phishing dataset...")

try:
    dataset = fetch_ucirepo(id=967)

    urls = dataset.data.features["URL"]
    labels = dataset.data.targets["label"]

    df = pd.DataFrame({
        "url": urls,
        "label": labels
    })

    # Convert labels:
    # 0 = Legitimate
    # 1 = Phishing
    df["label"] = (df["label"] == 0).astype(int)

    df = df.dropna(subset=["url"])
    df = df.drop_duplicates(subset=["url"])

    df.to_csv("data/raw/urls.csv", index=False)

    print("\nDownload successful!")
    print("Total URLs:", len(df))
    print("Legitimate:", (df["label"] == 0).sum())
    print("Phishing:", (df["label"] == 1).sum())

    print("\nDataset saved successfully!")

except Exception as error:
    print("Error:", error)