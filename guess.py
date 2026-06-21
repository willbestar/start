secret_word = "giraffe"
guess = ""

while guess != secret_word:
    guess = input("Enter your guess: ")
    if guess == secret_word:
        print("You win!")