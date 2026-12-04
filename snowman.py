import game_logic

if __name__ == "__main__":
    while True:
        game_logic.play_game()
        again = input("Play again? (y/n): ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing!")
            break