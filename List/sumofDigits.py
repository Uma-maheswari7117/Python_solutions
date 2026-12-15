n = int(input())
numbers = list(map(int, input().split()))

total = 0

for nums in numbers:
    total += nums

print(total)
