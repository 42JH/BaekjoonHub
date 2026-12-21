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
arr = [0] + list(map(int, input().split()))
tree = [0] * (N + 1)
for i in range(1, N + 1):
	update(i, arr[i])

M = int(input())
change = []
question = []
for _ in range(M):
	cmd = list(map(int, input().split()))
	if cmd[0] == 1:
		change.append((cmd[1], cmd[2]))
	else:
		question.append((cmd[1], cmd[2], cmd[3], len(question)))

question.sort()
ans = [0] * len(question)
now = 0
for k, i, j, idx in question:
	while now < k:
		pos, val = change[now]
		update(pos, val - arr[pos])
		arr[pos] = val
		now += 1
	ans[idx] = query(j) - query(i - 1)

for x in ans:
	print(x)
