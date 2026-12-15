n = int(input())
nums = list(map(int, input().split()))

cur = 1
max = 1

for i in range(1, n):
    if nums[i] > nums[i - 1]:
        cur = cur + 1
        if cur > max:
            max = cur
    else:
        cur = 1

print(max)
