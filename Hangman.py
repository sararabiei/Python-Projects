#Hangman project
import random
import stageman
print(stageman.logo)
import wordlist
from replit import clear
          
chosen_word = random.choice(wordlist.word_list)
print(chosen_word)

empty_place = []
lives = 6
incorrect_letter = ""
for letter in chosen_word:
    empty_place += "_"
    
while "_" in empty_place:
    guess = str(input("choose letter: "))
    clear()
    if guess in empty_place:
        print("you have already chosen this word!")
    if guess in incorrect_letter:
         print("you already chose this incorrect word!")


    for letter in range(len(chosen_word)):
        if chosen_word[letter] == guess:
            empty_place[letter] = guess
    print(empty_place)

    if guess not in chosen_word:
        lives -= 1
        print(stageman.stages[lives])
        incorrect_letter += guess

    if lives == 0:
        print("you ran out of life!")
        break
if "_" not in empty_place:
    print("you win")