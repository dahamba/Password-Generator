# Random Password Generator
import random
import string

def generate_password(length):
    if type(length) != int:
        return "Password length must be an integer"
    if length <= 3:
        return "Password length must be greater than three"
    # ask user if they want uppercase letters
    # Define characters
    required_characters = ""

    user_lowercase = input("Include lowercase letters? (y/n): ").lower()
    use_uppercase = input("Include uppercase letters? (y/n): ").lower()
    use_numbers = input("include numbers? (y/n): ").lower()
    use_special = input("include special characters? (y/n): ").lower()
    # Build character set based on user preferences
    if user_lowercase != 'y' and use_uppercase != 'y' and use_numbers != 'y' and use_special != 'y':
        print("You must select at least one character type.")
        return None
    # Force all selected preference to be used at least once in the password
    if use_uppercase == 'y':
        required_characters += random.choice(string.ascii_uppercase)

    if use_numbers == 'y':
        required_characters += random.choice(string.digits)

    if use_special == 'y':
        required_characters += random.choice(string.punctuation)
    
    if user_lowercase == 'y':
        required_characters += random.choice(string.ascii_lowercase)

    # Build a pool of allowed characters based on user selection
    pool = ""
    if user_lowercase == 'y':
        pool += string.ascii_lowercase
    if use_uppercase == 'y':
        pool += string.ascii_uppercase
    if use_numbers == 'y':
        pool += string.digits
    if use_special == 'y':
        pool += string.punctuation

    # Fill the rest of the password length from the pool
    while len(required_characters) < length:
        required_characters += random.choice(pool)

    required_characters = list(required_characters)
    random.shuffle(required_characters)

    password = ''.join(required_characters)
    return password

# Example usage
length = int(input("Enter the desired password length: "))


# press enter to generate another
while True:
    print("Generated password:\n", generate_password(length)); input("")