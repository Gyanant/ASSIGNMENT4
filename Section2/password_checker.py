import re

password = input("Enter your password: ")

score = 0
feedback = []

# Length check
if len(password) >= 8:
    score += 1
else:
    feedback.append("Password should be at least 8 characters long")

# Uppercase check
if re.search(r"[A-Z]", password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter")

# Lowercase check
if re.search(r"[a-z]", password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter")

# Number check
if re.search(r"[0-9]", password):
    score += 1
else:
    feedback.append("Include at least one number")

# Special character check
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1
else:
    feedback.append("Add at least one special character")

# Strength evaluation
if score <= 2:
    strength = "Weak"
elif score <= 4:
    strength = "Medium"
else:
    strength = "Strong"

print("\nPassword Strength:", strength)
print("Score:", score, "/5")

if feedback:
    print("\nRecommendations:")
    for f in feedback:
        print("-", f)
else:
    print("\nExcellent! Your password is strong.")