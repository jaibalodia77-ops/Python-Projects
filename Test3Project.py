students = {
    "Kevin": 85,
    "Sophia": 68,
    "Albert": 96,
    "Ellen": 98,
    "Rick": 74,
}
for name,score in students.items():
    print(name,":", score)
average = sum(students.values())/len(students)
print("The class average is", average)
highest_scorer = max(students, key=students.get)
print("The highest scorer is", highest_scorer, "=", students[highest_scorer])
lowest_scorer = min(students, key=students.get)
print("The lowest scorer is", lowest_scorer, "=", students[lowest_scorer])
