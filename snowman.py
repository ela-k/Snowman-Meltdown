import random
import stages

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def building_hidden_word(secret_word, guessed_letter, hidden_word):
    if guessed_letter in secret_word:
        index = secret_word.find(guessed_letter)
        hidden_word[index] = guessed_letter
    return hidden_word

def print_chars_with_spaces(char_list):
    print(" ".join(char_list))

def display_game_state(mistakes, hidden_word):
    stage_list = stages.game_stages()
    print(stage_list[mistakes])
    print_chars_with_spaces(hidden_word)


def play_game():
    secret_word = get_random_word()
    hidden_word = ["_ "] * len(secret_word)
    print("Welcome to Snowman Meltdown!")
    mistakes = 0
    print("Secret word selected: " + secret_word)  # for testing, later remove this line

    display_game_state(0, hidden_word)
    while mistakes < 3:
        guess = input("Guess a letter: ").lower()
        if guess in secret_word:
            index = secret_word.find(guess)
            hidden_word[index] = guess
            display_game_state(mistakes, hidden_word)
        else:
            mistakes += 1
            display_game_state(mistakes, hidden_word)


if __name__ == "__main__":
    play_game()