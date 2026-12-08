import string
import random

# Store characters (lower, upper, digits, punctuations)
s1 = list(string.ascii_lowercase)
s2 = list(string.ascii_uppercase)
s3 = list(string.digits)
s4 = list(string.punctuation)

# Take number of characters from user
while True:
    try:
        number = int(input("How many characters do you want for the password? "))
        if number < 6:
            print("You need at least 6 characters.")
        elif number > 52:
            print("Password cannot be this long.")
        else:
            break
    except ValueError:
        print("Please enter a valid number.")

# Shuffle all lists
random.shuffle(s1)
random.shuffle(s2)
random.shuffle(s3)
random.shuffle(s4)

password = []

# Ensure at least one character from each category for safety
password.append(random.choice(s1))
password.append(random.choice(s2))
password.append(random.choice(s3)) 
password.append(random.choice(s4)) 

# Fill the rest of the password randomly from all categories combined
all_chars = s1 + s2 + s3 + s4
# Extra shuffle for maximum randomness
random.shuffle(all_chars) 

for i in range(number - 4):
    password.append(random.choice(all_chars))

# Shuffle the final password and print it
random.shuffle(password)
final_password = "".join(password)
print(f"Password: {final_password}")