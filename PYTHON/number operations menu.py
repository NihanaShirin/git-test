while True:
    print("\n---Number Operations Menu---")
    print("1.Check Even or Odd")
    print("2.Find sum of Digits")
    print("3.Reverse a Number")
    print("4.Exit")

    choice=int(input("Enter your choice(1-4):"))
    if choice==1:
        num=int(input("Enter a number:"))
        if num % 2==0:
            print("The number is Even")
        else:
            print("The number is Odd")
    elif choice==2:
        num=int(input("Enter a number:"))
        sum_digits=0
        while num>0:
            sum_digits+=num%10
            num//=10
        print("sum of digits:",sum_digits)
    elif choice==3:
        num=int(input("Enter a number:"))
        reverse=0
        while num>0:
            reverse=reverse*10+num%10
            num//=10
        print("Reversed number:",reverse)
    elif choice==4:
        print("Exiting program...")
        break
    else:
        print("Invalid choice!please select between 1 and 4.")
        
