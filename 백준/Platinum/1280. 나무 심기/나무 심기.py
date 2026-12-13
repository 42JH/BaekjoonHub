import sys
input = sys.stdin.readline
MAX = 200000
MOD = 1000000007

def update(tree, i, diff):
	while i <= MAX:
		tree[i] += diff
		i += i & -i

def query(tree, i):
	result = 0
	while i > 0:
		result += tree[i]
		i -= i & -i
	return result

N = int(input())
cnt = [0] * (MAX + 1)
dist = [0] * (MAX + 1)
total = 0
ans = 1
for i in range(N):
	x = int(input()) + 1
	if i > 0:
		left_cnt = query(cnt, x)
		left_sum = query(dist, x)
		right_cnt = i - left_cnt
		right_sum = total - left_sum
		cost = (x * left_cnt - left_sum) + (right_sum - x * right_cnt)
		ans = ans * cost % MOD
	update(cnt, x, 1)
	update(dist, x, x)
	total += x

print(ans)
