import random
import hangman_stages
word_list = ["house", "gun", "flowers", "camel", "tiger"]  
lives =6
chosen_word = random.choice(word_list)
print(chosen_word)
display = []
for letter in range(len(chosen_word)): #0123456
    display += "_"
print(display)
game_over = False
while not game_over:
    guessed_letter = input("Guess a letter: ").lower()
    for position in range(len(chosen_word)):
        letter = chosen_word[position]
        if letter== guessed_letter:
            display[position] = guessed_letter
    print(display)
    if guessed_letter not in chosen_word:
        lives -= 1
        print(f"Wrong guess! Lives left: {lives}")
        if lives == 0:
            game_over = True
            print("You lose!")

    if "_" not in display:
        game_over = True
        print("You win!")
        print(display)
    print(hangman_stages.stages[lives])          