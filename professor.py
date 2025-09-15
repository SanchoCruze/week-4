import random

def main():
    level = get_level()
    score = 0  # Tracks the number of correct answers

    # Generate 10 problems
    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        correct_answer = x + y
        tries = 0

        while tries < 3:
            try:
                user_input = input(f"{x} + {y} = ")
                user_answer = int(user_input)
                if user_answer == correct_answer:
                    score += 1
                    break  # Correct, move to next problem
                else:
                    print("EEE")
            except ValueError:
                print("EEE")  # Non-numeric input
            tries += 1

        if tries == 3:
            print(correct_answer)  # Show correct answer after 3 incorrect tries

    print(f"Score: {score} / 10")


def get_level():
    while True:
        try:
            level = int(input("Level (1, 2, or 3): "))
            if level in [1, 2, 3]:
                return level
        except ValueError:
            pass
        print("Invalid level. Please enter 1, 2, or 3.")


def generate_integer(level):
    if level == 1:
        return random.randint(0, 9)
    elif level == 2:
        return random.randint(10, 99)
    elif level == 3:
        return random.randint(100, 999)
    else:
        raise ValueError("Level must be 1, 2, or 3.")


if __name__ == "__main__":
    main()
