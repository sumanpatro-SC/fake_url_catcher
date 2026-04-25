import re

def analyze_url(url):
    score = 0
    reasons = []

    # Rule 1: HTTPS check
    if not url.startswith("https://"):
        score += 2
        reasons.append("URL does not use HTTPS")

    # Rule 2: URL length
    if len(url) > 75:
        score += 2
        reasons.append("URL is too long")

    # Rule 3: Suspicious characters
    if "@" in url or "-" in url:
        score += 1
        reasons.append("Suspicious characters found")

    # Rule 4: IP address usage
    ip_pattern = r"(http|https)://\d+\.\d+\.\d+\.\d+"
    if re.match(ip_pattern, url):
        score += 3
        reasons.append("IP address used instead of domain")

    # Rule 5: Phishing keywords
    phishing_words = [
        "login", "verify", "update",
        "secure", "account", "bank"
    ]

    for word in phishing_words:
        if word in url.lower():
            score += 1
            reasons.append(f"Suspicious keyword found: {word}")
            break

    # Final decision
    if score >= 5:
        status = "Phishing"
    elif score >= 3:
        status = "Suspicious"
    else:
        status = "Safe"

    return {
        "status": status,
        "score": score,
        "reasons": reasons
    }
