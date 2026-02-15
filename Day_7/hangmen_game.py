import random
from hangmen_word_list import word_list
from hangmen_art import stages
from hangmen_art import welcome
from hangmen_art import logo
 #1. TODO - Randomly choose a word from the word_list and assign it to a variable .the print it

#word_list = ["aardvark" , "baboon" , "camel"]
live = 6

print(welcome)
print(logo)
chooes_word = random.choice(word_list)
print(chooes_word)

#2 TODO Create a Placeholder with the same number of blanks as the chooesn word
placeholder = ""
word_length = len(chooes_word)
for position in range(word_length):
    placeholder+= "_"
print(placeholder)

#2. TODO - ASK THE USER GUESS A LATTER AND ASSIGN THEIR ANSWER TO A VARIABLE CALLED GUESS . MAKE LOWER CASE
# TODO - Useing whie loop for guessing again and again
game_over = False

correct_list = []
gu_word = []

while not game_over:



    print(f"**********  Lives Left **************** :-   {live}")
    print(f"****==== selected word by system ====****:-  {chooes_word}")
    print(f"=====entered word by user ======== :- {gu_word}  ")




    guess_word = input("Guess a latter: ").lower()
    if guess_word in correct_list:
        print(f"you've already guessed {guess_word}")
    print(guess_word)
    gu_word.append(guess_word)



#3. TODO CREATE a "display" that puts the guess letter in right positions and _


#3. TODO - CHECK IF THE LATTER THE  USER GUESSED (guess) is one of them in the chossen_word . print right
#.  TODO  if it is 'wrong'

    display = ""
    for latter in chooes_word:
        if latter == guess_word:
         display+= latter
         correct_list.append(latter)
        elif latter in correct_list:
            display += latter

        else:
         display += "_"
    print(display)


    if guess_word not in chooes_word:
        live -=1
        if live==0:
            game_over = True
            print("You loss")




    if "_" not in display:
        game_over=True
        print("You Win")

    print(stages[live])

