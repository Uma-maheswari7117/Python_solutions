a=int(input())
rev=0
ori=a
while a>0:
  digit=a%10
  rev=rev*10+digit
  a=a//10
if(rev==ori):
  print("Palindrome")
else:
  print("Not")
  
