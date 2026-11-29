import subprocess
import platform

from games import (
    guess_the_number,
    rock_paper_scissors,
    tic_tac_toe
)


def clear_screen():
    command = "cls" if platform.system() == "Windows" else "clear"
    subprocess.run(command, shell=True)


def main():
    while True:
        clear_screen()

        print("------ Terminal Games ------")
        print("| [1] Guess the Number     |")
        print("| [2] Rock Paper Scissors  |")
        print("| [3] Tic Tac Toe          |")
        print("| [0] Exit                 |")
        print("============================")

        choice = input("Choose a game: ")

        match choice:
            case "1":
                clear_screen()
                guess_the_number.play()
            case "2":
                clear_screen()
                rock_paper_scissors.play()
            case "3":
                clear_screen()
                tic_tac_toe.play()
            case "0":
                clear_screen()
                print("👋 Thanks for playing!")
                break
            case _:
                print("Invalid choice! Please try again.")
                input("Press Enter to continue...")
        

if __name__ == "__main__":
    main()