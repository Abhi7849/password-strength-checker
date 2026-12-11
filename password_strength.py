#!/usr/bin/env python3
"""Password Strength Checker - checks strength locally, never stores passwords."""
import argparse
import getpass
import math
import re
import sys

COMMON = {
    "password", "123456", "123456789", "qwerty", "abc123", "letmein",
    "admin", "welcome", "monkey", "dragon", "football", "iloveyou",
    "password1", "12345678", "sunshine", "princess", "login", "passw0rd",
}

def check(password: str) -> dict:
    """Return score 0-100, label, entropy bits, and tips. Does not store input."""
    tips = []
    score = 0
    length = len(password)

    if length == 0:
        return {"score": 0, "label": "Empty", "entropy_bits": 0, "tips": ["Enter a password."]}

    # Length: up to 40 points
    score += min(40, length * 3)
    if length < 8:
        tips.append("Use at least 12 characters.")
    elif length < 12:
        tips.append("Longer is stronger - aim for 12+ characters.")

    # Character variety: up to 40 points
    classes = 0
    if re.search(r"[a-z]", password): classes += 1
    else: tips.append("Add lowercase letters.")
    if re.search(r"[A-Z]", password): classes += 1
    else: tips.append("Add uppercase letters.")
    if re.search(r"\d", password): classes += 1
    else: tips.append("Add numbers.")
    if re.search(r"[^A-Za-z0-9]", password): classes += 1
    else: tips.append("Add symbols like ! @ # $.")
    score += classes * 10

    # Bonuses / penalties: up to 20
    if length >= 16 and classes >= 3:
        score += 10
    if password.lower() in COMMON:
        score = min(score, 10)
        tips.append("This is a very common password - never use it.")
    if re.search(r"(.)\1\1", password):
        score -= 10
        tips.append("Avoid repeating the same character 3+ times.")
    if re.search(r"(012|123|234|345|456|567|678|789|abc|qwerty)", password.lower()):
        score -= 10
        tips.append("Avoid sequences like 123, abc, qwerty.")
    if len(set(password)) <= max(2, length // 3):
        score -= 5
        tips.append("Use more varied characters.")

    score = max(0, min(100, score))

    # Entropy estimate
    pool = 0
    if re.search(r"[a-z]", password): pool += 26
    if re.search(r"[A-Z]", password): pool += 26
    if re.search(r"\d", password): pool += 10
    if re.search(r"[^A-Za-z0-9]", password): pool += 32
    entropy = round(length * math.log2(pool), 1) if pool else 0

    if score < 30: label = "Weak"
    elif score < 55: label = "Fair"
    elif score < 75: label = "Good"
    elif score < 90: label = "Strong"
    else: label = "Excellent"

    if not tips:
        tips.append("Great password. Use a unique one for every account.")
    return {"score": score, "label": label, "entropy_bits": entropy, "tips": tips}

def main(argv=None):
    parser = argparse.ArgumentParser(description="Check password strength locally. Passwords are never stored or sent anywhere.")
    parser.add_argument("password", nargs="?", help="Password to check (omit for hidden prompt - recommended)")
    args = parser.parse_args(argv)
    password = args.password if args.password is not None else getpass.getpass("Enter password (hidden): ")
    result = check(password)
    bar = "#" * (result["score"] // 5) + "-" * (20 - result["score"] // 5)
    print(f"\nStrength: {result['label']}  ({result['score']}/100)")
    print(f"[{bar}]")
    print(f"Entropy:  {result['entropy_bits']} bits")
    print("Tips:")
    for tip in result["tips"]:
        print(f"  - {tip}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
