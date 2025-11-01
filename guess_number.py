import random


secret_number = random.randint(1, 50)

lives = 5
score = 100

print("Guess the number (1,50) ")

while lives > 0:
    guess = int(input("Guess the number "))

    if guess == secret_number:
        print(f" You win the secret number was  {secret_number}")
        print(f"Your score   {score}")
        break
    else:
        lives -= 1
        score -= 10
        hint="less" if guess>secret_number else "more"
        print(f"Wrong try {hint} lives: {lives}, score:{score}")
        
        
if lives == 0:
    print(f"You don't have lives you lose the secret number was  {secret_number}")