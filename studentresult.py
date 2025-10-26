def calculate_grade(avg):
    if avg >= 90:
        return "A+"
    elif avg >= 75:
        return "A"
    elif avg >= 60:
        return "B"
    elif avg >= 40:
        return "C"
    else:
        return "Fail"

def show_results(students):
    print("\n--- Student Results ---")
    print("{:<10} {:<8} {:<8} {:<8} {:<8} {:<8} {:<6}".format(
        "Name", "Sub1", "Sub2", "Sub3", "Total", "Avg", "Grade"))
    print("-" * 60)
    for s in students:
        print("{:<10} {:<8} {:<8} {:<8} {:<8} {:<8.2f} {:<6}".format(
            s["name"], s["sub1"], s["sub2"], s["sub3"], s["total"], s["avg"], s["grade"]))

def main():
    students = []
    n = int(input("Enter number of students: "))

    for i in range(n):
        print(f"\nEnter details for Student {i+1}:")
        name = input("Name: ")
        sub1 = int(input("Marks in Subject 1: "))
        sub2 = int(input("Marks in Subject 2: "))
        sub3 = int(input("Marks in Subject 3: "))

        total = sub1 + sub2 + sub3
        avg = total / 3
        grade = calculate_grade(avg)

        students.append({
            "name": name,
            "sub1": sub1,
            "sub2": sub2,
            "sub3": sub3,
            "total": total,
            "avg": avg,
            "grade": grade
        })

    show_results(students)

if __name__ == "__main__":
    main()
