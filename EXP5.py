DANGEROUS = {".exe", ".bat", ".scr", ".js", ".vbs", ".ps1", ".jar", ".com"}
DOCUMENT = {".pdf", ".doc", ".docx", ".jpg", ".txt", ".xlsx"}

def inspect(filename):
    parts = filename.lower().split(".")
    reasons = []
    if len(parts) > 1 and "." + parts[-1] in DANGEROUS:
        reasons.append("executable/script extension")
        if len(parts) > 2 and "." + parts[-2] in DOCUMENT:
            reasons.append("double extension (disguised document)")
    return reasons

files = ["report.pdf", "invoice.pdf.exe", "notes.txt", "setup.bat",
         "photo.jpg", "resume.doc.scr", "update.ps1"]

for f in files:
    r = inspect(f)
    print(f"{f:<18}", "SUSPICIOUS -> " + "; ".join(r) if r else "OK")
