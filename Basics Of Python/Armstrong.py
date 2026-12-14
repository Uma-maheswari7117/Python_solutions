n = int(input())
ar = 0
ori = n

while n > 0:
    digit = n % 10
    ar = ar + digit * digit * digit
    n = n // 10

if ar == ori:
    print("Armstrong")
else:
    print("Not")
