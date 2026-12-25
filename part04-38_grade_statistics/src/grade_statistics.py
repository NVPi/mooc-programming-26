
results = []
stats_points = 0
stats_exercise = 0
grades = [[], [], [], [], [], []]
fails = 0
n_students = 0

while True:
    user_results = input("Exam points and exercises completed: ")
    if not user_results:
        break
    if len(user_results) > 6:
        print("Too many characters")
    if len(user_results) < 7:
        results = "".join(user_results)
        points = results[0:2]
        exercise = results[2:6]
        points = int(points)
        exercise = int(exercise)
        e_points = exercise // 10
        grade = points + e_points
        n_students += 1
        
        
        if points < 10 or grade <= 14 :
            grades[0].append("*")
            fails += 1
        elif grade > 14 and grade <= 17:
            grades[1].append("*")
        elif grade > 17 and grade <= 20:
            grades[2].append("*")
        elif grade > 20 and grade <= 23:
            grades[3].append("*")
        elif grade > 23 and grade <= 27:
            grades[4].append("*")
        elif grade > 27 and grade <= 30:
            grades[5].append("*")
        






    stats_points += points
    stats_exercise += e_points
    stats_t = round((stats_points + stats_exercise) / n_students, 1)


    pass_percentage = round(((n_students - fails) / n_students) * 100, 1)





print("Statistics: ")
print(f"Points average: {stats_t}")
print(f"Pass percentage: {pass_percentage}")
print("Grade distribution: ")
print(f"5: {''.join(grades[5])}")
print(f"4: {''.join(grades[4])}")
print(f"3: {''.join(grades[3])}")
print(f"2: {''.join(grades[2])}")
print(f"1: {''.join(grades[1])}")
print(f"0: {''.join(grades[0])}")
