from collections import defaultdict, Counter

# Data storage
marks_data = defaultdict(list)         #student-> list of marks
attendence_data = defaultdict(Counter)  #student-> P/A count
subject_topper = defaultdict(lambda:("",0))   # subject-> (name,marks)

while True:
    name = input("Enter student name(or 'stop' to finish):")

    if name.lower() == "stop":
        break

    subject = input("Enter subject:")
    marks = int(input("Enter marks:"))
    attendance = input("Enter attendence (P/A):").upper()

    #store marks
    marks_data[name].append(marks)

    #store attendance
    attendance_data[name][attendance] + = 1

    #subject-wise topper
    if marks > subject_topper[subject][1]:
        subject_topper[subject] = (name, marks)

print("\n--- Average Marks of Each student ---")
for student, marks_list in marks_data.items():
    avg =sum(marks_list)/ len(marks_list)
    print(student, ":",avg)

print("\n--- Attendance Count ---")
for student, count in attendance_data.items():
    print(student, "-> present:", count['p'], "Absent:", count['A'])

print("\n--- Students with Attendance Below 75% ---")
for student, count in attendance_data.items():
    total = count['p'] + count ['A']
    if total > 0:
        percentage = (count['p'] / total) * 100
        if percentage < 75:
            print(student,"-",percentage, "%")

print("\n--- Subject-Wise Highest Scorer ---")
for subject,data in subject_topper.items():
    print(subject, "->",data[0], "with marks", data[1])

