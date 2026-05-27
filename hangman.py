import random

words = ["python", "hangman", "programming", "challenge", "developer"]
word = random.choice(words)
guesses = ""
turns = 6

stages = [
 """
_______________
  |     |
  |
  |
  |
  |
  |
  |
  ______________
  """,
  """
_______________
 |     |
 |     O
 |
 |
 |
 |
 |
 ______________""",
 """
_______________
|     |
|     O
|    /
|
|
|
|
_______________
""",
"""
_______________
|     |
|     O
|    / \\
|     
|
|
|
_______________
""",
"""
_______________
|     |
|     O
|    /|\\
|   
|
|
|
_______________
""",
"""
_______________
|     |
|     O
|    /|\\
|    / 
|
|
|
_______________
""",
"""
_______________
|     |
|     O
|    /|\\
|    / \\
|
|
|
_______________
""",
]

while turns > 0:

    failed = 0
    
    


    
    for char in word:
        if char in guesses:
            print(char, end=" ")
        else:
            print("_", end=" ")
            failed += 1

    print()

    if failed == 0:
        print("You Win!")
        break

    guess = input("Guess a letter: ").lower()

    if guess in guesses:
        print("You already guessed that letter!")
        continue

    guesses += guess

    if guess not in word:
        turns -= 1
        print("Wrong guess!")
        print("Turns left:", turns)

    


    if guess not in word:
       print(stages[6 - turns])
       print("person hanged!!!")
       print("guessed word:", guesses)
        
if turns == 0:
    print("Game Over!")
    print("The word was:", word) 


