import random 

easy_words = ["apple","train","tiger","money","india"]
medium_words = ["python","bottle","monkey","planet","guitar"]
hard_words = ["elephant","diamond","umbrella","computer","mountain"]

print("Welcome to the password guessing game")
print("Choose a difficulty level: easy, medium, hard")

level = input("Enter difficulty level: ").lower()   

if level == "easy":
    secret_word = random.choice(easy_words)
elif level == "medium":
    secret_word = random.choice(medium_words)
elif level == "hard":
    secret_word = random.choice(hard_words)
else:
    print("Invalid level selected. Defaulting to easy.")
    secret_word = random.choice(easy_words)
    
attempts = 0
print("\nGuess the secret password")

while True:
    guess = input("Enter your guess: ").lower()
    attempts += 1
    
    if guess == secret_word:
        print(f"Congratulations! You've guessed the password '{secret_word}' in {attempts} attempts.")
        break
    
    hint = ""
    for i in range(len(secret_word)):
        if i < len(guess) and guess[i] == secret_word[i]:
            hint += guess[i]
        else:
            hint += "_"

    print("Hint:", hint)
