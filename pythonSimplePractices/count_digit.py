n=int(input("enter a number:"))
count=0
while n>0:
    last_ditit=n%10
    count+=1
    n=n//10
print(f"total digit in the number is {count}")    
