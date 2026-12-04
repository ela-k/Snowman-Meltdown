import random
import ascii_art

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def display_game_state(mistakes, hidden_word):
    """Displaying the game state from ascii_art."""
    stage_list = ascii_art.game_stages()
    print(stage_list[mistakes])
    print(" ".join(hidden_word))

def get_valid_guess(guessed_letters):
    """Prompts the user until they enter a valid, unguessed single letter."""
    while True:
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter.")
        else:
            return guess


def play_game():
    """Final game logic, including guessing and mistake counts."""
    HIDDEN_CHAR = "_ "
    secret_word = get_random_word()
    hidden_word = [HIDDEN_CHAR] * len(secret_word)
    guessed_letters = []
    print("Welcome to Snowman Meltdown!")
    max_mistakes = len(ascii_art.game_stages()) - 1
    mistakes = 0
    display_game_state(0, hidden_word)

    while mistakes < max_mistakes and HIDDEN_CHAR in hidden_word:
        guess = get_valid_guess(guessed_letters)
        guessed_letters.append(guess)

        if guess in secret_word:
            for i in range(len(secret_word)):
                if secret_word[i] == guess:
                    hidden_word[i] = guess
        else:
            mistakes += 1

        display_game_state(mistakes, hidden_word)

    if HIDDEN_CHAR in hidden_word:
        print("You didn't manage to save the snowman")
    else:
        print("You saved the snowman")