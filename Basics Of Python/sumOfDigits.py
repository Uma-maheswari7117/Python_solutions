n=int(input())
sum=0

for i in range(n):
   digit=n%10
   sum=sum+digit
   n=n//10
  
print(sum)
