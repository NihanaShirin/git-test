num=int(input("Enter a four-digit number:"))
sum_digits=0
temp=num

while temp>0:
    sum_digits+=temp % 10
    temp//=10
print("sum of digits:",sum_digits)
