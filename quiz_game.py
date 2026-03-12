print("Welcome to the economy quiz. ")

playing = input("Do you ant to play? ")
if playing.lower() != "yes":
    quit()

print("Okay! Let's play! :) ")
score = 0

ans = "gross domestic product"
ans_length = len(ans)
print(ans_length)
question = input("What does GDP stands for? ")
if question.lower() != "gross domestic product":
    print("false!")
else:
    print("correct!")
    score += 1


answer = input("What is the main goal of monetary policy in Pakistan? ")
if answer.lower() != "control inflation":
    print("false!")
else:
    print("correct!")
    score += 1


answer = input("What does SBP stands for in Pakistans economy? ")
if answer.lower() != "state bank of pakistan":
    print("false!")
else:
    print("correct!")
    score += 1


answer = input("What economic indicator measures average income per person? ")
if answer.lower() != "gdp per capita":
    print("false!")
else:
    print("correct!")
    score += 1


answer = input("Which country is expected to lead AI spending? ")
if answer.lower() != "united states of america":
    print("false!")
else:
    print("correct!")
    score += 1


answer = input("What's a major risk to global economy in 2026? ")
if answer.lower() != "geopolitical tensions":
    print("false!")
else:
    print("correct!")
    score += 1

print("END GAME! ")
print("you got " +str(score)+ " answers right. ")

print("you got " +str((score/6)*100)+ " % correct. ")