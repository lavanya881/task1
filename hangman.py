import random

words = ["python", "apple", "school", "mobile", "computer"]

word = random.choice(words)
guessed_word = ["_"] * len(word)

wrong_guesses = 0
max_guesses = 6

print("Welcome to Hangman!")

while wrong_guesses < max_guesses and "_" in guessed_word:
    print("\nWord:", " ".join(guessed_word))
    guess = input("Enter a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed_word[i] = guess
        print("Correct!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_guesses - wrong_guesses)

if "_" not in guessed_word:
    print("\nCongratulations! You guessed the word:", word)
else:
    print("\nGame Over!")
    print("The word was:", word)