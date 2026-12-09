import sys
input = sys.stdin.readline

def dfs(x):
	for y in graph[x]:
		if visited[y] or y == banned:
			continue
		visited[y] = True
		if match[y] == -1 or dfs(match[y]):
			match[y] = x
			return True
	return False

n = int(input())
arr = list(map(int, input().split()))
prime = [True] * 2001
prime[0] = prime[1] = False
for i in range(2, 2001):
	if prime[i]:
		for j in range(i * i, 2001, i):
			prime[j] = False

left = []
right = []
for x in arr:
	if x % 2 == arr[0] % 2:
		left.append(x)
	else:
		right.append(x)

ans = []
if len(left) == len(right):
	m = len(left)
	graph = [[] for _ in range(m)]
	for i in range(m):
		for j in range(m):
			if prime[left[i] + right[j]]:
				graph[i].append(j)
	for banned in graph[0]:
		match = [-1] * m
		cnt = 0
		for i in range(1, m):
			visited = [False] * m
			if dfs(i):
				cnt += 1
		if cnt == m - 1:
			ans.append(right[banned])
ans.sort()
if ans:
	print(' '.join(map(str, ans)))
else:
	print(-1)
