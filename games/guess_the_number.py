import random


def play():
    print("=" * 40)
    print("👋 Welcome to Guess The Number".center(40))
    print("=" * 40)

    while True:
        print("-" * 40)
        print("🎯 Guess a number between 1 and 100".center(40))
        print("-" * 40)

        secret_number = random.randint(1, 100)
        tries = 0

        while True:
            try:
                guess = int(input("Guess The Number: "))

                if guess > 100 or guess < 1:
                    print("⚠️  Your guess is out of range!")
                    continue

                tries += 1

                if guess < secret_number:
                    print("⬆️  Go higher!")
                elif guess > secret_number:
                    print("⬇️  Go lower!")
                else:
                    print("🏆  You got it!")
                    break
            except ValueError:
                print("⚠️  Please enter a number, not text!")
                continue

        print(f"\n🔢 You tried {tries} times!")

        play_again = input("\n🔄️ Play again? (y/n): ").lower()

        if play_again == "y":
            continue
        else:
            break