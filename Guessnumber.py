import random
min_number = 0
max_number = 5
tries = 1

secret_number = random.randint(min_number,max_number)

guess = input("enter your guess..." )
if guess == secret_number:
  print("you win...")
else:
  print("you lost")

