score1 = int(input("Enter the score test 1: "))
score2 = int(input("Enter the score test 2: "))
score3 = int(input("Enter the score test 3: "))

total = score1 + score2 + score3
average = total / 3

print(f"The average score is: {average}")
if average == 95:
    print("Excellent performance!")
    print("keep up the good work!")
