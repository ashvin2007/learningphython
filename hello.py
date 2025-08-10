import random
import string

def generate_password(length=12):
    # Define the character sets
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    # Combine all characters
    all_chars = letters + digits + symbols
    # Ensure at least one of each type is included
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols)
    ]

    # Fill the rest of the password length with random choices
    password += random.choices(all_chars, k=length - 3)

    # Shuffle the password list to ensure randomness
    random.shuffle(password)

    return ''.join(password)

# Ask user for desired password length
try:
    user_length = int(input("Enter desired password length (min 6): "))
    if user_length < 6:
        print("Password too short. Using default length of 12.")
        user_length = 12
except ValueError:
    print("Invalid input. Using default length of 12.")
    user_length = 12

# Generate and display the password
new_password = generate_password(user_length)
print(f"Your new password is: {new_password}")