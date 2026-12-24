import re

TRUSTED = "mybank.com"
URGENT = ["urgent", "immediately", "suspended", "verify your account", "act now"]

def analyze(sender, subject, body):
    text = (subject + " " + body).lower()
    domain = sender.split("@")[-1].lower()
    flags = []
    if domain != TRUSTED and "mybank" in domain:
        flags.append("Look-alike sender domain: " + domain)
    if any(w in text for w in URGENT):
        flags.append("Urgent or threatening language")
    if re.search(r"https?://\d{1,3}(\.\d{1,3}){3}", body):
        flags.append("Link uses a raw IP address")
    if re.search(r"bit\.ly|tinyurl", body):
        flags.append("Shortened URL hides destination")
    if "password" in text or "pin" in text.split():
        flags.append("Asks for credentials")
    score = len(flags)
    verdict = "Likely phishing" if score >= 3 else "Suspicious" if score else "Probably safe"
    return score, verdict, flags

emails = [
    ("support@mybank-secure.com", "URGENT: Account suspended",
     "Verify your account now: http://192.168.4.9/login and enter your password."),
    ("statements@mybank.com", "Your monthly statement", "Your statement is ready in net banking."),
]
for s, sub, body in emails:
    score, verdict, flags = analyze(s, sub, body)
    print(f"From: {s}\nScore: {score}  Verdict: {verdict}")
    for f in flags:
        print("   -", f)
    print()
