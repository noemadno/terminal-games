import random


def play():
    print("=" * 40)
    print("👋 Welcome to Rock Paper Scissors".center(40))
    print("=" * 40)

    choices = ("rock", "paper", "scissors")

    winning_moves = {
            "rock": "scissors",
            "paper": "rock",
            "scissors": "paper"
    }

    while True:
        print("-" * 40)
        print("[1] 🪨  Rock")
        print("[2] 📄  Paper")
        print("[3] ✂️  Scissors")
        print("[0] 🚪  Exit")
        print("-" * 40)

        user_score = 0
        computer_score = 0

        while True:
            user_input = input("Your choice: ")

            if user_input == "0":
                break

            if user_input not in ("1", "2", "3"):
                print("⚠️  Invalid choice!")
                continue

            user_choice = choices[int(user_input) - 1]

            computer_choice = random.choice(choices)

            print(f"👤 You chose: {user_choice.title()}")
            print(f"🤖 Computer chose: {computer_choice.title()}")

            if user_choice == computer_choice:
                print("🤝 Draw!")
            elif winning_moves[user_choice] == computer_choice:
                user_score += 1
                print("🏆 You win!")
            else:
                computer_score += 1
                print("🤖 Computer wins!")

        print(f"\n📊 Score: You {user_score} - {computer_score} Computer")

        play_again = input("\n🔄️ Play again? (y/n): ").lower()

        if play_again == "y":
            continue
        else:
            break