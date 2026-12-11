import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from password_strength import check

def test_empty():
    assert check("")["score"] == 0

def test_common_is_weak():
    r = check("password")
    assert r["score"] <= 10
    assert r["label"] == "Weak"

def test_short_is_weak():
    assert check("abc")["score"] < 30

def test_strong_password():
    r = check("Tr7!kQ9#mZ2$xL8p")
    assert r["score"] >= 75
    assert r["label"] in ("Strong", "Excellent")

def test_tips_for_missing_classes():
    r = check("abcdefghijkl")
    assert any("uppercase" in t.lower() for t in r["tips"])

def test_sequence_penalty():
    assert check("Abc123!xyz")["score"] < check("Axq9!mzK2#")["score"] + 20

def test_entropy_grows_with_length():
    assert check("Ab1!Ab1!Ab1!Ab1!")["entropy_bits"] > check("Ab1!")["entropy_bits"]

def test_score_in_range():
    for pw in ["a", "Password1!", "x" * 50, "Tr7!kQ9#mZ2$xL8pW4&"]:
        assert 0 <= check(pw)["score"] <= 100
