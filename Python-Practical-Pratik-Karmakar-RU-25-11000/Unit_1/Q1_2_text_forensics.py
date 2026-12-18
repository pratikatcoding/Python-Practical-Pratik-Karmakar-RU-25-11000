# Name: Pratik Karmakar
# Roll Number: RU-25-11000
# Unit: 1 | Question: 1.2
# Text Forensics & Password Policy Auditor

import re
import string

def mask_text(text):
    """Mask email addresses and phone-like digit sequences."""
    text = re.sub(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}',
                  lambda m: m.group(0)[:2] + "***@***" + m.group(0)[m.group(0).rfind("."):],
                  text)
    text = re.sub(r'\b\d{7,}\b',
                  lambda m: "*" * (len(m.group(0)) - 4) + m.group(0)[-4:],
                  text)
    return text

def password_audit(password):
    checks = {
        "At least 10 characters": len(password) >= 10,
        "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains a digit": any(c.isdigit() for c in password),
        "Contains a special symbol": any(c in string.punctuation for c in password),
        "Contains no spaces": not any(c.isspace() for c in password),
    }
    print("\nPASSWORD SECURITY REPORT")
    for rule, passed in checks.items():
        print(f"{'PASS' if passed else 'FAIL'} - {rule}")
    print(f"Strength score: {sum(checks.values())}/5")

def main():
    paragraph = input("Enter a multi-word paragraph: ").strip()
    words = re.findall(r"\b[\w']+\b", paragraph)
    sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

    print("\nTEXT FORENSICS REPORT")
    print("Word count:", len(words))
    print("Sentence count:", len(sentences))
    print("Characters:", len(paragraph))
    print("Uppercase:", sum(c.isupper() for c in paragraph))
    print("Lowercase:", sum(c.islower() for c in paragraph))
    print("Digits:", sum(c.isdigit() for c in paragraph))
    print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))
    print("Spaces:", sum(c.isspace() for c in paragraph))

    palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    print("Palindrome words:", palindrome_words or "None")
    print("Reversed words:", [w[::-1] for w in words])
    print("Masked preview:", mask_text(paragraph))

    candidate = input("\nEnter a candidate password to audit: ")
    password_audit(candidate)

if __name__ == "__main__":
    main()
