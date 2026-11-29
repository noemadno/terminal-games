import random


def display_board(board):
    print("-" * 13)

    for i in range(0, 9, 3):
        print(f"| {board[i]} | {board[i + 1]} | {board[i + 2]} |")

        if i < 6:
            print("-" * 13)

    print("-" * 13)


def check_winner(board):
    winning_combinations = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] != " ":
            return board[a]

    return None


def player_move(board):
    while True:
        try:
            position = int(input("Choose a position (1-9): "))

            if position < 1 or position > 9:
                print("⚠️  Please enter a number between 1 and 9")
                continue

            if board[position - 1] != " ":
                print("⚠️  This position is already taken!")
                continue

            board[position - 1] = "X"
            break
        except ValueError:
            print("⚠️  Please enter a valid number")


def computer_move(board):
    available_moves = [i for i in range(9) if board[i] == " "]

    position = random.choice(available_moves)
    board[position] = "O"

    print(f"Computer chose position {position + 1}.")


def play():
    print("=" * 40)
    print("👋 Welcome to Tic Tac Toe".center(40))
    print("=" * 40)

    while True:

        board = [" "] * 9
        
        while True:
            display_board(board)

            player_move(board)

            winner = check_winner(board)

            if winner:
                break

            if " " not in board:
                break

            computer_move(board)

            winner = check_winner(board)

            if winner:
                break

            if " " not in board:
                break

        display_board(board)

        if winner == "X":
            print("🏆 Congratulations! You won!")
        elif winner == "O":
            print("🤖 Computer won! Better luck next time.")
        else:
            print("🤝 It's a draw!")

        play_again = input("\n🔄️ Play again? (y/n): ").lower()

        if play_again == "y":
            continue
        else:
            break