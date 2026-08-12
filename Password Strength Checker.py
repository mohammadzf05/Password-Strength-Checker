import string
#request user input for password to check its strength
password = input("Enter a password to check its strength: ")
#score rules to determine the strength of the password
score = 0
feedback = []
#score based on length of the password
if len(password) >= 16:
    score += 3
elif len(password) >= 12:
    score += 2
elif len(password) >= 8:
    score += 1
else:
    feedback.append("Password is too short (use at least 8 characters, ideally 12+).")
#score based on character variety
if any(char in string.ascii_lowercase for char in password):
    score += 1
else:
    feedback.append("Add at least one lowercase letter.")

if any(char in string.ascii_uppercase for char in password):
    score += 1
else:
    feedback.append("Add at least one uppercase letter.")

if any(char in string.digits for char in password):
    score += 1
else:
    feedback.append("Add at least one number.")

if any(char in string.punctuation for char in password):
    score += 1
else:
    feedback.append("Add at least one symbol (e.g. !@#$%).")

#total score and feedback
if score <= 2:
    rating = "Weak"
elif score <= 4:
    rating = "Moderate"
elif score <= 6:
    rating = "Strong"
else:
    rating = "Very Strong"

#results display
print("\nPassword Strength:", rating)
if feedback:
    print("Suggestions to improve:")
    for item in feedback:
        print("-", item)
else:
    print("Great job! Your password meets all the basic criteria.")