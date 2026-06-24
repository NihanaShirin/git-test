def student_grade(m1,m2,m3):
    total=m1+m2+m3
    avg=total/3
    if avg>=90:
        grade='A'
    elif avg>=75:
        grade='B'
    else:
        grade='C'
    return total,grade
print('student 1::Total::Grade=',student_grade(80,75,90))
print('student 2::Total::Grade=',student_grade(60,55,70))
print('student 3::Total::Grade=',student_grade(95,90,93))
