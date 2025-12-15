import random
import string

def generate_password(length, include_lowercase, include_uppercase, include_numbers, include_symbols):
    characters = ""
    
    if include_lowercase:
        characters += string.ascii_lowercase
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_numbers:
        characters += string.digits
    if include_symbols:
        characters += string.punctuation

    if not characters:
        return None 

    password = ''.join(random.choice(characters) for _ in range(length))
    return password

def main():
    while True: 
        print("\nPassword Generator")
        
        length = int(input("Enter password size: "))
        include_lowercase = input("Include lowercase letters? (y/n): ").lower() == 'y'
        include_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
        include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
        include_symbols = input("Include symbols? (y/n): ").lower() == 'y'

        password = generate_password(length, include_lowercase, include_uppercase, include_numbers, include_symbols)
        
        if password is None:
            print("Error: Choose something at least to include in the password.")
        else:
            print(f"Generated password: {password}")
            break  

if __name__ == "__main__":
    main()
