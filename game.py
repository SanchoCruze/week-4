import random

def get_positive_integer(prompt):
    while True:
        user_input = input(prompt)
        if user_input.isdigit() and int(user_input) > 0:
            return int(user_input)
        print("Please enter a positive integer.")

def main():
    n = get_positive_integer("Enter the maximum number (level): ")

    number_to_guess = random.randint(1, n)

    while True:
        guess = get_positive_integer("Guess the number: ")
        if guess < number_to_guess:
            print("Too small!")
        elif guess > number_to_guess:
            print("Too large!")
        else:
            print("Just right!")
            break

if __name__ == "__main__":
    main()
