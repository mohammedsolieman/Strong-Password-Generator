# Strong Password Generator

## Description
A secure and interactive command-line password generator built with Python. It creates highly secure passwords by ensuring a mix of uppercase letters, lowercase letters, digits, and punctuation marks.

## Features
- **Custom Length:** The user can choose the desired password length (minimum 6 characters, maximum 52 characters).
- **Guaranteed Complexity:** Every generated password is guaranteed to contain at least:
  - 1 lowercase letter
  - 1 uppercase letter
  - 1 digit
  - 1 punctuation mark
- **Maximum Randomness:** The character sets and the final password are shuffled using `random.shuffle()` to ensure unpredictable and secure results.
- **Input Validation:** Handles invalid inputs (like letters or symbols instead of numbers) gracefully.

## Technologies Used
- Python 3
- `string` module (for easy access to character sets)
- `random` module (for shuffling and random selection)

## How to Run
1. Make sure Python 3 is installed on your device.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run the following command:
   ```bash
   python password_generator.py