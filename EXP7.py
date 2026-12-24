import random

CAPACITY = 100

def simulate(attack_rate, limit=None, seconds=60, start=20, end=40, seed=1):
    random.seed(seed)
    served = total = 0
    during = [0, 0]
    for t in range(seconds):
        legit = random.randint(40, 60)
        attack = attack_rate if start <= t < end else 0
        if limit is not None:
            attack = min(attack, limit)
        load = legit + attack
        ok = legit if load <= CAPACITY else legit * CAPACITY / load
        served += ok
        total += legit
        if start <= t < end:
            during[0] += ok
            during[1] += legit
    return served / total * 100, during[0] / during[1] * 100

for label, lim in [("No protection", None), ("Rate limit = 30 req/s", 30)]:
    overall, attack_window = simulate(500, lim)
    print(f"{label:<22} overall availability: {overall:6.2f}%   during attack: {attack_window:6.2f}%")
