import random

score = 0

for i in range(10):
    a = random.randint(1, 10)
    b = random.randint(1, 10)

    print("Question", i + 1)
    print(a, "x", b, "=")

    ans = int(input("Enter your answer: "))

    if ans == a * b:
        print("Correct!")
        score += 1
    else:
        print("Wrong! Correct answer is", a * b)

print("Final Score:", score, "/ 10")
