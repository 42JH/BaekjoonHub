import sys
input = sys.stdin.readline

def dfs(x):
	for y in graph[x]:
		if visited[y]:
			continue
		visited[y] = True
		if match[y] == -1 or dfs(match[y]):
			match[y] = x
			return True
	return False

n = int(input())
shark = [tuple(map(int, input().split())) for _ in range(n)]
graph = [[] for _ in range(n)]
for i in range(n):
	for j in range(n):
		if i == j:
			continue
		a = shark[i]
		b = shark[j]
		if a == b:
			if i < j:
				graph[i].append(j)
		elif a[0] >= b[0] and a[1] >= b[1] and a[2] >= b[2]:
			graph[i].append(j)
match = [-1] * n
ans = 0
for i in range(n):
	for _ in range(2):
		visited = [False] * n
		if dfs(i):
			ans += 1
print(n - ans)
