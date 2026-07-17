n=int(input("enter a number:"))
pal=n
rev=0
while pal>0:
    r=pal%10
    rev=rev*10+r
    pal=pal//10
if n==rev:
    print("palindrome number")
else:
    print("not palindrome number")