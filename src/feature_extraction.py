# PHISHING DETECTION SYSTEM
# Stage 3: URL Feature Extraction

import re
import socket
from urllib.parse import urlparse

def extract_features(url):

    # Add HTTP scheme if missing
    if not re.match(r"^https?://", url, re.I):
        url = "http://" + url

    parsed = urlparse(url)
    hostname = parsed.hostname or ""

    features = {}

    # 1. URL length
    features["url_length"] = len(url)

    # 2. HTTPS check
    features["https"] = int(parsed.scheme == "https")

    # 3. Number of dots
    features["dots"] = url.count(".")

    # 4. Number of hyphens
    features["hyphens"] = url.count("-")

    # 5. @ symbol check
    features["at_symbol"] = int("@" in url)

    # 6. IP address check
    try:
        socket.inet_aton(hostname)
        features["ip_address"] = 1
    except OSError:
        features["ip_address"] = 0

    # 7. Number of subdomains
    features["subdomains"] = max(
        0, len(hostname.split(".")) - 2
    )

    # 8. Suspicious words
    suspicious_words = [
        "login", "verify", "account",
        "update", "secure", "banking",
        "password", "signin"
    ]

    features["suspicious_words"] = sum(
        word in url.lower()
        for word in suspicious_words
    )

    # 9. Number of slashes
    features["slashes"] = url.count("/")

    # 10. Number of digits
    features["digits"] = sum(
        char.isdigit() for char in url
    )

    return features


# Test the function
if __name__ == "__main__":

    test_url = "http://secure-login-example.com/verify"

    result = extract_features(test_url)

    print("URL FEATURE EXTRACTION")
    print("----------------------")
    print("URL:", test_url)

    for feature, value in result.items():
        print(feature, ":", value)