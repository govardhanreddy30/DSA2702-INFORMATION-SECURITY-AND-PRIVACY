policy = {
    "min_password_length": 12,
    "mfa_required": True,
    "max_password_age_days": 90,
    "allowed_protocols": {"https", "ssh", "sftp"},
}

def validate(cfg):
    issues = []
    if cfg["password_length"] < policy["min_password_length"]:
        issues.append("Password shorter than 12 characters")
    if policy["mfa_required"] and not cfg["mfa"]:
        issues.append("MFA is not enabled")
    if cfg["password_age_days"] > policy["max_password_age_days"]:
        issues.append("Password older than 90 days")
    bad = set(cfg["protocols"]) - policy["allowed_protocols"]
    if bad:
        issues.append("Disallowed protocols: " + ", ".join(sorted(bad)))
    return issues

systems = {
    "HR-Server":  {"password_length": 14, "mfa": True, "password_age_days": 30,
                   "protocols": ["https", "ssh"]},
    "Dev-Server": {"password_length": 8, "mfa": False, "password_age_days": 200,
                   "protocols": ["http", "telnet", "ssh"]},
}

for name, cfg in systems.items():
    problems = validate(cfg)
    print(f"{name}: {'PASS' if not problems else 'FAIL'}")
    for p in problems:
        print("   -", p)
