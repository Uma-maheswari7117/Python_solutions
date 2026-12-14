n = int(input())
ori = n
sum = 0

while n > 0:
    digit = n % 10
    n = n // 10

    rev = 1
    for i in range(1, digit + 1):
        rev = rev * i

    sum = sum + rev

if sum == ori:
    print("Strong Number")
else:
    print("Not Strong Number")
