import sys
from functools import cmp_to_key
input = sys.stdin.readline

def compare(a, b):
	if a + b > b + a:
		return -1
	if a + b < b + a:
		return 1
	return 0

k, n = map(int, input().split())
nums = [input().strip() for _ in range(k)]
big = max(nums, key=int)
for _ in range(n - k):
	nums.append(big)
nums.sort(key=cmp_to_key(compare))
print(''.join(nums))
