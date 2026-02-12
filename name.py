secret_number = 7

guess = 0

while guess != secret_number:

    guess = int(input("Enter your guess: "))

    if guess < secret_number:

        print("Too low! Try again.")

    elif guess > secret_number:

        print("Too high! Try again.")

    else:

        print("Congratulations! You guessed the correct number.")
