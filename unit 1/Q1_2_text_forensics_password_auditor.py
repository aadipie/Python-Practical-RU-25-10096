# Name: Aditya Kumar
# ERP: RU-25-10096
# Unit: 1
# Question Number: 1.2

import re
import string

paragraph = input("Enter a multi-word paragraph: ").strip()
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]
counts = {
    "Uppercase": sum(c.isupper() for c in paragraph),
    "Lowercase": sum(c.islower() for c in paragraph),
    "Digits": sum(c.isdigit() for c in paragraph),
    "Special symbols": sum(not c.isalnum() and not c.isspace() for c in paragraph),
    "Spaces": sum(c.isspace() for c in paragraph),
}
palindromes = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
reversed_words = [w[::-1] for w in words]

def mask_sensitive(text):
    # Mask email addresses and phone-like digit sequences.
    text = re.sub(r"([\w.+-])[A-Za-z0-9._%+-]*(@[\w.-]+\.[A-Za-z]{2,})",
                  r"\1***\2", text)
    return re.sub(r"\b\d{6,}\b", lambda m: "*" * (len(m.group()) - 2) + m.group()[-2:], text)

rules = [
    ("At least 10 characters", len(password) >= 10),
    ("Contains uppercase and lowercase", any(c.isupper() for c in password) and any(c.islower() for c in password)),
    ("Contains a digit", any(c.isdigit() for c in password)),
    ("Contains a symbol", any(c in string.punctuation for c in password)),
    ("Contains no spaces", not any(c.isspace() for c in password)),
]

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
for label, count in counts.items():
    print(f"{label}: {count}")
print("Palindrome words:", palindromes or "None")
print("Reversed words:", reversed_words)
print("Masked preview:", mask_sensitive(paragraph))
print("\n--- PASSWORD POLICY ---")
for label, passed in rules:
    print(f"[{'PASS' if passed else 'FAIL'}] {label}")
score = sum(passed for _, passed in rules)
print(f"Strength score: {score}/5")
print("Strength:", "Strong" if score == 5 else "Moderate" if score >= 3 else "Weak")
