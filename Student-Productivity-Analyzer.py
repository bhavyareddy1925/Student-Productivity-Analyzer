
print("===== STUDENT PRODUCTIVITY ANALYZER =====")

name = input("Enter your name: ")

study = float(input("Enter study hours per day: "))
sleep = float(input("Enter sleep hours per day: "))
assignments = int(input("Enter assignments completed: "))
distractions = int(input("Enter distractions per day: "))

# Calculate score
score = 0

# Study score
if study >= 6:
    score += 35
elif study >= 4:
    score += 25
elif study >= 2:
    score += 15
else:
    score += 5

# Sleep score
if 7 <= sleep <= 9:
    score += 20
elif 6 <= sleep < 7:
    score += 15
else:
    score += 10

# Assignment score
if assignments >= 5:
    score += 25
elif assignments >= 3:
    score += 20
elif assignments >= 1:
    score += 10

# Distraction score
if distractions <= 2:
    score += 20
elif distractions <= 5:
    score += 10
else:
    score += 5

print("\n===== PRODUCTIVITY REPORT =====")
print("Student:", name)
print("Study Hours:", study)
print("Sleep Hours:", sleep)
print("Assignments Completed:", assignments)
print("Distractions:", distractions)
print("Productivity Score:", score, "/ 100")

if score >= 80:
    print("Status: Excellent")
    print("Suggestion: Keep up your good routine!")
elif score >= 60:
    print("Status: Good")
    print("Suggestion: Try to improve your study time.")
else:
    print("Status: Needs Improvement")
    print("Suggestion: Reduce distractions and study regularly.")