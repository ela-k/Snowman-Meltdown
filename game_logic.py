import random
import ascii_art

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]


def building_hidden_word(secret_word, guessed_letter, hidden_word):
    """Building the hidden word according to the guessed letter."""
    if guessed_letter in secret_word:
        index = secret_word.find(guessed_letter)
        hidden_word[index] = guessed_letter
    return hidden_word


def display_game_state(mistakes, hidden_word):
    """Displaying the game state from ascii_art."""
    stage_list = ascii_art.game_stages()
    print(stage_list[mistakes])
    print(" ".join(hidden_word))


def play_game():
    """Final game logic, including guessing and mistake counts"""
    secret_word = get_random_word()
    hidden_word = ["_ "] * len(secret_word)
    print("Welcome to Snowman Meltdown!")
    mistakes = 0
    display_game_state(0, hidden_word)
    while mistakes < 3 and "_ " in hidden_word :
        guess = input("Guess a letter: ").lower()
        if guess in secret_word:
            index = secret_word.find(guess)
            hidden_word[index] = guess
            display_game_state(mistakes, hidden_word)
        else:
            mistakes += 1
            display_game_state(mistakes, hidden_word)

    if "_ " in hidden_word:
        print("You didn't manage to save the snowman")
    else:
        print("You saved the snowman")