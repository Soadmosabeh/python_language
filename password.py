import random
import string
from abc import ABC, abstractmethod

class password(ABC):
    @abstractmethod
    def validate(self, total_length, letters_count, numbers_count, symbols_count):
        """Validate the requested password composition."""

    @abstractmethod
    def generate(self, total_length, letters_count, numbers_count, symbols_count):
        """Generate a password matching the requested specification."""


class PasswordGenerator(password):
    def validate(self, total_length, letters_count, numbers_count, symbols_count):
        if total_length <= 0:
            raise ValueError("Password length must be positive.")
        if letters_count < 0 or numbers_count < 0 or symbols_count < 0:
            raise ValueError("Counts for letters, numbers, and symbols cannot be negative.")
        if letters_count + numbers_count + symbols_count != total_length:
            raise ValueError(
                "Invalid input. The sum of letters, numbers and symbols does not match the password length."
            )
        return True

    def generate(self, total_length, letters_count, numbers_count, symbols_count):
        self.validate(total_length, letters_count, numbers_count, symbols_count)

        password_chars = []
        password_chars.extend(random.choice(string.ascii_letters) for _ in range(letters_count))
        password_chars.extend(random.choice(string.digits) for _ in range(numbers_count))
        password_chars.extend(random.choice(string.punctuation) for _ in range(symbols_count))

        random.shuffle(password_chars)
        return "".join(password_chars)


if __name__ == "__main__":
    print("Welcome to the Password Generator")

    try:
        total_length = int(input("Enter the total number of characters in the password: "))
        pass_letters = int(input("Enter the number of letters in the password: "))
        pass_num = int(input("Enter the number of numbers in the password: "))
        pass_symbols = int(input("Enter the number of symbols in the password: "))

        generator = PasswordGenerator()
        generated_password = generator.generate(total_length, pass_letters, pass_num, pass_symbols)
        print(f"Generated password: {generated_password}")
    except ValueError as exc:
        print(f"Invalid input: {exc}")