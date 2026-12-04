import random

words = ["apple", "python", "banana", "computer", "coffee"]
word = random.choice(words)
guessed = []
attempts = 6

print("Welcome to Hangman!")

while attempts > 0:
    display = " ".join(letter if letter in guessed else "_" for letter in word)
    print("\nWord:", display)

    if all(letter in guessed for letter in word):
        print("You won!")
        break

    print("Attempts left:", attempts)
    guess = input("Guess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Enter one letter.")
        continue

    if guess in guessed:
        print("Already guessed!")
        continue

    guessed.append(guess)

    if guess not in word:
        attempts -= 1
        print("Wrong guess!")
    else:
        print("Correct guess!")
else:
    print("Game over! The word was:", word)
