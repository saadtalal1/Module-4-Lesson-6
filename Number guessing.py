import random

while True:
    name=input("May I get your name?")
    print("Hello",name,", today we shall play a game of number guessing between 0-100.")
    random_num=random.randint(0,101)
    if random_num%2==0:
            print("The number I'm thinking of is even.")
    else:
            print("The number I'm thinking of is odd.")

    for i in range(4):
        guess=int(input("Please take your guess."))
        if guess==random_num:
            print("Nice, you got it correct.")
        else:
            print("No, please try again")
            if guess>random_num:
                print("too high")
            else:
                print("too low")
    print("My number was actually",random_num)
    retry=input("Would you like to try again? Type yes or no.").lower()
    if retry=="no":
            print("Thank you for playing.")
            break

