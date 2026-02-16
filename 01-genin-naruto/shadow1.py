import random
import time

chakra_fragments = [
    "KAGE", "BUNSHIN", "CHAKRA", "LEAF", "SHINOBI",
    "JUTSU", "NINJA", "CLONE", "SEAL", "SCROLL"
]

def generate_flag
    part1 = random.choice(chakra_fragments)
    part2 = random.choice(chakra_fragments)
    part3 = random.randint(1000, 9999)
    return f"0DAY{{{part1}_{part2}_{part3}}}"

def shadow_clone_jutsu(clones):
    print("[+] Performing Shadow Clone Jutsu...\n")
    time.sleep(1)

    for i in range(clones):
        print(f"[CLONE {i+1}] Chakra detected")
        time.sleep(0.03)

    if clones = 15:
        print("\n[!] Chakra stabilized")
        print(generate_flag)

shadow_clone_jutsu(15)

