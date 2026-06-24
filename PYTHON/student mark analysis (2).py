marks = []

while True:
    mark=int(input("Enter student mark(-1 to stop):"))
    if mark==-1:
        break
    marks.append(mark)
if len(marks)==0:
    print("No marks entered.")
else:
    total=0
    passed=0
    failed=0

    for m in marks:
        total+=m
        if m>=40:
            passed+=1
        else:
            failed+=1
    average=total/len(marks)
    print("\n---student Marks Analysis---")
    print("Total students :",len(marks))
    print("Highest Mark   :",max(marks))
    print("Lowest Mark    :",min(marks))
    print("Average Mark   :",average)
    print("passed students:",passed)
    print("failed students:",failed)

   
