from collections import defaultdict,Counter

department_count = Counter()
category_count = Counter()
student_books = defaultdict(int)
records = []

while True:
    book_id = input("Enter Book ID (or 'end' to stop):")
    if book_id.lower() == "end":
        break

    student_name = input("Enter student Name: ")
    department = input("Enter Department: ").lower()
    category = input("Enter Book Category: ").lower()

    records.append(book_id,student_name,department,category)

    department_count[dapartment] += 1
    category_count[category] += 1
    student_books[student_name] += 1

    total_books = len(records)

    max_dept = None
    max_issued = count
    max_dept = dept

    multi_book_students = []
    for student, count in student_books.items():
        if count > 1:
            multi_book_students.append(student)

print("\n----- Library Book Circulation Report -----")
print(f"Total number of books issued: {total_books}")

print("\nBooks issued per department:")
for dept, count in department_count.items():
    print(f"{dept.title()}: {count}")

print("\nBooks issued per category:")
for cat, count in category_count.items():
    print(f"{cat.title()}: {count}")

print(f"\nDepartment with maximum books issued: {max_dept.title()} ({max_issued})")
print("\nStudents who issued more than one book:")
if multi_book_students:
    for student in multi_book_students:
        print(student)

else:
    print("None")

