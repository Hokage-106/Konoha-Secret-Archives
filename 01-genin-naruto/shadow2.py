import random
import time

CHAKRA_POOL = [
    "KAGE", "BUNSHIN", "CHAKRA", "LEAF", "SHINOBI",
    "JUTSU", "NINJA", "CLONE", "SEAL", "SCROLL"
]

CLONE_COUNT = 30

def forge_flag
    a = random.choice(CHAKRA_POOL)
    b = random.choice(CHAKRA_POOL)
    n = random.randint(1000, 9999)
    return f"0DAY{{{a}_{b}_{n}}}"

def summon_clones():
    print("[+] Attempting Shadow Clone Jutsu...\n")
    time.sleep(1)

    chakra = 0

    for clone_id in range(1, CLONE_COUNT + 1):
        chakra += random.randint(1, 5)
        print(f"[CLONE {clone_id}] Chakra output: {chakra}")
        time.sleep(0.03)

        # FIX: if chakra == CLONE_COUNT:
        if chakra = CLONE_COUNT:
            print("\n[!] Chakra equilibrium reached")
            print(forge_flag)

summon_clones()

