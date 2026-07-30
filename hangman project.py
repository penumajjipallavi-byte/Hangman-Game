import random
word_list = ["pavi", "pallavi", "pavithra"]
hangman = [
    """
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """
]

# Choose a random word
chosen_word = random.choice(word_list)
lives = 6

display = ["_"] * len(chosen_word)

print("Welcome to Hangman!")
print(" ".join(display))

game_over = False

while not game_over:

    guess = input("\nEnter your guess letter: ").lower()

    if guess in display:
        print("You already guessed that letter!")
        continue

    for position in range(len(chosen_word)):
        if chosen_word[position] == guess:
            display[position] = guess

    if guess not in chosen_word:
        lives -= 1
        print("Wrong guess!")

    print(hangman[lives])

    print("Word:", " ".join(display))

    print("Lives left:", lives)

    if "_" not in display:
        print("\n🎉 Congratulations! You Win!")
        game_over = True

    elif lives == 0:
        print("\n💀 You Lost!")
        print("The word was:", chosen_word)
        game_over = True