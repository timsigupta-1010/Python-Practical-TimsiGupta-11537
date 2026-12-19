
# Unit 1 - Question 1.2
# Text Forensics & Password Policy Auditor

text = input("Enter a paragraph: ")
password = input("Enter a password: ")

# Word and sentence count
words = text.split()
sentences = text.count('.') + text.count('!') + text.count('?')

print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", sentences)

# Character breakdown
upper = lower = digits = special = spaces = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    elif ch.isspace():
        spaces += 1
    else:
        special += 1

print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digits)
print("Special characters:", special)
print("Spaces:", spaces)

# Palindrome words
print("\nPalindrome words:")
for word in words:
    w = word.strip(".,!?").lower()
    if len(w) > 1 and w == w[::-1]:
        print(w)

# Reverse each word
print("\nReversed words:")
for word in words:
    print(word[::-1], end=" ")

# Masked preview
print("\n\nMasked preview:")
print(text[:3] + "*" * max(0, len(text)-3))

# Password checking
score = 0

if len(password) >= 10:
    score += 1
if any(c.isupper() for c in password) and any(c.islower() for c in password):
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(not c.isalnum() and not c.isspace() for c in password):
    score += 1
if " " not in password:
    score += 1

print("\n--- PASSWORD REPORT ---")
print("Password strength:", score, "/5")

if score >= 4:
    print("Strong password")
elif score >= 3:
    print("Medium password")
else:
    print("Weak password")
