import random

# Word list with hints
words = {
    "python": "A popular programming language",
    "hangman": "This game!",
    "developer": "Someone who writes code",
    "keyboard": "You type on it",
    "internet": "Global network"
}

# Choose random word
word = random.choice(list(words.keys()))
hint = words[word]

# Game variables
guessed = ["_"] * len(word)
attempts = 6
used_letters = set()

# Hangman stages (visual)
stages = [
    """
     -----
     |   |
         |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
         |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
     |   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|   |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
         |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    /    |
         |
    --------
    """,
    """
     -----
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    --------
    """
]

print(" Welcome to Hangman!")
print(" Hint:", hint)

# Game loop
while attempts > 0 and "_" in guessed:
    print(stages[6 - attempts])
    print("Word:", " ".join(guessed))
    print("Used letters:", ", ".join(sorted(used_letters)))

    guess = input("Enter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Enter a single valid letter.")
        continue

    if guess in used_letters:
        print("⚠️ You already guessed that letter!")
        continue

    used_letters.add(guess)

    # Check guess
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print(" Correct!")
    else:
        attempts -= 1
        print(" Wrong! Attempts left:", attempts)

# Final result
print(stages[6 - attempts])

if "_" not in guessed:
    print(" You won! The word was:", word)
else:
    print(" You lost! The word was:", word)