import random

bank = [
    ("Which is the strongest password?",
     ["password123", "Tr!9#qL2$vB8", "qwerty", "12345678"], 1),
    ("What should you do with an unexpected e-mail attachment?",
     ["Open it", "Forward it to friends", "Report it and do not open it", "Reply to the sender"], 2),
    ("What does MFA stand for?",
     ["Multi-Factor Authentication", "Main File Access", "Managed Firewall App", "Multiple Folder Archive"], 0),
    ("Which protocol encrypts web traffic?",
     ["HTTP", "FTP", "Telnet", "HTTPS"], 3),
    ("A public Wi-Fi hotspot is best used with a:",
     ["VPN", "Shared password", "Plain HTTP site", "USB drive"], 0),
]

random.seed(7)
quiz = random.sample(bank, 3)
student_answers = [1, 2, 0]          # simulated responses (option numbers)

score = 0
for n, ((q, opts, key), ans) in enumerate(zip(quiz, student_answers), 1):
    print(f"Q{n}. {q}")
    for i, o in enumerate(opts):
        print(f"   {i}. {o}")
    correct = ans == key
    score += correct
    print(f"   Answer given: {ans}  ->  {'Correct' if correct else 'Wrong (correct = ' + str(key) + ')'}\n")

print(f"Score: {score}/{len(quiz)}  ({score / len(quiz) * 100:.0f}%)")
