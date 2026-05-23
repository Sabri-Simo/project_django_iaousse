import random
def lancer_des():
    d1 = random.randint(1, 6)
    d2 = random.randint(1, 6)
    return d1, d2

def test(d1, d2):
    return d1 == d2

def simulation(n):
    count = 0
    for _ in range(n):
        d1, d2 = lancer_des()
        if test(d1, d2):
            count += 1
    if n == 0:
        return 0
    return count / n
        