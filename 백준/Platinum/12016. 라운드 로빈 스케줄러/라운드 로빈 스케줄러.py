import sys
input = sys.stdin.readline

def update(i, diff):
	while i <= N:
		tree[i] += diff
		i += i & -i

def query(i):
	result = 0
	while i > 0:
		result += tree[i]
		i -= i & -i
	return result

N = int(input())
arr = list(map(int, input().split()))
tree = [0] * (N + 1)
tasks = []
for i in range(N):
	tasks.append((arr[i], i + 1))
	update(i + 1, 1)
tasks.sort()

ans = [0] * (N + 1)
done = 0
alive = N
for t, i in tasks:
	ans[i] = done + (t - 1) * alive + query(i)
	update(i, -1)
	done += t
	alive -= 1

for i in range(1, N + 1):
	print(ans[i])
