risks = [
    ("Phishing attack", 4, 3),
    ("Ransomware", 3, 5),
    ("Power failure", 2, 2),
    ("Insider data theft", 2, 4),
]

def rating(score):
    if score >= 15:
        return "High"
    if score >= 8:
        return "Medium"
    return "Low"

print(f"{'Risk':<22}{'L':>3}{'I':>3}{'Score':>7}  Level")
for name, l, i in sorted(risks, key=lambda r: r[1] * r[2], reverse=True):
    score = l * i
    print(f"{name:<22}{l:>3}{i:>3}{score:>7}  {rating(score)}")
