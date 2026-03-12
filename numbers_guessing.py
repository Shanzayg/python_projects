import random

top_of_range = input("enter a number :")

if top_of_range.isdigit():
    top_of_range = int(top_of_range)

    if top_of_range <= 0 :
        print('please enter a number larger than zero')
        quit()

else:
    print('please enter a number.')
    quit()


random_number = random.randint(0, top_of_range)
guesses = 0

while True:
    guesses += 1
    user_guess = input("guess the number: ")
    if user_guess.isdigit():
        user_guess = int(user_guess)
    else:
        print('please enter a number next time. ')
        continue

    if user_guess == random_number:
        print('you got it right!')
        break
    elif user_guess > random_number:
            print('you guessed above the number.')
    else:
            print('you guessed below the number')
        

print('you got it in' ,guesses, 'guesses.')
