import random

print("Number Guessing Game")

# ask user for range
low = int(input("Enter the lower bound: "))
high = int(input("Enter the upper bound: "))

# generate random number
secret_number = random.randint(low, high)

# guessing loop
while True:
    guess = int(input(f"Guess a number between {low} and {high}: "))

    if guess < secret_number:
        print("Too low! Try again.")
    elif guess > secret_number:
        print("Too high! Try again.")
    else:
        print("🎉 Congratulations! You guessed the number:", secret_number)
        break
