n=int(input("enter a number:"))
x=len(str(n))
temp=n
sum=0
while (temp>0):
    r=temp%10
    sum=sum+r**x
    temp=temp//10
if (n==sum):
    print("armstrong number")
else:
    print("not armstrong number")