n=int(input("Enter number of students:"))
pass_count=0
fail_count=0
for i in range(1,n+1):
    marks=int(input(f"Enter marks of student{i}:"))

    if marks>=90:
       print("Grade:A")
       pass_count+=1
    elif marks>=75:
       print("Grade:B")
       pass_count+=1
    elif marks>=60:
       print("Grade:C")
       pass_count+=1
    else:
        print("Grade:Fail")
        fail_count+=1
print("\nTotal passed students:",pass_count)
print("Total Failed students:",fail_count)
