import random
# TODO-11: Update the code to use word_list from hangman_words.
from hangman import hangman_word, hangman_art
from hangman.hangman_art import stages, logo
# from hangman.hangman_art import logo
# TODO-8.1: Creat a variable called "live" to keep track of the number of lives left. Set 'lives' to equal 6.
live = 6

# TODO-13: Import the logo from hangman_arts and print it at the start of the game.
print(logo)

# TODO-1: Randomly choose a word from word_list and assign it to a variable called chosen_word, and print it.
chosen_word = random.choice(hangman_word.word_list).lower()
print(chosen_word)

# TODO-4: Create a "Placeholder" with the same number of blanks as the chosen_word.
placeholder = ""
word_length = len(chosen_word)
for position in range(word_length):
    placeholder += "-"
print(placeholder)


# TODO-6: Use a while loop to let the user to guess again.
game_over = False
correct_letters = []
while not game_over:
    # TODO-16: Update the code below to tell the user how many lives they have left.
    print(f"**************************<???>{live}/6 LIVES LEFT**************************")
    # TODO-2: Ask the user to guess a letter and assign their answer to a variable called guess, and make guess lowercase.
    guess = input("Guess a letter: ").lower()

    # TODO-14: If the user has entered a letter they've already guessed, print the letter and let them know.
    if guess in correct_letters:
        print(f"You have already guessed this letter: {guess}")

    # TODO-5: Create a "display" that puts the guess letter i the right position and - in the rest of the string.
    display = ""

    # TODO-3: Check if the letter the user guessed (guess) in one of the letters in the chosen_word. Print "Right" if it is, "Wrong" if it's not.
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(guess)
        elif letter in correct_letters:
            display += letter
        else:
            display += "-"
    print(display)
    # TODO-9: If guess is not a letter in the chosen_word, then reduce 'lives' by 1.
    #   If lives goes down to 0 then the game should stop and it should print "You lose".
    if guess not in chosen_word:
        live -= 1
        print(f"You guessed {guess}, that's not there in the word. You lost a live!")
        if live == 0:
            game_over = True
            # TODO-17: Update the print statement to give the user the correct word they were trying to guess.
            print(f"*********************************IT WAS {chosen_word}, oYOU LOSE!**************************************")

# TODO-15: If the letter is not in the chosen_word, print out the letter and let them know.
#   e.g. You guessed "d", that is not in the word, You lost a life.



# TODO-7: Change the for loop so that you keep the previous correct letters in display.
    if "-" not in display:
        game_over = True
        print("You win!")

# TODO-10: Print the ASCII art from 'stages' that corresponds to the current number of 'lives' the user has remaining.
    print(stages[-live - 1])
# TODO-12: Update the code to use the stages from hangman_arts.




