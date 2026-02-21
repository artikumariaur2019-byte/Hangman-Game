import random

# Predefined word list (5 words)
words = ["python", "laptop", "college", "student", "keyboard"]

# Random word select
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_wrong = 6

print("===== WELCOME TO HANGMAN GAME =====")

while wrong_guesses < max_wrong:

    display_word = ""

    # Show guessed letters and blanks
    for letter in word:
        if letter in guessed_letters:
            display_word = display_word + letter + " "
        else:
            display_word = display_word + "_ "

    print("\nWord:", display_word)

    guess = input("Enter a letter: ")
    guess = guess.lower()

    # Check valid input
    if len(guess) != 1:
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct Guess ")
    else:
        wrong_guesses = wrong_guesses + 1
        print("Wrong Guess ")
        print("Remaining Chances:", max_wrong - wrong_guesses)

    # Check win condition
    win = True
    for letter in word:
        if letter not in guessed_letters:
            win = False
            break

    if win:
        print("\n Congratulations! You won!")
        print("The word was:", word)
        break

# If player loses
if wrong_guesses == max_wrong:
    print("\n Game Over!")
    print("The word was:", word)
