score = 0
print("Welcome to the Mini Tech & AI Quiz! ")
name = input("what is your name ")
print("Good luck, " + name + "!\n")

# Question 1
answer1 = input("1. what does AI stand for? ").lower()
if answer1 == "artificial intelligence":
    print("Correct!")
    score += 1
else:
    print("Not quite! it stands for artificial intelligence.")

# Question 2
answer2 = input("2. Which language are we coding in right now? (Python / Java / C++): ").lower()
if answer2 == "python":
    print("spot on!")
    score += 1
elif answer2 == "java" or answer2 == "c++":
    print("Good guess, those are real languages, but we are using Python!")
else:
    print("Nope, it is Python!")
    # Question 3
answer3 = input("3. What is the name of the website where developers save and share their code? ").lower()
if answer3 == "github" or answer3 == "github.com":
    print("Correct! GitHub is where your portfolio lives!")
    score += 1
else:
    print("Not quite! It is GitHub.")

print("Your current score is:", score)
if score == 2:
    print("Rank: Future AI Engineer! Full marks!")
elif score == 1:
    print("Rank: Tech Apprentice! Solid start!")
else:
    print("Rank: Beginner! Keep practising!")

    
