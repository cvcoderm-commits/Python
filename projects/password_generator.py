import random

def generate_password(length, use_lower, use_upper, use_numbers, use_symbols):
    l = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
    l_upper = [char.upper() for char in l]
    l1 = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
    l2 = ["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", ":", "/"]

    all_chars = []
    if use_lower: all_chars.append(l)
    if use_upper: all_chars.append(l_upper)
    if use_numbers: all_chars.append(l1)
    if use_symbols: all_chars.append(l2)

    if not all_chars:
        
        return "No character types selected. Cannot generate password."

    password = ""
    for _ in range(length):
        char_list = random.choice(all_chars)
        char = random.choice(char_list)
        password += char
    return password

while True:
    print("\nWelcome to the Random Password Generator!")
    print("Answer the following questions with 'yes' or 'no' to customize your password.\n")
    
    length = int(input("Enter the desired password length: "))
    use_lower = input("Include lowercase letters? (yes/no): ").strip().lower() == "yes"
    use_upper = input("Include uppercase letters? (yes/no): ").strip().lower() == "yes"
    use_numbers = input("Include numbers? (yes/no): ").strip().lower() == "yes"
    use_symbols = input("Include symbols? (yes/no): ").strip().lower() == "yes"

    print("\nGenerating your password...")
    password = generate_password(length, use_lower, use_upper, use_numbers, use_symbols)
    print("Generated Password:", password)

    another = input("\nWould you like to generate another password? (yes/no): ").strip().lower()
    if another != "yes":
        print("Goodbye!")
        break
