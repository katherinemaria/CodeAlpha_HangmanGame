import random
words=["apple","tiger","house","chair","water"]
secret_word=random.choice(words)
guessed_letters=[]
wrong_guesses=0
max_attempts=6
print("Welcome to Hangman Game!")
while wrong_guesses<max_attempts:
    display_word=""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + ""
        else:
            display_word +="_"
    print("\nWord:",display_word)
    print("Wrong guesse:",wrong_guesses,"/",max_attempts)
    if all(letter in guessed_letters for letter in secret_word):
        print("Congratulations! You guessed the word:",secret_word)
        break
    guess = input("Guess a letter:").lower()
    if len(guess)!=1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue
    guessed_letters.append(guess)
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
else:
    print("\nGame Over!")
    print("The correct word was:",secret_word)
    print("Thank you for playing!")
