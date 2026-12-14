arr = [4, 7, 2, 9, 10, 6, 3]
c = 0

for i in range(0, len(arr)):
    if arr[i] % 2 == 0:
        c = c + 1

print(c)
