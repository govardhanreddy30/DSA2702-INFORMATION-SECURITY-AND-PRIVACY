inventory = {
    "Customer database": ("High",   "SQL injection",     "Unvalidated user input"),
    "Web server":        ("High",   "DDoS attack",       "No rate limiting"),
    "Employee laptop":   ("Medium", "Malware infection", "Outdated operating system"),
    "Backup tapes":      ("Medium", "Physical theft",     "Unlocked storage room"),
    "Wi-Fi network":     ("Low",    "Eavesdropping",      "Weak WEP encryption"),
}

print(f"{'Asset':<20}{'Value':<8}{'Threat':<20}{'Vulnerability'}")
print("-" * 70)
for asset, (value, threat, vuln) in inventory.items():
    print(f"{asset:<20}{value:<8}{threat:<20}{vuln}")

high = [a for a, v in inventory.items() if v[0] == "High"]
print("\nHigh-value assets to protect first:", ", ".join(high))
