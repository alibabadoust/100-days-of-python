import random
stages=['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
word_list=["aardvark","baboon","camel"]
chosen_word=random.choice(word_list)
print(chosen_word)
placeholder=len(chosen_word)*"-"
print(placeholder)
life=7
correct_letters=[]
game_Over=False
while(game_Over==False):#while not game_Over:
   display=""
   guess=input("please guess a letter:").lower()
   for letter in chosen_word :
     if(letter==guess):
       display+=guess
       
       if(letter  not in correct_letters):
          correct_letters.append(guess)
     elif(letter in correct_letters):
        display+=letter
     else:
        display+="_"
   print(stages[0])    
   print(display)
   
   if "_" not in display:#exit from loop
     print("you win")
     game_Over=True
   if guess not in chosen_word:
      life-=1
      if (0 <= 7-life < len(stages)):
        print(stages[7-life])
   if life==0:
        print("you lose")
        print(f"True word is {chosen_word}")
        game_Over=True     

  
